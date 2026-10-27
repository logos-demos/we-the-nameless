<!-- logos:status:start -->
# The Odyssey

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [PerseusDL/canonical-greekLit](https://github.com/PerseusDL/canonical-greekLit) in `src/canonical-greekLit`. Commit `0189b9c8d8d1f148133f2f0af309b4ee90ea4332`.
- 🟢 Structure: 24 books, numbered Greek lines; English prose may span line ranges.
- 🟢 Text: 2,432 source units, 2,432 paired units, 24 chapters/sections.
- 🟢 Import: Greek lines grouped only by Murray TEI line milestones; retained ranges are not English verse numbers. Defective/repeated boundaries are conservatively coalesced inside intact surrounding anchors; see alignment_notes. Omitted Greek lines remain omitted and source_lines records the surviving labels.
- 🟢 TeX: `\Verse` blocks; 2 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [A. T. Murray (Perseus eng3; TEI header verified)](https://github.com/PerseusDL/canonical-greekLit/tree/master/data/tlg0012/tlg002).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
