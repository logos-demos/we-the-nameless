# Signs, words, witnesses and verse divisions

The build reads the frozen sources here. It does not contact a website or run a
language model. The reviewed Sandars English, its 490 verse blocks, and authored
commentary remain in place. The new rendering changes the original column.

## What was recovered

`signs.json.gz` contains 3,179 numbered source entries: all twelve Standard
Babylonian tablets (2,683 entries), and the Old Babylonian II, III, VA+BM and IM
captures. These entries include ranges and damaged or missing passages, so this
count is not a claim of 3,179 complete surviving poetic lines. It preserves 150
chapter-local manuscript records and 74,745 sign tokens across their witnesses.
The `display` section additionally projects all 2,016 source selections in
`paired-lines.json.gz`, including its SEAL and Sumerian passages.

| File | Contents |
| --- | --- |
| `signs.json.gz` | Full projection: reconstructed words, syllabic signs, physical states, reading flags, explicit word alignments, lemmas, source translations, manuscripts, variants, metrical and section markers, and the chosen display spellings. |
| `signs.tsv.gz` | One row per sign token in the reviewed source selections. Includes reading, whole normalized word where aligned, lemma, state, physical condition, museum label, provenance and exact source identity. Compound signs can occupy several Unicode characters. |
| `cuneiform-clean.txt.gz` | One numbered source entry per row. Unicode composite assembled from explicitly aligned manuscript words, with no editorial bracket clutter. Unidentified signs use `x`; unknown-length gaps use `…`. |
| `sign-values.json.gz` | Retained Unicode mapping and evidence for additional mappings uniquely recovered from earlier saved eBL converter returns. Rebuilding the projection does not require the ignored converter cache. |
| `ebl-I.json.gz` … `ebl-XII.json.gz` | Full, unchanged eBL display responses, now retained as authoritative inputs rather than ignored caches. Includes information omitted by the smaller projection. |
| `old-babylonian-*.json.gz` | Full eBL responses for the older recensions. |
| `paired-lines.json.gz` | Existing reviewed source identities, supplemental transliterations and paragraph translations; unchanged. |
| [`../VERSE-DIVISIONS.md`](../VERSE-DIVISIONS.md) | Separately editable poetic reference with source numbering, parallel-line groups, caesuras, sections, repeated lines and source English. It does not drive the current verse blocks. |

These are Unicode sign identities, not drawings or facsimiles of individual
tablets. A logogram or determinative is not necessarily a pronounced syllable.
The original sign reading, type and role remain available; no syllabic expansion
or English word gloss has been invented.

## Relationship to Great Library

