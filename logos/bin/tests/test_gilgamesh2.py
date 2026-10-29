"""The independent George edition preserves printed stanzas and visible loss."""
from collections import Counter
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gilgamesh2 as g
import pipeline
from storage import digest, read_json
from verses import parse


class GeorgeEditionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = pipeline.books('gilgamesh2')[0]
        cls.directory = pipeline.HERE / cls.book['id']
        cls.corpus = read_json(cls.directory / 'corpus.json')
        cls.stanzas = read_json(cls.directory / 'sources/george-stanzas.json')['stanzas']

    def test_english_and_boundaries_are_the_frozen_pdf_stanzas(self):
        records = self.corpus['records']
        self.assertEqual(len(records), 580)
        self.assertEqual({r['chapter'] for r in records}, {f'{n:02}' for n in range(1, 13)})
        for row, stanza in zip(records, self.stanzas):
            self.assertEqual(row['nt_lines'], stanza['nt_lines'])
            self.assertEqual(row['nt'], pipeline.clean(' '.join(stanza['nt_lines'])))
            self.assertEqual(row['source_line_ids'], stanza['source_line_ids'])
            self.assertEqual(row['pdf'], stanza['pdf'])
        self.assertTrue(self.corpus['preserve_source_boundaries'])
        self.assertTrue(records[0]['nt'].startswith('He who saw the Deep,'))
        self.assertTrue(records[-1]['nt'].rstrip("'\"’”").endswith('the street.'))

    def test_no_placeholders_are_printed_as_cuneiform(self):
        states = Counter()
        for row in self.corpus['records']:
            self.assertTrue(row['cuneiform'])
            self.assertTrue(all(c == ' ' or 0x12000 <= ord(c) <= 0x1254f
                                for c in row['cuneiform']))
            self.assertEqual(''.join(s['glyph'] for s in row['cuneiform_signs']), row['cuneiform'])
            self.assertEqual(' '.join(''.join(s['glyph'] for s in line)
                                     for line in row['cuneiform_line_signs']), row['cuneiform'])
            for sign in row['cuneiform_signs']:
                if sign['state'] != 'space':
                    self.assertTrue(sign['source'])
                    states[sign['state']] += 1
                    if sign.get('supplied') or sign.get('condition') == 'missing':
                        self.assertEqual(sign['state'], 'restored')
        self.assertEqual(set(states), {'intact', 'damaged', 'restored'})

    def test_source_preservation_survives_inside_one_word(self):
        word = dict(tr='īmuru', ref='amāru', wc=dict(ms='I:1', cun='o0i d0mu b0ru'))
        result = g.erech_word(word, dict(source_line='SB|1|1'),
                              dict(i='𒄿', mu='𒈬', ru='𒊒'), 'SB|1|1')
        self.assertEqual([s['state'] for s in result['signs']], ['intact', 'damaged', 'restored'])

    def test_spelling_search_preserves_distinct_akkadian_consonants(self):
        self.assertEqual(g.form('ḫassu'), g.form('hassu'))
        self.assertEqual(g.form('šadû'), g.form('šadu'))
        self.assertNotEqual(g.form('šēru'), g.form('ṣēru'))
        self.assertNotEqual(g.form('ṣēru'), g.form('sēru'))
        self.assertNotEqual(g.form('ṭābu'), g.form('tābu'))

    def test_reading_doubt_is_gray_even_when_the_sign_is_physically_preserved(self):
        word = dict(tr='īmuru', ref='amāru', wc=dict(ms='I:1', cun='o0i o0mu o0ru'),
                    spell=[['I:1', 'i-mu?-ru', 'o0i o0mu o0ru']])
        result = g.erech_word(word, {}, dict(i='𒄿', mu='𒈬', ru='𒊒'), 'SB|1|1')
        self.assertEqual(result['signs'][1]['condition'], 'preserved')
        self.assertTrue(result['signs'][1]['uncertain'])
        self.assertEqual(result['signs'][1]['state'], 'damaged')
        word['wc']['cun'] = 'o0i d0mu o0ru'
        self.assertEqual(g.erech_word(word, {}, dict(i='𒄿', mu='𒈬', ru='𒊒'),
                                      'SB|1|1')['signs'][1]['condition'], 'preserved')

    def test_borrowed_spelling_is_pale_even_when_its_parallel_is_intact(self):
        parallel = dict(normalized='ana', source=dict(source_line='SB|1|1'),
                        atf='a-na', signs=[dict(glyph='𒀀', state='intact')])
        word = g.restored_word('ana', ['ana'], dict(source_line='SB|4|1'),
                                {'ana': [parallel]}, {}, {})
        self.assertEqual(word['source']['source_line'], 'SB|4|1')
        self.assertEqual(word['restoration']['source']['source_line'], 'SB|1|1')
        self.assertTrue(all(s['supplied'] and s['state'] == 'restored' for s in word['signs']))
        self.assertEqual(parallel['signs'][0]['state'], 'intact')

    def test_syllabic_inference_is_explicit_and_does_not_invent_unknown_words(self):
        word = g.restored_word('tûltu', ['tûltu'], {}, {}, {'tûltu': 'tu-ul-tu'},
                               {'tu': '𒌅', 'ul': '𒌌'})
        self.assertEqual(word['restoration']['method'], 'editorial-syllabic-spelling')
        self.assertEqual(''.join(s['glyph'] for s in word['signs']), '𒌅𒌌𒌅')
        with self.assertRaisesRegex(ValueError, 'explicit editorial decision'):
            g.restored_word('unattested', [], {}, {}, {}, {})

    def test_the_pdf_tablet_four_passages_follow_their_relocated_sources(self):
        by_id = {r['pdf_stanza_id']: r for r in self.corpus['records']}
        self.assertEqual(by_id['pdf-255']['chapter'], '04')
        self.assertEqual(by_id['pdf-255']['source_line_ids'], ['SB|5|103', 'SB|5|104'])
        self.assertEqual(by_id['pdf-262']['source_line_ids'], [f'SB|5|{n}' for n in range(49, 53)])
        refs = [key for r in self.corpus['records'] for key in r['source_line_ids']]
        self.assertEqual(len(refs), len(set(refs)))

    def test_page_turns_do_not_create_new_stanzas(self):
        by_id = {r['pdf_stanza_id']: r for r in self.corpus['records']}
        self.assertNotIn('pdf-664', by_id)
        instructions = by_id['pdf-663']
        self.assertEqual(instructions['pdf']['page'], 252)
        self.assertEqual(instructions['pdf']['continuations'][0]['page'], 253)
        self.assertIn('You must not wear sandals on your feet,', instructions['nt_lines'])
        self.assertIn('pdf-085', by_id)
        self.assertEqual(by_id['pdf-085']['source_line_ids'], ['SB|2|44', 'SB|2|45', 'SB|2|46'])

    def test_preservation_palette_has_three_distinct_shades_and_missing_is_palest(self):
        palette = self.book['sign_gray']
        self.assertLess(palette['intact'], palette['damaged'])
        self.assertLess(palette['damaged'], palette['restored'])
        self.assertEqual(palette['restored'], max(palette.values()))
        master = (self.directory / 'master.tex').read_text()
        for state, macro in [('intact', 'sv'), ('damaged', 'sd'), ('restored', 'sr')]:
            match = re.search(r'\\newcommand\{\\' + macro + r'\}\[1\]\{\{\\color\[gray\]\{([^}]+)\}', master)
            self.assertIsNotNone(match)
            self.assertEqual(float(match[1]), palette[state])

    def test_generated_verses_have_only_cuneiform_in_the_original_column(self):
        count = 0
        for path in (self.directory / 'tex').rglob('*.tex'):
            text = path.read_text()
            for args in parse(text):
                original = text[slice(*args[0])]
                self.assertIn(r'\cuneiform{', original)
                self.assertNotIn(r'\su{x}', original)
                self.assertNotIn('not verified', original)
                count += 1
        self.assertEqual(count, len(self.stanzas))

    def test_every_glyph_is_present_in_the_bundled_cuneiform_font(self):
        from fontTools.ttLib import TTFont
        with TTFont(pipeline.HERE / 'bin/fonts/NotoSansCuneiform-Regular.ttf') as font:
            coverage = font.getBestCmap()
        glyphs = {ord(c) for r in self.corpus['records'] for c in r['cuneiform'] if c != ' '}
        self.assertFalse(glyphs - coverage.keys())

    def test_frozen_inputs_and_generated_sources_are_valid(self):
        pipeline.validate(self.corpus, require_ready=True)
        pipeline.check_generated(self.book)
        for source in self.corpus['sources']:
            self.assertEqual(digest(self.directory / source['path']), source['sha256'])
        for source in read_json(self.directory / 'sources/signs.json')['sources']:
            self.assertEqual(digest(self.directory / source['path']), source['sha256'])
        for source in read_json(self.directory / 'sources/george-sign-values.json')['inputs']:
            self.assertEqual(digest(self.directory / source['path']), source['sha256'])

    def test_the_stanza_concordance_identifies_its_exact_pdf(self):
        source = read_json(self.directory / 'sources/george-stanzas.json')
        self.assertEqual(source['pdf_sha256'], digest(self.directory / source['source']))

    def test_epub_text_retains_the_same_gray_categories_without_exposing_transliteration(self):
        import publishing
        signs = [dict(glyph='𒀀', state='intact'), dict(glyph='𒈬', state='damaged'),
                 dict(glyph='𒊒', state='restored')]
        row = dict(division='01-fixture', chapter='01', unit='1', nt='Fixture.',
                   ot='unprinted transliteration', alignment='explicit-fixture',
                   cuneiform='𒀀𒈬𒊒', cuneiform_signs=signs)
        for bw in (False, True):
            files = publishing.epub_files(self.book, dict(complete=True, records=[row]), monochrome=bw)
            body = files['EPUB/chapter-0001.xhtml']
            self.assertNotIn('unprinted transliteration', body)
            for state in ('intact', 'damaged', 'restored'):
                self.assertIn(f'class="sign-{state}"', body)
                self.assertIn('.sign-' + state, files['EPUB/style.css'])


if __name__ == '__main__':
    unittest.main()
