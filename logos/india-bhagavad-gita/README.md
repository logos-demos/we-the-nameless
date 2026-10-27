<!-- logos:status:start -->
# Bhagavad Gita

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [Tanmaisutrave/BhagavadGita-Dataset](https://github.com/Tanmaisutrave/BhagavadGita-Dataset). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 18 chapters, 701 source verse positions including the additional Arjuna question at 13.1.
- 🟢 OT normalized: 640 source units in 18 chapter/section files. 701 of 701 source verse positions covered (13.1 is the additional Arjuna question).
- 🟢 NT: 640 explicitly paired source units; 0 independently indexed chapter files. Swami Sivananda (sampled wording matches; full attribution review pending).
- 🟢 TeX: paired chapters generated with `\Verse` blocks.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 Requested Brahmi script is not supplied by these sources; Sanskrit is retained in Devanagari. Add a separately verified Brahmi rendering without replacing source text.
- data/processed/bhagavad_gita_complete.json supplies Sanskrit and English with chapter/verse IDs. Preserve combined ranges and reject gaps, conflicts, and empty translations.
- The source uses Devanagari, not Brahmi. Preserve the source script; a scholarly Brahmi conversion remains separate.
- English is upstream scaffolding; translator attribution is unresolved, so no translator is invented.
- The upstream file has 700 rows, repeated combined ranges, and omits 2.17. An explicit gita/gita ID join repairs 2.17; see sources/gita-2-17-evidence.json. The 640 normalized pairs cover all 701 source positions.

English lead: [Swami Sivananda (sampled wording matches; full attribution review pending)](https://bhagavadgita.com/).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
