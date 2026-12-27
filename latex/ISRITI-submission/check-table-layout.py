#!/usr/bin/env python3
"""Check PDF positions of the country, ablation and zero-shot result tables."""

import argparse
import json
from pathlib import Path
import re

from pypdf import PdfReader


def check(pdf_path, report_path, aux_path=None):
    aux = (aux_path or pdf_path.with_suffix(".aux")).read_text()
    reader = PdfReader(pdf_path)
    runs = []
    for page_number, page in enumerate(reader.pages, 1):
        width, height = float(page.mediabox.width), float(page.mediabox.height)

        def visit(text, cm, tm, font, size):
            if not text.strip():
                return
            x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
            y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
            runs.append((" ".join(text.split()), (page_number, int(x >= width / 2), height - y)))

        page.extract_text(visitor_text=visit)

    def position(pattern, start=None, end=None):
        hits = [pos for text, pos in runs if re.search(pattern, text)
                and (start is None or start <= pos) and (end is None or pos < end)]
        if not hits:
            raise ValueError(f"Cannot locate PDF text: {pattern}")
        return min(hits)

    tables = []
    errors = []
    for label, section, next_section in [
        ("tab:country-four", "Country-Labeled Source Subsets", "Four- versus Six-Class Training"),
        ("tab:ablation", "Four- versus Six-Class Training", "Zero-Shot Transfer and Domain Shift"),
        ("tab:transfer", "Zero-Shot Transfer and Domain Shift", "Visual Error Examples"),
    ]:
        match = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{([^{}]+)\}", aux)
        if not match:
            raise ValueError(f"Missing compiled table label: {label}")
        number = match.group(1)
        start = position(re.escape(section))
        end = position(re.escape(next_section))
        reference = position(r"\bTable\s+" + re.escape(number) + r"\b", start, end)
        caption = position(r"^TABLE\s+" + re.escape(number) + r"$")
        column_gap = 2 * (caption[0] - reference[0]) + caption[1] - reference[1]
        inside_section = start <= reference <= caption < end
        nearby = 0 <= column_gap <= 1
        item = {
            "label": label, "number": number, "section": section,
            "first_reference_in_section": reference, "caption": caption,
            "section_start": start, "next_section_start": end,
            "column_gap": column_gap, "within_section": inside_section,
            "near_first_reference": nearby,
        }
        tables.append(item)
        if not inside_section or not nearby:
            errors.append(f"Table {number} needs layout review: outside its subsection or more than one column from its first reference in that subsection.")

    report = {"pdf": str(pdf_path), "pages": len(reader.pages), "passed": not errors, "tables": tables, "errors": errors}
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    for item in tables:
        print(f"Table {item['number']}: section reference page {item['first_reference_in_section'][0]}, table page {item['caption'][0]}, within subsection={item['within_section']}, column gap={item['column_gap']}.")
    if errors:
        raise SystemExit("\n".join(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--aux", type=Path, help="Compiled labels, when stored separately from the PDF.")
    args = parser.parse_args()
    check(args.pdf, args.report, args.aux)
