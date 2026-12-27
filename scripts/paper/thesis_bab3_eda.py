#!/usr/bin/env python3
"""Draw the source country composition and training box area plots."""

import argparse
from collections import Counter, defaultdict
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, MultipleLocator

from thesis_bab3_distribution import ARTIFACT_MAP, BLUE, BOOK, BUILD, CLASSES, PEACH, ROOT, SAGE, thousands


COUNTRIES = {
    "China": ("China", BLUE),
    "India": ("India", PEACH),
    "Japan": ("Jepang", SAGE),
}


def read_labels(dataset):
    counts = defaultdict(Counter)
    areas = {i: [] for i in range(len(CLASSES))}
    for split in ("train", "val", "test"):
        image_paths = sorted((dataset / split / "images").glob("*.jpg"))
        for image in image_paths:
            country = image.stem.split("_", 1)[0]
            if country not in COUNTRIES:
                raise ValueError(f"Unexpected country in {image.name}")
            path = dataset / split / "labels" / f"{image.stem}.txt"
            for row in path.read_text().splitlines():
                if not row.strip():
                    continue
                code, _, _, width, height = row.split()
                class_id = int(code)
                if not 0 <= class_id < len(CLASSES):
                    raise ValueError(f"Unexpected class ID {code} in {path}")
                counts[country][class_id] += 1
                if split == "train":
                    areas[class_id].append(float(width) * float(height) * 100)
    if set(counts) != set(COUNTRIES) or any(not values for values in areas.values()):
        raise ValueError("Source labels do not cover the expected countries and classes")
    return counts, areas


def style_axis(ax):
    ax.grid(axis="x", color="#DEE4E8", linewidth=0.65)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#A0A9B0")
    ax.tick_params(axis="both", length=0, pad=4)


def save(fig, stem):
    fig.savefig(BOOK / "gambar" / f"{stem}.pdf",
                metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(BUILD / f"{stem}.png", dpi=175)
    plt.close(fig)


def plot_country(counts):
    fig, ax = plt.subplots(figsize=(5.5, 3.27), layout="constrained")
    positions = np.arange(len(CLASSES))
    for offset, (country, (name, color)) in zip((-0.24, 0, 0.24), COUNTRIES.items(), strict=True):
        values = [counts[country][i] for i in positions]
        bars = ax.barh(positions + offset, values, height=0.21, color=color, label=name)
        ax.bar_label(bars, labels=[thousands(n) for n in values], padding=3, fontsize=7.5)
    ax.set_yticks(positions, CLASSES)
    ax.invert_yaxis()
    ax.set_xlabel("Jumlah anotasi")
    largest = max(value for country in counts.values() for value in country.values())
    ax.set_xlim(0, largest * 1.12)
    ax.xaxis.set_major_locator(MultipleLocator(1000))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: thousands(int(value))))
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.015), ncol=3, frameon=False)
    style_axis(ax)
    save(fig, "bab3-kelas-menurut-negara")


def plot_area(stats):
    fig, ax = plt.subplots(figsize=(5.5, 2.53), layout="constrained")
    for i, (low, median, high) in enumerate(stats):
        color = "#156D79" if CLASSES[i] == "D40" else "#596978"
        ax.hlines(i, low, high, lw=3, color=color, zorder=3)
        ax.scatter(median, i, s=35, color=color, edgecolor="white", linewidth=0.6, zorder=4)
        median_text = f"{median:.2f}".replace(".", ",") + "%"
        ax.text(1.02, i, median_text, transform=ax.get_yaxis_transform(), ha="left", va="center",
                color=color, fontweight="bold" if CLASSES[i] == "D40" else "normal")
    ax.text(1.02, 1.025, "Median", transform=ax.transAxes, va="bottom", fontweight="bold")
    ax.set_yticks(range(len(CLASSES)), CLASSES)
    ax.set_ylim(len(CLASSES) - 0.55, -0.45)
    ax.set_xscale("log")
    ax.set_xlim(0.03, 60)
    ax.set_xticks([0.05, 0.1, 0.5, 1, 5, 10, 50], ["0,05", "0,1", "0,5", "1", "5", "10", "50"])
    ax.tick_params(axis="x", which="minor", length=0)
    ax.set_xlabel("Luas kotak terhadap luas citra (%)")
    style_axis(ax)
    save(fig, "bab3-luas-kotak")


def main(country_only=False):
    dataset = ROOT / json.loads(ARTIFACT_MAP.read_text())["source_datasets"]["six_class"]
    counts, areas = read_labels(dataset)
    BUILD.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42})
    plot_country(counts)
    evidence = {
        "dataset": str(dataset.relative_to(ROOT)),
        "classes": CLASSES,
        "country_all_split_raw_counts": {name: [counts[name][i] for i in range(len(CLASSES))]
                                         for name in COUNTRIES},
        "colors": {name: color for name, (_, color) in COUNTRIES.items()},
    }
    if not country_only:
        stats = [np.percentile(areas[i], (25, 50, 75)).tolist() for i in range(len(CLASSES))]
        plot_area(stats)
        evidence["area_percent_of_image_train_only"] = {
            code: {"n": len(areas[i]), **dict(zip(("q1", "median", "q3"), stats[i], strict=True))}
            for i, code in enumerate(CLASSES)
        }
    (BUILD / "bab3-kelas-menurut-negara.json").write_text(json.dumps(evidence, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--country-only", action="store_true", help="Update only the country chart.")
    main(country_only=parser.parse_args().country_only)
