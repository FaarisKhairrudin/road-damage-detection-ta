#!/usr/bin/env python3
"""Plot verified source-test annotations by country, without inference."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "latex/buku-ta-template"
BUILD = BOOK / "build/contoh-anotasi-negara"
STEM = "bab4-anotasi-tiga-negara"
COUNTRIES = {"China": "China", "Japan": "Jepang", "India": "India"}
EXPECTED_COUNTS = {"China": 180, "Japan": 705, "India": 110}
CLASSES = {
    0: ("D00", "#779DBA"),
    1: ("D10", "#8FA87C"),
    2: ("D20", "#C6A15C"),
    3: ("D40", "#C48070"),
}
# The prediction comparison and the source-target illustration already use these frames.
EXISTING_EXAMPLES = {
    "China_MotorBike_000790", "China_MotorBike_001779", "China_MotorBike_000863",
    "China_MotorBike_001890", "Japan_006352", "Japan_011914", "Japan_005925",
    "Japan_008835", "India_005081", "India_004602", "India_002009", "India_003007",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def read_boxes(label_path: Path) -> dict[int, list[list[float]]]:
    boxes: dict[int, list[list[float]]] = {class_id: [] for class_id in CLASSES}
    for label in label_path.read_text().splitlines():
        if not label.strip():
            continue
        class_id, *coordinates = label.split()
        if int(class_id) in boxes:
            boxes[int(class_id)].append([float(value) for value in coordinates])
    return boxes


def select_examples(
    stats: list[dict[str, str]], manifest: dict[str, dict[str, str]], test: Path
) -> tuple[list[dict], dict[str, float]]:
    country_medians = {
        country: median(float(row["sharpness"]) for row in stats if row["domain"] == country)
        for country in COUNTRIES
    }
    samples = []
    for country in COUNTRIES:
        center = country_medians[country]
        candidates = []
        for row in stats:
            if row["domain"] != country:
                continue
            image = Path(row["relative_path"])
            frame = image.name.split("_jpg.rf.", 1)[0]
            if frame in EXISTING_EXAMPLES:
                continue
            label = test / "labels" / image.with_suffix(".txt").name
            boxes = {class_id: values for class_id, values in read_boxes(ROOT / label).items()
                     if values}
            if not boxes:
                continue
            sharpness = float(row["sharpness"])
            candidates.append((abs(sharpness - center), image, label, sharpness, boxes))
        candidates.sort(key=lambda item: (item[0], item[1].name))

        if len(candidates) < 3:
            raise ValueError(f"Fewer than three eligible examples for {country}.")
        for distance, image, label, sharpness, boxes in candidates[:3]:
            image_digest, label_digest = sha(ROOT / image), sha(ROOT / label)
            source = manifest[str(image)]
            if image_digest != source["image_sha256"] or label_digest != source["label_sha256"]:
                raise ValueError(f"Frozen source input mismatch: {image.name}")
            samples.append({
                "country": country,
                "image": str(image),
                "label": str(label),
                "image_sha256": image_digest,
                "label_sha256": label_digest,
                "image_sharpness": sharpness,
                "distance_from_country_median": distance,
                "ground_truth_xywh_normalized_by_class_id": boxes,
            })
    return samples, country_medians


def render(samples: list[dict], pdf: Path, preview: Path) -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    fig, grid = plt.subplots(3, 3, figsize=(6.0, 5.85))
    fig.subplots_adjust(left=0.064, right=0.998, bottom=0.003, top=0.948,
                        wspace=0.025, hspace=0.025)
    for index, (ax, sample) in enumerate(zip(grid.flat, samples, strict=True)):
        with Image.open(ROOT / sample["image"]) as source:
            image = source.convert("RGB")
        width, height = image.size
        ax.imshow(image, extent=(0, width, height, 0), interpolation="none")
        for class_id, boxes in sample["ground_truth_xywh_normalized_by_class_id"].items():
            _, color = CLASSES[class_id]
            for xc, yc, w, h in boxes:
                box = Rectangle(((xc - w / 2) * width, (yc - h / 2) * height),
                                w * width, h * height, fill=False,
                                edgecolor=color, linewidth=1.0)
                box.set_path_effects([
                    patheffects.withStroke(linewidth=1.9, foreground="#202832")
                ])
                ax.add_patch(box)
        ax.set_xlim(0, width)
        ax.set_ylim(height, 0)
        ax.axis("off")
        if index % 3 == 0:
            ax.text(-0.08, 0.5, COUNTRIES[sample["country"]], transform=ax.transAxes,
                    rotation=90, ha="center", va="center", color="#14202A",
                    fontsize=10.5, fontweight="bold")
    handles = [
        Line2D([], [], color=color, label=code, linewidth=2.0,
               path_effects=[patheffects.withStroke(linewidth=3.1, foreground="#202832")])
        for code, color in CLASSES.values()
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.53, 0.997),
               frameon=False, ncol=4, fontsize=9.8, handlelength=1.5,
               columnspacing=1.4, borderaxespad=0)
    fig.savefig(pdf, dpi=300, facecolor="white", metadata={"CreationDate": None})
    fig.savefig(preview, dpi=240, facecolor="white")
    plt.close(fig)


def main() -> None:
    artifacts = json.loads((ROOT / "docs/FINAL_ARTIFACTS.json").read_text())
    test = Path(artifacts["source_datasets"]["six_class"]) / "test"
    analysis = artifacts["domain_analysis_v4"]
    bundle = ROOT / analysis["directory"]
    source_provenance = ROOT / analysis["provenance"]
    archived_hashes = json.loads(source_provenance.read_text())["outputs"]
    input_hashes = {str(source_provenance.relative_to(ROOT)): sha(source_provenance)}
    for filename in ("manifest.csv", "image_stats.csv"):
        path = bundle / filename
        digest = sha(path)
        if digest != archived_hashes[filename]:
            raise ValueError(f"Archived source statistics mismatch: {filename}")
        input_hashes[str(path.relative_to(ROOT))] = digest

    stats = [row for row in read_csv(bundle / "image_stats.csv") if row["domain"] in COUNTRIES]
    manifest_rows = [row for row in read_csv(bundle / "manifest.csv") if row["domain"] in COUNTRIES]
    manifest = {row["relative_path"]: row for row in manifest_rows}
    stats_membership = {row["relative_path"]: row["domain"] for row in stats}
    data_membership = {str(path.relative_to(ROOT)) for path in (ROOT / test / "images").glob("*.jpg")}
    if (Counter(row["domain"] for row in stats) != EXPECTED_COUNTS
            or len(stats) != len(stats_membership) or len(manifest_rows) != len(manifest)
            or stats_membership != {name: row["domain"] for name, row in manifest.items()}
            or set(stats_membership) != data_membership):
        raise ValueError("Archived source membership does not match the canonical test split.")

    samples, country_medians = select_examples(stats, manifest, test)
    BUILD.mkdir(parents=True, exist_ok=True)
    pdf = BOOK / "gambar" / f"{STEM}.pdf"
    preview = BUILD / f"{STEM}.png"
    render(samples, pdf, preview)
    provenance = {
        "selection": (
            "Three source-test frames per country with at least one D00, D10, D20 or D40 box. "
            "Rank candidates by absolute distance from the country's test median of "
            "the archived full-image Laplacian variance, then by image filename. "
            "Skip images already shown in the book's source prediction or source-target "
            "panels. Columns indicate separate samples and are not assigned classes. "
            "No predictions or model scores inform selection."
        ),
        "ground_truth": "Native YOLO labels; all annotated D00, D10, D20 and D40 boxes are shown.",
        "sharpness_scope": "Descriptive whole-image proxy, sensitive to scene composition.",
        "split": str(test),
        "country_counts": EXPECTED_COUNTS,
        "country_sharpness_medians": country_medians,
        "inputs": input_hashes,
        "excluded_prior_frames": sorted(EXISTING_EXAMPLES),
        "samples": samples,
        "outputs": {str(path.relative_to(ROOT)): sha(path) for path in (pdf, preview)},
    }
    (BUILD / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(pdf.relative_to(ROOT))


if __name__ == "__main__":
    main()
