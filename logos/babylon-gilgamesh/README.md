<!-- logos:status:start -->
# Gilgamesh

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [lurnake/world-myth-archive](https://github.com/lurnake/world-myth-archive) in `src/world-myth-archive`. Commit `6262fd68dafc4433bcb0cba0f6fdf9a9e2624a89`.
- 🟢 Structure: 12 tablets; manuscript witnesses and line numbering vary.
- 🟢 Text: 2,683 source units, 2,683 paired units, 12 chapters/sections.
- 🟢 Import: All 12 tablets, using eBL reconstructions and attached English. Original eBL labels (including primes, insertions and lacunae) are displayed; numeric file ordinals do not replace them. Cuneiform, where available, is a normalized rendering of the most legible attached manuscript, identified per passage; it is not the composite reconstruction.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Cuneiform: 2,576 manuscript-backed sign renderings; normalized Akkadian and source damage marks remain alongside them.
- ⚪ 15 source lines have no English in eBL; they carry an explicit gap notice. No translation was invented.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Andrew R. George and eBL collaborators; see source chapter credits](https://www.ebl.lmu.de/corpus/L/1/4).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
