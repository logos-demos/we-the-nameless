"""The Sandars concordance conserves English and exposes its source limits."""
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import editorial
import pipeline
import sandars
from storage import read_json, read_text, stored_path, write


class SandarsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = pipeline.books('gilgamesh')[0]
        cls.directory = pipeline.HERE / cls.book['id']
        cls.corpus = sandars.acquire(cls.book)

    def previous(self, chapter, unit):
        return next(r for r in self.corpus['records']
                    if r['chapter'] == chapter and unit in r['previous_units'])

    def fixture(self, root):
        directory = root / self.book['id']
        paths = {s['path'] for s in self.corpus['sources']}
        for relative in paths:
            source = stored_path(self.directory / relative)
            target = directory / relative
            if source.suffix == '.gz':
                target = Path(str(target) + '.gz')
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        return directory

    def test_complete_english_against_the_independent_pdf_extraction(self):
        text = read_text(self.directory / 'sources/sandars-eog.txt')
        text = text[text.index('\f', text.index('GLOSSARY OF NAMES')):]
        headings = [title.upper() for title in self.corpus['chapter_titles'].values()] + ['GLOSSARY OF NAMES']
        positions = [list(re.finditer(r'^\s*' + re.escape(title) + r'\s*$', text, re.M))[0]
                     for title in headings]
        for index, chapter in enumerate(self.corpus['chapter_titles']):
            body = text[positions[index].end():positions[index + 1].start()]
            body = re.sub(r'\f\s*[1-7]\s*$', '', body).replace('\f', '')
            body = re.sub(r'(?<=\w)-\n\s*(?=[a-z])', '-', body)
            for correction in self.corpus['english_capture_corrections']:
                body = body.replace(correction['before'], correction['after'])
            actual = ''.join(r['nt'] for r in self.corpus['records'] if r['chapter'] == chapter)
            # The existing edition normalizes the opening WILL to lower case.
            self.assertEqual(re.sub(r'\s+', '', actual).casefold(),
                             re.sub(r'\s+', '', body).casefold(), chapter)

    def test_source_lines_are_not_duplicated_across_adjacent_verses(self):
        previous = None
        for row in self.corpus['records']:
            keys = row['source_line_ids']
            self.assertEqual(len(keys), len(set(keys)))
            if previous and previous['chapter'] == row['chapter']:
                self.assertFalse(set(previous['source_line_ids']) & set(keys))
            previous = row

    def test_recovered_scenes_use_their_actual_recensions(self):
        cases = [('02', '7', 'ETCSL-1.8.1.5', 'Huwawa-A'),
                 ('02', '85', 'SEAL', 'harmal1'),
                 ('02', '89', 'SEAL', 'schoyen2'),
                 ('02', '141', 'SEAL', 'ishchali'),
                 ('02', '142', 'SEAL', 'ishchali'),
                 ('05', '3', 'SEAL', 'atrahasis-I'),
                 ('07', '7', 'ETCSL-1.8.1.3', 'Death')]
        for chapter, unit, family, tablet in cases:
            row = self.previous(chapter, unit)
            self.assertIn((family, tablet), {(r['family'], r['tablet']) for r in row['source_references']})
            self.assertRegex(row['cuneiform'], '[\U00012000-\U0001254f]')
            self.assertTrue(row['source_translations'])

    def test_gaps_never_borrow_a_transcription(self):
        gaps = [r for r in self.corpus['records'] if r['pairing_status'] == 'unmatched']
        self.assertEqual(len(gaps), 7)
        self.assertFalse(self.corpus['pairing_review']['all_counterparts_verified'])
        for row in gaps:
            self.assertFalse(row.get('cuneiform'))
            self.assertFalse(row['source_references'])
            self.assertIn('not verified', row['ot'])
            self.assertTrue(row['review_notes'])
        for row in self.corpus['records']:
            if row not in gaps:
                self.assertRegex(row['cuneiform'], '[\U00012000-\U0001254f]')

    def test_import_preserves_the_review_without_an_alignment_model(self):
        with patch.object(editorial, 'Embeddings', side_effect=AssertionError('model must not run')):
            corpus = sandars.acquire(self.book)
            self.assertIs(editorial.refine(self.book, corpus), corpus)
        self.assertEqual(corpus, self.corpus)

    def test_changed_capture_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(sandars, 'HERE', Path(tmp)):
            directory = self.fixture(Path(tmp))
            write(directory / 'sources/seal-harmal1-web.txt', 'A different capture')
            with self.assertRaisesRegex(ValueError, 'source changed'):
                sandars.acquire(self.book)

    def test_reordered_english_is_rejected_even_with_valid_verse_hashes(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(sandars, 'HERE', Path(tmp)):
            directory = self.fixture(Path(tmp))
            path = directory / 'sources/sandars-concordance.json'
            data = read_json(path)
            left, right = data['entries'][:2]
            for field in ('nt', 'english_sha256'):
                left[field], right[field] = right[field], left[field]
            write(path, data)
            with self.assertRaisesRegex(ValueError, 'lost or reordered'):
                sandars.acquire(self.book)

    def test_restored_local_lacunae_name_an_identical_attested_parallel(self):
        sources = read_json(self.directory / 'sources/paired-lines.json')['lines']
        edition = read_json(self.directory / 'sources/ebl-edition.json')
        originals = {(t['number'], line['label']):line for t in edition['tablets'] for line in t['lines']}
        restored = [line for line in sources.values() if line.get('cuneiform_parallel')]
        self.assertTrue(restored)
        for line in restored:
            ref = line['cuneiform_parallel']
            parallel = originals[ref['tablet'], ref['line']]
            normalize = lambda text: re.sub(r'[\[\]⌈⌉⌊⌋|?!#\s]', '', text)
            self.assertEqual(normalize(line['ot']), normalize(parallel['ot']))
            self.assertEqual(line['atf'], parallel['witness_atf'])
            self.assertEqual(line['witness'], parallel['witness'])
            self.assertTrue(line['cuneiform'].startswith('['))


if __name__ == '__main__':
    unittest.main()
