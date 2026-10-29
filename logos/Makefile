# Active numbered books; the independent proof-of-concept collection is in demos/.
.DEFAULT_GOAL := help
PYTHON ?= python3
ALLOW_PARTIAL ?= 0
PRINT_PLAN ?= 0
FLAGS := $(if $(filter 1 true,$(ALLOW_PARTIAL)),--allow-partial,) $(if $(filter 1 true,$(PRINT_PLAN)),--plan,)
# Declarative catalog; evaluating this only reads JSON, never runs a build.
NAMES := $(shell $(PYTHON) -c 'import sys; sys.path.insert(0,"bin"); from pipeline import CATALOG; b=CATALOG; print(" ".join(sorted({v for x in b for v in (x["id"],x["slug"],x["civilization"])})))')
COMMANDS := fetch import normalize validate status doctor plan pdf cover ebook ebook-release ebook-check clean clean-all suite bw pdf-bw cover-bw ebook-bw ebook-release-bw ebook-check-bw
PRINT := $(shell $(PYTHON) -c 'import sys; sys.path.insert(0,"bin"); from publishing import target_suffixes; print(" ".join(target_suffixes()))')
TARGETS := $(NAMES) $(foreach name,$(NAMES),$(addprefix $(name)-,$(COMMANDS) $(PRINT)))
.PHONY: help all test $(COMMANDS) $(PRINT) $(TARGETS)
help:
	@$(PYTHON) bin/logos.py help
all:
	$(PYTHON) bin/logos.py pdf all $(FLAGS)
$(COMMANDS) $(PRINT):
	$(PYTHON) bin/logos.py $@ all $(FLAGS)
$(TARGETS):
	$(PYTHON) bin/logos.py route $@ $(FLAGS)
test:
	$(PYTHON) -m unittest discover -s bin/tests -v

.PHONY: audit
audit:
	$(PYTHON) bin/audit.py
