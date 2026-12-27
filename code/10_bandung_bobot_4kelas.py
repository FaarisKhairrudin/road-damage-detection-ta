"""Uji tambahan: bobot 4 kelas vs bobot 6 kelas pada 307 citra Kabupaten Bandung.

Tidak masuk buku TA. Protokol sama dengan Subbab 3.6.1 (640 px, batch 16, conf 0,001, IoU NMS 0,6).
Bobot 6 kelas ikut dijalankan sebagai kontrol: nilainya harus sama dengan Gambar 4.8.
Jalankan: /usr/bin/python3.12 code/10_bandung_bobot_4kelas.py
"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

import pandas as pd
import yaml
from ultralytics import YOLO
from ultralytics.utils import LOGGER

LOGGER.setLevel("ERROR")
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "code/models"))
from custom_modules import patch_ultralytics

patch_ultralytics()

ARTEFAK = json.loads((REPO / "docs/FINAL_ARTIFACTS.json").read_text(encoding="utf-8"))
ACUAN = REPO / ARTEFAK["generated_report"]["directory"]
TARGET = REPO / ARTEFAK["target"]["dataset"] / ARTEFAK["target"]["evaluation_split"]
PETA = {int(k): v for k, v in ARTEFAK["target"]["canonical_class_mapping"].items()}
KELUARAN = REPO / "runs/validasi_ulang/bandung_bobot_4kelas"
KELAS = ["Longitudinal_Crack", "Transverse_Crack", "Alligator_Crack", "Pothole", "manhole", "patchy_road"]
KODE = ["D00", "D10", "D20", "D40", "D70", "D80"]
NAMA = {"yolov8n": "YOLOv8n", "yolov12n": "YOLOv12n", "yolov26n": "YOLO26n",
        "yolov8_pd": "YOLOv8-PD", "yolo_rd": "YOLO-RD"}
bobot = {(e["model"], e["regime"]): REPO / e["weights"] for e in ARTEFAK["experiments"]}


def siapkan(kerja, n_kelas):
    """Tautkan citra dan petakan label; untuk 4 kelas, anotasi D70/D80 dibuang tetapi citranya tetap dipakai."""
    d = kerja / f"kelas{n_kelas}"
    (d / "images").mkdir(parents=True)
    (d / "labels").mkdir()
    n, jumlah = 0, [0] * n_kelas
    for citra in sorted((TARGET / "images").iterdir()):
        (d / "images" / citra.name).symlink_to(citra.resolve())
        label = TARGET / "labels" / f"{citra.stem}.txt"
        baris = [b.split() for b in label.read_text().splitlines() if b.strip()] if label.exists() else []
        baris = [[PETA[int(b[0])], *b[1:]] for b in baris]
        baris = [b for b in baris if b[0] < n_kelas]
        for b in baris:
            jumlah[b[0]] += 1
        (d / "labels" / f"{citra.stem}.txt").write_text("".join(" ".join(map(str, b)) + "\n" for b in baris))
        n += 1
    assert n == 307, f"ditemukan {n} citra"
    print(f"{n_kelas} kelas: {n} citra, anotasi {dict(zip(KODE, jumlah))}")
    (d / "data.yaml").write_text(yaml.safe_dump({"path": str(d), "train": "images", "val": "images",
                                                 "test": "images", "names": dict(enumerate(KELAS[:n_kelas]))}))
    return d / "data.yaml"


kerja = Path(tempfile.mkdtemp(prefix="bandung4_"))
baris = []
try:
    for rezim, n_kelas in (("source_four", 4), ("source_six", 6)):
        data = siapkan(kerja, n_kelas)
        for m in NAMA:
            k = YOLO(str(bobot[m, rezim])).val(
                data=str(data), split="test", imgsz=640, batch=16, conf=0.001, iou=0.60, device=0, workers=0,
                plots=False, verbose=False, project=str(kerja / "val"), name=f"{m}{n_kelas}", exist_ok=True).box
            baris += [{"bobot": f"{n_kelas} kelas", "model": NAMA[m], "kelas": KODE[int(c)], "presisi": float(k.p[i]),
                       "recall": float(k.r[i]), "ap50": float(k.ap50[i]), "ap50_95": float(k.ap[i])}
                      for i, c in enumerate(k.ap_class_index)]
finally:
    shutil.rmtree(kerja, ignore_errors=True)

per_kelas = pd.DataFrame(baris)
rusak = per_kelas[per_kelas["kelas"].isin(KODE[:4])]
m50 = rusak.groupby(["model", "bobot"])["ap50"].mean().unstack()
ap = rusak.pivot(index="model", columns=["bobot", "kelas"], values="ap50")
transfer = pd.read_csv(ACUAN / "transfer_four_class.csv").set_index("model").rename(index=NAMA)
ablasi = pd.read_csv(ACUAN / "ablation_four_vs_six.csv").set_index("model").rename(index=NAMA)
t = pd.DataFrame({
    "bandung_6kelas_buku": transfer["target_mAP50"], "bandung_6kelas": m50["6 kelas"], "bandung_4kelas": m50["4 kelas"],
    "sumber_4kelas": ablasi["four_class_training_mAP50"],
    "lubang_6kelas": ap["6 kelas", "D40"], "lubang_4kelas": ap["4 kelas", "D40"]}).loc[list(NAMA.values())]
t["selisih_4_minus_6"] = t["bandung_4kelas"] - t["bandung_6kelas"]
t["penurunan_4kelas_persen"] = 100 * (1 - t["bandung_4kelas"] / t["sumber_4kelas"])
assert (t["bandung_6kelas"] - t["bandung_6kelas_buku"]).abs().max() < 0.005, "kontrol 6 kelas tidak cocok dengan buku"
KELUARAN.mkdir(parents=True, exist_ok=True)
per_kelas.to_csv(KELUARAN / "per_kelas.csv", index=False)
t.to_csv(KELUARAN / "ringkasan.csv")
pd.set_option("display.width", 220, "display.max_columns", 30)
print(t.round(4))
print(ap.round(3))
