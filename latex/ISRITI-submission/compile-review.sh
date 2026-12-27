#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
cd "$DIR"

mkdir -p build/review-anonymous hasil

# Derive the review source on every build so the scientific text stays in sync.
python3 - <<'PY'
from pathlib import Path
import difflib
import re

source = Path("main.tex").read_text()
review = source
hyperref = "\\usepackage[hidelinks]{hyperref}\n"
assert review.count(hyperref) == 1, "Unexpected hyperref declaration; review required."
review = review.replace(hyperref, "% Anonymous review: no PDF bookmarks or hyperlink annotations.\n", 1)

metadata_pattern = r"\\hypersetup\{\s*pdftitle=\{([^{}]*)\},\s*pdfauthor=\{[^{}]*\}\s*\}"
metadata = re.search(metadata_pattern, review)
assert metadata, "Unexpected PDF metadata block; review required."
title = metadata.group(1).replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
pdfinfo = "\\pdfinfo{\n  /Title (" + title + ")\n  /Author ()\n}"
review = review[:metadata.start()] + pdfinfo + review[metadata.end():]

author_pattern = r"\\author\{.*?\n\}\n(?=\n\\maketitle)"
review, count = re.subn(author_pattern, lambda _: "\\author{\\IEEEauthorblockN{Anonymous Authors}}\n", review, count=1, flags=re.S)
assert count == 1, "Unexpected author block; review required."
assert source.split("\\maketitle", 1)[1] == review.split("\\maketitle", 1)[1], "Scientific content changed."
assert source.count("\\maketitle") == review.count("\\maketitle") == 1

Path("build/review-anonymous.tex").write_text(review)
diff = difflib.unified_diff(source.splitlines(True), review.splitlines(True), fromfile="main.tex", tofile="build/review-anonymous.tex")
Path("build/review-anonymous-source.diff").write_text("".join(diff))
print("Anonymous review source generated; content after \\maketitle unchanged.")
PY

latexmk -pdf -outdir=build/review-anonymous -interaction=nonstopmode -halt-on-error build/review-anonymous.tex
cp build/review-anonymous/review-anonymous.pdf hasil/ISRITI_Review_Anonymous.pdf
printf 'PDF review anonim: %s/hasil/ISRITI_Review_Anonymous.pdf\n' "$DIR"
