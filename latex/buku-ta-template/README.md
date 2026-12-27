# Template Buku TA FIF

Template LaTeX berdasarkan `TEMPLATE BUKU TA FIF.docx` yang diberikan pengguna pada 1 November 2026. Bab I–V memuat penelitian Faaris Khairrudin. Buku mencakup abstrak Indonesia dan Inggris, kata pengantar, dan ucapan terima kasih. Identitas, pembimbing tunggal, kaprodi, dan tanggal draf pengesahan mengikuti metadata proposal di `latex/skripsi-telkom/main.tex`. Judul Indonesia dan Inggris memakai versi terbaru di `metadata.tex`.

**Pedoman utama sebelum mengganti isi:** baca [PEDOMAN-PENULISAN.md](PEDOMAN-PENULISAN.md). Satu file ini menghimpun seluruh aturan penulisan, contoh LaTeX, checklist, dan arsip lengkap materi panduan sumber, sehingga petunjuk di dalam bab `.tex` dapat diganti tanpa kehilangan pedomannya.

## Pratinjau Bab I–III

Jalankan `bash compile.sh bab123` dari folder ini (atau `bash latex/buku-ta-template/compile.sh bab123` dari akar repositori). Keluaran khusus: `hasil/Bab_I-III_Buku_TA.pdf`. Berkas `bab123.tex` memakai tiga sumber bab yang sama beserta daftar otomatis dan bibliografi; bagian awal pribadi serta Bab IV–V tidak ikut dalam pratinjau.

Catatan penyesuaian dan sumber bukti: `../../docs/progress/2026-11-02-transformasi-bab-1-2-3-buku-ta.md`.

## Revisi alur penjelasan Bab I–IV

Bab I–III mempertahankan alur penjelasan naskah awal dengan pembaruan metode aktual. Bab III disusun menjadi eksplorasi data, alur penelitian, rancangan arsitektur, pelaksanaan pelatihan, evaluasi performa, dan skenario penelitian. Definisi metrik dipindahkan dari Bab II ke bagian evaluasi Bab III. Tiga skenario pada Bab III–IV adalah deteksi sumber dan kelas pengecoh, efisiensi komputasi, serta generalisasi target Indonesia. Catatan mengenai proses penyusunan naskah dan pengulangan batas interpretasi telah diringkas; tabel hasil serta aset gambar tidak diubah.

Salinan sebelum revisi, termasuk kedua PDF, tersimpan di `build/revisi-alur-buku/sebelum/`. Pemetaan asal → salinan dan hash terdapat pada `build/revisi-alur-buku/manifest.json`; pemeriksaan terakhir di `build/revisi-alur-buku/qa/verification.json`. Catatan kerja aktif menggunakan `../../.agents/STATE.md` dan `../../.agents/MEMORY.md`.

Gambar 3.8 mempertahankan alur deteksi YOLOv8. §3.3.1 merujuk Gambar 2.2. Lihat [cuplikan](hasil/Arsitektur_Opsi_B.pdf) untuk Gambar 3.9 (YOLOv8-PD, Zeng dan Zhong) dan Gambar 3.10 (rekonstruksi YOLO-RD). Perbandingan modul ada di paragraf setelah Gambar 3.10. Diagram gabungan lama tetap tersedia. Cadangan dan QA di `build/arsitektur-tanpa-tabel/`.

Gambar 3.3 menggantikan tabel distribusi anotasi per kelas di Bab III. Regenerasi dengan `python3 scripts/paper/thesis_bab3_distribution.py` dari akar repositori. Grafik menghitung anotasi dari label data sumber sebelum penghapusan satu duplikat saat validasi. Salinan tabel lama, provenans, dan pemeriksaan kedua PDF tersedia di `build/distribusi-anotasi-bab3/`.

Gambar 3.4 menunjukkan sebaran anotasi per negara pada seluruh split sumber. Gambar 3.5 menunjukkan median dan rentang kuartil luas kotak pada data latih. Keduanya dibuat dengan `python3 scripts/paper/thesis_bab3_eda.py`. Rujukan Bučko, Xing, Xue, serta Benedetti dan Bortolotto memperkuat pembahasan label pengecoh dan transfer lintas data. Data grafik, salinan sebelum revisi, dan pemeriksaan PDF berada di `build/revisi-d40-dan-eda/`.

