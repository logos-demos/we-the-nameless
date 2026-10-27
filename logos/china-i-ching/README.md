<!-- logos:status:start -->
# I Ching

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [gujilab/chinese-classical-corpus](https://github.com/gujilab/chinese-classical-corpus) in `src/chinese-classical-corpus`. Commit `09a6873e46760f20027e20bf48814f5c5cc05d66`.
- 🟢 Additional source: `src/yigua-legge-1882`, commit `bf871bc375937fa678878e47842d2513a05ebef8`.
- 🟢 Structure: 64 hexagrams plus appendices; judgment, line statements and commentary.
- 🟢 Text: 1,034 source units, 1,034 paired units, 69 chapters/sections.
- 🟢 Import: All 64 hexagrams and Ten Wings. Judgment and six-line matches are explicit; Tuan, Xiang and Wenyan stay with their hexagrams. The five independent appendix sections use monotonic draft passage concordances. Base lines and commentaries are grouped by layer; the interleaved small Xiang is matched once per comment. Legge’s modern editorial apparatus remains in the source capture.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Editorial review: 77 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv`.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [James Legge (1882)](https://tianmu.org/good-work-library/confucian/general-texts/the-i-ching-james-legge).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
