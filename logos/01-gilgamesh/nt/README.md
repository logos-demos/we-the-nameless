# Selectable English

`andrew-george/01.md` through `12.md` retain the reference English, byte for
byte, from the former `01-gilgamesh/` directory. The existing
`tex/01-gilgamesh/*.tex` files retain their George English, original column and
editable commentary. Ordinary builds use those poetic lines directly.

`nk-sanders/` uses the same 566 references. The spelling of this directory and
the PDF filename follows the requested interface; the translator's name in
credits is N. K. Sandars.

```sh
make sanders                   # build/nk-sanders/master.pdf
make sanders-bw                # build/nk-sanders-bw/master.pdf
make TRANSLATION=nk-sanders build-pdf
make translations-check        # text checks, including fresh PDF extraction
make translations-test         # regression checks; synthetic fixtures only
make translations-review       # build/translation-concordance.tsv
```

The shared EPUB, print and suite commands continue to publish George. A
non-George `TRANSLATION` on those commands stops with an explanation; it cannot
silently publish the wrong English. The new selection targets produce reading
PDFs. Each translation and monochrome variant has its own default build folder.
The prepared Lua contents also change when a caller reuses a custom `BUILD`
folder with another selection.

## Rows and omissions

Every chapter file contains tab-separated rows:

```text
Gilgamesh 01:13<TAB>When the gods created Gilgamesh they gave him a perfect body.
Gilgamesh 01:13a<TAB>Shamash the glorious sun endowed him with beauty, ...
Gilgamesh 01:14<TAB>
```

`<TAB>` above means a literal tab. An empty row explicitly records absent
English. It prints an empty left column while the original and commentary
remain at their reference number. A missing row is an error; there is no
fallback to George or a nearby Sanders passage.

Letters identify insertions after their numeric anchor. `0a` precedes a
chapter's first reference verse. Insertions have an empty original column and
no authored commentary. They do not advance the reference counter. Small
medium-grey notes identify known source traditions; unknown provenance is
left unclaimed. `alignment.tsv` records omissions, additions, adaptations,
reordering, source character ranges and provenance without printing gap labels
in the book.

The LuaLaTeX hook replaces only the English argument when the alternate
translation is selected. It forwards the other two arguments unchanged.
Prepared data contain all reference keys, including empty ones, and reject
unknown keys. Measurement and printing can look up the same English repeatedly
without consuming any text.

## Maintaining the concordance

The PDF extraction and explicit spans in `sources/nk-sanders-*.json` are the
authority for Sanders rows. Review a boundary change there, then run
`make translations-refresh` and `make translations-check`. Editing a derived
row alone causes validation to stop. Commentary edits in the chapter TeX are
accepted without changing the concordance. Changes to reference English,
original spans or verse divisions require a reviewed concordance update.

Use this directory's `make normalize` to regenerate the reference edition.
It runs the existing shared normalizer, moves its English output back to
`nt/andrew-george/`, updates the shared generated-file checksums, then checks
both translations. A direct invocation of the parent normalizer still knows
the old book-shaped `nt/01-gilgamesh/` layout; after such an invocation, run
`python3 bin/translations.py migrate` before checking translations. Migration
refuses conflicting George text.

Another translation can use a named directory with the same complete numeric
row set, explicit empty rows, optional anchored lettered rows, and
`metadata.json` containing plain-text `credit` and `scope` strings. Selecting
`TRANSLATION=<directory-name>` prepares its lookup table without rewriting
chapter TeX. The source-span conservation checks are specific to the reviewed
Sanders import; a new translation needs its own source review.
