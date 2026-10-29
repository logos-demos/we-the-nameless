<!-- logos:status:start -->
# Beowulf

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [old-english-learner-texts/old-english-texts](https://github.com/old-english-learner-texts/old-english-texts) in `src/old-english-texts`. Commit `117a910ab47b74b9b1964a589c044ab5fd59a307`.
- 🟢 Structure: 43 fitts; supplied witness labels 1–3181, approximate internal passage spans.
- 🟢 Text: 768 editorial passages, 768 paired passages, 43 chapters/sections.
- 🟢 Import: Complete 43-fitt Old English witness (its labels end at 3181), paired with J. Lesslie Hall. Fitt agreement is explicit; passages of about 22 original lines use approximate internal boundaries. Hall poetic line breaks are retained. The usual 3182-line convention differs from this supplied witness.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 31.66 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Editorial review: 768 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv.gz`.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [J. Lesslie Hall (1892)](https://www.gutenberg.org/ebooks/16328).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
