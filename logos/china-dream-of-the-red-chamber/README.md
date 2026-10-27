<!-- logos:status:start -->
# Dream of the Red Chamber

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [JasonWade001/chtxt](https://github.com/JasonWade001/chtxt) in `src/chtxt`. Commit `6623a458ec1ef0578e0ebe75c543555fbd37c1d3`.
- 🟢 Structure: 120 chapters in the received edition; first 80 have distinct authorship history.
- 🟢 Text: 3,964 source units, 3,964 paired units, 120 chapters/sections.
- 🟢 Import: All 120 chapters: Joly 1–56 and Bonsall 57–120 (archived HKU scans, local Tesseract OCR). Chapter identity is explicit; multilingual monotonic passage boundaries and OCR are unreviewed. The translation changes at chapter 57 and is labeled in the edition.
- 🟢 TeX: `\Verse` blocks; 9 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Editorial review: 3,964 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv`.
- ⚪ OCR and the upstream passage alignment need human proofreading; draft status does not omit the work.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [H. Bencraft Joly (1–56); Bramwell Seaton Bonsall (57–120; OCR)](https://www.gutenberg.org/ebooks/9603).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
