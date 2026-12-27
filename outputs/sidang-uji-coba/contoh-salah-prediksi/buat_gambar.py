"""Slide lampiran: contoh penutup saluran yang terdeteksi sebagai lubang (data uji sumber).

Membaca prediksi tersimpan (conf 0,25, IoU NMS 0,6, 640 px), tidak menjalankan model.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

D = Path(__file__).resolve().parent
REPO = D.parents[2]
IMG = REPO / ("data/NRDD-2024/RDD_Split_Final_china_japan_india_6_classes/"
              "RDD_Split_Final_china_japan_india_6_classes/test/images")
S = 1.5  # skala terhadap 1920 x 1080
NAVY, TEAL, RED, GREY = "#14213d", "#007d76", "#d31232", "#44506a"
NAMA = {"yolov8n": "YOLOv8n", "yolo_rd": "YOLO-RD"}
prediksi = json.loads((D / "prediksi_tiga_foto.json").read_text())

KASUS = [  # foto, model, jumlah kelas latih, pusat potongan, setengah lebar, judul, penjelasan
    ("Japan_008878", "yolo_rd", 6, (570, 545), 70, "Semua bobot keliru",
     "Kelima model menebak lubang di sini, baik versi enam maupun empat kelas."),
    ("Japan_010228", "yolo_rd", 6, (416, 436), 70, "Satu objek, dua tebakan",
     "YOLO-RD enam kelas memberi label penutup saluran dan lubang pada objek yang sama."),
    ("Japan_008333", "yolov8n", 4, (520, 446), 70, "Keliru pada empat kelas",
     "YOLOv8n empat kelas menebak lubang. Versi enam kelas mengenalinya sebagai penutup."),
]


def font(px, gaya="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/liberation-sans-fonts/LiberationSans-{gaya}.ttf", round(px * S))


def n(v):
    return round(v * S)


def angka(v):
    return f"{int(v * 100 + 0.5) / 100:.2f}".replace(".", ",")  # bulatkan setengah ke atas


def panel(foto, model, nc, pusat, h, sisi):
    """Potongan foto dengan kotak prediksi dan foto utuh kecil di sudut kiri atas."""
    r = next(p for p in prediksi if p["img"].startswith(foto) and p["model"] == model and p["nc"] == nc)
    asli = Image.open(IMG / r["img"]).convert("RGB")
    x0, y0 = min(max(pusat[0] - h, 0), 640 - 2 * h), min(max(pusat[1] - h, 0), 640 - 2 * h)
    k = sisi / (2 * h)
    im = asli.crop((x0, y0, x0 + 2 * h, y0 + 2 * h)).resize((sisi, sisi), Image.LANCZOS)
    d, f = ImageDraw.Draw(im), font(23, "Bold")
    kotak = [b for b in r["boxes"] if x0 <= (b[2][0] + b[2][2]) / 2 <= x0 + 2 * h and y0 <= (b[2][1] + b[2][3]) / 2 <= y0 + 2 * h]
    dobel = len(kotak) == 2 and abs(kotak[0][2][0] - kotak[1][2][0]) < 5
    for c, s, b in kotak:
        a = [(b[0] - x0) * k, (b[1] - y0) * k, (b[2] - x0) * k, (b[3] - y0) * k]
        warna = RED if c == 3 else TEAL
        if dobel and c == 4:  # beri jarak supaya kedua kotak terlihat
            a = [a[0] - n(9), a[1] - n(9), a[2] + n(9), a[3] + n(9)]
        d.rectangle(a, outline=warna, width=n(5))
        teks = f"{'Lubang' if c == 3 else 'Penutup saluran'} {angka(s)}"
        w = d.textlength(teks, font=f) + n(18)
        tx = min(max(a[0], 0), sisi - w)
        ty = a[3] + n(5) if c == 4 else a[1] - n(37) - (n(12) if dobel else n(3))
        d.rectangle([tx, ty, tx + w, ty + n(33)], fill=warna)
        d.text((tx + n(9), ty + n(16)), teks, font=f, fill="white", anchor="lm")
    t = n(165)
    mini = asli.resize((t, t), Image.LANCZOS)
    m = t / 640
    ImageDraw.Draw(mini).rectangle([x0 * m, y0 * m, (x0 + 2 * h) * m, (y0 + 2 * h) * m], outline="#ffd400", width=n(3))
    im.paste("white", (0, 0, t + n(5), t + n(5)))
    im.paste(mini, (0, 0))
    return im


def bungkus(d, teks, f, lebar):
    baris = [""]
    for kata in teks.split():
        uji = f"{baris[-1]} {kata}".strip()
        if d.textlength(uji, font=f) <= lebar:
            baris[-1] = uji
        else:
            baris.append(kata)
    return baris


SISI, KIRI, JARAK = 500, 90, 120


def utama():
    slide = Image.new("RGB", (n(1920), n(1080)), "white")
    d = ImageDraw.Draw(slide)
    d.text((n(KIRI), n(62)), "Lampiran", font=font(24, "Bold"), fill=RED, anchor="lm")
    d.text((n(KIRI), n(134)), "Penutup saluran masih bisa terdeteksi sebagai lubang", font=font(58, "Bold"), fill=NAVY, anchor="lm")
    strip = Image.new("RGB", (n(3 * SISI + 2 * JARAK), n(SISI)), "white")
    for i, (foto, model, nc, pusat, h, judul, isi) in enumerate(KASUS):
        p = panel(foto, model, nc, pusat, h, n(SISI))
        p.save(D / f"foto-{i + 1}.png")
        x = KIRI + i * (SISI + JARAK)
        slide.paste(p, (n(x), n(205)))
        strip.paste(p, (n(i * (SISI + JARAK)), 0))
        d.text((n(x), n(735)), f"{NAMA[model]}, latih {'enam' if nc == 6 else 'empat'} kelas", font=font(22), fill=GREY, anchor="lm")
        d.text((n(x), n(778)), judul, font=font(32, "Bold"), fill=TEAL, anchor="lm")
        for j, b in enumerate(bungkus(d, isi, font(26), n(SISI + 20))):
            d.text((n(x), n(822 + 35 * j)), b, font=font(26), fill=GREY, anchor="lm")
    d.text((n(KIRI), n(955)), "Kasus ini jarang: 1–3 kotak per konfigurasi, tersebar di enam foto dari 995 citra uji.",
           font=font(30, "Bold"), fill=NAVY, anchor="lm")
    d.text((n(KIRI), n(1022)), "Buku TA, Tabel 4.3. Data uji sumber N-RDD2024. Skor keyakinan ≥ 0,25 dan IoU ≥ 0,5. "
           "Foto kecil menunjukkan lokasi potongan.", font=font(21, "Italic"), fill=GREY, anchor="lm")
    slide.save(D / "slide-lengkap.png")
    strip.save(D / "gambar-saja.png")


if __name__ == "__main__":
    utama()
