<!-- logos:status:start -->
# Gilgamesh

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [lurnake/world-myth-archive](https://github.com/lurnake/world-myth-archive) in `src/world-myth-archive`. Commit `6262fd68dafc4433bcb0cba0f6fdf9a9e2624a89`.
- 🟢 Structure: prologue and 7 chapters in the supplied eog.pdf; composite Akkadian and Sumerian witnesses.
- 🟢 Text: 490 editorial passages, 481 paired passages, 8 chapters/sections.
- 🟢 Import: Complete Sandars narrative English retained in order. Reviewed source passages use eBL Standard/Old Babylonian, Oxford ETCSL Death of Gilgamesh and Gilgamesh and Huwawa A, and SEAL Harmal 1, Schoyen 2, Ishchali and Atrahasis I. Adjacent English fragments sharing ancient lines are joined and their signs included once. Adaptations, partially corresponding passages and nine unverified counterparts remain explicit; an unverified passage has a gap notice, never borrowed or invented signs. The source translations and all original line identities remain available in sources/paired-lines.json.gz. The creation passage is divided into four editorial verses; the separate Shamash and Adad attributions retain explicit source gaps.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 36.52 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- 🟢 Source review: all 570 previous verses compared; 337 source windows corrected. Saved passage boundaries replay without a model. Full English, source translations and decisions are in `alignment-review.csv.gz`.
- ⚪ Correspondence: 397 parallel passages, 44 adaptations, 40 partial correspondences and 9 unverified counterparts. Unverified English retains an explicit original-language gap.
- 🟢 Cuneiform: 481 source-backed sign renderings from identified Babylonian manuscripts or Sumerian composites; four gray shades preserve sign-level damage, restoration and uncertainty, with transliteration and witness data retained in the corpus and source files.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [N. K. Sandars](sources/sandars-eog.pdf).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

## Opening and closing frames

`preface.tex` adapts the root `Logos Demos - Intro.md` before the Prologue; `afterword.tex` typesets `Logos Demos - Outro.md` after the final chapter. Their unnumbered chapter headings form a chiasm: “The Book” / “Hello World” … “Goodbye World” / “The Books”. The contents has one “Intro” link to the opening and one “Outro” link to the closing; the section headings retain their names. The contents and opening use Roman-numbered pages; the Prologue begins on page 1, and the closing continues the Arabic page numbers. Centered headings link to the contents. Centered author asides, rules, spacing and quotations come from `preface/style.tex`.

The narrative's paragraph rhythm and intentional glyph choices are preserved, including the shortened dictionary headword in the outro. All 28 opening image files remain in `preface/images/`. Fifteen text-bearing screenshots and memes are replaced in place by sixteen TeX quotations; their original image commands remain commented out. Account identities, timestamps, interface labels, link markers, platform references and dangling conversational pointers are omitted. Substantive claims, uncertainty, jokes and scholarly references remain. Every modern quotation uses `LogosHumanQuote`, which supplies the common attribution “-The Dynamic Read-Writable Free Encyclopedic Repository of the Modern State of Human Knowledge”. Maps, ancient signs, artifacts and drinking illustrations remain images.

The closing uses hanging numbered definitions, an aligned letter key, a centered mountain wordmark and the manuscript’s two-by-two logo. Its multilingual letters have explicit fonts; the wordmark aligns the visible consonant peaks and places the vowel peaks slightly lower. See [`preface/fonts/README.md`](preface/fonts/README.md) for font choices, Unicode coverage, sources and licenses. The TeX and its assets survive normalization and scaffolding; both Markdown sources remain intact. Rendering and publication identities include both frames and the shared style/font assets.

These frames are PDF/print matter; the EPUB exporter currently reads the bilingual corpus. No book was built for this change.

## Source review

The reviewed concordance preserves every word of the existing English in its existing order. It corrects 337 of the former 570 source windows and joins adjacent English fragments that share an ancient line. The creation passage is now four separate verses, giving 490 passages and 481 cuneiform renderings. Its four comments occupy Prologue 3–6; the original TeX footnote remains with the fourth comment. The separately displayed Shamash and Adad attributions have no verified counterpart in the retained Babylonian text and carry explicit gaps. The full comparison is retained in `alignment-review.csv.gz`: English, source translation, original text, ancient references, previous verse numbers, correspondence status and review notes.

The original column displays cuneiform without phonetic transliteration. Transliteration remains in `corpus.json.gz`, `ot/`, the source captures and the review table for scholarly work; normalization and imports preserve this display choice. The EPUB text follows the same rule.

`sources/sandars-concordance.json.gz` is the authoritative selection of English and source lines. `sources/paired-lines.json.gz` preserves the corresponding ancient text, translation, ATF or composite transliteration, witnesses and capture hashes. Imports verify these files and the English character stream; they do not run an alignment model or change reviewed boundaries to meet a word count.

The scholarly pairings used in the review are [eBL's Standard and Old Babylonian Gilgamesh](https://www.ebl.lmu.de/corpus/L/1/4), Oxford ETCSL's [Gilgamesh and Huwawa A](https://etcsl.orinst.ox.ac.uk/section1/tr1815.htm) and [Death of Gilgamesh](https://etcsl.orinst.ox.ac.uk/section1/tr1813.htm), and SEAL's [Harmal 1](https://seal.huji.ac.il/node/1526), [Schoyen 2](https://seal.huji.ac.il/node/1532), [Ishchali](https://seal.huji.ac.il/node/1529) and [Atrahasis I](https://seal.huji.ac.il/node/1515). SEAL's Gilgamesh editions reproduce Andrew R. George's numbered text and translation; ETCSL credits are retained in the original death captures. Rendered web captures of the newly retrieved editions and ETCSL sign list are stored under `sources/`.

Babylonian signs render an identified manuscript's syllabic spelling. Sumerian signs render the ETCSL composite, which draws on multiple manuscripts. The retained eBL converter returns and ETCSL sign list supply sign values. Four shades of gray now replace the old word-level display brackets: black for intact signs, dark gray for damaged or uncertain readings, lighter gray for restorations, and the lightest gray for unidentified or unencoded signs. The precise original marks remain in the saved ATF, and physical preservation is separate from reading uncertainty and encoding gaps. Twenty-one local Babylonian lacunae use a named manuscript parallel with exactly the same normalized Akkadian wording; their signs receive the restoration shade and `cuneiform_parallel` identifies the parallel. These renderings are not tablet facsimiles.

The review distinguishes 397 parallel passages, 44 adaptations, 40 partial correspondences and nine unverified counterparts. Sandars synthesizes different recensions and sometimes follows readings that differ from the current editions: a breastplate versus oil in a cloth, eight versus thirteen winds, and the closing praise of Enki versus Nisaba are examples. These differences remain recorded rather than silently changing the supplied English. The review compares published translations and source identities; it does not claim an independent Assyriological translation of every sign.

The following passages retain a visible gap in the original column. In the seven chapter passages, the former cuneiform belonged to a different scene or speech. In the two Prologue passages, the divine attribution has no verified counterpart in the retained source. An unverified counterpart does not establish that no ancient witness exists.

| Current verse | Previous verse | Unverified counterpart |
| --- | --- | --- |
| Prologue:4 | Prologue:3 | Shamash bestowing beauty. |
| Prologue:5 | Prologue:3 | Adad bestowing courage. |
| 2:2 | 2:3 | Royal power to bind and loose, and supremacy in battle. |
| 2:24 | 2:28 | The tearful conditional question before the prayer to Shamash. |
| 2:64 | 2:73 | Enkidu's disabled hand after opening the forest gate. |
| 3:43 | 3:46 | The divine council's death sentence; this needs the Hittite recension. |
| 3:44 | 3:47 | Shamash's protest and Enlil's reply in that council. |
| 3:46 | 3:49 | Enkidu's farewell at the threshold of the dead. |
| 3:76 | 3:87 | Enkidu's claim to have run for the water of life. |

English conservation, source identities, named parallel restorations, explicit gaps and deterministic imports have regression checks in `bin/tests/test_sandars.py`. Only text/data import and validation were run for this revision. Existing PDF/EPUB deliverables were not rebuilt.

## Sign data and poetic divisions

[The sign data guide](sources/SIGNS.md) describes the complete frozen eBL projection, the Great Library investigation and its retrieval limits, and how to access the signs, syllabic readings, normalized Babylonian words, lemmas, preservation states, translations and manuscript provenances. It includes the screenshot's K.2756 C / Nineveh and Rm.785 / Babylon witnesses. The data has 3,179 numbered source entries across twelve Standard Babylonian tablets and four Old Babylonian captures, with all manuscript variants retained. The PDF continues to use the reviewed concordance's chosen witnesses.

[`VERSE-DIVISIONS.md`](VERSE-DIVISIONS.md) preserves the scholarly line sequence, explicit parallel-line groups, metrical breaks, section markers and exact repetitions, with Andrew George's source English and normalized Babylonian. The supplemental passages are recorded separately. It is an editable reference for a later translation/boundary decision; the existing Sandars English, 490 verse blocks and commentary have not been repartitioned. Ordinary normalization leaves the reference alone.

The short macros `\sv`, `\sd`, `\sr` and `\su` are defined in `master.tex` and wrap each cuneiform character in the generated original-side `\Verse` arguments. Monochrome conversion preserves these grays. No book was built; the revised sources will be used by a future explicit `make gilgamesh`.
