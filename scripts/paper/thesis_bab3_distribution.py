#!/usr/bin/env python3
"""Plot the Chapter III annotation inventories from the final dataset labels."""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator


ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "latex/buku-ta-template"
BUILD = BOOK / "build/revisi-visualisasi-bab3"
ARTIFACT_MAP = ROOT / "docs/FINAL_ARTIFACTS.json"
CLASSES = ("D00", "D10", "D20", "D40", "D70", "D80")
CLASS_NAMES = (
    "Retak memanjang", "Retak melintang", "Retak buaya",
    "Lubang jalan", "Penutup saluran", "Jalan bertambal",
)
LABELS = tuple("\n".join((code, *name.split())) for code, name in zip(CLASSES, CLASS_NAMES, strict=True))
SAGE = "#9EB6A1"
PEACH = "#E8B49C"
BLUE = "#9CB6CD"
INK = "#242B31"
SPLITS = (
    ("train", "Latih", SAGE),
    ("val", "Validasi", PEACH),
    ("test", "Uji", BLUE),
)


def inventory(split: Path, class_ids: tuple[int, ...]) -> dict:
    counts = Counter()
    checksum = hashlib.sha256()
    images = sorted((split / "images").glob("*.jpg"))
    empty_labels = 0
    for image in images:
        path = split / "labels" / f"{image.stem}.txt"
        contents = path.read_bytes()
        checksum.update(path.name.encode() + b"\0" + contents + b"\0")
        if not contents.strip():
            empty_labels += 1
        for row in contents.splitlines():
            if row.strip():
                counts[int(row.split()[0])] += 1
    if set(counts) != set(class_ids):
        raise ValueError(f"Unexpected annotated classes in {split}: {sorted(counts)}")
    return {
        "counts": [counts[i] for i in class_ids],
        "total": counts.total(),
        "images": len(images),
        "empty_labels": empty_labels,
        "labels_sha256": checksum.hexdigest(),
    }


def thousands(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def save(fig: plt.Figure, stem: str, provenance: dict) -> None:
    BUILD.mkdir(parents=True, exist_ok=True)
    fig.savefig(BOOK / "gambar" / f"{stem}.pdf", metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(BUILD / f"{stem}.png", dpi=190)
    plt.close(fig)
    (BUILD / f"{stem}.json").write_text(json.dumps(provenance, indent=2) + "\n")


def plot_source(dataset: Path) -> None:
    class_ids = tuple(range(len(CLASSES)))
    split_data = {key: inventory(dataset / key, class_ids) for key, *_ in SPLITS}
    fig, ax = plt.subplots(figsize=(5.5, 3.1), layout="constrained")
    positions = list(range(len(CLASSES)))
    bottom = [0] * len(CLASSES)
    for key, legend, color in SPLITS:
        values = split_data[key]["counts"]
        bars = ax.bar(positions, values, width=0.72, bottom=bottom, color=color,
                      label=legend, edgecolor="white", linewidth=0.6)
        for bar, count in zip(bars, values, strict=True):
            x = bar.get_x() + bar.get_width() / 2
            y = bar.get_y() + count / 2
            if count >= 300:
                ax.text(x, y, thousands(count), ha="center", va="center",
                        color=INK, fontsize=7.4 if count < 370 else 8.7,
                        fontweight="bold")
            else:
                # Move labels for the two narrow final segments away from one another.
                label_y = y + (-95 if key == "val" else 175)
                ax.annotate(thousands(count), xy=(x + bar.get_width() / 2, y),
                            xytext=(x + 0.64, label_y), ha="left", va="center",
                            fontsize=8.7, fontweight="bold", color=INK,
                            arrowprops={"arrowstyle": "-", "color": color, "lw": 1})
        bottom = [a + b for a, b in zip(bottom, values, strict=True)]

    ax.set_xticks(positions, LABELS)
    ax.set_xlim(-0.55, 6.02)
    ax.set_ylim(0, max(bottom) * 1.05)
    ax.set_ylabel("Jumlah anotasi")
    ax.yaxis.set_major_locator(MultipleLocator(1000))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: thousands(int(value))))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#DFE4E8", linewidth=0.7)
    ax.spines[["right", "top"]].set_visible(False)
    for edge in ("left", "bottom"):
        ax.spines[edge].set_color("#969DA2")
    ax.tick_params(axis="both", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3, frameon=False)

    provenance = {
        "dataset": str(dataset.relative_to(ROOT)),
        "scope": "Raw annotation rows in the six-class source splits, before validator deduplication.",
        "classes": CLASSES,
        "splits": split_data,
        "colors": {key: color for key, _, color in SPLITS},
    }
    save(fig, "bab3-distribusi-anotasi", provenance)


def plot_target(target: dict) -> None:
    raw_ids = {canonical: int(raw) for raw, canonical in target["canonical_class_mapping"].items()}
    canonical_ids = sorted(raw_ids)
    dataset = ROOT / target["dataset"]
    split = target["evaluation_split"]
    data = inventory(dataset / split, tuple(raw_ids[class_id] for class_id in canonical_ids))
    expected = (target["images"], target["annotations"], target["empty_labels"])
    if (data["images"], data["total"], data["empty_labels"]) != expected:
        raise ValueError(f"Target inventory differs from the final artifact map for {dataset / split}")

    names = [CLASS_NAMES[class_id] for class_id in canonical_ids]
    values = data["counts"]
    colors = [PEACH if CLASSES[class_id] == "D80" else BLUE for class_id in canonical_ids]
    fig, ax = plt.subplots(figsize=(5.5, 2.08), layout="constrained")
    bars = ax.barh(names, values, color=colors, height=0.63)
    ax.bar_label(bars, labels=[thousands(n) for n in values], padding=5, color=INK, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.15)
    ax.set_xlabel("Jumlah anotasi")
    ax.xaxis.set_major_locator(MultipleLocator(50))
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#DFE4E8", linewidth=0.7)
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#969DA2")
    ax.tick_params(axis="both", length=0)
    provenance = {
        "dataset": str(dataset.relative_to(ROOT)),
        "split": split,
        "scope": "Raw annotation rows from the final target split, including D80 in the inventory.",
        "classes": [CLASSES[class_id] for class_id in canonical_ids],
        "names": names,
        "canonical_class_mapping": target["canonical_class_mapping"],
        "colors": colors,
        **data,
    }
    save(fig, "bab3-anotasi-target", provenance)


def main() -> None:
    routing = json.loads(ARTIFACT_MAP.read_text())
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42})
    plot_source(ROOT / routing["source_datasets"]["six_class"])
    plot_target(routing["target"])


if __name__ == "__main__":
    main()
