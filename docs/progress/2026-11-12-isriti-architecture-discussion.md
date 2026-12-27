# ISRITI — versi tambahan arsitektur untuk bimbingan

## Permintaan dan otorisasi

Pengguna melaporkan sudah mengunggah ulang revisi layout 6 halaman. Pengguna kemudian menunjuk usulan tabel ringkas perbedaan implementasi model, melampirkan Fig. 1 dan Fig. 2 YOLOv8-PD serta Fig. 2 YOLO-RD, dan meminta versi tambahan untuk dibandingkan dengan versi terunggah pada bimbingan besok (13 November 2026). Permintaan "kita buat versi yang di tambahin itu sama yang di submit sekarang" memberi izin membuat salinan diskusi terpisah; tidak ada izin atau tindakan upload oleh agen.

Baseline adalah `hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf`, SHA-256 `8e00e6dea660c80b9ef28d942d6b9a27358950e42c7cfce6e0ce8b7873f7a690`. File itu tetap utuh.

## Pilihan gambar dan alasan

Repo mempunyai diagram kelompok `paper_fig_architectures.pdf` dan dua diagram lengkap per layer. Diagram kelompok lama menggunakan teks 11 pt pada kanvas 1000 pt; jika diperkecil ke lebar teks sekitar 514 pt, label menjadi sekitar 5.7 pt. Diagram per layer lebih padat lagi jika dimasukkan secara penuh. Tidak dipilih memperkecil gambar-gambar tersebut sampai label sulit dibaca.

Diagram baru digambar sendiri sebagai schematic kelompok pada lebar akhir 514 pt dan tinggi 352 pt, dengan label >=8.3 pt. Dua panel disusun vertikal untuk YOLOv8-PD dan YOLO-RD. Diagram menjelaskan rute fitur implementasi lokal, bukan menyalin gambar paper untuk mengesankan layer dan channel-nya identik dengan model yang diuji.

Pertimbangan penting: model lokal merupakan rekonstruksi Ultralytics pada skala nano. Khusus YOLO-RD, operasi fusion lokal berbeda dari weighted fusion yang dijelaskan paper. Gambar asli tepat dipakai untuk menjelaskan desain referensi dengan atribusi, tetapi tidak otomatis menggambarkan implementasi yang menghasilkan hasil eksperimen penelitian ini. Fig. 1 paper PD hanya menggambarkan baseline YOLOv8n; tidak ditambahkan sebagai figure tersendiri dalam versi diskusi ini.

## Sumber penjelasan dan pemetaan klaim

| Aspek | Bukti referensi | Bukti implementasi lokal |
| --- | --- | --- |
| Modul PD | Fig. 2 dan uraian BoT, LSKA, C2fGhost, LSCD-Head; Zeng & Zhong, Scientific Reports, DOI 10.1038/s41598-024-62933-z | `code/models/yolov8-pd.yaml`; `LSCDHead`, `ConvGN`, `_LSCDBranch` pada `custom_modules.py` |
| RD scale/framework | Wang et al., Sensors 25, 1442, §4.2 menyatakan MMYOLO/MMDetection; §4.3 membandingkan baseline YOLOv8-s | `code/models/yolo-rd.yaml` dan pemilihan skala nano yang telah dijelaskan naskah; `args.yaml` run `yolo_rd_class_weight` dan `yolov8_pd_class_weight` menunjuk YAML lokal dan pipeline yang sama |
| RD fusion | Persamaan (4), bobot tahap dipelajari dengan jumlah bobot satu; DOI 10.3390/s25051442 | YAML layers 12–20: ARM pada tiga taps lalu Upsample--Concat--Conv 1x1; tidak diklaim sebagai reproduksi persis Eq. (4) |
| RD head | Fig. 2, §3.1 dan uraian wavelet-transform head | `WTConv` dan `WTHead`: Haar, default dua level, posisi pertama pada branch klasifikasi/regresi |

Sumber primer daring yang diperiksa: https://www.nature.com/articles/s41598-024-62933-z.pdf dan https://www.mdpi.com/1424-8220/25/5/1442. PDF PD lokal berupa hasil Print To PDF tanpa lapisan teks, sehingga kegagalan pencarian kata di file lokal tidak dianggap sebagai bukti bahwa modulnya tidak ada. Gambar pengguna dan sumber penerbit mengonfirmasi modul-modul PD. Tidak dibuat klaim baru mengenai ketersediaan kode resmi terkini.

## File dan perubahan

