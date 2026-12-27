#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
cd "$DIR"

# Separate editable draft; the submitted PDFs and their build scripts are preserved.
mkdir -p build/architecture-draft/latex hasil
latexmk -pdf -outdir=build/architecture-draft/latex -interaction=nonstopmode -halt-on-error review-architecture.tex
# Inspect the PDF before replacing the local draft; page numbers may change.
python3 check-table-layout.py build/architecture-draft/latex/review-architecture.pdf --report build/architecture-draft/table-layout.json
cp build/architecture-draft/latex/review-architecture.pdf hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf
printf 'Draft arsitektur: %s/hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf\n' "$DIR"
