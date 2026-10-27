<!-- logos:status:start -->
# Mahabharata

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [cltk/sanskrit_text_sacred_texts](https://github.com/cltk/sanskrit_text_sacred_texts) in `src/sanskrit_text_sacred_texts`. Commit `586185ccbb50d3afbd1579991b4135bf69a9e94f`.
- 🟢 Additional source: `src/itihasa`, commit `37df077a80c83dbba1598afbdb079674b9bf6daa`.
- 🟢 Additional source: `src/itihasa-original`, commit `a9e3807cdd20d46a0757f6d94760b92eefd46464`.
- 🟢 Structure: 18 parvas, source chapters, paired passage ordinals; canonical shloka numbering is not asserted.
- 🟢 Text: 73,659 source units, 73,659 paired units, 2,110 chapters/sections.
- 🟢 Import: All 18 books in the ordered Itihāsa/Dutt source: 2110 chapters, 73659 paired passages. Chapter files and passage IDs are dataset-order positions; source_chapter preserves OCR labels (including duplicates and 1O). These are not newly asserted canonical shloka numbers. OCR and the published alignment need editorial review.
- 🟢 Script: Brahmi is a modern mechanical transliteration using indic-transliteration 2.3.82; upstream Devanagari is retained in ot_devanagari and source files. It is not an ancient manuscript witness. Unmapped source marks retain a Devanagari fallback glyph.
- 🟢 TeX: `\Verse` blocks; 30 deterministic print volume(s), split only between chapters; see `volumes.json`.
- 🟢 Reading PDFs: 2/2 validated build targets.
- 🟢 EPUBs (EPUBCheck): 2/2 validated build targets.
- 🟢 KDP paperback and hardcover, color and monochrome: 4/4 validated build targets.
- 🟢 Lulu paperback and hardcover, color and monochrome: 4/4 validated build targets.
- ⚪ OCR and the upstream passage alignment need human proofreading; draft status does not omit the work.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed)](https://github.com/rahular/itihasa/tree/gh-pages/res).

From this directory: `make suite` builds the whole draft package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Append `-bw` for monochrome. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
