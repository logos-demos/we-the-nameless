<!-- logos:status:start -->
# Gilgamesh

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [lurnake/world-myth-archive](https://github.com/lurnake/world-myth-archive). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 12 tablets; manuscript witnesses and line numbering vary.
- ⚪ OT: original-language witness not acquired.
- 🟢 NT: 13 independently indexed tablet/chapter files. Thompson English retained by twelve tablets; Akkadian original unavailable. Browser-rendered Markdown snapshot is not a Git checkout.
- ⚪ Aligned TeX: deferred until original text and a concordance are available.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Akkadian/cuneiform OT is absent from the requested English archive. Obtain a cited composite or witness edition and tablet/column/line concordance.
- The requested archive supplies English retellings/translations, not an established Akkadian edition. Do not label its English as OT.
- Find a cited Akkadian composite/witness edition and align tablets and lines before generating bilingual TeX.

English lead: [R. Campbell Thompson (1928)](https://github.com/lurnake/world-myth-archive/blob/main/Corpus%20Forge/works/epic_of_gilgamish_full.md).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
