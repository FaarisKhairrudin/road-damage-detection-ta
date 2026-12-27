#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
cd "$DIR"

mkdir -p build/review-revised hasil

python3 - <<'PY'
from pathlib import Path
import difflib
import re

source = Path("main.tex").read_text()
review = source
hyperref = "\\usepackage[hidelinks]{hyperref}\n"
assert review.count(hyperref) == 1, "Unexpected hyperref declaration."
review = review.replace(hyperref, "% Anonymous review: no PDF bookmarks or hyperlink annotations.\n\\usepackage{stfloats}\n", 1)

metadata_pattern = r"\\hypersetup\{\s*pdftitle=\{([^{}]*)\},\s*pdfauthor=\{[^{}]*\}\s*\}"
metadata = re.search(metadata_pattern, review)
assert metadata, "Unexpected PDF metadata block."
title = metadata.group(1).replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
pdfinfo = "\\pdfinfo{\n  /Title (" + title + ")\n  /Author ()\n}"
review = review[:metadata.start()] + pdfinfo + review[metadata.end():]

author_pattern = r"\\author\{.*?\n\}\n(?=\n\\maketitle)"
review, count = re.subn(author_pattern, lambda _: "\\author{\\IEEEauthorblockN{Anonymous Authors}}\n", review, count=1, flags=re.S)
assert count == 1, "Unexpected author block."

# A bottom, two-column float can appear on the same page as its discussion.
assert review.count("\\begin{table*}[!t]") == 1
review = review.replace("\\begin{table*}[!t]", "\\begin{table*}[!b]", 1)

# User-requested local exception: workflow immediately after its intro sentence.
workflow = "\\begin{figure}[!tb]\n\\centering\n\\includegraphics[width=\\columnwidth]{gambar/methodology_workflow.png}"
assert review.count(workflow) == 1
review = review.replace(workflow, workflow.replace("[!tb]", "[H]"), 1)

# Keep the transfer table below the main Zero-Shot Transfer discussion.
transfer_pattern = r"\\begin\{table\}\[!tb\](?=\s*\\centering\s*\\caption\{Zero-shot mAP)"
review, count = re.subn(transfer_pattern, lambda _: "\\begin{table}[!b]", review, count=1)
assert count == 1, "Unexpected transfer table block."

def without_placement(text):
    return re.sub(r"(\\begin\{(?:figure|table)\*?\})\[[^\]]*\]", r"\1", text)

assert without_placement(source.split("\\maketitle", 1)[1]) == without_placement(review.split("\\maketitle", 1)[1]), "Scientific content changed."
Path("build/review-revised.tex").write_text(review)
diff = difflib.unified_diff(source.splitlines(True), review.splitlines(True), fromfile="main.tex", tofile="build/review-revised.tex")
Path("build/review-revised-source.diff").write_text("".join(diff))
print("Anonymous layout revision generated; scientific content unchanged.")
PY

latexmk -pdf -outdir=build/review-revised -interaction=nonstopmode -halt-on-error build/review-revised.tex
cp build/review-revised/review-revised.pdf hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf
printf 'PDF revisi layout: %s/hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf\n' "$DIR"