Istilah teknis Bab I–III memakai bentuk Inggris yang lazim dan ditulis miring, antara lain *loss function*, *multi-scale feature maps*, *detection head*, *feature fusion*, dan *class weighting*. Penjelasan tetap menggunakan bahasa Indonesia. Salinan sebelumnya, daftar perubahan, dan QA tersimpan di `build/terminologi-bab123/`; angka, persamaan, sitasi, dan Bab IV dipertahankan.

## Kompilasi

Dari akar repositori:

```bash
cd latex/buku-ta-template
bash compile.sh
```

Hasil aktif di `hasil/Template_Buku_TA_FIF.pdf`. Versi bernama `Draft_buku_ta.pdf`, versi kompresi, dan paket pra-sidang dipertahankan sebelum revisi Bab I–IV. Pemetaan salinan awal dan hash tersedia di `build/revisi-komparatif/manifest.json`. Semua berkas antara, log, dan render pemeriksaan disimpan di `build/`. Skrip dapat dipanggil dari direktori mana pun.

Gunakan **XeLaTeX**, `latexmk`, dan BibTeX. Font utama **Aptos**, heading **Aptos Display**, serta daftar pustaka **Times New Roman** (fallback TeX Gyre Termes). Pasang [Microsoft Aptos Fonts dari Microsoft](https://www.microsoft.com/en-us/download/details.aspx?id=106087), lalu jalankan `fc-cache` pada Linux. Font tidak dibundel dalam repositori. Font Aptos dan Aptos Display sengaja diwajibkan agar kompilasi tidak diam-diam menghasilkan tampilan berbeda.

Paket yang digunakan: `fontspec`, `babel`/`babel-indonesian`, `geometry`, `graphicx`, `amsmath`, `amssymb`, `array`, `tabularx`, `longtable`, `booktabs`, `xcolor`, `colortbl`, `float`, `ulem`, `enumitem`, `titlesec`/`titletoc`, `caption`, `fancyhdr`, `natbib`, `bibentry`, `hyperref`, dan `bookmark`. `IEEEtran.bst` disertakan dengan pemberitahuan lisensi aslinya.

Pemenggalan kata otomatis dimatikan agar mendekati Word dan menghindari pemakaian pola bahasa Inggris pada teks Indonesia. Bahasa/caption menggunakan locale Indonesia modern dari Babel. Karena itu template tidak memerlukan pola pemenggalan Indonesia tambahan. Line break tetap dapat sedikit berbeda antarversi font dan mesin tata letak.

## Berkas yang diedit

| Berkas | Fungsi |
| --- | --- |
| `main.tex` | Urutan halaman awal, bab, daftar pustaka, dan lampiran |
| `metadata.tex` | Semua identitas dan judul |
| `format.tex` | Margin, font, spasi, heading, caption, daftar otomatis, nomor halaman |
| `Cover.tex`, `Lembar-Pengesahan.tex`, `Lembar-Orisinalitas.tex` | Halaman identitas dan pengesahan |
| `Abstrak-Indo.tex`, `Abstract.tex`, `Kata-Pengantar.tex`, `Ucapan-Terima-Kasih.tex` | Halaman awal |
| `Pendahuluan.tex` sampai `Kesimpulan-dan-Saran.tex` | Bab I–V |
| `References.bib` | Pustaka penelitian yang digunakan pada Bab I–IV |
| `Lampiran.tex` | [Lampiran A–D](hasil/Lampiran_TA.pdf), hlm. cetak 57–65 atau halaman PDF 68–76. [Sumber tabel](build/lampiran-final/sources.json), [data grafik](build/lampiran-portrait/curves.json), [versi sebelumnya](build/lampiran-ringkas/manifest.json), dan [verifikasi](build/lampiran-ringkas/qa/verification.json). |
| `gambar/` | Logo, contoh catatan kaki dari Word, serta tiga gambar yang digunakan kembali dari proposal |
| `PEDOMAN-PENULISAN.md` | Pegangan lengkap dalam satu file sebelum mengisi/mengganti naskah |
| `AUDIT-PANDUAN.md`, `PANDUAN-PENGISIAN.md` | Pemetaan aturan sumber, bukti penerapan, pemeriksaan isi yang masih diperlukan, dan panduan abstrak asli |
| `PERBANDINGAN-FORMAT.md` | Hasil perbandingan, pilihan format, dan batas kesamaan |

Gunakan `\chapter`, `\section`, dan `\subsection` untuk judul. Gunakan `\label`/`\ref` untuk rujukan, `\cite` untuk pustaka, `\caption` di atas tabel dan di bawah gambar. Jangan mengetik nomor bab atau nomor halaman daftar isi secara manual. Daftar pustaka hanya menampilkan sumber yang dipanggil oleh `\cite` atau contoh entri lengkap `\ContohPustaka`; tidak ada `\nocite{*}`. `\ContohPustaka{key}` memakai database `.bib` yang sama untuk menampilkan nomor dan entri lengkap di bagian panduan. Catatan kaki dibuat dengan `\footnote`, bukan superskrip manual. Label seperti `[Nomor kutipan]` di penjelasan format tetap merupakan placeholder, bukan penghitung.

Lembar orisinalitas memakai redaksi dokumen sumber. Kedua abstrak disusun dalam empat bagian dengan batas 200 kata. Petunjuk abstrak asli tersedia di `PANDUAN-PENGISIAN.md`.

`latex/skripsi-telkom/` tetap menjadi naskah lama dan tidak diubah. Template baru ini berdiri sendiri.

Rujukan gambar dan tabel menggunakan `Gambar~\ref{fig:...}` dan `Tabel~\ref{tab:...}`; persamaan menggunakan `\eqref{eq:...}`. Semua contoh gambar dan tabel memiliki rujukan di paragraf. Contoh bibliografi serta catatan kaki tetap berasal dari materi template, bukan hasil validasi sumber penelitian.

Caption tabel: hanya label yang bold, diikuti dua spasi, lalu judul sentence case bertitik. Setelah setiap tabel/gambar, sertakan paragraf arti dan tujuan objek seperti contoh yang tersedia. Lihat `AUDIT-PANDUAN.md` untuk batas penerapan aturan pada template.

## Bab IV dan keterlacakan hasil

`Hasil-Percobaan-dan-Analisis.tex` menyajikan hasil dan interpretasi bersama per topik: data sumber, kompleksitas/kecepatan, generalisasi target, lalu keterbatasan. Pedoman §9 memberi contoh pemisahan hasil/analisis; integrasi ini mempertahankan isi yang diperlukan dan mendekatkan penjelasan pada tabel/gambar. Bab IV memakai empat tabel dan dua belas gambar. AP sumber memakai heatmap; AP target/negara memakai bar chart; bubble menunjukkan mAP sumber enam kelas, estimasi FPS, dan luas sebanding parameter fused. GFLOPs tetap dalam tabel efisiensi.

Tabel 4.3 membandingkan mAP empat kelas, AP@0,5 lubang jalan (D40), dan hitungan kotak prediksi bertumpang tindih untuk pelatihan enam dan empat kelas. AP D40 berasal dari kelas ID 3 pada CSV uji sumber final, dengan 312 anotasi pada kedua konfigurasi. Tabel berada di halaman cetak 42. Gambar 4.6 di halaman 43 menampilkan TP, FP, dan F1 D40 pada ambang tetap. Grafik dirender dari `build/f1-lubang/score-data.json` dengan `python3.12 build/revisi-komparatif/plot_d40.py`. Salinan sebelum penambahan AP D40 dan pemeriksaan versi tersebut tersedia di `build/ap-lubang-dan-koreksi-bahasa/`.

Gambar 4.5 menampilkan tiga contoh uji beserta anotasi acuan dari tiap negara sumber. Regenerasi panel dengan `python3 scripts/paper/thesis_bab4_source_examples.py` dari akar repositori. Provenans, salinan sebelum revisi, dan verifikasi PDF tersedia di `build/contoh-anotasi-negara/`.

Dua panel ISRITI disalin tanpa perubahan untuk contoh GT/prediksi negara dan perbandingan karakteristik citra sumber/target. Pembahasan tekstur kasar dengan cekungan kecil dikaitkan dengan kesalahan yang tampak pada contoh target, sebagai kemungkinan penjelas yang belum diuji secara terpisah. Grafik transfer dan AP per kelas target memakai D00, D10, D20, dan D40 dari evaluasi bobot enam kelas. Hasil tambahan lima kelas dapat dilihat di [laporan hasil](../../docs/RESULTS_TABLE.md). Versi grafik sebelum revisi, data plot, dan QA ada di `build/transfer-empat-kelas/`. Satu UMAP melengkapi pembahasan dengan seluruh 995 citra sumber dan 307 target; koordinat V4 digunakan kembali, dengan penanda Indonesia merah tua. UMAP merupakan visualisasi fitur citra dari YOLOv8n enam kelas, bukan metrik empat kelas atau bukti penyebab penurunan mAP.

Tabel/kurva awal: `python3 scripts/paper/thesis_bab4_assets.py`. Empat grafik awal: `python3 scripts/paper/thesis_bab4_visuals.py` (`--only-bars` untuk kedua bar chart). Grafik transfer/UMAP: `python3 scripts/paper/thesis_bab4_domain_visuals.py`. Jalankan dari akar repositori. Semua memakai hasil final yang sudah ada; script terakhir hanya membaca CSV dan koordinat tersimpan, tanpa training, inferensi, atau fitting UMAP. Sembilan berkas tabel lama tetap tersedia, termasuk lima yang kini tidak dimasukkan ke naskah. Aset lama, Bab I–III, notebook, hasil ilmiah dan PDF submission dipertahankan.

Salinan sebelum revisi kualitatif beserta pemetaan/hash berada di `build/bab4-kualitatif/manifest.json`; data plot di `plot-data.json`; QA terbaru di `qa/verification.json`. Versi setelah revisi kualitatif menghasilkan 60 halaman (Bab IV PDF 40–56); teks I–III saat revisi tersebut tetap identik. Setelah penambahan sumber modul di bawah, buku penuh menjadi 61 halaman dan Bab IV bergeser ke PDF 41–57. Riwayat visualisasi sebelumnya tetap tersedia di `build/bab4-visuals/`.

Catatan audit Bab IV: `../../docs/progress/2026-11-04-penyusunan-bab-4-buku-ta.md`. Pratinjau `bab123` tetap hanya Bab I–III; baca hasil kompilasi penuh untuk Bab IV.

## Sumber modul dan penambahan pustaka

Buku lengkap memakai 32 referensi. Revisi modul terdahulu memperluas pustaka dari 17 menjadi 28 karya. Sebelas karya ditambahkan pada teori modul di Bab II, penelitian terkait, dan implementasi Bab III. Sumber mencakup BoTNet, LSKNet, GroupNorm, star operation, Dynamic Head, deformable convolution, WTConv, SimAM, Focal Loss, serta studi Maeda/Mandal. Pratinjau I–III memakai 29 referensi. Tidak ada penambahan pustaka melalui `nocite`.

Pemetaan sumber asli dan adaptasi arsitektur: [module_sources.md](../../docs/references/module_sources.md). LSCD-Head tetap diatribusikan kepada Zeng–Zhong, sedangkan sumber GroupNorm dicantumkan terpisah. Referensi LSKA pada paper PD ditelusuri ke LSKNet, tanpa menyamakannya dengan paper lain bernama Large Separable Kernel Attention. Susunan YOLO-RD tetap dirujuk ke Wang dkk.; operasi dasar star/deformable/wavelet memiliki sumber masing-masing. Perbedaan fusi lokal dipertahankan.

Kedua perintah kompilasi pada README tetap berlaku. Saat revisi pustaka ini, buku penuh berjumlah 61 halaman dan pratinjau I–III 34 halaman. Gambar 3.4 tetap portrait pada PDF 33/preview 25. Salinan sebelum revisi dan hash: `build/referensi-modul/manifest.json`; pemeriksaan akhir: `build/referensi-modul/qa/verification.json`. Sepuluh arsip dan 189 hash terlindungi terverifikasi; persamaan, aset ilmiah, kode model, Bab I dan Bab IV tetap utuh.

### Lampiran D

Dari akar proyek, jalankan `python3.12 scripts/paper/thesis_appendix_training.py` untuk membuat lima PDF vektor dari CSV pelatihan enam kelas. Skrip membaca `docs/FINAL_ARTIFACTS.json` dan memeriksa epoch terbaik terhadap laporan final. Setiap grafik memakai data per epoch tanpa penghalusan. YOLO26n memakai L1 loss pada panel ketiga dan empat model lainnya memakai DFL loss.

Kompilasi buku dengan `bash compile.sh` dari direktori buku, lalu perbarui `hasil/Lampiran_TA.pdf` dari rentang halaman lampiran pada buku lengkap. Pastikan rentang halaman masih sesuai setelah perubahan naskah.
