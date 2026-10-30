BOOK := 01-gilgamesh
include ../bin/shared/book.mk
# Keep the shared command surface; local normalization also rehomes its English.
LOGOS := bin/translations.py shared

.DEFAULT_GOAL := all
.DELETE_ON_ERROR:
LATEX := lualatex
TRANSLATION ?= andrew-george
MONOCHROME ?= 0
BUILD ?= build$(if $(filter-out andrew-george,$(TRANSLATION)),/$(TRANSLATION),)$(if $(filter 1,$(MONOCHROME)),-bw,)
TRANSLATION_FILE := $(BUILD)/translation.lua
TRANSLATION_SOURCES := $(wildcard nt/*/*.md nt/*/*.json sources/nk-sanders-*.json) corpus.json.gz bin/translations.py
LATEX_INPUT := \def\LogosMonochrome{$(MONOCHROME)}\input{master.tex}
ifneq ($(TRANSLATION),andrew-george)
LATEX_INPUT := \def\GilgameshTranslationFile{$(TRANSLATION_FILE)}\def\LogosMonochrome{$(MONOCHROME)}\input{master.tex}
endif
LATEXFLAGS := -interaction=nonstopmode -halt-on-error -file-line-error -recorder -jobname=master -output-directory=$(BUILD)
TEX_SOURCES := $(shell find . -path './build' -prune -o -name '*.tex' -print)
SHARED_SOURCES := $(wildcard ../bin/shared/*.tex ../bin/fonts/*) ../ld-logo.tex

export TEXMFVAR := $(abspath $(BUILD)/texmf-var)
export GILGAMESH_TRANSLATION := $(TRANSLATION)

.PHONY: all build-pdf open view progress logos sanders sanders-bw translations-check translations-refresh translations-test translations-review translations-force translation-help
all: open

progress:
	@grep -lzP '(?m)^\{\s*^\}' tex/$(BOOK)/*.tex | head -z -n 1 | xargs -0 -r xdg-open

build-pdf: $(BUILD)/master.pdf

logos:
	$(MAKE) TRANSLATION=logos-demos BUILD=build/logos-demos open

sanders:
	$(MAKE) TRANSLATION=nk-sanders BUILD=build/nk-sanders open

sanders-bw:
	$(MAKE) TRANSLATION=nk-sanders MONOCHROME=1 BUILD=build/nk-sanders-bw build-pdf

translations-check:
	$(PYTHON) bin/translations.py check --pdf

translations-refresh:
	$(PYTHON) bin/translations.py refresh

translations-test:
	$(PYTHON) -m unittest discover -s tests -v

translations-review:
	$(PYTHON) bin/translations.py review --output "build/translation-concordance.tsv"

help: translation-help
translation-help:
	@printf '%s\n' 'make logos: build and open build/logos-demos/master.pdf.' 'make sanders / sanders-bw: reading PDFs in build/nk-sanders/ and build/nk-sanders-bw/.' 'make translations-check / translations-test: verify without building the book.' 'make translations-review: write build/translation-concordance.tsv.'

# Preparation is cheap and checks deletions as well as edits. It changes this
# file only when its contents change, including a selection in a reused BUILD.
translations-force:
$(TRANSLATION_FILE): translations-force $(TRANSLATION_SOURCES) $(wildcard tex/$(BOOK)/*.tex)
	$(PYTHON) bin/translations.py prepare --translation "$(TRANSLATION)" --monochrome "$(MONOCHROME)" --output "$@"

$(BUILD)/master.pdf: Makefile $(TEX_SOURCES) $(SHARED_SOURCES) $(wildcard img/*) $(TRANSLATION_FILE) | translations-check
	@mkdir -p "$(BUILD)" "$(TEXMFVAR)"
	$(LATEX) $(LATEXFLAGS) "$(LATEX_INPUT)"
	$(LATEX) $(LATEXFLAGS) "$(LATEX_INPUT)"
	@set -e; for pass in 3 4; do \
		if ! grep -Eq 'Rerun to get|Rerun LaTeX|Label\(s\) may have changed|There were undefined references' "$(BUILD)/master.log"; then break; fi; \
		$(LATEX) $(LATEXFLAGS) "$(LATEX_INPUT)"; \
	done; \
	if grep -Eq 'Rerun to get|Rerun LaTeX|Label\(s\) may have changed|There were undefined references' "$(BUILD)/master.log"; then \
		echo 'TeX references did not stabilize after four passes.' >&2; exit 1; \
	fi

open view: build-pdf
	@if command -v xdg-open >/dev/null 2>&1; then \
		xdg-open "$(BUILD)/master.pdf" >/dev/null 2>&1 & \
	else \
		echo "Built $(BUILD)/master.pdf"; \
	fi
