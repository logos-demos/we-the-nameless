<!-- logos:status:start -->
# The Aeneid

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [ilaydabdogan/ancient-wisdom-atlas](https://github.com/ilaydabdogan/ancient-wisdom-atlas). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 12 books, numbered Latin lines; Dryden uses a different English line count.
- 🟢 OT normalized: 12 source units in 12 chapter/section files. Complete chapter-level witnesses; English is independently indexed. Verse/sentence concordance deferred.
- 🟢 NT: 0 explicitly paired source units; 12 independently indexed chapter files. John Dryden.
- ⚪ TeX: deferred until English is aligned; no guessed pairs generated.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Latin and Dryden are complete by book, but their line counts differ. Supply a reviewed concordance before paired TeX or artifact builds.
- Requested Latin file: texts/public-domain/roman/project-gutenberg/aeneid-latin-vergil.md. Inspect completeness before normalization.
- Dryden expands and rearranges line lengths. Split both editions by book; bilingual verses need an explicit Latin-to-Dryden concordance.
- Latin source and Dryden (Gutenberg 228) recovered in full. Each of the 12 books is preserved as an independent text unit; Dryden arguments remain part of NT.

English lead: [John Dryden](https://www.gutenberg.org/ebooks/228).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
