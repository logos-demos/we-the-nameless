<!-- logos:status:start -->
# The Iliad

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [PerseusDL/canonical-greekLit](https://github.com/PerseusDL/canonical-greekLit). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 24 books, numbered Greek lines; English prose may span line ranges.
- 🟢 OT normalized: 3138 source units in 24 chapter/section files. Greek lines grouped only by Murray TEI line milestones; retained ranges are not English verse numbers. Defective/repeated boundaries are conservatively coalesced inside intact surrounding anchors; see alignment_notes. Omitted Greek lines remain omitted and source_lines records the surviving labels.
- 🟢 NT: 3138 explicitly paired source units; 0 independently indexed chapter files. A. T. Murray (Perseus eng3; TEI header verified).
- 🟢 TeX: paired chapters generated with `\Verse` blocks.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- Use data/tlg0012/tlg001/tlg0012.tlg001.perseus-grc2.xml; verify English TEI translator and edition in its header.
- English milestone anchors may delimit ranges, not individual Greek lines. Keep ranges together; never zip Greek lines to English paragraphs.
- Whole source and English TEI files were recovered through the browser. corpus.json alignment_notes records removed defective boundaries; source_lines retains actual Greek line labels, including editorial omissions.

English lead: [A. T. Murray (Perseus eng3; TEI header verified)](https://github.com/PerseusDL/canonical-greekLit/tree/master/data/tlg0012/tlg001).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
