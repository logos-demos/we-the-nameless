<!-- logos:status:start -->
# Dream of the Red Chamber

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [JasonWade001/chtxt](https://github.com/JasonWade001/chtxt). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 120 chapters in the received edition; first 80 have distinct authorship history.
- 🟢 OT normalized: 120 source units in 120 chapter/section files. Chinese 120/120 chapters; Joly English 56/120 chapters. Independent complete chapters are retained; sentence alignment is deferred.
- 🟢 NT: 0 explicitly paired source units; 56 independently indexed chapter files. H. Bencraft Joly (partial).
- ⚪ TeX: deferred until English is aligned; no guessed pairs generated.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Joly ends at chapter 56. Obtain an English witness for chapters 57–120; sentence pairing remains deferred.
- The inspected x.小說 tree contains 三國演義.txt, 世說新語.txt, 西遊記.txt; no 紅樓夢 file was visible. Locate another complete Chinese edition if checkout confirms this.
- Joly's public-domain English is partial (56 chapters). Preserve chapter-level text independently; sentence alignment is deferred.
- The novel uses vernacular literary Chinese; it should not be described as uniformly 文言文.
- Gutenberg 24264 provides all 120 Chinese chapters; 9603 and 9604 supply Joly 1–56. The duplicated Chinese chapter 45 heading is retained within chapter 45; positional numerals such as 一零零 are decoded explicitly.

English lead: [H. Bencraft Joly (partial)](https://www.gutenberg.org/ebooks/9603).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
