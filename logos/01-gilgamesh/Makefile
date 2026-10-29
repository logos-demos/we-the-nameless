BOOK := 01-gilgamesh
include ../bin/shared/book.mk

.DEFAULT_GOAL := all
.DELETE_ON_ERROR:
LATEX := lualatex
BUILD := build
LATEXFLAGS := -interaction=nonstopmode -halt-on-error -file-line-error -recorder -output-directory=$(BUILD)
TEX_SOURCES := $(shell find . -path './build' -prune -o -name '*.tex' -print)
SHARED_SOURCES := $(wildcard ../bin/shared/*.tex ../bin/fonts/*) ../ld-logo.tex

export TEXMFVAR := $(abspath $(BUILD)/texmf-var)

.PHONY: all build-pdf open view progress
all: open

progress:
	@grep -lzP '(?m)^\{\s*^\}' tex/$(BOOK)/*.tex | head -z -n 1 | xargs -0 -r xdg-open

build-pdf: $(BUILD)/master.pdf

$(BUILD)/master.pdf: Makefile $(TEX_SOURCES) $(SHARED_SOURCES) $(wildcard img/*)
	@mkdir -p "$(BUILD)" "$(TEXMFVAR)"
	$(LATEX) $(LATEXFLAGS) master.tex
	$(LATEX) $(LATEXFLAGS) master.tex
	@set -e; for pass in 3 4; do \
		if ! grep -Eq 'Rerun to get|Rerun LaTeX|Label\(s\) may have changed|There were undefined references' "$(BUILD)/master.log"; then break; fi; \
		$(LATEX) $(LATEXFLAGS) master.tex; \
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
