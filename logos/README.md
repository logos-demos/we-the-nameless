# Logos Demos

Twelve bilingual draft editions with captured sources, paired text, TeX, reflowable EPUBs, front covers, and KDP/Lulu publication packages. Default interiors use black references/rules, red original and English text, and blue commentary. Every format also has a monochrome target.

These are complete **captured-source draft editions**. OCR, inferred passage boundaries, and final visual/platform-template proofing remain editorial work. Each edition README records its exceptions with 🟢 / 🔴 / ⚪. See [ARTIFACTS.md](ARTIFACTS.md) for the verified output inventory.

| Edition | Make alias | Paired blocks | Print volumes | English |
| --- | --- | ---: | ---: | --- |
| [Gilgamesh](babylon-gilgamesh/README.md) | `gilgamesh` | 2,683 | 1 | Andrew R. George and eBL collaborators; see source chapter credits |
| [Enuma Elish](babylon-enuma-elish/README.md) | `enuma-elish` | 1,098 | 1 | Benjamin R. Foster (eBL edition) |
| [I Ching](china-i-ching/README.md) | `i-ching` | 1,034 | 1 | James Legge (1882) |
| [The Art of War](china-art-of-war/README.md) | `art-of-war` | 60 | 1 | Lionel Giles |
| [Dream of the Red Chamber](china-dream-of-the-red-chamber/README.md) | `dream-of-the-red-chamber` | 3,964 | 9 | H. Bencraft Joly (1–56); Bramwell Seaton Bonsall (57–120; OCR) |
| [Bhagavad Gita](india-bhagavad-gita/README.md) | `bhagavad-gita` | 640 | 1 | Swami Sivananda (sampled wording matches; full attribution review pending) |
| [Ramayana](india-ramayana/README.md) | `ramayana` | 19,371 | 8 | Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed) |
| [Mahabharata](india-mahabharata/README.md) | `mahabharata` | 73,659 | 30 | Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed) |
| [The Iliad](greece-iliad/README.md) | `iliad` | 3,138 | 3 | A. T. Murray (Perseus eng3; TEI header verified) |
| [The Odyssey](greece-odyssey/README.md) | `odyssey` | 2,432 | 2 | A. T. Murray (Perseus eng3; TEI header verified) |
| [The Aeneid](rome-aeneid/README.md) | `aeneid` | 396 | 2 | John Dryden |
| [Beowulf](england-beowulf/README.md) | `beowulf` | 168 | 1 | J. Lesslie Hall (1892) |

`make` alone shows help. Artifact targets are explicit; the parent We The Nameless book is never built by this system.

```sh
make -C logos status
make -C logos doctor
make -C logos validate
make -C logos test
make -C logos audit                  # verify current output evidence; no builds

make -C logos suite                  # all twelve editions, all twelve targets each
make -C logos gilgamesh-suite         # one complete package
make -C logos gilgamesh               # reading master.pdf
make -C logos gilgamesh-bw            # reading master-bw.pdf
make -C logos gilgamesh-ebook
make -C logos gilgamesh-ebook-bw
make -C logos gilgamesh-kdp
make -C logos gilgamesh-lulu
make -C logos gilgamesh-kdp-hardcover
make -C logos gilgamesh-lulu-hardcover
make -C logos gilgamesh-kdp-bw
make -C logos gilgamesh-kdp-hardcover-bw
make -C logos gilgamesh-kdp-check      # inspect existing files and provenance
make -C logos gilgamesh-plan          # resolve print paths/settings without building
```

Every full directory name is also an alias. Civilization aliases are `babylon`, `china`, `india`, `greece`, `rome`, and `england`; they accept the same suffixes. Inside an edition directory, use `make pdf`, `make ebook`, `make kdp`, `make lulu`, and their `-bw` variants; `make suite` builds both styles. `PRINT_PLAN=1` resolves a print target without writing artifacts.

Each edition contains:

```text
src/<repository-name>/              real Git checkouts; ignored by Git
sources/                           frozen inputs, URLs, SHA-256 inventories, repository registry
corpus.json                        authoritative normalized text and alignment evidence
ot/<division>/<chapter>.md         original, reference<TAB>text
nt/<division>/<chapter>.md         corresponding English
tex/<division>/<chapter>.tex       paired Verse blocks
ot-devanagari/                     preserved Sanskrit source beside modern Brahmi output
alignment-review.csv               draft-boundary diagnostics and excerpts
volumes.json, volumes/*.tex        balanced print plan; cuts only between source chapters
master.tex, book.tex, edition.tex   miniature edition settings and imprint
cover.tex, Makefile                local entry points
master.pdf, master-bw.pdf           whole-work reading PDFs, with navigation
cover.pdf, cover-bw.pdf             standalone front covers
pdf/                               individual volume interiors for long works
pub/kdp/, pub/lulu/                 covers, interiors, reports, volume manifests
ebook/<slug>[-bw].epub              whole-work EPUBs
build/                             reproducible intermediates, notes pages, superseded outputs
```

