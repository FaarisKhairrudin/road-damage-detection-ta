"""Render Appendix D from the five archived six-class training logs."""
import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "latex/buku-ta-template"
WORK = BOOK / "build/lampiran-portrait"
MODELS = {"yolov8n": "YOLOv8n", "yolov12n": "YOLOv12n", "yolov26n": "YOLO26n",
          "yolov8_pd": "YOLOv8-PD", "yolo_rd": "YOLO-RD"}
TRAIN, VAL, MAP, INK = "#0072B2", "#D55E00", "#644795", "#223140"
MAP50, FITNESS = "metrics/mAP50(B)", "metrics/mAP50-95(B)"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def plot(exp, summary):
    model = exp["model"]
    path = ROOT / exp["training_curve"]
    with path.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    x = [int(r["epoch"]) for r in rows]
    best = max(x, key=lambda i: float(rows[i-1][FITNESS]))
    end = len(rows)
    assert x == list(range(1, end + 1))
    assert (best, end) == (int(summary["best_epoch"]), int(summary["total_epochs"]))
    third = "l1_loss" if model == "yolov26n" else "dfl_loss"
    panels = [
        ("Box loss", ["train/box_loss", "val/box_loss"]),
        ("Classification loss", ["train/cls_loss", "val/cls_loss"]),
        ("L1 loss" if third == "l1_loss" else "DFL loss", ["train/"+third, "val/"+third]),
        ("mAP validasi", [MAP50, FITNESS]),
        ("Precision validasi", ["metrics/precision(B)"]),
        ("Recall validasi", ["metrics/recall(B)"]),
    ]
    fig, axes = plt.subplots(3, 2, figsize=(14/2.54, 18.5/2.54))
    fig.subplots_adjust(left=.103, right=.973, bottom=.076, top=.887, wspace=.31, hspace=.54)
    step = 30 if end <= 155 else (40 if end <= 200 else 60)
    ticks = [1] + list(range(step, end - step//2, step)) + [end]
    plotted = {}
    for idx, (ax, (title, keys)) in enumerate(zip(axes.flat, panels)):
        ax.set_title(title, loc="left", color=INK, weight="bold", fontsize=9.4, pad=7)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DBE2E7", lw=.55)
        ax.spines[["right", "top"]].set_visible(False)
        ax.spines[["left", "bottom"]].set(color="#8D9AA5", linewidth=.6)
        ax.tick_params(length=2.4, width=.55, color="#8D9AA5", pad=3, labelsize=7.7)
        marker = ax.axvline(best, color="#46535C", ls=(0, (4, 3)), lw=.9, zorder=1)
        assert list(marker.get_xdata()) == [best, best]
        lines = []
        for key in keys:
            y = [float(row[key]) for row in rows]
            assert all(math.isfinite(value) for value in y)
            color = TRAIN if key.startswith("train/") else MAP if key == FITNESS else VAL
            line, = ax.plot(x, y, color=color, lw=1.12)
            assert list(line.get_xdata()) == x and list(line.get_ydata()) == y
            plotted[key] = list(map(float, line.get_ydata()))
            lines.append(line)
            if not key.startswith("train/"):
                ax.scatter(best, y[best-1], color=color, s=18, edgecolor="white", lw=.65, zorder=4)
        if idx == 0:
            fig.legend([*lines, marker], ["Pelatihan", "Validasi", f"Epoch terbaik ({best})"],
                       loc="upper center", bbox_to_anchor=(.51, 1), ncol=3,
                       fontsize=8.6, frameon=False, handlelength=2.35, columnspacing=1.9)
        if idx == 3:
            ax.legend(lines, ["mAP@0,5", "mAP@0,5:0,95"], frameon=False, loc="lower left",
                      bbox_to_anchor=(.1, 0), fontsize=7.3, handlelength=1.5, borderaxespad=.2)
        if idx >= 3:
            ax.set_ylim(0, .75)
            ax.set_yticks([0, .2, .4, .6])
        else:
            ax.margins(y=.08)
            ax.yaxis.set_major_locator(MaxNLocator(nbins=5, steps=[1, 2, 2.5, 5, 10]))
        digits = 3 if "l1_loss" in keys[0] else 2 if any(
            abs(t*10-round(t*10)) > 1e-6 for t in ax.get_yticks()) else 1
        ax.yaxis.set_major_formatter(FuncFormatter(
            lambda v, pos, d=digits: f"{v:.{d}f}".replace(".", ",")))
        ax.set_xticks(ticks)
        ax.set_xlim(0, end+1)
        if idx >= 4:
            ax.set_xlabel("Epoch", labelpad=4)
    out = BOOK / "gambar" / ("lampiran-kurva-" + model.replace("_", "-") + ".pdf")
    fig.savefig(out, metadata={"Title": MODELS[model]+" — pelatihan enam kelas",
                               "CreationDate": None, "ModDate": None})
    plt.close(fig)
    assert len(plotted) == 10
    return dict(model=model, source=str(path.relative_to(ROOT)), source_sha256=sha(path),
                graphic=str(out.relative_to(ROOT)), graphic_sha256=sha(out),
                best_epoch=best, validation_map=plotted[FITNESS][best-1], epochs=x, curves=plotted)


def main():
    art = json.loads((ROOT / "docs/FINAL_ARTIFACTS.json").read_text())
    experiments = {e["model"]: e for e in art["experiments"] if e["regime"] == "source_six"}
    assert experiments.keys() == MODELS.keys()
    report = ROOT / art["generated_report"]["directory"] / "source_six_class.csv"
    with report.open() as f:
        summary = {row["model"]: row for row in csv.DictReader(f)}
    WORK.mkdir(exist_ok=True, parents=True)
    with mpl.rc_context({"font.family": "DejaVu Sans", "font.size": 8.5, "pdf.fonttype": 42,
                         "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                         "path.simplify": False, "axes.labelcolor": INK}):
        data = [plot(experiments[m], summary[m]) for m in MODELS]
    (WORK / "curves.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
