.DEFAULT_GOAL := help
PYTHON ?= python3
ALLOW_PARTIAL ?= 0
PRINT_PLAN ?= 0
FLAGS := $(if $(filter 1 true,$(ALLOW_PARTIAL)),--allow-partial,) $(if $(filter 1 true,$(PRINT_PLAN)),--plan,)
# Declarative catalog; evaluating this only reads JSON, never runs a build.
NAMES := $(shell $(PYTHON) -c 'from pipeline import CATALOG; b=CATALOG; print(" ".join(sorted({v for x in b for v in (x["id"],x["slug"],x["civilization"])})))')
COMMANDS := fetch import normalize validate status doctor plan pdf cover ebook ebook-release ebook-check clean suite bw pdf-bw cover-bw ebook-bw ebook-release-bw ebook-check-bw
PRINT := $(shell $(PYTHON) -c 'from publishing import target_suffixes; print(" ".join(target_suffixes()))')
TARGETS := $(NAMES) $(foreach name,$(NAMES),$(addprefix $(name)-,$(COMMANDS) $(PRINT)))
.PHONY: help all test $(COMMANDS) $(PRINT) $(TARGETS)
help:
	@$(PYTHON) logos.py help
all: $(filter %-%, $(shell $(PYTHON) -c 'from pipeline import CATALOG; print(" ".join(x["id"] for x in CATALOG))'))
$(COMMANDS) $(PRINT):
	$(PYTHON) logos.py $@ all $(FLAGS)
$(TARGETS):
	$(PYTHON) logos.py route $@ $(FLAGS)
test:
	$(PYTHON) -m unittest discover -s tests -v

.PHONY: audit
audit:
	$(PYTHON) audit.py
