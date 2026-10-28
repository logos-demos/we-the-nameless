<!-- logos:status:start -->
# The Great Learning

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [gujilab/chinese-classical-corpus](https://github.com/gujilab/chinese-classical-corpus) in `src/chinese-classical-corpus`. Commit `09a6873e46760f20027e20bf48814f5c5cc05d66`.
- 🟢 Structure: root text and 10 commentary chapters in Zhu Xi’s received arrangement; source chapters retained.
- 🟢 Text: 11 editorial passages, 11 paired passages, 11 chapters/sections.
- 🟢 Import: Complete received edition: 11 published bilingual passages in 11 sections. Source boundaries and references retained; no generated translation or sentence-count matching. Detailed source scope and exceptions are recorded below this status block.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [James Legge](https://ruism.org/library/the-great-learning).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

- 🟢 Original and James Legge English: [Ruism reader](https://ruism.org/library/the-great-learning/1), received Zhu Xi arrangement: root text (`00.md`) and commentary chapters 1–10. All eleven sections are paired as complete chapters; finer sentence boundaries are not inferred.
- 🟢 `src/chinese-classical-corpus` and `sources/original-witness.json.gz` preserve gujilab’s alternate Chinese witness. It follows the Liji order; the edition uses the explicit bilingual Zhu Xi arrangement instead of assuming those orders match.
- ⚪ The fifth commentary chapter includes Zhu Xi’s reconstruction of the lost investigation-of-things passage; it is part of this received edition, not a surviving ancient paragraph.
- ⚪ Long chapter pairs can span pages using the shared Verse primitive. A future editorial pass may split them only with a documented bilingual concordance.

- 🟢 Source imports, compressed-input integrity, structural coverage and font coverage checked locally.
- ⚪ PDF, EPUB, KDP and Lulu outputs were deliberately not built. Run an explicit artifact target when a build is wanted; a visual proof and publisher-template comparison remain pending.
