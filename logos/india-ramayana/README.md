<!-- logos:status:start -->
# Ramayana

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [cltk/sanskrit_text_sacred_texts](https://github.com/cltk/sanskrit_text_sacred_texts). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 7 kandas, sargas, numbered shlokas.
- ⚪ OT extraction, NT acquisition, and aligned TeX: pending source acquisition and edition review.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Full source acquisition is blocked by shell DNS. Retry make fetch with network access, inspect the source files and stripped numeric labels, and add an edition-specific original-text adapter. English candidates are recorded, but are not downloaded or aligned.
- 🔴 Requested Brahmi is not supplied upstream. The original-text adapter must preserve Devanagari and add a separately verified Brahmi rendering.
- Use devangari/ (upstream spelling), retaining kanda/sarga/shloka IDs. latin/ contains Sanskrit transliteration, not English.
- Griffith is a candidate English translation. Its canto/verse arrangement is not automatically one-to-one with this Sanskrit edition.
- The upstream text uses Devanagari; Brahmi conversion remains a separate task.
- The inspected Mahabharata scraper removes numeric labels before writing text. Recover verse numbering from the original source HTML rather than relabeling physical text lines as canonical shlokas.

English lead: [Ralph T. H. Griffith (candidate)](https://sacred-texts.com/hin/rama/).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