Investigation on 2026-10-29 started at the requested
[Gilgamesh reader](https://greatlibraryproject.com/epic-of-gilgamesh.html), its
[library](https://greatlibraryproject.com/), and the supplied screenshot.
The browser retrieval exposed the reader's static JavaScript shell rather than
its rendered text. Direct HTTP retrieval failed DNS in this environment. Attempts
to retrieve `shelf-data.js`, `js/shelf-data.js`, `assets/shelf-data.js`, `reader.js`,
`epic-of-gilgamesh.js` and likely data paths through the browsing tool also failed.
Those JavaScript names other than the user's `shelf-data.js` were probes, not
verified dependencies. No Great Library repository was located. **The site's
JavaScript and its exact composite/selection rules were not recovered.**

The comparable scholarly source is the
[electronic Babylonian Library Gilgamesh edition](https://www.ebl.lmu.de/corpus/L/1/4),
whose complete display responses were already captured here. Its upstream
[frontend](https://github.com/ElectronicBabylonianLiterature/ebl-frontend) and
[API](https://github.com/ElectronicBabylonianLiterature/ebl-api) are public.
This source demonstrably supplies the requested kinds of data: SB I:3 identifies
**K.2756 C, Nineveh**, with the damaged readings `i#-mu#-ru#` explicitly aligned to
the normalized word `īmuru`. Another witness for that same word is **Rm.785,
Babylon**, with intact `i-mu-ru`. These are the named witnesses in the user's
examples, and the syllables/whole word in the screenshot. This establishes the
availability of comparable primary data; it does not prove what JavaScript or
selection algorithm Great Library uses.

Great Library's [license page](https://greatlibraryproject.com/license.html)
distinguishes ancient source text from its own English and annotations. No bulk
Great Library translations, glosses or notes were copied. The retained modern
English is the already supplied local Sandars/eBL/SEAL/ETCSL material, with its
existing credits. eBL chapter-specific editors, revisers and translators are
retained in `sources[].credit` and in each raw response; the English is credited
to Andrew R. George where the capture so specifies.

## Reading the schema

The JSON has `schema: 1` and these main collections:

- `sources`: logical file paths, decompressed SHA-256 hashes, original API URLs
  and chapter credits. Imports reject changed source captures.
- `manuscripts[capture_filename][id]`: the source's museum number, provenance,
  period, siglum, notes and bibliographic metadata. IDs are local to a chapter.
- `lines["SB|1|3"]`: the exact numbered source entry. All variants retain their
  reconstruction tokens and manuscript spellings. `translations` keeps the
  original markup and range extents, rather than pretending every translation
  is independent of neighbouring lines.
- `variants[].manuscripts[].words[]`: the manuscript word's ATF, sign sequence,
  whole normalized Babylonian word, lemma and explicit `reconstruction_index`.
  That index refers to the source's reconstruction token array, including
  metrical tokens. It is not a guessed ordinal among visible words.
- `composite_words`: one spelling per normalized word, selected only among
  explicitly aligned words. Preference is fewer unknown, restored and damaged
  signs, then more intact signs, with stable source order breaking ties. This is
  a useful clean reading, not a new critical edition. Every selection names its
  actual manuscript; a normalized word without an aligned witness retains `x`.
- `display[source_line_id]`: the exact manuscript selected by the existing
  Sandars concordance, or its explicitly named parallel. This is the spelling
  actually used for the PDF. Sumerian text remains an ETCSL composite and does
  not pretend to come from a single named tablet.

Each sign retains `glyph`, `reading`, `atf`, physical `condition`, `uncertain`,
`supplied`, `unidentified`, `encoding_missing`, and the original eBL enclosures,
flags and erasure status when present. A compound's glyph can contain more than
one Unicode character; the renderer wraps each character separately with the
compound's source state. `source` records the capture, museum label, provenance,
manuscript ID, column labels, manuscript line and reconstructed line identity.
Supplemental sources instead identify their URL and named witness or composite.

`normalized: null` means the source supplies no explicit word alignment. It is
common for unread signs and occasionally occurs with readable or ditto signs.
The complete normalized line and all manuscript words remain available, but no
unsupported word correspondence is asserted. ETCSL and syllabically edited SEAL
passages do not always supply normalized whole words. Parenthesized normalized
SEAL words are retained when explicit. Line translations and lemmas support later
word-translation work; they are not claimed to be word-by-word glosses.

## The four printed shades

| Macro in `master.tex` | Gray value | Meaning |
| --- | --- | --- |
| `\sv{…}` | 0.00, black | An identified sign preserved without a damage or uncertainty flag. |
| `\sd{…}` | 0.32 | Damaged, possibly lost, erased, or an uncertain reading. |
| `\sr{…}` | 0.60 | A restored/supplied sign, including a sign borrowed from the concordance's explicitly named parallel. |
| `\su{…}` | 0.76 | Unidentified sign, unknown-length gap, unattested spelling, or unavailable Unicode encoding. |

These are preservation categories, not numerical probabilities of a translation
being right. A damaged but confidently read sign is still marked damaged. A
well-supported restoration is still restored. Physical loss and reading
uncertainty remain separate in the data. An encoding gap is explicitly marked
as such, rather than falsely reporting that a tablet is broken.

eBL `BROKEN_AWAY` enclosures indicate restoration, `#` damage and `?` reading
uncertainty; omissions and removals remain separate facts. The supplemental
ETCSL convention `/…\` means partial damage, as documented in its
[display conventions](https://etcsl.orinst.ox.ac.uk/display.htm). SEAL's half
brackets indicate damage and square brackets restoration. The parser carries
these states across words and through brackets embedded within a sign reading.
SEAL alternatives retain their source text rather than choosing a reading.

The master uses native gray ink, scoped per character. Long words retain sign
break opportunities. Color and monochrome PDFs use the same four grays; the
monochrome PDF conversion preserves neutral ink instead of flattening it to
black. The plain cuneiform and all annotations remain available independently
of these TeX commands. The EPUB continues to use plain cuneiform.

## Reproduce without building a book

From `logos/`:

```sh
python3 bin/gilgamesh.py --prepare
python3 bin/logos.py import gilgamesh
make gilgamesh-validate
python3 -m unittest discover -s bin/tests -v
```

Preparation reads frozen local files and rewrites the derived projection and
`VERSE-DIVISIONS.md`; save any editorial changes to that reference before
deliberately regenerating it. Ordinary import/normalize does not rewrite the
verse reference. Commentary survives import/normalization. No book was built
for this work; existing deliverables need an explicitly requested future build.

Inspect with ordinary gzip/JSON/TSV tools:

```sh
gzip -cd babylon-gilgamesh/sources/signs.tsv.gz | head
gzip -cd babylon-gilgamesh/sources/cuneiform-clean.txt.gz | head
```
