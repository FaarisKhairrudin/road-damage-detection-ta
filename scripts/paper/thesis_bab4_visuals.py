#!/usr/bin/env python3
"""Create the selected Chapter IV plots from archived final-report CSVs.

This script only renders existing results. It does not regenerate the report,
load detector weights, train a model, or run inference.

Default: source-class heatmap, country bars, target-class bars, and bubble plot.
Use --only-bars to create just the two bar charts without replacing older plots
or their provenance record.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize
from matplotlib.ticker import FuncFormatter, MultipleLocator


ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "latex/buku-ta-template"
FIGURES = BOOK / "gambar"
QA = BOOK / "build/bab4-visuals"
BAR_QA = QA / "bar-chart"
ARTIFACT_MAP = ROOT / "docs/FINAL_ARTIFACTS.json"
MODELS = ["yolov8n", "yolov12n", "yolov26n", "yolov8_pd", "yolo_rd"]
DISPLAY = ["YOLOv8n", "YOLOv12n", "YOLO26n", "YOLOv8-PD", "YOLO-RD"]
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#65538B"]
CODES = {0: "D00", 1: "D10", 2: "D20", 3: "D40", 4: "D70", 5: "D80"}
BUBBLE_AREA_PER_MILLION = 70.0
FPS_SUMMARY = ROOT / "code/fps_benchmark/results/fps_summary_nvidia-geforce-rtx-4070-super.csv"


def decimal(value: float, digits: int = 3) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def load_csv(path: Path) -> tuple[list[dict[str, str]], dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    return rows, {
        "path": str(path.relative_to(ROOT)),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def ordered_models(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    assert len(rows) == len(MODELS)
    by_model = {row["model"]: row for row in rows}
    assert len(by_model) == len(MODELS)
    assert set(by_model) == set(MODELS)
    return [by_model[model] for model in MODELS]


def class_matrix(rows: list[dict[str, str]], class_ids: list[int]) -> np.ndarray:
    by_pair = {(row["model"], int(row["class_id"])): row for row in rows}
    assert len(by_pair) == 30
    assert set(model for model, _ in by_pair) == set(MODELS)
    values = []
    for model in MODELS:
        current = []
        for class_id in class_ids:
            row = by_pair[model, class_id]
            assert row["evaluated"].lower() == "true"
            assert int(row["support"]) > 0
            value = float(row["mAP50"])
            assert math.isfinite(value) and 0 <= value <= 1
            current.append(value)
        values.append(current)
    return np.asarray(values)


def save(fig: plt.Figure, stem: str, qa_directory: Path = QA) -> None:
    qa_directory.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / f"{stem}.pdf", bbox_inches="tight", facecolor="white")
    fig.savefig(qa_directory / f"{stem}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def heatmap(
    values: np.ndarray, labels: list[str], stem: str, colorbar_label: str
) -> None:
    assert values.shape == (len(MODELS), len(labels))
    fig, ax = plt.subplots(figsize=(6.4, 2.85), layout="constrained")
    normalizer = Normalize(vmin=0, vmax=1)
    cmap = plt.get_cmap("YlGnBu")
    mesh = ax.pcolormesh(
        np.arange(len(labels) + 1) - 0.5,
        np.arange(len(MODELS) + 1) - 0.5,
        values, cmap=cmap, norm=normalizer, shading="flat",
        edgecolors="white", linewidth=0.8, rasterized=False,
    )
    ax.set_xlim(-0.5, len(labels) - 0.5)
    ax.set_ylim(len(MODELS) - 0.5, -0.5)
    ax.set_xticks(range(len(labels)), labels, fontsize=11)
    ax.set_yticks(range(len(MODELS)), DISPLAY, fontsize=11)
    ax.tick_params(axis="both", which="major", length=0, pad=7)
    ax.set_xticks(np.arange(-0.5, len(labels), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(MODELS), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.1)
    ax.tick_params(which="minor", bottom=False, left=False)
    for row in range(len(MODELS)):
        for column in range(len(labels)):
            value = float(values[row, column])
            r, g, b, _ = cmap(normalizer(value))
            # Contrast-aware labels, while retaining a fixed 0–1 color scale.
            luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
            ax.text(
                column, row, decimal(value), ha="center", va="center",
                fontsize=11.5, color="white" if luminance < 0.48 else "#152735",
            )
    for spine in ax.spines.values():
        spine.set_visible(False)
    colorbar = fig.colorbar(mesh, ax=ax, fraction=0.042, pad=0.035)
    colorbar.solids.set_rasterized(False)
    colorbar.set_ticks([0, 0.25, 0.5, 0.75, 1])
    colorbar.ax.yaxis.set_major_formatter(
        FuncFormatter(lambda value, position: decimal(value, 2))
    )
    colorbar.ax.tick_params(labelsize=9.5, length=3)
    colorbar.set_label(colorbar_label, fontsize=10.5, labelpad=7)
    colorbar.outline.set_visible(False)
    save(fig, stem)


def horizontal_grouped_bars(
    values: np.ndarray,
    group_labels: list[str],
    series_labels: list[str],
    colors: list[str],
    stem: str,
    x_label: str,
    height: float,
) -> None:
    """Render each group/series value as an independently labeled vector bar."""
    n_groups, n_series = values.shape
    assert n_groups == len(group_labels) and n_series == len(series_labels)
    assert len(colors) == n_series
    assert np.isfinite(values).all() and ((0 <= values) & (values <= 1)).all()
    fig, ax = plt.subplots(figsize=(6.4, height))
    fig.subplots_adjust(
        left=0.18 if n_series == 3 else 0.12,
        right=0.975, bottom=0.12 if n_series == 3 else 0.095,
        top=0.85 if n_series == 3 else 0.84,
    )
    centers = np.arange(n_groups) * 1.12
    step = 0.26 if n_series == 3 else 0.18
    bar_height = 0.24 if n_series == 3 else 0.14
    offsets = (np.arange(n_series) - (n_series - 1) / 2) * step
    for column, (label, color, offset) in enumerate(zip(series_labels, colors, offsets)):
        positions = centers + offset
        ax.barh(
            positions, values[:, column], height=bar_height,
            label=label, color=color, edgecolor="none", zorder=3,
        )
        for position, value in zip(positions, values[:, column]):
            # High values are labeled inside the bar so the 0–1 axis stays exact.
            inside = value >= 0.8
            ax.text(
                value - 0.018 if inside else value + 0.012,
                position, decimal(float(value)),
                ha="right" if inside else "left", va="center",
                fontsize=10.8, color="white" if inside else "#172532",
                zorder=4,
            )
    ax.set_xlim(0, 1)
    ax.set_ylim(centers[-1] + 0.56, -0.56)
    ax.set_yticks(centers, group_labels, fontsize=11)
    ax.tick_params(axis="y", length=0, pad=7)
    ax.tick_params(axis="x", labelsize=10.5)
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, position: decimal(value, 1)))
    ax.set_xlabel(x_label, fontsize=11.5, labelpad=7)
    ax.grid(axis="x", alpha=0.20, linewidth=0.65)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    handles, legend_labels = ax.get_legend_handles_labels()
    if n_series == 5:
        # Preserve the usual model order when the two-row legend is read by rows.
        legend_order = [0, 3, 1, 4, 2]
        handles = [handles[index] for index in legend_order]
        legend_labels = [legend_labels[index] for index in legend_order]
    fig.legend(
        handles, legend_labels, loc="upper center",
        bbox_to_anchor=(0.56, 0.995), ncol=3, frameon=False,
        fontsize=10.5, columnspacing=1.5, handlelength=1.25,
        handletextpad=0.5, borderpad=0.4, labelspacing=0.65,
    )
    save(fig, stem, BAR_QA)


def bubble(rows: list[dict[str, str]]) -> list[dict[str, float | str]]:
    fig, ax = plt.subplots(figsize=(6.4, 4.05))
    fig.subplots_adjust(left=0.135, right=0.98, bottom=0.16, top=0.80)
    points = []
    speeds = {row["model"]: row for row in load_csv(FPS_SUMMARY)[0]}
    offsets = [(10, 15), (0, 15), (0, 14), (-4, -16), (0, 19)]
    for row, label, color, offset in zip(rows, DISPLAY, COLORS, offsets):
        fps = float(speeds[row["model"]]["fps_rerata"])
        fps_sd = float(speeds[row["model"]]["fps_sd"])
        map50 = float(row["mAP50"])
        params = float(row["params_M_fused"])
        area = params * BUBBLE_AREA_PER_MILLION
        assert fps > 0 and params > 0 and 0 <= map50 <= 1
        ax.errorbar(fps, map50, xerr=fps_sd, color=color, linewidth=1.2, capsize=3, zorder=2)
        ax.scatter(
            fps, map50, s=area, color=color, alpha=0.9,
            edgecolor="white", linewidth=0.9, zorder=3,
        )
        ax.annotate(
            label, (fps, map50), xytext=offset, textcoords="offset points",
            ha="center", va="center", fontsize=11, color="#1B2632", zorder=4,
        )
        points.append({
            "model": row["model"], "label": label, "color": color,
            "fps": fps, "fps_sd": fps_sd, "mAP50_six_class": map50, "params_M_fused": params,
            "GFLOPs_fused_context": float(row["GFLOPs_fused"]),
            "area_points_squared": area,
        })
    ax.set_xlim(200, 700)
    ax.set_ylim(0.61, 0.675)
    ax.xaxis.set_major_locator(MultipleLocator(100))
    ax.yaxis.set_major_locator(MultipleLocator(0.01))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, pos: decimal(value, 2)))
    ax.set_xlabel("Estimasi FPS", fontsize=11.5, labelpad=8)
    ax.set_ylabel("mAP@0,5 sumber (6 kelas)", fontsize=11.5, labelpad=8)
    ax.tick_params(labelsize=10.5)
    ax.grid(alpha=0.2, linewidth=0.65)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    legend_sizes = [2, 4, 7]
    handles = [
        ax.scatter(
            [], [], s=value * BUBBLE_AREA_PER_MILLION, color="#8A96A4",
            edgecolor="white", linewidth=0.8, alpha=0.85,
        )
        for value in legend_sizes
    ]
    fig.legend(
        handles, [str(value) for value in legend_sizes],
        title="Parameter fused (juta)", loc="upper center",
        bbox_to_anchor=(0.56, 1.005), ncol=3, frameon=False,
        fontsize=10.5, title_fontsize=11, columnspacing=2.0,
        handletextpad=1.0, borderpad=0.4,
    )
    save(fig, "bab4-map-fps")
    return points


def main(only_bars: bool = False) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    routing = json.loads(ARTIFACT_MAP.read_text())
    report = ROOT / routing["generated_report"]["directory"]
    loaded = {}
    provenance = []
    for name in [
        "source_six_class.csv", "source_per_class.csv",
        "country_four_class.csv", "target_per_class.csv",
    ]:
        rows, source = load_csv(report / name)
        loaded[name] = rows
        provenance.append(source)
    source = ordered_models(loaded["source_six_class.csv"])
    source_ids = [0, 1, 2, 3, 4, 5]
    target_ids = [0, 1, 2, 3]
    source_values = class_matrix(loaded["source_per_class.csv"], source_ids)
    target_values = class_matrix(loaded["target_per_class.csv"], target_ids)
    for row, values in zip(source, source_values):
        assert math.isclose(
            float(np.mean(values)), float(row["mAP50"]),
            rel_tol=1e-12, abs_tol=1e-12,
        )
        assert int(row["support"]) == 2425
    for row in loaded["target_per_class.csv"]:
        if int(row["class_id"]) == 4:
            assert row["evaluated"].lower() == "false" and int(row["support"]) == 0
    countries = ["China", "Japan", "India"]
    country_rows = ordered_models(loaded["country_four_class.csv"])
    country_values = np.asarray([
        [float(row[country]) for country in countries] for row in country_rows
    ])
    assert np.isfinite(country_values).all()
    assert ((0 <= country_values) & (country_values <= 1)).all()
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })
    old_outputs = [
        FIGURES / f"{stem}.pdf" for stem in [
            "bab4-ap-sumber", "bab4-negara", "bab4-ap-target", "bab4-map-fps",
        ]
    ] + [QA / "plot-data.json"]
    preserved = [
        {"path": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
        for path in old_outputs if path.exists()
    ] if only_bars else []
    if not only_bars:
        heatmap(
            source_values, [CODES[value] for value in source_ids],
            "bab4-ap-sumber", "AP@0,5",
        )
    country_colors = ["#0072B2", "#009E73", "#E69F00"]
    country_display = ["China (n = 180)", "Jepang (n = 705)", "India (n = 110)"]
    horizontal_grouped_bars(
        country_values, DISPLAY, country_display, country_colors,
        "bab4-negara-bar", "mAP@0,5 (4 kelas kerusakan)", height=4.6,
    )
    horizontal_grouped_bars(
        target_values.T, [CODES[value] for value in target_ids], DISPLAY, COLORS,
        "bab4-ap-target-bar", "AP@0,5 target", height=4.8,
    )
    points = bubble(source) if not only_bars else None
    record = {
        "routing_map": str(ARTIFACT_MAP.relative_to(ROOT)),
        "report_directory": str(report.relative_to(ROOT)),
        "inputs": provenance,
        "model_order": MODELS, "display_order": DISPLAY,
        "generation_mode": "only-bars" if only_bars else "selected-mixed-designs",
        "selected_designs": {
            "source_per_class": "annotated heatmap (generated only in default mode)",
            "country_four_class": "horizontal grouped bars by model, series by country",
            "target_per_class": "horizontal grouped bars by class, series by model",
            "bubble": "mAP/FPS/parameter scatter (generated only in default mode)",
        },
        "heatmap_normalization": {"vmin": 0, "vmax": 1, "colormap": "YlGnBu"},
        "source_per_class": {
            "evaluated_class_ids": source_ids, "matrix_full_precision": source_values.tolist(),
            "means_equal_source_six_mAP50": True,
        },
        "country_four_class": {
            "countries": countries, "image_counts": [180, 705, 110],
            "evaluated_class_ids": [0, 1, 2, 3],
            "matrix": country_values.tolist(),
            "precision_note": "Values retain the existing three-decimal country-report precision.",
        },
        "target_per_class": {
            "evaluated_class_ids": target_ids, "matrix_full_precision": target_values.tolist(),
            "omitted_class_ids": {
                "4": "No D70 ground-truth annotations on the target.",
                "5": "D80 is outside the four damage classes shown.",
            },
        },
        "bar_axes": {
            "country": {"x_limits": [0, 1], "zero_baseline": True, "x_metric": "mAP@0.5, four damage classes", "y_groups": DISPLAY, "series": country_display, "colors": country_colors},
            "target": {"x_limits": [0, 1], "zero_baseline": True, "x_metric": "Target AP@0.5", "y_groups": [CODES[value] for value in target_ids], "series": DISPLAY, "colors": COLORS, "plot_matrix_orientation": "Transpose of target_per_class.matrix_full_precision: class x model"},
        },
        "preserved_previous_outputs": preserved,
        "analysis_execution": "Existing CSV values only; no report regeneration, model loading or inference.",
    }
    if points is not None:
        record["bubble"] = {
            "points_full_precision": points,
            "area_formula": "scatter area in pt^2 = params_M_fused * 70.0",
            "legend_parameters_million": [2, 4, 7],
            "x": "Mean FPS over five rounds, preprocess + inference + postprocess",
            "y": "Source-test mAP@0.5 over six classes",
        }
    for item in preserved:
        assert hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() == item["sha256"]
    record_directory = BAR_QA if only_bars else QA
    (record_directory / "plot-data.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print("Created two bar-chart PDFs only; previous plots/provenance preserved." if only_bars else "Created source heatmap, two bar charts, and bubble plot.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--only-bars", action="store_true",
        help="Render only new country/target bar charts and their separate provenance.",
    )
    main(only_bars=parser.parse_args().only_bars)
