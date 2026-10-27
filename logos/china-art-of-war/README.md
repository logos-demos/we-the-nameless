<!-- logos:status:start -->
# The Art of War

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [3D3Q3/chtext](https://github.com/3D3Q3/chtext). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 13 chapters; Giles paragraph numbers are translation-specific.
- 🟢 OT normalized: 13 source units in 13 chapter/section files. Complete chapter-level witnesses; English is independently indexed. Verse/sentence concordance deferred.
- 🟢 NT: 0 explicitly paired source units; 13 independently indexed chapter files. Lionel Giles.
- ⚪ TeX: deferred until English is aligned; no guessed pairs generated.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 The requested quote scraper is not a full edition. Full fallback witnesses are present, but paragraph/sentence concordance is still needed before generating paired TeX.
- The requested repository is a ctext.org quote generator using Google Translate, not a full bilingual edition. Running random quote generation cannot recover a complete book.
- Use a complete Chinese witness and Lionel Giles's translation; chapter agreement alone does not establish paragraph alignment.
- Fallback Chinese: Project Gutenberg 23864; English: Gutenberg 132. All 13 chapters retained; the English source includes clearly bracketed Giles commentary.

English lead: [Lionel Giles](https://www.gutenberg.org/ebooks/132).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
