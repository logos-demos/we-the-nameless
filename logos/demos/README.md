# Book proofs of concept

This collection has its own tools and catalog. Its opening definitions share
one [TeX source](../bin/shared/opening-definitions.tex) with the active books
and `../gilgamesh/`, through `bin/shared/opening-definitions.tex` (a symbolic
link). Edit that source to update every book on its next build. The definitions
occupy their own page after the dark cover and white title page, before Contents.
Run `make` here for help, `make <book>` for a reading PDF, and
`make <book>-ebook`, `make <book>-kdp`, or `make <book>-lulu` for other formats.
Each book also has its own Makefile. The active George edition of Gilgamesh
lives in [../01-gilgamesh/](../01-gilgamesh/).

# Logos Demos

Twenty bilingual draft editions with captured sources, paired text, TeX, and shared targets for reflowable EPUBs, front covers, and KDP/Lulu publication packages. Interiors follow We The Nameless: English left, original right, both black; commentary underneath in We’s `\aB` red (RGB 130/0/0). Monochrome uses slanted English and upright black commentary in the same FreeSerif family. The Four Books and Five Classics use shorter bilingual verses, with received chapter divisions and exact source spans retained. See the [verse concordance guide](VERSE_CONCORDANCE.md).

These are **captured-source draft editions**. Existing PDFs/EPUBs may belong to a previous edition; explicit build targets refresh the requested artifacts, and per-book status records current suite validation. OCR, inferred passage boundaries, and final visual/platform-template proofing remain editorial work. Each edition README records its exceptions with 🟢 / 🔴 / ⚪. [ARTIFACTS.md](ARTIFACTS.md) preserves the historical output inventory; [source-review.json.gz](source-review.json.gz) records the three review rounds and current source checks.

| Edition | Make alias | Paired blocks | Print volumes | English |
| --- | --- | ---: | ---: | --- |
| [Gilgamesh](babylon-gilgamesh/README.md) | `gilgamesh` | 490 | 1 | N. K. Sandars |
| [Enuma Elish](babylon-enuma-elish/README.md) | `enuma-elish` | 394 | 1 | Benjamin R. Foster (eBL edition) |
| [I Ching](china-i-ching/README.md) | `i-ching` | 1,842 | 1 | James Legge (1882) |
| [The Art of War](china-art-of-war/README.md) | `art-of-war` | 376 | 1 | Lionel Giles, corrected Standard Ebooks edition |
| [Dream of the Red Chamber](china-dream-of-the-red-chamber/README.md) | `dream-of-the-red-chamber` | 29,421 | 14 | H. Bencraft Joly (1–56); Bramwell Seaton Bonsall (57–120; OCR) |
| [Bhagavad Gita](india-bhagavad-gita/README.md) | `bhagavad-gita` | 606 | 1 | Swami Sivananda (sampled wording matches; full attribution review pending) |
| [Ramayana](india-ramayana/README.md) | `ramayana` | 16,852 | 9 | Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed) |
| [Mahabharata](india-mahabharata/README.md) | `mahabharata` | 69,051 | 34 | Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed) |
| [The Iliad](greece-iliad/README.md) | `iliad` | 5,862 | 3 | A. T. Murray (Perseus eng3; TEI header verified) |
| [The Odyssey](greece-odyssey/README.md) | `odyssey` | 4,414 | 2 | A. T. Murray (Perseus eng3; TEI header verified) |
| [The Aeneid](rome-aeneid/README.md) | `aeneid` | 3,256 | 2 | John Dryden |
| [Beowulf](england-beowulf/README.md) | `beowulf` | 768 | 1 | J. Lesslie Hall (1892) |
| [The Great Learning](china-great-learning/README.md) | `great-learning` | 109 | 1 | James Legge |
| [The Doctrine of the Mean](china-doctrine-of-the-mean/README.md) | `doctrine-of-the-mean` | 235 | 1 | James Legge |
| [The Analects](china-analects/README.md) | `analects` | 1,036 | 1 | James Legge |
| [Mencius](china-mencius/README.md) | `mencius` | 2,034 | 1 | James Legge |
| [Classic of Poetry](china-classic-of-poetry/README.md) | `classic-of-poetry` | 1,853 | 1 | James Legge; bilingual stanza transcription |
| [Book of Documents](china-book-of-documents/README.md) | `book-of-documents` | 1,445 | 1 | James Legge; Canon of Yao recollated from the captured translation |
| [Book of Rites](china-book-of-rites/README.md) | `book-of-rites` | 6,078 | 3 | James Legge |
| [Spring and Autumn Annals](china-spring-and-autumn-annals/README.md) | `spring-and-autumn-annals` | 1,897 | 1 | James Legge; 26 continuation entries separately indexed |

