<!-- logos:status:start -->
# Bhagavad Gita

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [Tanmaisutrave/BhagavadGita-Dataset](https://github.com/Tanmaisutrave/BhagavadGita-Dataset) in `src/BhagavadGita-Dataset`. Commit `388a7642b6d67e1f710edeab6c1193103f68ce08`.
- 🟢 Structure: 18 chapters, 701 source verse positions including the additional Arjuna question at 13.1.
- 🟢 Text: 640 source units, 640 paired units, 18 chapters/sections.
- 🟢 Import: 701 of 701 source verse positions covered (13.1 is the additional Arjuna question).
- 🟢 Script: Brahmi is a modern mechanical transliteration using indic-transliteration 2.3.82; upstream Devanagari is retained in ot_devanagari and source files. It is not an ancient manuscript witness. Unmapped source marks retain a Devanagari fallback glyph.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Swami Sivananda (sampled wording matches; full attribution review pending)](https://bhagavadgita.com/).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
