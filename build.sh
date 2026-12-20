#!/usr/bin/env bash
# One-command autobuild for the Allocative Dynamics package.
# Rebuilds the main compiled volume and the MAPs poster from the markdown sources,
# then refreshes the poster preview PNG. Idempotent: safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")"

PY=".pdfvenv/bin/python"
if [ ! -x "$PY" ]; then
  echo "ERROR: $PY not found." >&2
  echo "Create it with: python3 -m venv .pdfvenv && .pdfvenv/bin/pip install weasyprint markdown latex2mathml pypdf" >&2
  exit 1
fi

echo "== Allocative Dynamics autobuild @ $(date '+%Y-%m-%d %H:%M:%S') =="

build_one() {
  local script="$1"; local out="$2"
  echo "-- building $out (via $script)"
  "$PY" "$script" >/dev/null 2>&1
  if [ -f "$out" ]; then
    printf "   OK  %-40s %8s bytes\n" "$out" "$(stat -c%s "$out")"
  else
    echo "   MISSING: $out not produced by $script" >&2; return 1
  fi
}

build_one build_pdf.py     Allocative_Dynamics_theory.pdf
build_one build_poster.py  Allocative_Dynamics_MAPs_poster.pdf

# digital twin: runs the MAPs loop and writes digital_maps_trace.png (also prints the wave)
if [ -f digital_maps.py ]; then
  echo "-- running digital twin (digital_maps.py)"
  if "$PY" digital_maps.py >/dev/null 2>&1 && [ -f digital_maps_trace.png ]; then
    printf "   OK  %-40s %8s bytes\n" "digital_maps_trace.png" "$(stat -c%s digital_maps_trace.png)"
  else
    echo "   WARN: digital twin did not produce digital_maps_trace.png" >&2
  fi
fi

# refresh the preview PNG of the poster (needs pdftoppm)
if command -v pdftoppm >/dev/null 2>&1; then
  pdftoppm -png -r 140 Allocative_Dynamics_MAPs_poster.pdf MAPs_poster_preview >/dev/null 2>&1 \
    && mv -f MAPs_poster_preview-1.png MAPs_poster_preview.png 2>/dev/null || true
fi

echo "== done: $(stat -c%s Allocative_Dynamics_theory.pdf) + $(stat -c%s Allocative_Dynamics_MAPs_poster.pdf) bytes of PDF =="
