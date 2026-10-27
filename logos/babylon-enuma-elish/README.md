<!-- logos:status:start -->
# Enuma Elish

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [Communio-Templorum/cuneiform-text-corpus](https://github.com/Communio-Templorum/cuneiform-text-corpus) in `src/cuneiform-text-corpus`. Commit `9a4bfa6ba0776d0c9b22e367244256e281d2ddc7`.
- 🟢 Structure: 7 tablets; original eBL line labels, including insertions and damaged text.
- 🟢 Text: 1,098 source units, 1,098 paired units, 7 chapters/sections.
- 🟢 Import: All 7 tablets, using eBL reconstructions and attached English. Original eBL labels (including primes, insertions and lacunae) are displayed; numeric file ordinals do not replace them. Cuneiform, where available, is a normalized rendering of the most legible attached manuscript, identified per passage; it is not the composite reconstruction.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Cuneiform: 1,085 manuscript-backed sign renderings; normalized Akkadian and source damage marks remain alongside them.
- ⚪ 2 source lines have no English in eBL; they carry an explicit gap notice. No translation was invented.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Benjamin R. Foster (eBL edition)](https://www.ebl.lmu.de/corpus/L/1/2).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
