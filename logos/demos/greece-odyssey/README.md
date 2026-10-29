<!-- logos:status:start -->
# The Odyssey

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [PerseusDL/canonical-greekLit](https://github.com/PerseusDL/canonical-greekLit) in `src/canonical-greekLit`. Commit `0189b9c8d8d1f148133f2f0af309b4ee90ea4332`.
- 🟢 Structure: 24 books, numbered Greek lines; English prose may span line ranges.
- 🟢 Text: 4,414 editorial passages, 4,414 paired passages, 24 chapters/sections.
- 🟢 Import: Greek lines grouped only by Murray TEI line milestones; retained ranges are not English verse numbers. Defective/repeated boundaries are conservatively coalesced inside intact surrounding anchors; see alignment_notes. Omitted Greek lines remain omitted and source_lines records the surviving labels.
- 🟢 TeX: `\Verse` blocks; 2 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 30.1 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Editorial review: 4,235 draft passage boundaries. Similarity scores are diagnostics, not measured accuracy. See `alignment-review.csv.gz`.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [A. T. Murray (Perseus eng3; TEI header verified)](https://github.com/PerseusDL/canonical-greekLit/tree/master/data/tlg0012/tlg002).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