`make` alone shows help. Artifact targets are explicit; the parent We The Nameless book is never built by this system.

```sh
make -C logos status
make -C logos doctor
make -C logos validate
make -C logos test
make -C logos audit                  # verify current output evidence; no builds

make -C logos suite                  # all twenty editions, eight formats each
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

Every full directory name is also an alias. Civilization aliases are `babylon`, `china`, `india`, `greece`, `rome`, and `england`; they accept the same suffixes. Inside an edition directory, use `make pdf`, `make ebook`, `make kdp`, `make lulu`, etc. Reading PDF/EPUB have independent `-bw` variants. **Every paperback is monochrome and every hardcover is color**, including legacy print targets named `hardcover-bw`. A suite contains eight distinct formats. `PRINT_PLAN=1` resolves a print target without writing artifacts.

Pipeline JSON, JSONL, CSV, TSV, XML, HTML, source text/Markdown, and build logs are stored as `.gz`. All targets accept compressed inputs, including `--corpus FILE.gz`; legacy plain inputs remain readable. Identical plain/gzip copies left by an interrupted conversion are readable; conflicting copies stop with both paths identified. Recorded paths keep their logical names (for example, `sources/itihasa.json`) and SHA-256 hashes cover **decompressed bytes**, preserving existing normalization markers. TeX, editable chapter Markdown, fonts, SQLite databases, PDFs and EPUBs retain their native formats. Real Git checkouts in `src/` and the LuaTeX cache remain under their tools’ control; builds use the compressed frozen captures in `sources/`.

New pipeline writes compress data atomically. External TeX logs are compressed after each engine run, including failures. The one-time existing-data conversion is `python3 logos/bin/storage.py` from the repository root: it uses `pigz`, checks every decompressed hash before removing its original, preserves timestamps/permissions, and can be rerun safely. Ordinary targets do not run this migration. `pigz` is needed only for migration; normal targets use Python’s gzip support.

Each edition contains:

```text
src/<repository-name>/              real Git checkouts; ignored by Git
sources/                           frozen inputs, URLs, SHA-256 inventories, repository registry
corpus.json.gz                     authoritative normalized text and alignment evidence
ot/<division>/<chapter>.md         original, reference<TAB>text
nt/<division>/<chapter>.md         corresponding English
tex/<division>/<chapter>.tex       three-argument Verse blocks; editable commentary
ot-devanagari/                     preserved Sanskrit source beside modern Brahmi output
alignment-review.csv.gz            draft-boundary diagnostics and excerpts
volumes.json.gz, volumes/*.tex      balanced print plan; cuts only between source chapters
master.tex, book.tex, edition.tex   edition settings and front matter
cover.tex, Makefile                local entry points
master.pdf, master-bw.pdf           whole-work reading PDFs, with navigation
cover.pdf, cover-bw.pdf             standalone front covers
pdf/                               individual volume interiors for long works
pub/kdp/, pub/lulu/                 covers, interiors, reports, volume manifests
ebook/<slug>[-bw].epub              whole-work EPUBs
build/                             reproducible intermediates, notes pages, superseded outputs
```

Source checkouts now use `src/<repo>/`, including supplemental repositories. `src/itihasa-original/` identifies the ordered `gh-pages` branch; Itihāsa’s default branch contains randomized training splits and must not be used as narrative order. Source registries record commits and sparse patterns. `make fetch` restores requested and additional checkouts, preserves existing working trees, and never pulls or executes upstream scrapers. Building an existing edition uses the versioned source captures and does not require GitHub or the alignment model.

All build code, shared TeX/Lua, tools, tests, bundled fonts and dependency lists live under [`bin/`](bin/README.md). The root and book-local Make targets remain the public interface.

Edition metadata lives in `bin/catalog.json.gz`; `python3 bin/logos.py scaffold` refreshes the derived settings and front matter without building. For text corrections, decompress `corpus.json.gz` to a working JSON file, edit it, and run `python3 ../bin/logos.py normalize BOOK --corpus FILE` from the book directory (using its alias for `BOOK`). Keep that working file outside the book directory to avoid conflicting plain/gzip copies. The input may be plain JSON or gzip. `make normalize` reuses the current compressed corpus. Original/English generated text remains protected by hashes. The final TeX argument is editable commentary: normalization preserves it, and EPUB converts it with Pandoc. If a text correction was made directly in TeX, put the same correction in the corpus; normalization accepts an exact generated-body match while preserving commentary and verifying source-unit identities. Regrouping that would discard an authored comment stops for reconciliation. `make import` re-runs the adapter against frozen inputs, using a concordance cache only when its inputs and recipe match. New semantic concordances require [requirements-alignment.txt](bin/requirements-alignment.txt); the model revision is pinned in `bin/alignment.py`. Similarity scores are review diagnostics, not measured accuracy percentages.

Build targets automatically normalize when corpus checksums, normalization code/book settings, or generated files are stale or missing. `normalized-recipe.sha256` records the generator and book settings. Repairs use the same edit/commentary checks as `make normalize`; they never fetch sources or rerun alignment. Changed source captures, conflicting authored text, and orphaned commentary still fail with an actionable explanation. Plan, validate, and publication `-check` commands remain inspections and do not repair or build artifacts.

Commands report the book, stage, elapsed time, external commands, output paths, and log paths. Long external commands emit progress every 30 seconds. Failures return a nonzero status and batch commands continue through the other books; unexpected exceptions include tracebacks. Use `python3 bin/logos.py ACTION BOOK --debug` for tracebacks on expected failures too. TeX diagnostics remain in `BOOK/build/.../engine.txt.gz` and `output.log.gz`, readable with `gzip -cd FILE`.

Render caches verify output checksums, the render code and engine, bundled fonts, and files recorded by TeX, including nested inputs and installed packages/fonts. Old caches without that evidence rebuild once. Changed invocations start with fresh auxiliary files; failed renders retain diagnostics and cannot receive a success stamp. Final reading PDFs/EPUBs are replaced only after validation, so a failed rebuild preserves the previous deliverable. Vectorization builds missing or stale original print files before producing outlined files.

PDF and print interiors share the main book’s navigation pattern: contents links lead to sections or chapters, section headings link back to the contents, and verse headings link to their chapter. The contents lists the selected volume’s chapters directly up to 80 entries; longer works use received divisions when there are at least four, otherwise groups of 20 chapters. Sections have their own chapter links. `bin/shared/contents.lua` reads the selected TeX inputs directly, so normalization needs no second chapter index and individual volumes have no links to absent chapters. The contents uses the main book’s blue links (black in monochrome), two columns and Roman page numbers.

`\Chapter{...}` resets the automatic verse counter. `\Verse` now has three arguments, preserving We’s original/English/commentary order; no verse number is supplied:

```tex
\Verse
{
    \hP{Original text}
}
{
    \eP{English translation}
}
{

}
```

The empty final slot contains two newlines. Add ordinary TeX prose there; it appears in red automatically, and `\aB{...}` also works. Explicit monochrome editions use black commentary. `editable-tex.json.gz` records the generated body separately from commentary. Displayed verse numbers are chapter-local editorial numbers. Ancient labels and passage evidence remain in `source_references`, source spans, TeX source comments, and `alignment-review.csv.gz`.

Genesis/Exodus average about 24/26 English words per verse. The review joins short paired fragments and subdivides oversized draft spans inside known source boundaries. Most revised editions average about 24–34 words. Explicit I Ching lines stay distinct, and transmitted Sanskrit pairs remain intact where subdivision would weaken the evidence. Very long passages can continue across pages in parallel columns. Source streams are checked for dropped or duplicated text after separately recorded capture corrections.

The source choices are deliberate:

- Gilgamesh retains the supplied Sandars English in full, including the three recorded capture typo repairs. Its reviewed concordance uses [eBL](https://www.ebl.lmu.de/corpus/L/1/4), Oxford ETCSL's [Huwawa](https://etcsl.orinst.ox.ac.uk/section1/tr1815.htm) and [death](https://etcsl.orinst.ox.ac.uk/section1/tr1813.htm) poems, and SEAL's numbered Babylonian editions. All 570 previous verses were compared with the source translations; neighboring English fragments sharing ancient lines were joined before the creation passage was divided into four verses. Of the resulting 490 passages, 481 have cuneiform. Nine unverified counterparts and 40 partial correspondences remain explicit. The saved decisions replay without similarity matching; see the [source review and remaining gaps](babylon-gilgamesh/README.md#source-review).
- Enuma Elish retains all seven eBL tablets and Foster English; neighboring short lines are grouped without dropping damage marks or manuscript-backed cuneiform. Unavailable signs use `x`.
- The Gita preserves all 701 source positions, including the additional question at 13.1 and the separately evidenced repair at 2.17. Ramayana and Mahabharata preserve all seven/eighteen books in the ordered Itihāsa/Dutt parallel corpus. Their chapter/passage IDs are source-order positions, with original OCR labels retained. Brahmi is a modern mechanical transliteration; Devanagari is preserved.
- Greek editions retain Murray’s explicit line milestones, coalescing defective boundaries. The I Ching has all 450 judgment/line passages plus the Ten Wings; interleaved Chinese line commentary is separated before matching English.
- The Art of War, Dream, and Dryden Aeneid use draft monotonic semantic concordances inside known chapters/books. The Aeneid uses an explicitly Latin-anchored Williams translation as an English bridge to Dryden. Dryden’s arguments remain in `source_apparatus`, leaving editorial commentary empty.
- Dream includes all 120 chapters: Joly 1–56 and Bonsall 57–120. Gutenberg errata were removed from the story and uniquely identifiable corrections applied. Bonsall scan-file prefixes were reattached to the preceding chapter before a new clause-level concordance. Raw scans, OCR, exact boundary offsets and a conservative spelling-repair list remain available. Damaged OCR and uncertain boundaries still need proofreading.
- Beowulf uses J. Lesslie Hall and a complete 43-fitt Old English witness; its internal passage boundaries are approximate, and its source labels end at 3181 rather than the common 3182 convention.

The [Four Books and Five Classics](https://en.wikipedia.org/wiki/Four_Books_and_Five_Classics) are all represented: the existing I Ching plus eight new editions. `confucian.py` imports their frozen bilingual captures without a translation API or alignment model. The Four Books and Annals use the [Ruism digital library](https://ruism.org/sources); Poetry uses the [Xinxingren bilingual Legge transcription](https://xinxingren.gen.nz/classics/詩經_Book_of_Odes.html); Documents and Rites use the [Chinese Notes repository](https://github.com/alexamies/chinesenotes.com). Each also has a sparse checkout and frozen Chinese witness from [gujilab](https://github.com/gujilab/chinese-classical-corpus). The gujilab witness is supplemental: its Documents file has 57 sections and its Zuo file contains commentary, so neither is silently treated as the complete requested work.

The published sayings, dialogues, stanzas and paragraph pairs anchor frozen concordances of shorter bilingual verses. All received chapters remain intact. The nine classics now contain 16,529 verses, averaging 28.3 English words (median 27); no verse exceeds 100 words. The Annals ends its main text at Duke Ai 14.1 and indexes the source's later entries separately under `13-zuo-school-continuation`. Documents retains all 58 received chapters, sets aside two additional pieces, and restores one missing English paragraph from a second captured Legge transcription. Original source labels survive in the corpus and TeX comments; displayed verse numbers remain chapter-local. The per-book READMEs record OCR, textual variants and proofreading work.

All existing target suffixes work for the new aliases, for example `make analects`, `make analects-bw`, `make analects-ebook`, `make analects-kdp`, `make analects-kdp-hardcover`, and `make analects-lulu`. `make china` now includes all eleven Chinese editions. Use `make analects-plan` to inspect a print plan without compiling. Each edition’s `build-report.json.gz` records its current PDF, EPUBCheck and publication-package checks. Rites uses three volumes, divided only between received chapters.

Print defaults are 7×10 inches for both bindings. Longer works are balanced into volumes using text size and estimated verse-layout space; actual page limits are checked after an explicit build. KDP produces embedded-font originals and outlined PDFs; Lulu defaults to originals. Short KDP hardcovers receive ruled notes pages to meet the binding minimum. Every wrap includes front, spine and back, calculated from its finished interior. Monochrome is typeset with slanted English, retains searchable text, and uses a grayscale cover.

Covers share smaller Logos/Demos type, more space between the words, a moderately smaller LD mark and a larger title. Only the LD mark remains on the back. Front matter contains the title without a translation credit; source provenance stays in the catalog and READMEs. Chinese originals use larger type to balance the longer English: 22pt for The Art of War and I Ching, and 16.5pt for Dream of the Red Chamber, against 11pt English. The same proportions apply in EPUBs.

```text
BOOK/pub/kdp/SLUG[-volume-NN]-{cover,interior}-{paperback,hardcover}-7x10[-bw]-{original,vectorized}.pdf
BOOK/pub/lulu/SLUG[-volume-NN]-{cover,interior}-{paperback,hardcover}-7x10[-bw]-original.pdf
```

Print qualifiers are `BOOK-{kdp,lulu}[-paperback|-hardcover][-simplecover][-original|-vectorized][-7x10|-8.25x11][-build|-vectorize|-check][-bw]`. Explicit 8.25×11 profiles remain available. Publication reports record page counts, geometry, file hashes, edition identity, fonts and structural checks. The manifest is the authoritative list of current volumes. Obsolete volume outputs move to `build/superseded/` instead of lingering among current publication files.

Paperback stock factors follow [KDP’s submission guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950); supported trims/page limits are described in [Print Options](https://kdp.amazon.com/en_US/help/topic/G201834180). Lulu spines use its [perfect-bound formula and casewrap table](https://help.api.lulu.com/en/support/solutions/articles/64000254616-how-is-spine-width-calculated-). Hardcover wraps retain the parent project’s template-derived geometry model. Comparison with a fresh platform template and a physical proof remains a release check; no upload is performed.

EPUB3 output has the same cover artwork and ink styles, chapter-local numbering, chapter navigation, language tags, paired blocks, static font subsets, and preserved shaping. Wide screens show English left/original right; narrow screens show English followed by original. Commentary comes from the same editable TeX slots. Each build must pass EPUBCheck before replacing its final file. Print/ebook commands safely refresh stale generated data and reject changed source captures. `ALLOW_PARTIAL=1` remains available only for explicitly labeled reading fragments, never print releases.

Build dependencies: Python 3 with [requirements.txt](bin/requirements.txt), LuaLaTeX, Fontconfig, FreeSerif, Noto Serif Devanagari, Noto Serif CJK TC, DejaVu Sans, Latin Modern, Poppler, Ghostscript, qpdf, Pandoc and EPUBCheck. Brahmi, cuneiform and a static CJK font are bundled under [bin/fonts/](bin/fonts/README.md). Source recovery additionally uses Tesseract and the explicit scripts in [bin/tools/](bin/tools/README.md). The LD logo and publisher geometry modules are local copies; only the opening definitions are shared with the active collection.

`python3 logos/bin/tests/proof_typography.py /tmp/logos-typography-proof` tests the shared layout, both ink styles, scripts, counter resets, long passages and front/spine/back artwork using a fictitious edition. It never builds an actual book.

`make clean` removes every edition’s `build/` intermediates, including superseded artifacts. Final PDFs/EPUBs, sources, corpus, normalized text, TeX commentary, fonts and normalization indexes remain.

`make clean-all` also removes final reading/cover/volume PDFs, EPUBs, publication PDFs and machine reports, ebook cover images, and build reports. At collection scope it also clears the shared `.cache/` and Python bytecode caches, waiting for active builds before clearing shared caches. It preserves all source/editorial layers, README files, and `.gitkeep` files. The next artifact target rebuilds what it needs. Neither cleanup runs a build.

Use `make gilgamesh-clean` / `make gilgamesh-clean-all` to limit cleanup to one edition; civilization aliases work too. Inside a book directory, `make clean` / `make clean-all` affect only that book and keep the shared cache. Generated binaries and caches are ignored by Git.
