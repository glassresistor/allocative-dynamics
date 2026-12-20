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

help:
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-8s\033[0m %s\n", $$1, $$2}'
