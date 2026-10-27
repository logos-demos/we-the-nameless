# Logos Demos

Twelve miniature editions, with one shared text and publishing pipeline. Start with each book's README for its 🟢 completed, 🔴 blocked, and ⚪ pending steps. No actual book, cover, print PDF, or EPUB has been built. The standing instruction against book builds was preserved.

| Edition / Make alias | Original text | English | Paired TeX |
| --- | --- | --- | --- |
| [Gilgamesh](babylon-gilgamesh/README.md) / `gilgamesh` | Not acquired | Thompson: 12 tablets + notes | Deferred |
| [Enuma Elish](babylon-enuma-elish/README.md) / `enuma-elish` | Tablet 1, sign-name transliteration | 161 explicit source pairs | 161 blocks; fragment |
| [I Ching](china-i-ching/README.md) / `i-ching` | 64 hexagrams + 5 appendix sections | Legge lead; download blocked | Deferred |
| [The Art of War](china-art-of-war/README.md) / `art-of-war` | 13 chapters | Giles: 13 chapters, including commentary | Chapter concordance only |
| [Dream of the Red Chamber](china-dream-of-the-red-chamber/README.md) / `dream-of-the-red-chamber` | 120 chapters | Joly: chapters 1–56 | Sentence alignment deferred |
| [Bhagavad Gita](india-bhagavad-gita/README.md) / `bhagavad-gita` | 18 chapters, Devanagari | Complete source numbering, repaired 2.17 | 640 blocks covering 701 source positions |
| [Ramayana](india-ramayana/README.md) / `ramayana` | Acquisition blocked | Griffith lead | Deferred |
| [Mahabharata](india-mahabharata/README.md) / `mahabharata` | Acquisition blocked | Ganguli lead | Deferred |
| [The Iliad](greece-iliad/README.md) / `iliad` | All 24 books | Murray, TEI line anchors | 3,138 ranges |
| [The Odyssey](greece-odyssey/README.md) / `odyssey` | All 24 books | Murray, TEI line anchors | 2,432 ranges |
| [The Aeneid](rome-aeneid/README.md) / `aeneid` | All 12 books | Dryden: all 12 books | Book concordance only |
| [Beowulf](england-beowulf/README.md) / `beowulf` | Incomplete fallback through 2601; labels conflict | Tolkien not acquired | Deferred |

All twelve Git clone attempts failed because the shell cannot resolve `github.com`. The `src/` directories are empty placeholders, never counterfeit checkouts. Ten editions have browser-recovered source material in `sources/`; the two large Sanskrit epics still need acquisition and adapters. `sources/provenance.json` records URLs, capture methods, and SHA-256 hashes. Browser captures identify the saved text, not an upstream Git commit. They sometimes normalize presentation/newlines or deliberately project selected JSON fields. GitHub's rendered Gilgamesh text is explicitly labeled as a rendered projection.

The Gita source repeats combined verse ranges and omits 2.17. Identical repeated ranges were deduplicated; a separately recorded Sanskrit/English ID join repairs 2.17. The source includes the additional Arjuna question at 13.1, so its complete numbering has 701 positions. No combined Sanskrit or English verse was split by guesswork. Brahmi rendering is still pending; Devanagari remains the recorded source script.

Perseus English milestones define Greek line ranges. Repeated, reversed, or out-of-bounds boundary labels are removed by coalescing text inside intact surrounding anchors, without inventing replacement numbers. `corpus.json` records these cases in `alignment_notes`; each pair retains its actual Greek labels in `source_lines`, including editorial omissions. English prose ranges are not labeled as English poetic verses.

The original I Ching repository's merged/duplicate sections remain in `sources/zhouyi.projection.json`. Its normalized OT instead uses a complete, explicitly headed Gutenberg witness. Dream's duplicated chapter 45 heading stays inside chapter 45, and both Chinese numbering conventions are recognized. Beowulf's malformed range labels remain in an unindexed fragment. None of these unresolved editions acquires guessed bilingual TeX.

Each edition contains:

```text
README.md                       observed status and exceptions
src/                            requested Git clone, once network access works
sources/                        captured upstream inputs + provenance
corpus.json                     normalized, reviewable source of truth (when imported)
ot/01-work/01.md                 original text, stable reference<TAB>text
nt/01-work/01.md                 English, same layout where supported
tex/01-work/01.tex               only explicitly paired units
content.tex                     generated chapter includes
master.tex, book.tex, edition.tex
cover.tex, Makefile
pub/kdp/, pub/lulu/, ebook/      reserved output directories
```

Single works use one numbered work directory and chapter-equivalent files: Greek books, Roman books, and Babylonian tablets are chapter equivalents. Dream uses `001.md` through `120.md`. I Ching has `01-hexagrams/` and `02-appendices/`. A chapter-only row omits a verse suffix; the matching OT/NT filename establishes a chapter relationship, not sentence equivalence. Independently indexed English is separate from paired records in `corpus.json`. Empty hierarchies contain only `.gitkeep`.

Commands that do **not** build books:

```sh
make -C logos                     # help; default never builds
make -C logos status              # coverage and clone status
make -C logos doctor              # tools and font availability
make -C logos validate            # validate existing data and generated files
make -C logos test                # synthetic fixtures only, including EPUBCheck
make -C logos bhagavad-gita-plan   # resolved KDP filenames/settings; no build
make -C logos fetch               # retry all twelve clones; does not pull or execute upstream code
make -C logos iliad-import        # import saved inputs; creates text and TeX, never runs TeX
make -C logos iliad-normalize     # regenerate after editing corpus.json
```