- `scripts/paper/paper_fig_architectures_compact.py`: gambar vektor baru dengan font tertanam; memvalidasi input/output head dan rute ARM/fusion terhadap YAML lokal sebelum menggambar. Tidak membangun atau menjalankan model.
- `latex/ISRITI-submission/gambar/architecture_compact_discussion.pdf`: asset gambar baru; semua asset lama dipertahankan.
- `latex/ISRITI-submission/discussion/main.tex`: snapshot source revisi layout, dengan tambahan package `array` dan input `discussion/architecture-addition.tex`.
- `discussion/architecture-addition.tex`: paragraf pengantar, satu figure dua panel, dan satu tabel empat aspek tentang referensi dan implementasi.
- `compile-discussion.sh`: membangun hanya draft diskusi ke `build/discussion/` dan menyalin hasil ke `hasil/ISRITI_Architecture_Discussion_Draft.pdf`.

Menghapus satu input baru dan satu deklarasi package `array` dari snapshot menghasilkan source baseline yang identik byte demi byte. Teks/hasil eksperimen lama tidak disunting. Penambahan materi menyebabkan penomoran otomatis gambar/tabel berubah: diagram baru Fig. 2, tabel baru Table I, dengan objek lama berikutnya bergeser satu nomor. Referensi tetap 20 entri dan berkas `.bbl` tetap identik.

## Masalah yang ditemukan saat QA dan perbaikan

1. Tabel dengan kolom paragraf rata kiri-kanan menghasilkan dua underfull hbox. Kolom tabel tambahan diubah menjadi ragged-right menggunakan `array`; tidak diubah ukuran font atau margin. Log final bersih.
2. ReportLab semula membawa resource default Helvetica yang tidak tertanam, meskipun tidak dipakai menggambar teks. Pemeriksaan `pdffonts` mendeteksinya. `Canvas` diberi `initialFontName="Arch"` dengan font TTF Liberation Sans terdaftar, sehingga seluruh resource font tertanam. Setelah fix, semua teks halaman identik; content stream halaman 1–2 dan 4–7 juga identik dengan versi sebelum fix. Halaman 3 dirender ulang dan diperiksa.
3. Pemeriksaan font diagram dibatasi pada label diagram baru di halaman 3. Ukuran label kecil pada gambar lama tidak dianggap hasil audit label diagram baru atau diubah diam-diam.

## Hasil akhir dan verifikasi

| Pemeriksaan | Hasil |
| --- | --- |
| Deliverable | `hasil/ISRITI_Architecture_Discussion_Draft.pdf`, terpisah dari semua PDF yang telah diunggah |
| Ukuran/jumlah | 7 halaman A4; diagram baru dan tabel implementasi pada halaman 3 |
| Label diagram baru | Minimum sekitar 8.302 pt pada PDF hasil kompilasi |
| Font | Semua 16 font tertanam |
| Metadata/anonimitas | Metadata author kosong; Anonymous Authors; tanpa bookmark, link aktif, lampiran atau XMP |
| Source lama | Identik setelah dua tambahan preamble/input dikeluarkan; tidak ada pengubahan hasil, tabel lama, caption lama atau gambar lama |
| Bibliography | `.bbl` identik byte demi byte, 20 entri |
| Pelestarian file | 61 file yang dicatat sebelum penambahan tetap cocok SHA-256; semua 251 file folder IEEE asal tetap cocok snapshot |
| Kompilasi | Tanpa warning, overfull/underfull box, undefined citation/reference atau error pada pass final |
| Visual | Ketujuh halaman dirender 150 dpi dan diperiksa; tidak ada clipping, overlap, header/footer/nomor halaman atau objek keluar margin baru |

Bukti lokal di folder submission: `build/architecture-discussion-verification.json`, `build/architecture-discussion-baseline-sha256.json`, `build/discussion-source-vs-submitted.diff`, `build/discussion-fonts.txt`, `build/discussion-compile.log`, dan `build/render-discussion/`.

## Untuk bimbingan

Bandingkan versi terunggah 6 halaman dengan draft tambahan 7 halaman. Keputusan yang perlu dibahas: apakah satu halaman diagram/tabel cukup membantu pembaca untuk dipertahankan, atau tabel penjelasan saja sudah mencukupi sementara diagram lengkap menjadi materi pendamping. Penjelasan fidelity khusus RD fusion dan skala/framework tetap perlu disampaikan secara jelas apa pun pilihan gambarnya.

Tidak ada eksperimen baru, perubahan angka hasil, atau upload ke EDAS pada pekerjaan ini. Draft belum dinyatakan lolos pemeriksaan EDAS, similarity iThenticate, atau IEEE PDF eXpress.
