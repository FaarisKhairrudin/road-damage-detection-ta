#!/usr/bin/env python3
"""Dua chart EDA untuk slide sidang, dihitung dari label sumber enam kelas."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts/paper"))
from thesis_bab3_distribution import ARTIFACT_MAP, inventory, plt, thousands
from thesis_bab3_eda import read_labels

OUT = Path(__file__).parent
CODES = ("D00", "D10", "D20", "D40", "D70", "D80")
NAMES = ("Retak memanjang", "Retak melintang", "Retak buaya", "Lubang", "Penutup saluran", "Tambalan aspal")
INK, MUTED, GRID = "#16243b", "#42536a", "#DEE4E8"
DAMAGE, DISTRACTOR = "#1f5fbf", "#d31232"
# Warna negara sama dengan grafik mAP per negara di slide hasil.
COUNTRIES = (("China", "China", "#0072B2"), ("Japan", "Jepang", "#009E73"), ("India", "India", "#E69F00"))
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 19, "text.color": INK,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": INK})


def finish(ax, xmax, stem, handles=None):
    ax.set_yticks(range(6), [f"{n} ({c})" for n, c in zip(NAMES, CODES)])
    ax.invert_yaxis()
    ax.set_xlim(0, xmax)
    ax.set_xticks([])
    ax.tick_params(length=0)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.spines["left"].set_color("#A0A9B0")
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.36, 1.0), ncol=3, frameon=False,
              handlelength=0.9, handleheight=0.9, columnspacing=1.4)
    ax.figure.savefig(OUT / f"{stem}.png", dpi=200, facecolor="white")


dataset = ROOT / json.loads(ARTIFACT_MAP.read_text())["source_datasets"]["six_class"]
train = inventory(dataset / "train", tuple(range(6)))["counts"]
country, _ = read_labels(dataset)
assert train == [4555, 3219, 4385, 2192, 2270, 471] and country["India"][1] == 35

fig, ax = plt.subplots(figsize=(8.5, 5.8), layout="constrained")
bars = ax.barh(range(6), train, height=0.6, color=[DAMAGE] * 4 + [DISTRACTOR] * 2)
ax.bar_label(bars, [thousands(n) for n in train], padding=6, fontweight="bold")
finish(ax, 5300, "eda-anotasi-per-kelas",
       [plt.Rectangle((0, 0), 1, 1, color=DAMAGE, label="Kerusakan"),
        plt.Rectangle((0, 0), 1, 1, color=DISTRACTOR, label="Pengecoh")])

fig, ax = plt.subplots(figsize=(8.5, 5.8), layout="constrained")
for offset, (key, name, color) in zip((-0.27, 0, 0.27), COUNTRIES):
    values = [country[key][i] for i in range(6)]
    bars = ax.barh([i + offset for i in range(6)], values, height=0.24, color=color, label=name)
    ax.bar_label(bars, [thousands(n) for n in values], padding=5, fontsize=15)
finish(ax, 5700, "eda-kelas-per-negara")
print(train, {k: [country[k][i] for i in range(6)] for k in country})
