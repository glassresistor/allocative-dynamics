PY     := .pdfvenv/bin/python
VOLUME := Allocative_Dynamics_theory.pdf
POSTER := Allocative_Dynamics_MAPs_poster.pdf

.PHONY: all volume poster twin watch clean help

all: volume poster twin		## default: rebuild everything (autobuild)
	@echo "autobuild complete"

volume: build_pdf.py README.md $(wildcard docs/*.md)
	$(PY) build_pdf.py
	@echo "built $(VOLUME)"

poster: build_poster.py
	$(PY) build_poster.py
	@if command -v pdftoppm >/dev/null 2>&1; then \
		pdftoppm -png -r 140 $(POSTER) MAPs_poster_preview >/dev/null 2>&1 && \
		mv -f MAPs_poster_preview-1.png MAPs_poster_preview.png || true; fi
	@echo "built $(POSTER)"

twin: digital_maps.py		## run the digital twin -> digital_maps_trace.png
	$(PY) digital_maps.py >/dev/null 2>&1 && echo "built digital_maps_trace.png"

watch:				## continuous auto-rebuild on change (Ctrl-C to stop)
	$(PY) watch_build.py

clean:
	rm -f combined.html poster_maps.html MAPs_poster_preview-1.png
	@echo "removed build intermediates"

PYTHON ?= python3

.PHONY: verify check-lean check-sims install-hooks

verify:		## full regression gate: Lean proofs + cheap deterministic sims; drift shows in git status
	@bash scripts/verify.sh $(VERIFY_FLAGS)

check-lean:	## Lean proof build only (lake build in formal/)
	@bash scripts/verify.sh --no-sims

check-sims:	## cheap deterministic sims + regression diff gate only (~10 s)
	@bash scripts/verify.sh --no-lean

install-hooks:	## install the pre-push hook that blocks pushes failing verification
	@mkdir -p .git/hooks && cp scripts/git_hooks/pre-push .git/hooks/pre-push && chmod +x .git/hooks/pre-push && echo "pre-push hook installed"

site:		## build the static GitHub Pages site into _site/ (HTML docs + PDF downloads)
	$(PY) scripts/build_site.py

check-links:	## stale-link gate: every internal markdown link in README/docs/paper must resolve
	python3 scripts/check_corpus.py

claims:		## regenerate claims.yaml (machine-readable claim ledger) from README §2 + docs/37
	python3 scripts/build_claims.py

check-notation: ## lint corpus prose + committed PDFs for stale notation (docs/42 §1)
	python3 scripts/check_notation.py corpus && python3 scripts/check_notation.py --artifacts

help:
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-8s\033[0m %s\n", $$1, $$2}'
