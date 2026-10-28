<!-- logos:status:start -->
# The Doctrine of the Mean

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [gujilab/chinese-classical-corpus](https://github.com/gujilab/chinese-classical-corpus) in `src/chinese-classical-corpus`. Commit `09a6873e46760f20027e20bf48814f5c5cc05d66`.
- 🟢 Structure: 33 chapters; received chapter boundaries retained.
- 🟢 Text: 33 editorial passages, 33 paired passages, 33 chapters/sections.
- 🟢 Import: Complete received edition: 33 published bilingual passages in 33 sections. Source boundaries and references retained; no generated translation or sentence-count matching. Detailed source scope and exceptions are recorded below this status block.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [James Legge](https://ruism.org/library/doctrine-of-the-mean).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

- 🟢 Original and James Legge English: [Ruism reader](https://ruism.org/library/doctrine-of-the-mean/1), all 33 received chapters. Each chapter is one paired block; chapter identity is explicit and finer boundaries are deferred.
- 🟢 An alternate Chinese witness remains in `src/chinese-classical-corpus` and `sources/original-witness.json.gz`. Zhu Xi’s explanatory notes in the reader are excluded from the book’s original and English columns.
- ⚪ Some chapters contain lengthy dialogues. The shared Verse primitive allows page continuations; shorter editorial passages can be added later with a documented concordance.

- 🟢 Source imports, compressed-input integrity, structural coverage and font coverage checked locally.
- ⚪ PDF, EPUB, KDP and Lulu outputs were deliberately not built. Run an explicit artifact target when a build is wanted; a visual proof and publisher-template comparison remain pending.
