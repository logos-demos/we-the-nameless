<!-- logos:status:start -->
# Gilgamesh

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [lurnake/world-myth-archive](https://github.com/lurnake/world-myth-archive) in `src/world-myth-archive`. Commit `6262fd68dafc4433bcb0cba0f6fdf9a9e2624a89`.
- 🟢 Structure: prologue and 7 chapters in the supplied eog.pdf; composite Akkadian and Sumerian witnesses.
- 🟢 Text: 570 editorial passages, 570 paired passages, 8 chapters/sections.
- 🟢 Import: English is the supplied eog.pdf (N. K. Sandars; its title page misspells the surname Sanders): prologue and all seven narrative chapters. The glossary is retained in the captured PDF, outside the bilingual narrative. Sandars combines and rearranges versions. Original-language windows come from eBL Standard/Old Babylonian and ETCSL 1.8.1.3 (Sumerian death poem), identified per passage. This is a draft semantic concordance, not a line-for-line translation or complete Standard Babylonian edition; source windows may overlap or repeat. The earlier twelve-tablet source captures remain available.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 31.39 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Editorial review: 570 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv.gz`.
- 🟢 Cuneiform: 449 manuscript-backed sign renderings; normalized Akkadian and source damage marks remain alongside them.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [N. K. Sandars](sources/sandars-eog.pdf).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
