<!-- logos:status:start -->
# I Ching

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [gujilab/chinese-classical-corpus](https://github.com/gujilab/chinese-classical-corpus). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 64 hexagrams plus appendices; judgment, line statements and commentary.
- 🟢 OT normalized: 69 source units in 69 chapter/section files. 64 hexagrams and five separate appendix sections from Gutenberg 25501. Embedded Tuan, Xiang and Wenyan remain with their hexagrams; source repo projection retained separately.
- ⚪ NT: 0 explicitly paired source units; 0 independently indexed chapter files. James Legge (candidate).
- ⚪ TeX: deferred until English is aligned; no guessed pairs generated.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 English Legge text was not recovered; ctext.org returned 403. Obtain a downloadable edition, then align hexagrams, line statements, and appendices.
- output/wujing/zhouyi.json contains merged and duplicate sections: the Kun record also contains hexagram 3. Source section IDs are not hexagram numbers.
- Preserve source sections until judgment, six lines, and the Wings can be separated and matched to Legge without guessing.
- Complete fallback OT is Gutenberg 25501: 64 hexagrams plus five appendix files. The defective 69-record repository projection remains in sources/ for audit.

English lead: [James Legge (candidate)](https://ctext.org/book-of-changes).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
