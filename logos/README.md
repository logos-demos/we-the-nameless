# Logos Demos

Logos Demos is a publishing and commentary project connected to We The Nameless.
The active work is [Gilgamesh](01-gilgamesh/). Earlier proofs of concept live in
[demos](demos/); they demonstrate books we could develop into commentaries.

Work from the directory that matches the task:

- Here: project information and builds for active, numbered books.
- `01-gilgamesh/`: Gilgamesh text, commentary, sources, translations and outputs.
- `demos/`: the independent collection of proofs of concept and its build tools.

`make` shows help and never builds. Explicit build commands include:

```sh
make gilgamesh
make gilgamesh-ebook
make gilgamesh-kdp
make gilgamesh-lulu
make gilgamesh-kdp-hardcover
make gilgamesh-suite
```

Inside `01-gilgamesh/`, use `make pdf`, `make ebook`, `make kdp`, `make lulu`,
`make kdp-hardcover`, or `make suite`. Existing PDFs remain alongside the book;
print packages are in `pub/`, EPUBs in `ebook/`, and intermediates in `build/`.

`make status`, `make validate`, `make doctor`, `make plan` and `make test` inspect
or check the active collection. `make normalize` regenerates editable text from
the reviewed corpus while preserving commentary; it does not build a book.
`make clean` removes intermediates; `make clean-all` also removes deliverables.

Each collection owns its catalog, tools, bundled fonts, logo and cover geometry.
Both collections and `gilgamesh/` include the same
[opening definitions](bin/shared/opening-definitions.tex), on a separate page
after the dark cover and white title page, before Contents. Edit that TeX file
to change the definitions in every book on its next build. The demos' shared
file is a symbolic link to this source; `Opening Definitions.md` is the original
transcription source.
System dependencies are listed in [bin/README.md](bin/README.md).

To add an active book, give it a numbered directory and an entry in
`bin/catalog.json.gz` with that directory as `id` and its command name as `slug`.
Its Makefile sets `BOOK := <id>` and includes `../bin/shared/book.mk`.
The top-level Makefile discovers book and format targets from the catalog.

Project and brand material is in [doc/](doc/). Saved task prompts are in
[prompts/](prompts/); they preserve historical instructions and paths.
