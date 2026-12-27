#!/usr/bin/env python3
"""Render thesis transfer/UMAP figures from frozen results and coordinates.

No training, inference, feature extraction, or dimensionality-reduction fitting
is performed. Existing detector outputs and domain-analysis assets are read only.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, MultipleLocator


ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "latex/buku-ta-template"
FIGURES = BOOK / "gambar"
QA = BOOK / "build/bab4-kualitatif"
ARTIFACT_MAP = ROOT / "docs/FINAL_ARTIFACTS.json"
MODELS = ["yolov8n", "yolov12n", "yolov26n", "yolov8_pd", "yolo_rd"]
DISPLAY = ["YOLOv8n", "YOLOv12n", "YOLO26n", "YOLOv8-PD", "YOLO-RD"]
DOMAINS = ["China", "Japan", "India", "Indonesia"]
DOMAIN_DISPLAY = ["China", "Jepang", "India", "Indonesia"]
EXPECTED_COUNTS = {"China": 180, "Japan": 705, "India": 110, "Indonesia": 307}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def decimal(value: float, digits: int = 3) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def save(fig: plt.Figure, stem: str) -> dict[str, str]:
    pdf = FIGURES / f"{stem}.pdf"
    png = QA / f"{stem}.png"
    fig.savefig(pdf, facecolor="white")
    fig.savefig(png, dpi=200, facecolor="white")
    plt.close(fig)
    return {str(path.relative_to(ROOT)): sha(path) for path in (pdf, png)}


def transfer_plot(rows: list[dict[str, str]]) -> dict[str, str]:
    fig, ax = plt.subplots(figsize=(6.4, 3.7))
    fig.subplots_adjust(left=0.20, right=0.80, bottom=0.18, top=0.82)
    source_color, target_color = "#0072B2", "#D55E00"
    source = np.array([float(row["source_mAP50"]) for row in rows])
    target = np.array([float(row["target_mAP50"]) for row in rows])
    y = np.arange(len(rows))
    ax.hlines(y, target, source, color="#ABB4BA", linewidth=2, zorder=2)
    ax.scatter(source, y, s=52, color=source_color, label="Sumber", zorder=3)
    ax.scatter(target, y, s=58, color=target_color, marker="D", label="Target Indonesia", zorder=4)
    for i, row in enumerate(rows):
        ax.annotate(decimal(source[i]), (source[i], i), xytext=(0, 10),
                    textcoords="offset points", ha="center", color=source_color, fontsize=10)
        ax.annotate(decimal(target[i]), (target[i], i), xytext=(0, -17),
                    textcoords="offset points", ha="center", color=target_color, fontsize=10)
        ax.text(1.13, i, decimal(float(row["relative_drop_pct"]), 1) + "%",
                transform=ax.get_yaxis_transform(), ha="center", va="center", fontsize=10.5)
    ax.text(1.13, 1.04, "Turun relatif", transform=ax.transAxes,
            ha="center", va="bottom", fontsize=10)
    ax.set_yticks(y, DISPLAY, fontsize=10.5)
    ax.set_ylim(len(rows) - 0.25, -0.55)
    ax.set_xlim(0, 1)
    ax.set_xlabel("mAP@0,5 (empat kelas kerusakan)", fontsize=10.5, labelpad=8)
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, position: decimal(value, 1)))
    ax.tick_params(axis="x", labelsize=10)
    ax.tick_params(axis="y", length=0, pad=9)
    ax.grid(axis="x", color="#E4E8EB", linewidth=0.8, zorder=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#89939A")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.13), ncol=2,
              frameon=False, fontsize=10, handletextpad=0.5, columnspacing=1.4)
    return save(fig, "bab4-transfer-empat-kelas")


def umap_plot(coords: np.ndarray, domains: np.ndarray) -> dict[str, str]:
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.16, top=0.97)
    colors = ["#0072B2", "#E69F00", "#009E73", "#C51B3A"]
    for domain, display, color in zip(DOMAINS, DOMAIN_DISPLAY, colors):
        points = coords[domains == domain]
        target = domain == "Indonesia"
        ax.scatter(points[:, 0], points[:, 1], s=27 if target else 19,
                   marker="^" if target else "o", color=color,
                   alpha=0.86 if target else 0.62, linewidths=0,
                   label=f"{display} (n={len(points)})", rasterized=False,
                   zorder=4 if target else 2)
    ax.set_xlabel("UMAP 1", fontsize=10.5, labelpad=6)
    ax.set_ylabel("UMAP 2", fontsize=10.5, labelpad=5)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, position: f"{value:g}".replace(".", ",")))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, position: f"{value:g}".replace(".", ",")))
    ax.tick_params(labelsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper right", frameon=True, framealpha=0.97,
              fontsize=10, borderpad=0.6, labelspacing=0.6,
              handletextpad=0.5, markerscale=1.25)
    return save(fig, "bab4-umap-domain")


def main() -> None:
    registry = json.loads(ARTIFACT_MAP.read_text())
    report = ROOT / registry["generated_report"]["directory"]
    bundle = ROOT / registry["domain_analysis_v4"]["directory"]
    csv_path = report / "transfer_four_class.csv"
    provenance_path = ROOT / registry["domain_analysis_v4"]["provenance"]
    original = json.loads(provenance_path.read_text())
    with csv_path.open(newline="", encoding="utf-8") as source:
        raw = list(csv.DictReader(source))
    by_model = {row["model"]: row for row in raw}
    assert len(raw) == len(MODELS) and set(by_model) == set(MODELS)
    rows = [by_model[model] for model in MODELS]
    for row in rows:
        s, t = float(row["source_mAP50"]), float(row["target_mAP50"])
        assert 0 < t < s <= 1
        assert math.isclose((s - t) / s * 100, float(row["relative_drop_pct"]), abs_tol=1e-10)
        assert math.isclose((s - t) * 100, float(row["absolute_drop_pp"]), abs_tol=1e-10)
    protected = [csv_path, provenance_path]
    for name in ["umap.npy", "domains.npy", "embeddings.npy", "manifest.csv"]:
        path = bundle / name
        assert sha(path) == original["outputs"][name], f"Domain input hash mismatch: {name}"
        protected.append(path)
    coords = np.load(bundle / "umap.npy", allow_pickle=False)
    domains = np.load(bundle / "domains.npy", allow_pickle=False)
    with (bundle / "manifest.csv").open(newline="", encoding="utf-8") as source:
        manifest = list(csv.DictReader(source))
    assert coords.shape == (1302, 2) and np.isfinite(coords).all()
    assert domains.shape == (1302,)
    assert np.array_equal(domains, np.array([row["domain"] for row in manifest]))
    counts = {domain: int((domains == domain).sum()) for domain in DOMAINS}
    assert counts == EXPECTED_COUNTS == original["inputs"]["counts"]
    assert original["embedding_shape"] == [1302, 256]
    assert len({row["relative_path"] for row in manifest}) == 1302
    before = {str(path.relative_to(ROOT)): sha(path) for path in protected}
    FIGURES.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42,
                         "ps.fonttype": 42, "axes.unicode_minus": False})
    outputs = transfer_plot(rows)
    outputs.update(umap_plot(coords, domains))
    assert before == {str(path.relative_to(ROOT)): sha(path) for path in protected}
    provenance = {
        "producer": str(Path(__file__).relative_to(ROOT)),
        "scope": "Plot existing common-four-class metrics and archived UMAP coordinates only; no inference, feature extraction, projection fitting or metric regeneration.",
        "inputs": before,
        "transfer": {"classes": ["D00", "D10", "D20", "D40"],
                     "model_order": MODELS, "data_full_precision": rows,
                     "relative_drop_formula": "100 * (source_mAP50 - target_mAP50) / source_mAP50",
                     "axis_limits": [0, 1]},
        "umap": {"counts": counts, "coordinate_shape": list(coords.shape),
                 "embedding_shape": original["embedding_shape"],
                 "embedding_model": "final six-class YOLOv8n",
                 "embedding_layer": original["inputs"]["embedding_layer"],
                 "imgsz": original["inputs"]["imgsz"], "normalization": "L2",
                 "projection_settings": original["umap"],
                 "class_filter": None, "sampling": None,
                 "coordinates_reused_without_refitting": True,
                 "target_marker": "triangle", "target_color": "#C51B3A",
                 "interpretation": "Descriptive whole-image features from one model, not a four-class metric, a physical distance or a causal explanation of detection errors."},
        "checks": {"domain_hashes_match_provenance": True,
                   "manifest_and_domain_order_match": True,
                   "relative_and_absolute_drops_recomputed_match": True,
                   "input_hashes_unchanged_after_render": True},
        "outputs": outputs,
    }
    (QA / "plot-data.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(json.dumps({"outputs": list(outputs), "checks": provenance["checks"]}, indent=2))


if __name__ == "__main__":
    main()
