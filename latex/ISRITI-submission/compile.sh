#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
cd "$DIR"

mkdir -p build hasil
latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error main.tex
cp build/main.pdf hasil/ISRITI_Submission_A4.pdf
printf 'PDF ISRITI A4: %s/hasil/ISRITI_Submission_A4.pdf\n' "$DIR"
