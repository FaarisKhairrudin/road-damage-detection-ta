"""Slide lampiran: contoh kesalahan YOLOv12n (latih enam kelas) pada foto uji India.

prediksi_india_5_model.json: conf 0,25, IoU NMS 0,6, 640 px. gt = [kelas, kotak, cocok], pr = [kelas, skor, kotak, status].
"""
import json

from PIL import Image, ImageDraw

from buat_gambar import D, GREY, IMG, JARAK, KIRI, NAVY, RED, S, SISI, TEAL, angka, bungkus, font, n

KUNING = "#ffd400"
KELAS = ["Retak memanjang", "Retak melintang", "Retak buaya", "Lubang", "Penutup saluran", "Jalan bertambal"]
data = json.loads((D / "prediksi_india_5_model.json").read_text())
KASUS = [  # foto, (x0, y0, sisi potongan), judul, penjelasan
    ("India_007470", (140, 280, 360), "Retak terlewat",
     "Retak memanjang di kiri tidak terdeteksi oleh kelima model."),
    ("India_005878", (130, 435, 205), "Noda dikira lubang",
     "Tiga dari lima model menebak lubang pada noda gelap ini."),
    ("India_000823", (130, 130, 510), "Kelas berbeda dari anotasi",
     "Kelima model menebak retak buaya, sedangkan anotasinya lubang."),
]


def putus(d, a, warna, tebal):
    x0, y0, x1, y1 = a
    g, j = n(16), n(9)
    x = x0
    while x < x1:
        for y in (y0, y1):
            d.line([x, y, min(x + g, x1), y], fill=warna, width=tebal)
        x += g + j
    y = y0
    while y < y1:
        for x in (x0, x1):
            d.line([x, y, x, min(y + g, y1)], fill=warna, width=tebal)
        y += g + j


def panel(foto, potong, sisi):
    nama = next(k for k in data if k.startswith(foto))
    r, (px, py, lebar) = data[nama]["yolov12n"], potong
    asli = Image.open(IMG / nama).convert("RGB")
    k = sisi / lebar
    im = asli.crop((px, py, px + lebar, py + lebar)).resize((sisi, sisi), Image.LANCZOS)
    d, f = ImageDraw.Draw(im), font(23, "Bold")

    def label(x, y, teks, latar, warna):
        w = d.textlength(teks, font=f) + n(18)
        x = min(max(x, 0), sisi - w)
        d.rectangle([x, y, x + w, y + n(33)], fill=latar)
        d.text((x + n(9), y + n(16)), teks, font=f, fill=warna, anchor="lm")

    def skala(b):
        return [(b[0] - px) * k, (b[1] - py) * k, min((b[2] - px) * k, sisi - n(3)), (b[3] - py) * k]

    dalam = lambda b: b[0] >= px - 1 and b[1] >= py - 1 and b[2] <= px + lebar + 1 and b[3] <= py + lebar + 1
    salah_kelas = any(p[3].startswith("KELAS") for p in r["pr"])
    for c, s, b, status in r["pr"]:
        if dalam(b):
            a, warna = skala(b), TEAL if status == "TP" else RED
            d.rectangle(a, outline=warna, width=n(5))
            label(a[0], a[1] - n(36), f"{KELAS[c]} {angka(s)}", warna, "white")
    for c, b, cocok in r["gt"]:
        if cocok is None and dalam(b):
            a = skala(b)
            putus(d, a, KUNING, n(5))
            if salah_kelas:
                label(a[0] + n(6), a[1] + n(6), f"Anotasi: {KELAS[c].lower()}", KUNING, NAVY)
            else:
                label(a[0], a[3] + n(14), f"Terlewat: {KELAS[c].lower()}", KUNING, NAVY)
    if lebar < 500:
        t = n(150)
        mini, m = asli.resize((t, t), Image.LANCZOS), t / 640
        ImageDraw.Draw(mini).rectangle([px * m, py * m, (px + lebar) * m, min((py + lebar) * m, t - 2)], outline=KUNING, width=n(3))
        im.paste("white", (0, 0, t + n(5), t + n(5)))
        im.paste(mini, (0, 0))
    return im


gt = [g for v in data.values() for g in v["yolov12n"]["gt"]]
terlewat = sum(g[2] is None for g in gt)
print(f"YOLOv12n melewatkan {terlewat} dari {len(gt)} anotasi ({100 * terlewat / len(gt):.1f}%)")
slide = Image.new("RGB", (n(1920), n(1080)), "white")
d = ImageDraw.Draw(slide)
d.text((n(KIRI), n(62)), "Lampiran", font=font(24, "Bold"), fill=RED, anchor="lm")
d.text((n(KIRI), n(134)), "Contoh kesalahan deteksi pada citra India", font=font(58, "Bold"), fill=NAVY, anchor="lm")
strip = Image.new("RGB", (n(3 * SISI + 2 * JARAK), n(SISI)), "white")
for i, (foto, potong, judul, isi) in enumerate(KASUS):
    p = panel(foto, potong, n(SISI))
    p.save(D / f"india-{i + 1}.png")
    x = KIRI + i * (SISI + JARAK)
    slide.paste(p, (n(x), n(205)))
    strip.paste(p, (n(i * (SISI + JARAK)), 0))
    d.text((n(x), n(752)), judul, font=font(32, "Bold"), fill=TEAL, anchor="lm")
    for j, b in enumerate(bungkus(d, isi, font(26), n(SISI + 20))):
        d.text((n(x), n(800 + 35 * j)), b, font=font(26), fill=GREY, anchor="lm")
d.text((n(KIRI), n(940)), f"Kesalahan utama adalah objek terlewat, yaitu {terlewat} dari {len(gt)} anotasi pada 110 foto uji India.",
       font=font(30, "Bold"), fill=NAVY, anchor="lm")
d.text((n(KIRI), n(1015)), "YOLOv12n, latih enam kelas. Skor keyakinan ≥ 0,25 dan IoU ≥ 0,5. "
       "Hijau benar, merah keliru, kuning putus-putus anotasi acuan.", font=font(21, "Italic"), fill=GREY, anchor="lm")
slide.save(D / "india-slide-lengkap.png")
strip.save(D / "india-gambar-saja.png")
