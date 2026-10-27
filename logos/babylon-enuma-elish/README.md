<!-- logos:status:start -->
# Enuma Elish

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [Communio-Templorum/cuneiform-text-corpus](https://github.com/Communio-Templorum/cuneiform-text-corpus). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 7 tablets, numbered lines; requested repository contains only Tablet 1.
- 🟢 OT normalized: 161 source units in 1 chapter/section files. Tablets present: 01.
- 🟢 NT: 161 explicitly paired source units; 0 independently indexed chapter files. Attribution requires review of upstream sources.
- 🟢 TeX: paired chapters generated with `\Verse` blocks.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Tablets 2–7 and verified cuneiform signs are absent from the supplied source file. Acquire the remaining tablet texts; the current paired edition is a transliteration fragment.
- src/enuma-elish.html pairs English and sign-name transliteration in each li. Preserve that explicit pairing.
- Sign-name transliteration is retained. Reconstructing Unicode cuneiform is a separate, unverified step; it is not a manuscript facsimile.

English lead: [Attribution requires review of upstream sources](https://github.com/Communio-Templorum/cuneiform-text-corpus/blob/master/src/enuma-elish.html).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
