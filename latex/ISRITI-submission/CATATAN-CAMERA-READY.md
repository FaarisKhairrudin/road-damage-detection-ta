# Catatan camera-ready ISRITI: FPS perlu diperbarui

Status: **belum dikerjakan**, ditunda atas permintaan penulis (25 Desember 2026). Naskah dan PDF ISRITI belum diubah.

## Masalah
Paper menyebut YOLOv8-PD memiliki throughput tertinggi (368.4 FPS), dari satu kali evaluasi.
Pengukuran ulang lima putaran di RTX 4070 SUPER menunjukkan YOLO26n tertinggi. Urutannya sama pada kelima putaran.

| Model | FPS di paper | FPS baru (rata-rata ± SD) |
|---|---:|---:|
| YOLOv8n | 219.7 | 479.9 ± 29.4 |
| YOLOv12n | 319.3 | 409.2 ± 7.4 |
| YOLO26n | 293.3 | 629.3 ± 18.5 |
| YOLOv8-PD | 368.4 | 440.1 ± 5.9 |
| YOLO-RD | 189.4 | 256.9 ± 3.6 |

Protokol: 995 citra uji, 640 piksel, batch 16, satu putaran pemanasan dibuang, urutan model diacak,
Python 3.12.3, PyTorch 2.5.1, CUDA 12.1, Ultralytics 8.4.108. mAP cocok dengan paper.
Data: `code/fps_benchmark/results/`. Notebook: `code/08_fps_benchmark.ipynb`.

## Bagian yang perlu diubah di `review-architecture.tex`
- Baris 124: tambahkan lima putaran, pemanasan, dan batch 16.
- Baris 142-150: kolom FPS pada tabel hasil sumber.
- Baris 154: keterangan cara menghitung FPS.
- Baris 173: "had the highest measured throughput" untuk YOLOv8-PD.
- Baris 332: periksa kalimat keterbatasan throughput.
- Baris 337: kesimpulan "YOLOv8-PD had the highest measured throughput".

`main.tex` memuat pernyataan serupa di baris 118, 140-151, 165, 314, dan 319.
Simpan hasil dengan nama PDF baru. Jangan menimpa snapshot yang sudah dikirim.
