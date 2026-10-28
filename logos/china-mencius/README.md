<!-- logos:status:start -->
# Mencius

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [gujilab/chinese-classical-corpus](https://github.com/gujilab/chinese-classical-corpus) in `src/chinese-classical-corpus`. Commit `09a6873e46760f20027e20bf48814f5c5cc05d66`.
- 🟢 Structure: 7 books in upper/lower parts; numbered dialogues.
- 🟢 Text: 260 editorial passages, 260 paired passages, 14 chapters/sections.
- 🟢 Import: Complete received edition: 260 published bilingual passages in 14 sections. Source boundaries and references retained; no generated translation or sentence-count matching. Detailed source scope and exceptions are recorded below this status block.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [James Legge](https://ruism.org/library/mencius).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

- 🟢 Original and James Legge English: [Ruism reader](https://ruism.org/library/mencius), all seven books, both parts of each, and 260 numbered dialogues. `01-book-1/01.md` and `02.md` mean Book 1 upper/lower parts; the other six books follow the same pattern.
- 🟢 Source labels such as `1A.1` are retained. The alternate gujilab Chinese witness remains in `src/chinese-classical-corpus` and `sources/original-witness.json.gz`; no sentence-count or machine-translation matching is used.
- ⚪ Dialogues may be long. They remain complete source units and can continue across pages; finer splits require an editorial concordance. Zhu Xi’s explanatory notes are excluded from the paired text.

- 🟢 Source imports, compressed-input integrity, structural coverage and font coverage checked locally.
- ⚪ PDF, EPUB, KDP and Lulu outputs were deliberately not built. Run an explicit artifact target when a build is wanted; a visual proof and publisher-template comparison remain pending.