Source checkouts now use `src/<repo>/`, including supplemental repositories. `src/itihasa-original/` identifies the ordered `gh-pages` branch; Itihāsa’s default branch contains randomized training splits and must not be used as narrative order. Source registries record commits and sparse patterns. `make fetch` restores requested and additional checkouts, preserves existing working trees, and never pulls or executes upstream scrapers. Building an existing edition uses the versioned source captures and does not require GitHub or the alignment model.

Edition metadata lives in `catalog.json`; `python3 logos/logos.py scaffold` refreshes the derived settings and imprints without building. For text corrections, edit `corpus.json`, then run `make normalize` in the book directory. Generated files are protected by hashes; human edits there stop regeneration instead of disappearing. `make import` re-runs the edition adapter against frozen inputs, using a concordance cache only when its inputs and adapter recipe match. New semantic concordances require [requirements-alignment.txt](requirements-alignment.txt); the public model revision is pinned in `alignment.py`. Similarity scores are review diagnostics, not measured accuracy percentages. Chapter and passage identifiers stay separate from source verse labels.

The source choices are deliberate:

- Gilgamesh and Enuma Elish use all twelve/seven standard Babylonian eBL tablet editions and their attached English. Cuneiform renders an identified manuscript beside the composite Akkadian; damage and missing English remain explicit, and unavailable signs use `x`.
- The Gita preserves all 701 source positions, including the additional question at 13.1 and the separately evidenced repair at 2.17. Ramayana and Mahabharata preserve all seven/eighteen books in the ordered Itihāsa/Dutt parallel corpus. Their chapter/passage IDs are source-order positions, with original OCR labels retained. Brahmi is a modern mechanical transliteration; Devanagari is preserved.
- Greek editions retain Murray’s explicit line milestones, coalescing defective boundaries. The I Ching has all 450 judgment/line passages plus the Ten Wings; interleaved Chinese line commentary is separated before matching English.
- The Art of War, Dream, and Dryden Aeneid use draft monotonic semantic concordances inside known chapters/books. The Aeneid uses an explicitly Latin-anchored Williams translation as an English bridge to Dryden. Dryden’s arguments appear in blue.
- Dream includes all 120 chapters: Joly 1–56 and Bonsall 57–120, the latter OCR from archived HKU scans. Beowulf uses J. Lesslie Hall and a complete 43-fitt Old English witness; its internal passage boundaries are approximate, and its source labels end at 3181 rather than the common 3182 convention.

Print defaults are 7×10 inches for both bindings. Longer works are balanced into volumes and checked against each provider’s actual page limits. KDP produces embedded-font originals and outlined PDFs; Lulu defaults to originals. Short KDP hardcovers receive ruled notes pages to meet the binding minimum. Every wrap includes front, spine and back, calculated from that particular finished interior. Monochrome interiors retain searchable text and convert the text/rules to solid black; covers become grayscale.

```text
BOOK/pub/kdp/SLUG[-volume-NN]-{cover,interior}-{paperback,hardcover}-7x10[-bw]-{original,vectorized}.pdf
BOOK/pub/lulu/SLUG[-volume-NN]-{cover,interior}-{paperback,hardcover}-7x10[-bw]-original.pdf
```

Print qualifiers are `BOOK-{kdp,lulu}[-paperback|-hardcover][-simplecover][-original|-vectorized][-7x10|-8.25x11][-build|-vectorize|-check][-bw]`. Explicit 8.25×11 profiles remain available. Publication reports record page counts, geometry, file hashes, edition identity, fonts and structural checks. The manifest is the authoritative list of current volumes. Obsolete volume outputs move to `build/superseded/` instead of lingering among current publication files.

Paperback stock factors follow [KDP’s submission guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950); supported trims/page limits are described in [Print Options](https://kdp.amazon.com/en_US/help/topic/G201834180). Lulu spines use its [perfect-bound formula and casewrap table](https://help.api.lulu.com/en/support/solutions/articles/64000254616-how-is-spine-width-calculated-). Hardcover wraps retain the parent project’s template-derived geometry model. Comparison with a fresh platform template and a physical proof remains a release check; no upload is performed.

EPUB3 output has a front-cover image, chapter navigation, language tags, paired blocks, static font subsets, and preserved shaping. Each build must pass EPUBCheck before replacing its final file. Reading PDFs retain chapter/volume bookmarks. Print/ebook commands reject stale generated data and changed source captures. `ALLOW_PARTIAL=1` remains available only for explicitly labeled reading fragments, never print releases; the current editions do not need it.

Build dependencies: Python 3 with [requirements.txt](requirements.txt), LuaLaTeX, Fontconfig, FreeSerif, Noto Serif Devanagari, Noto Serif CJK TC, DejaVu Sans, Latin Modern, Poppler, Ghostscript, qpdf and EPUBCheck. Brahmi, cuneiform and a static CJK font are bundled under [fonts/](fonts/README.md). Source recovery additionally uses Tesseract and the explicit scripts in [tools/](tools/README.md). The LD logo and publisher geometry modules are shared with the parent repository, so run this collection inside that repository.

`make clean` removes only an edition’s `build/` intermediates. PDFs, EPUBs, sources and normalized text remain. Generated binaries and caches are ignored by Git.
