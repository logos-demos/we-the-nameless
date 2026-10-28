<!-- logos:status:start -->
# Gilgamesh

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [lurnake/world-myth-archive](https://github.com/lurnake/world-myth-archive) in `src/world-myth-archive`. Commit `6262fd68dafc4433bcb0cba0f6fdf9a9e2624a89`.
- 🟢 Structure: prologue and 7 chapters in the supplied eog.pdf; composite Akkadian and Sumerian witnesses.
- 🟢 Text: 487 editorial passages, 480 paired passages, 8 chapters/sections.
- 🟢 Import: Complete Sandars narrative English retained in order. Reviewed source passages use eBL Standard/Old Babylonian, Oxford ETCSL Death of Gilgamesh and Gilgamesh and Huwawa A, and SEAL Harmal 1, Schoyen 2, Ishchali and Atrahasis I. Adjacent English fragments sharing ancient lines are joined and their signs included once. Adaptations, partially corresponding passages and seven unverified counterparts remain explicit; an unverified passage has a gap notice, never borrowed or invented signs. The source translations and all original line identities remain available in sources/paired-lines.json.gz.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 36.75 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- 🟢 Source review: all 570 previous verses compared; 337 source windows corrected. Saved passage boundaries replay without a model. Full English, source translations and decisions are in `alignment-review.csv.gz`.
- ⚪ Correspondence: 396 parallel passages, 44 adaptations, 40 partial correspondences and 7 unverified counterparts. Unverified English retains an explicit original-language gap.
- 🟢 Cuneiform: 480 source-backed sign renderings from identified Babylonian manuscripts or Sumerian composites; transliteration and visible damage/restoration marks remain alongside them.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [N. K. Sandars](sources/sandars-eog.pdf).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

## Preface

`preface.tex` typesets the root `Hello World.md` as PDF/print front matter before the Prologue. “The Book” and “Hello World” are unnumbered chapter headings on Roman-numbered pages; the Prologue still begins on page 1. The manuscript’s wording, paragraph and line breaks, and all 28 illustrations remain in order, with unchanged images bundled in `preface/images/`. The TeX is editable and survives normalization and scaffolding; the Markdown source remains intact.

## Source review

The reviewed concordance preserves every word of the existing English in its existing order. It corrects 337 of the former 570 source windows and joins adjacent English fragments that share an ancient line. The resulting 487 passages include 480 cuneiform renderings. The full comparison is retained in `alignment-review.csv.gz`: English, source translation, original text, ancient references, previous verse numbers, correspondence status and review notes. The authored commentary in Prologue 3 is preserved.

`sources/sandars-concordance.json.gz` is the authoritative selection of English and source lines. `sources/paired-lines.json.gz` preserves the corresponding ancient text, translation, ATF or composite transliteration, witnesses and capture hashes. Imports verify these files and the English character stream; they do not run an alignment model or change reviewed boundaries to meet a word count.

The scholarly pairings used in the review are [eBL's Standard and Old Babylonian Gilgamesh](https://www.ebl.lmu.de/corpus/L/1/4), Oxford ETCSL's [Gilgamesh and Huwawa A](https://etcsl.orinst.ox.ac.uk/section1/tr1815.htm) and [Death of Gilgamesh](https://etcsl.orinst.ox.ac.uk/section1/tr1813.htm), and SEAL's [Harmal 1](https://seal.huji.ac.il/node/1526), [Schoyen 2](https://seal.huji.ac.il/node/1532), [Ishchali](https://seal.huji.ac.il/node/1529) and [Atrahasis I](https://seal.huji.ac.il/node/1515). SEAL's Gilgamesh editions reproduce Andrew R. George's numbered text and translation; ETCSL credits are retained in the original death captures. Rendered web captures of the newly retrieved editions and ETCSL sign list are stored under `sources/`.

Babylonian signs render an identified manuscript's syllabic spelling. Sumerian signs render the ETCSL composite, which draws on multiple manuscripts. The retained eBL converter returns and ETCSL sign list supply sign values. Brackets in the sign rendering flag words touching damaged or restored spans; the precise original marks remain in the saved ATF. `x` can mean a missing, unread or unencoded sign. Twenty-one local Babylonian lacunae use a named manuscript parallel with exactly the same normalized Akkadian wording; their restored signs remain bracketed and `cuneiform_parallel` identifies the parallel. These renderings are not tablet facsimiles.

The review distinguishes 396 parallel passages, 44 adaptations, 40 partial correspondences and seven unverified counterparts. Sandars synthesizes different recensions and sometimes follows readings that differ from the current editions: a breastplate versus oil in a cloth, eight versus thirteen winds, and the closing praise of Enki versus Nisaba are examples. These differences remain recorded rather than silently changing the supplied English. The review compares published translations and source identities; it does not claim an independent Assyriological translation of every sign.

The following passages retain a visible gap in the original column. Their former cuneiform belonged to a different scene or speech. An unverified counterpart does not establish that no ancient witness exists.

| Current verse | Previous verse | Unverified counterpart |
| --- | --- | --- |
| 2:2 | 2:3 | Royal power to bind and loose, and supremacy in battle. |
| 2:24 | 2:28 | The tearful conditional question before the prayer to Shamash. |
| 2:64 | 2:73 | Enkidu's disabled hand after opening the forest gate. |
| 3:43 | 3:46 | The divine council's death sentence; this needs the Hittite recension. |
| 3:44 | 3:47 | Shamash's protest and Enlil's reply in that council. |
| 3:46 | 3:49 | Enkidu's farewell at the threshold of the dead. |
| 3:76 | 3:87 | Enkidu's claim to have run for the water of life. |

English conservation, source identities, named parallel restorations, explicit gaps and deterministic imports have regression checks in `tests/test_sandars.py`. Only text/data import and validation were run for this revision. Existing PDF/EPUB deliverables were not rebuilt.