`import` supports the ten acquired editions. It does not execute a random quote scraper or pretend the Sanskrit corpus's Latin transliteration is English. The two large Sanskrit adapters remain explicitly blocked. To introduce another reviewed edition, supply schema-1 records with `python3 logos/logos.py import BOOK --corpus /path/to/reviewed.json`. A record identifies `division`, `chapter`, `unit`, `ot`, `nt`, and its explicit `alignment` evidence. Set `nt` and `alignment` to null when untranslated. Independent English chapter records belong in `english`, with `text` and `granularity: "chapter"`. Preserve original edition labels and record source hashes. `complete` means whole-work coverage, not editorial or publication approval.

Generated text is protected by hashes. Put corrections in `corpus.json`, then normalize; edited generated files stop regeneration instead of being silently overwritten. Add human exceptions outside each README's generated status markers; those notes survive status refreshes. Imports validate before replacement, clear their readiness marker during replacement, and lock each book against concurrent builds. Print/ebook commands reject stale generated data, changed captured sources, unaligned chapters, and incomplete works. `ALLOW_PARTIAL=1` permits an explicitly labeled reading PDF/EPUB of an aligned fragment; it never enables a print release. `make clean` removes only a book's `build/` directory.

When a book build is explicitly requested, the commands are:

```sh
make -C logos bhagavad-gita       # india-bhagavad-gita/master.pdf
make -C logos greece-iliad        # greece-iliad/master.pdf
make -C logos babylon            # reading PDFs for both Babylonian projects
make -C logos bhagavad-gita-cover
make -C logos bhagavad-gita-kdp
make -C logos bhagavad-gita-lulu
make -C logos bhagavad-gita-kdp-hardcover
make -C logos bhagavad-gita-lulu-hardcover
make -C logos bhagavad-gita-ebook
make -C logos bhagavad-gita-ebook-release
make -C logos bhagavad-gita-ebook-check   # checks an existing EPUB; no build
```

Civilization aliases are `babylon`, `china`, `india`, `greece`, `rome`, and `england`. Every fully spelled directory name is also a target. Append the same suffixes to any book or civilization alias. Inside a book directory, use `make pdf`, `make cover`, `make kdp`, `make lulu`, or `make ebook`. A civilization target can fail for books that still lack aligned text; the status table explains those blockers.

Only the simple cover style is implemented. The front matches the main project's CMYK colors and cover font, with centered Logos above Demos, a larger LD mark at the spine's 50:64 ratio, and the book title below. Print wraps reuse that artwork. Interiors use FreeSerif English, script-specific original fonts, HarfBuzz for Sanskrit, and LuaTeX-ja for Chinese line breaking. They keep original and English adjacent; line-range labels are preserved. TeX reports of missing glyphs or overfull boxes stop artifact publication. Actual pagination and visual quality remain untested until an authorized build.

Paperback defaults to 7×10 inches. KDP hardcover defaults to 8.25×11; Lulu hardcover defaults to 7×10. Both use the existing parent project's color-stock geometry. KDP retains searchable originals and adds outlined/vectorized PDFs; Lulu defaults to searchable originals. Qualifiers are:

```text
BOOK-{kdp,lulu}[-paperback,-hardcover][-simplecover]
    [-original,-vectorized][-7x10,-8.25x11][-build,-vectorize,-check]
```

For example, `make -C logos iliad-kdp-hardcover-simplecover-original-8.25x11 PRINT_PLAN=1` only prints the plan. `-build` produces/checks originals; `-vectorize` requires matching checked originals; `-check` checks existing files and their provenance without compiling. Ordinary print targets run the selected stages. Output paths follow:

```text
BOOK/pub/kdp/SLUG-{cover,interior}-paperback-7x10-{original,vectorized}.pdf
BOOK/pub/kdp/SLUG-{cover,interior}-hardcover-8.25x11-{original,vectorized}.pdf
BOOK/pub/lulu/SLUG-{cover,interior}-paperback-7x10-original.pdf
BOOK/pub/lulu/SLUG-{cover,interior}-hardcover-7x10-original.pdf
BOOK/ebook/SLUG.epub
```

Print covers derive their spine from the finished interior. Short spines omit lettering. Both staged PDFs are checked before replacing publication files, and the final report records their hashes and corpus identity. Configured page limits stop oversize books with an instruction to split into volumes; volume divisions are not invented. Platform template comparison, barcode placement review, visual proofing, and device checks are still pending. Nothing uploads to a publisher or store.

EPUB3 uses reflowable original/English blocks, a front-cover image, navigation, stable publication UUIDs, and embedded static font subsets. Font collections are reduced to the selected face; variable fonts use regular weight and normal width, with other axes at their defaults. Shaping tables and original poetic line breaks are retained. Every EPUB build runs EPUBCheck before replacing its final file. Corpus text, not TeX scraping or sentence segmentation, supplies the ebook. Partial editions receive a different identity and a visible incomplete-edition label.

Python 3, FontTools, LuaLaTeX, the named fonts, Fontconfig, Poppler (`pdfinfo`, `pdffonts`, `pdftocairo`), Ghostscript, qpdf, and EPUBCheck are the build dependencies. No network is needed for already captured inputs. This directory intentionally reuses the parent repository's `ld-logo.tex` and KDP/Lulu geometry modules; run it within this repository. `catalog.json` owns edition metadata; `python3 logos/logos.py scaffold` refreshes derived `book.tex`, `edition.tex`, and status READMEs without building anything.

Validation performed: source/normalized-file integrity, paired reference coverage, all Make aliases and print-profile grammar, installed tool/font availability, original-font glyph coverage, and synthetic unit/EPUB fixtures. No actual publication artifact or visual proof is claimed.
