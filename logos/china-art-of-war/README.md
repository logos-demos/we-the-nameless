<!-- logos:status:start -->
# The Art of War

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [3D3Q3/chtext](https://github.com/3D3Q3/chtext) in `src/chtext`. Commit `57916383baa33e7c3215073d63ad7fa9ac80624b`.
- 🟢 Structure: 13 chapters; Giles paragraph numbers are translation-specific.
- 🟢 Text: 60 source units, 60 paired units, 13 chapters/sections.
- 🟢 Import: All 13 chapters, Giles translation proper. Bracketed historical commentary remains in the captured source. Passage boundaries use a monotonic multilingual embedding concordance within each explicit chapter and need review; no sentences are dropped.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Editorial review: 60 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv`.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Lionel Giles](https://www.gutenberg.org/ebooks/132).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
