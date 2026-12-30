#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
cd "$DIR"

# Separate editable draft; the submitted PDFs and their build scripts are preserved.
mkdir -p build/camera-ready/latex hasil
latexmk -pdf -outdir=build/camera-ready/latex -interaction=nonstopmode -halt-on-error camera-ready.tex
# Inspect the PDF before replacing the local draft; page numbers may change.
python3 check-table-layout.py build/camera-ready/latex/camera-ready.pdf --report build/camera-ready/table-layout.json
cp build/camera-ready/latex/camera-ready.pdf hasil/ISRITI_Camera_Ready.pdf
printf 'Camera-ready: %s/hasil/ISRITI_Camera_Ready.pdf\n' "$DIR"
