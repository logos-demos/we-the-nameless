# Gilgamesh commentary workspace

Active edition: Andrew George stanza boundaries with traceable cuneiform readings.
This continues the former `babylon-gilgamesh2` project.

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
- 🟢 Text: 580 editorial passages, 580 paired passages, 12 chapters/sections.
- 🟢 Import: English follows the supplied Andrew George PDF, retaining its printed stanza boundaries and poetic lines. Only Standard Babylonian text and its Akkadian Tablet XII appendix are included. Restored and inferred spellings use the palest gray; every supplied spelling retains its evidence. Untranslated lacunae supply no invented words. No book has been built.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- 🟢 Cuneiform: 580 sign renderings with preservation attached to each sign; black for intact, gray for damaged or uncertain, and the palest gray for restored or inferred spellings.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Andrew George](sources/george-gilgamesh.pdf).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone builds and opens `build/master.pdf`. See [the shared guide](../README.md).
<!-- logos:status:end -->


## This second edition

The earlier Sandars edition is preserved in [../demos/babylon-gilgamesh/](../demos/babylon-gilgamesh/). This edition replaces Sandars with Andrew George’s supplied PDF: 580 stanzas, twelve tablets, and 19,825 English words. The long PDF introduction, later Sumerian poems and explicitly labelled older insertions are excluded; the Akkadian Tablet XII appendix is included. Eight stanzas continue across page turns without creating arbitrary new blocks.

The original column contains cuneiform alone, with no `x` or other placeholder. Black marks preserved signs, gray marks damage, and the palest gray marks restoration or inference. Missing words use identified spelling parallels first; 61 reconstructed forms require explicit editorial syllabic spellings. Their evidence and uncertainty remain in the corpus.

**Twelve older readings still require collation before this can be certified as an exact bilingual publication text.** See [the editorial review](EDITORIAL-REVIEW.md). They are also explained beside the affected verses. Text validation and glyph checks pass; no book was built.

[Text, signs and reconstruction](sources/PROVENANCE.md) explains the sources, preservation marks, spelling inference, excluded matter, original comments and commands that validate without building.

Verification: 60 focused regression checks passed, including the unchanged first edition and synthetic shared-pipeline checks. The reproducibility and original-directory audit is saved in `validation.json.gz`.
