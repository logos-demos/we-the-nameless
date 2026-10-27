<!-- logos:status:start -->
# Beowulf

- 🟢 Book directory, `src/`, `ot/`, `nt/`, `tex/`, `pub/`, and `ebook/` created.
- 🔴 Source clone: [old-english-learner-texts/old-english-texts](https://github.com/old-english-learner-texts/old-english-texts). Shell network cannot resolve github.com. Retry `make fetch`; browser snapshots in `sources/` are not Git clones.
- 🟢 Indexing model recorded: 3182 Old English lines, conventionally grouped into fitts.
- 🟢 OT normalized: 1 source units in 1 chapter/section files. Fallback Klaeber transcription ends at line 8367; conflicting labels require an unindexed source fragment, with every supplied label retained. Tolkien English unavailable.
- ⚪ NT: 0 explicitly paired source units; 0 independently indexed chapter files. J. R. R. Tolkien (requested; not acquired).
- ⚪ TeX: deferred until English is aligned; no guessed pairs generated.
- 🟢 Simplified `master.tex`, `Makefile`, and simple LD `cover.tex` configured.
- 🟢 KDP/Lulu paperback, hardcover, and EPUB targets configured; complete-work builds require validated text.
- ⚪ PDF/cover/EPUB builds and visual/publisher review: not run (standing instruction: do not build books).
- ⚪ Publication readiness: proofing, source/translation attribution, and platform review remain. No release files are claimed.

- 🔴 The requested checkout is unavailable. The acquired fallback ends at line 2601 and contains overlapping range labels, so OT is preserved as an unindexed fragment. Acquire the complete Old English witness and the requested Tolkien English.
- beowulf/ contains Brunetti, Perseus and Thorpe material; inspect whether the witness is complete before importing.
- Tolkien's requested English was not found in the source repository. Obtain a supplied digital text and an explicit Old English line concordance; Thorpe is a named fallback, not Tolkien.
- Keep half-line and full-line labels distinct; do not align token rows with translation sentences.
- Fallback: BenjaminNolan/beowulf-in-ipa/resources/Klaeber_edition.md. It is incomplete and its physical lines are not treated as canonical verse numbers.

English lead: [J. R. R. Tolkien (requested; not acquired)](https://github.com/old-english-learner-texts/old-english-texts/tree/master/beowulf).

From this directory: `make fetch`, `make import`, `make validate`, `make plan`. See [the shared guide](../README.md). `make pdf`, `make kdp`, `make lulu`, and `make ebook` build only when explicitly requested.
<!-- logos:status:end -->
