# Gilgamesh commentary workspace

Active edition: Andrew George’s second-edition English with retained, traceable cuneiform spans.
This continues the former `babylon-gilgamesh2` project.

English translations now live in `nt/andrew-george/`, `nt/nk-sanders/` and
`nt/logos-demos/`. `make logos` builds and opens `build/logos-demos/master.pdf`:
a complete literary adaptation using George’s passage and line structure,
with Sandars’s diction and phrasing wherever the underlying meaning agrees.
All 566 references and 2,492 poetic lines remain, including Tablet XII.
See [the editorial method and text format](nt/README.md#logos-demos).

`make sanders` builds `build/nk-sanders/master.pdf`; `make sanders-bw` builds
`build/nk-sanders-bw/master.pdf`. Both select Sandars English at typesetting time,
retain the reference originals and commentary, and insert lettered passages for
additional material. The existing chapter TeX still contains George, and the
default build retains its poetic lines. The Logos Demos selection also prints
each poetic line separately. No book was built for these changes.

`make translations-check` re-extracts the supplied PDF and verifies complete
text coverage. `make translations-test` checks conservation, omission handling,
commentary preservation, and the selection hook with synthetic TeX fixtures.
`make translations-review` writes a side-by-side TSV to
`build/translation-concordance.tsv`. See [the translation interface](nt/README.md)
and [the Sandars alignment and provenance](sources/NK-SANDERS.md).

Run `make` to build and open `build/master.pdf`; LaTeX intermediates and its
font cache stay in `build/`. `make build-pdf` builds without opening the PDF.
Run `make help` for publishing commands; `make pdf`, `make ebook`, `make kdp` and `make lulu`
build this book. From the project root, use `make gilgamesh` and its format suffixes.

Reference translation PDFs are in `translations/`; extracted English text and
the Logos Demos introduction and outro are here. Artwork is in `img/`, and
the supplied Library of Erech data is in `src/0-library-of-erech/`. Frozen
build inputs remain in `sources/`, editable parallel text and commentary in
`tex/`, print packages in `pub/`, and EPUBs in `ebook/`.

<!-- logos:status:start -->
# Gilgamesh

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Sources: Supplied Andrew George PDF; frozen Erech and eBL word/witness data; ORACC Sign List for additional encodings.
- 🟢 Structure: Standard Babylonian Tablets I–XI and the Akkadian Tablet XII appendix; printed Andrew George stanza boundaries.
- 🟢 Text: 566 editorial passages, 566 passages retaining original spans, 12 chapters/sections.
- 🟢 Import: English in Tablets I–XI follows the supplied second-edition transcription, retaining its poetic lines. Newly recovered stanzas share adjacent original spans where separate cuneiform has not been collated. Only Standard Babylonian text and its Akkadian Tablet XII appendix are included. Restored and inferred spellings use the palest gray; every supplied spelling retains its evidence. Untranslated lacunae supply no invented words. No book has been built.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- 🟢 Cuneiform: 566 sign renderings with preservation attached to each sign; black for intact, gray for damaged or uncertain, and the palest gray for restored or inferred spellings.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Andrew George](sources/george-gilgamesh.pdf).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone builds and opens `build/master.pdf`. See [the shared guide](../README.md).
<!-- logos:status:end -->


## Original George import (before the English revision)

The earlier Sandars edition is preserved in [../demos/babylon-gilgamesh/](../demos/babylon-gilgamesh/). This edition replaces Sandars with Andrew George’s supplied PDF: 580 stanzas, twelve tablets, and 19,825 English words. The long PDF introduction, later Sumerian poems and explicitly labelled older insertions are excluded; the Akkadian Tablet XII appendix is included. Eight stanzas continue across page turns without creating arbitrary new blocks.

The original column contains cuneiform alone, with no `x` or other placeholder. Black marks preserved signs, gray marks damage, and the palest gray marks restoration or inference. Missing words use identified spelling parallels first; 61 reconstructed forms require explicit editorial syllabic spellings. Their evidence and uncertainty remain in the corpus.

**The original import recorded twelve reading differences; these are historical after the English revision. Exact bilingual collation remains unfinished.** See [the editorial review](EDITORIAL-REVIEW.md). They are also explained beside the affected verses. Text validation and glyph checks pass; no book was built.

[Text, signs and reconstruction](sources/PROVENANCE.md) explains the sources, preservation marks, spelling inference, excluded matter, original comments and commands that validate without building.

Verification: 60 focused regression checks passed, including the unchanged first edition and synthetic shared-pipeline checks. The reproducibility and original-directory audit is saved in `validation.json.gz`.

## George second-edition English revision

Tablets I–XI now contain all 585 Standard Babylonian stanzas (2,339 poetic
lines) from [the supplied transcription](gilgamesh-andrew-george-pages-34-82.md).
This includes Gilgamesh’s chest measurement, restored descriptions and speeches,
and the expanded Forest of Cedar episode. Passages formerly assigned to the end
of Tablet IV now follow their placement in Tablet V. Tablet XII remains unchanged:
the supplied range contains its editorial introduction but not its translation.
Explicitly labelled Old/Middle Babylonian and Hittite supplements remain excluded,
following the existing edition’s scope.

There are now 566 numbered passages, including Tablet XII. Where a recovered
stanza has no separately collated original, it shares the preceding passage’s
original span. Superseded fragments are regrouped with their revised passage.
All existing cuneiform signs and commentary are retained. This revision corrects
the English; it does not certify a new sign-by-sign bilingual alignment.

[The concordance](sources/second-edition-concordance.tsv) maps every included
source stanza to its current passage and previous verse numbers. `corpus.json.gz`
is authoritative for normalization; each revised record retains the transcription’s
raw lines and source stanza IDs. The frozen first-George-edition extraction in
`sources/george-stanzas.json.gz` is historical: reimporting that PDF would restore
the older English. Use normalization to preserve this revision.

Verified without building: complete source-line coverage and order, corpus/Markdown/
TeX consistency, unchanged Tablet XII, retained sign evidence and commentary,
and successful text export. No book was built.
