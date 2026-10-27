<!-- logos:status:start -->
# The Aeneid

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [ilaydabdogan/ancient-wisdom-atlas](https://github.com/ilaydabdogan/ancient-wisdom-atlas) in `src/ancient-wisdom-atlas`. Commit `07b52ea814bd96b0d6322ec684eeb555fe9dd10f`.
- 🟢 Additional source: `src/canonical-latinLit`, commit `0700a6b7e010707367502a83e08e99ebbbb3666c`.
- 🟢 Structure: 12 books, numbered Latin lines; Dryden uses a different English line count.
- 🟢 Text: 396 source units, 396 paired units, 12 chapters/sections.
- 🟢 Import: All twelve books: numbered Perseus Latin, John Dryden English. Theodore C. Williams’s explicitly Latin-anchored card sections are an English semantic pivot; monotonic matching supplies draft Dryden boundaries without assuming equal line counts. Every Latin line and every word of Dryden’s poem is retained. Dryden’s arguments appear in blue. Greenough’s editorial deletions, including the Helen episode, are retained in brackets instead of disappearing from the original.
- 🟢 TeX: `\Verse` blocks; 2 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Editorial review: 396 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv`.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [John Dryden](https://www.gutenberg.org/ebooks/228).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
