# Peta kerja TA — mulai di sini

Dokumen hasil dan narasi telah diselaraskan dengan artefak final. Agregasi CSV dan grafik diperbarui tanpa training ulang. Fitur/UMAP, t-SNE dan statistik domain V4 telah diregenerasi dan diverifikasi. Notebook dan naskah/PDF terunggah tetap dipertahankan.

- [Aturan agen](../AGENTS.md), [status pekerjaan](../.agents/STATE.md), [pengetahuan proyek](../.agents/MEMORY.md).
- [Peta artefak final](FINAL_ARTIFACTS.json): lokasi dataset, bobot, konfigurasi, CSV dan naskah.
- [Riwayat pemindahan dan status pembaruan isi](REORGANIZATION.md).

## Hasil dan analisis aktif

| Kebutuhan | Acuan |
|---|---|
| Analisis naratif bergambar | [draft-analisis-rapih.md](draft-analisis-rapih.md) |
| Tabel hasil final | [RESULTS_TABLE.md](RESULTS_TABLE.md), dihasilkan dari CSV/config/audit final |
| Log mentah historis | [RESULTS.md](RESULTS.md), dipertahankan sebagai bukti |
| Dataset/run/bobot/konfigurasi final | [FINAL_ARTIFACTS.json](FINAL_ARTIFACTS.json); `args.yaml` mengungguli konstanta notebook |
| CSV sumber per kelas | `runs/rdd_yolov8n_local/*_class_weight_test_per_class_metrics.csv` |
| CSV empat kelas v8n/v12n/v26n | `runs/rdd_4class_local_pc_lab/*_4cls_class_weights_test_per_class_metrics.csv` |
| CSV empat kelas PD/RD | `runs/rdd_4class_local/*_4cls_class_weights_test_per_class_metrics.csv` |
| Target V4 per kelas | [zs_per_class_metrics.csv](../runs/rdd_yolov8n_local/evaluation/zero_shot_indo_v4/zs_per_class_metrics.csv) |
| Agregat laporan yang diregenerasi | `runs/rdd_yolov8n_local/evaluation/final_report/`; grafik di [docs/figures/final_results/](figures/final_results/) |
| Kompleksitas fused | [model_complexity.json](../runs/rdd_yolov8n_local/model_complexity.json), dengan protokol di dalamnya |

Overall sumber memakai enam kelas. Transfer, ablasi dan perbandingan negara di buku memakai empat kelas kerusakan yang sama. Hasil tambahan lima kelas bersama, termasuk patchy road tanpa manhole, tersedia di [laporan hasil](RESULTS_TABLE.md). Perbandingan negara mengikuti presisi tiga desimal pada paper; tidak ditambah presisi rekaan.

Reproduksi laporan/narasi: `python3.12 scripts/build_final_results.py`, lalu `python3.12 scripts/build_analysis_narrative.py`. Ini tidak menjalankan model. Generator Word lama `make_docx_v4.py` sudah dinonaktifkan agar tidak menghasilkan klaim/metadata lama; gunakan arahan pada [make_docx_rapih.py](../scripts/paper/make_docx_rapih.py) bila ekspor Word memang diminta. Tidak ada DOCX yang diregenerasi pada pembaruan ini.

## Dataset dan arsip

| Peran | Lokasi |
|---|---|
| Source enam kelas | `data/NRDD-2024/RDD_Split_Final_china_japan_india_6_classes/RDD_Split_Final_china_japan_india_6_classes/` |
| Turunan source empat kelas | `data/NRDD-2024/RDD_4class/` |
| Target final | [RDD-indo-v4](../data/RDD-indo-v4/): Roboflow versi 4, 307 gambar, 502 anotasi, 39 label kosong; split valid sebagai test |
| Bahan mentah | `data/archive/`, tetap dipertahankan |
| Ekspor target sebelumnya | `data/_archive/`; nama lama di `data/` hanya alias kompatibilitas |
| Remapping V4 | `runs/rdd_yolov8n_local/indo_v4_remapped/` |

Baca [data/README.md](../data/README.md) untuk mapping kelas dan protokol. Remapped views lama tetap berupa direktori fisik karena notebook lama memakai `shutil.rmtree(REM)`. Alias historis masih writable; jangan menulis run baru ke alias karena dapat menimpa arsip.

## Notebook dan analisis domain

Semua notebook tetap di lokasi dan pada isi awal tugas ini, termasuk perubahan pengguna yang sudah ada sebelumnya. Konfigurasi aktif harus diverifikasi dari run sebenarnya.

| Kebutuhan | Lokasi / status |
|---|---|
| Training komparatif bertahap | `code/03_1_modelling_comparative_local.ipynb`, `03_2_...`, `03_3_...` |
| Training ablasi | `code/04_1_modelling_4class.ipynb` sampai `04_4_modelling_4class.ipynb` |
| Zero-shot V4 | [05_zero_shot_indo_v4.ipynb](../code/05_zero_shot_indo_v4.ipynb); header/agregasi notebook belum diubah |
| Analisis negara | [06_per_country_analysis.ipynb](../code/06_per_country_analysis.ipynb); agregat notebook lama tidak selalu empat kelas bersama |
| Visualisasi domain historis | [07_domain_visualization.ipynb](../code/07_domain_visualization.ipynb), masih menunjuk V2 |
| Bundle V2 | [arsip domain_viz](../runs/_archive/indonesia_v2/domain_viz/), 995 sumber + 308 Indonesia V2; tidak ditimpa |
| Script domain V4 | [domain_analysis_v4.py](../scripts/domain_analysis_v4.py); selesai untuk 995 source + 307 target V4 |
| Hasil domain V4 | [Grafik dan provenance](figures/domain_v4/); data fitur/manifest pada `runs/rdd_yolov8n_local/evaluation/domain_viz_v4/` |
| Rekonstruksi PD/RD | [code/models/README.md](../code/models/README.md); model executable tidak diubah |
| Diagram RD bergaya blok sesuai YAML | [Aset dan panduan](figures/architectures/README.md); PNG pilihan pengguna di `latex/buku-ta-template/gambar/arsitektur_yolo_rd_yaml.png`; SVG/PDF versi awal dipertahankan, belum disisipkan ke naskah |
| Dependensi riset | [requirements_yolov8_local.txt](../code/requirements_yolov8_local.txt) |

Eksekusi V4 selesai pada GPU RTX 3050 dengan 1.302 embedding (256 dimensi). Bundle tersimpan di direktori V4 terpisah; status, hash keluaran dan jumlah domain telah diverifikasi. Grafik UMAP/t-SNE adalah analisis eksploratif, bukan bukti penyebab selisih performa. Untuk run terpisah, pilih `--output` baru; `--resume` hanya untuk bundle yang input dan pengaturannya cocok.

## Naskah

| Peran | Acuan / kompilasi yang sudah ada |
|---|---|
| Buku TA aktif | [Buku revisi, 76 halaman](../latex/buku-ta-template/hasil/Draft_Sidang_Faaris%20Khairrudin.pdf) dan [pratinjau I–III, 40 halaman](../latex/buku-ta-template/hasil/Bab_I-III_Buku_TA.pdf). Jalankan `bash compile.sh` atau `bash compile.sh bab123` dari [folder buku](../latex/buku-ta-template/). Versi bernama Draft_buku_ta, PDF kompresi, dan gabungan pra-sidang 66 halaman tetap merupakan versi sebelum revisi. |
| Buku dengan surat sidang | [PDF gabungan 78 halaman](../latex/buku-ta-template/hasil/Buku_TA_dengan_Surat_Sidang_Faaris_Khairrudin.pdf) memuat kedua halaman surat asli dan buku 76 halaman. [Verifikasi](../latex/buku-ta-template/build/gabungan-surat-sidang/qa/verification.json). |
| Lampiran A–D | [Hlm. 57–65](../latex/buku-ta-template/hasil/Lampiran_TA.pdf) memuat repositori, [metrik per kelas dan evaluasi pada ambang tetap](../latex/buku-ta-template/build/lampiran-final/sources.json), serta lima halaman potret dengan kurva pelatihan enam kelas. [Generator](../scripts/paper/thesis_appendix_training.py), [data grafik](../latex/buku-ta-template/build/lampiran-portrait/curves.json), [cadangan sebelum peringkasan](../latex/buku-ta-template/build/lampiran-ringkas/manifest.json), dan [QA](../latex/buku-ta-template/build/lampiran-ringkas/qa/verification.json). |
| Revisi komparatif Bab I–IV | [Checkpoint terverifikasi](../latex/buku-ta-template/build/revisi-komparatif/manifest.json) termasuk [draft 64 halaman](../latex/buku-ta-template/build/revisi-komparatif/before/latex/buku-ta-template/hasil/Draft_buku_ta.pdf), [perubahan naskah](../latex/buku-ta-template/build/revisi-komparatif/qa/bab-i-iv.diff), dan [QA](../latex/buku-ta-template/build/revisi-komparatif/qa/verification.json). |
| Abstrak TA | [Abstrak Indonesia](../latex/buku-ta-template/Abstrak-Indo.tex) dan [abstract Inggris](../latex/buku-ta-template/Abstract.tex) merangkum deteksi sumber, konfigurasi label, kecepatan, dan generalisasi lintas domain. [PDF hlm. iv–v](../latex/buku-ta-template/hasil/Abstrak_TA.pdf), [cadangan](../latex/buku-ta-template/build/abstrak-konfigurasi/manifest.json), [QA 188 dan 189 kata](../latex/buku-ta-template/build/abstrak-konfigurasi/qa/verification.json). |
| Susunan Bab I | [Bab Pendahuluan](../latex/buku-ta-template/Pendahuluan.tex) mengikuti enam subbab [proposal](proposal.pdf), dengan tujuan, batasan, dan kegiatan disesuaikan dengan eksperimen final. Tabel 1.1 mencatat rencana enam bulan. [Cadangan susunan Bab I](../latex/buku-ta-template/build/bab1-format-proposal/) dan [verifikasi tujuan serta batasan](../latex/buku-ta-template/build/batasan-masalah-bab1/). |
| Penyelarasan Bab I–III | [Proposal acuan](proposal.pdf), [cadangan sumber dan PDF](../latex/buku-ta-template/build/alur-proposal-bab123/before/latex/buku-ta-template/), dan [verifikasi](../latex/buku-ta-template/build/alur-proposal-bab123/qa/verification.json). Revisi memperjelas alur latar belakang, sintesis pustaka, dan hubungan EDA dengan metode. |
| Teori dan metode | §2.2 membahas YOLOv8 dan dua generasi lebih baru. §2.3 membahas dua model khusus kerusakan jalan. §2.4 memuat empat persamaan untuk jumlah sampel efektif, bobot awal, normalisasi, dan BCE. §3.4.2 menjelaskan penerapan dan §3.5 mempertahankan metrik, Persamaan (3.1)–(3.7). |
| Penelitian terkait | §2.6 pada halaman cetak 15–17. Tabel 2.2 membandingkan metode, dataset, kelebihan, dan keterbatasan studi. [Cadangan dan verifikasi](../latex/buku-ta-template/build/penelitian-terkait-format-proposal/). |
| Distribusi anotasi Bab III | [Generator Matplotlib](../scripts/paper/thesis_bab3_distribution.py) menghasilkan Gambar 3.3 untuk [anotasi sumber per pembagian data](../latex/buku-ta-template/gambar/bab3-distribusi-anotasi.pdf) dan Gambar 3.6 untuk [anotasi target per kategori](../latex/buku-ta-template/gambar/bab3-anotasi-target.pdf). Gambar 3.3 dan 3.4 memakai palet lembut dengan angka gelap. [Provenans, cadangan, dan QA](../latex/buku-ta-template/build/revisi-visualisasi-bab3/). |
| Revisi D40 dan EDA | [Generator Matplotlib](../scripts/paper/thesis_bab3_eda.py) untuk distribusi kelas menurut negara (Gambar 3.4) dan luas relatif kotak pada data latih (Gambar 3.5). Empat sitasi baru menunjang label pengecoh dan transfer. Data grafik, arsip, dan QA di `build/revisi-d40-dan-eda/` dalam direktori buku. |
| F1 lubang pada ambang tetap | Bab III §3.6.1 dan Bab IV §4.1.4. [Hasil per kelas dan F1 makro](../latex/buku-ta-template/build/f1-lubang/score-data.json) dihitung dari prediksi uji sumber tersimpan pada confidence ≥0,25 dan IoU ≥0,5. [Pemeriksaan PDF dan preservasi](../latex/buku-ta-template/build/f1-lubang/qa/verification.json). |
| Perbandingan D40 | [Gambar 4.6](../latex/buku-ta-template/gambar/bab4-d40-ambang-tetap.pdf) memperlihatkan TP, FP, dan F1 pada dua konfigurasi. [Data grafik](../latex/buku-ta-template/build/revisi-komparatif/plot-data.json) dari arsip F1 pada ambang tetap. [Pembuat PDF](../latex/buku-ta-template/build/revisi-komparatif/plot_d40.py). |
| Visualisasi Bab IV | `scripts/paper/thesis_bab4_visuals.py`: heatmap, dua bar chart, dan bubble; `scripts/paper/thesis_bab4_domain_visuals.py`: transfer empat kelas dan UMAP dari koordinat V4 yang sudah ada. Dua panel ISRITI mendukung prediksi negara dan perbandingan sumber–target. Bab IV memakai empat tabel dan sebelas gambar. |
| Contoh anotasi uji per negara | [Gambar 4.5](../latex/buku-ta-template/gambar/bab4-anotasi-tiga-negara.pdf) memuat tiga citra berbeda per negara dari data uji sumber dengan anotasi asli dan palet lembut. [Generator Matplotlib](../scripts/paper/thesis_bab4_source_examples.py) menggunakan [statistik citra tersimpan](../latex/buku-ta-template/build/contoh-anotasi-negara/provenance.json). [Cadangan dan QA revisi palet](../latex/buku-ta-template/build/tanpa-titik-koma-dan-warna-anotasi/). |
| Fokus transfer empat kelas | [Grafik AP target](../latex/buku-ta-template/gambar/bab4-ap-target-bar.pdf) memakai D00, D10, D20 dan D40 dari evaluasi bobot enam kelas. Versi sebelumnya, data plot, dan QA di `build/transfer-empat-kelas/` dalam direktori buku. |
| Kesimpulan dan saran | [Bab V](../latex/buku-ta-template/Kesimpulan-dan-Saran.tex) menjawab tiga rumusan masalah pada halaman cetak 53. Arsip dan [pemeriksaan PDF saat penulisan Bab V](../latex/buku-ta-template/build/bab-v-kesimpulan/qa/verification.json) tersedia di `build/bab-v-kesimpulan/`. |
| Sumber modul dan pustaka buku | [Pemetaan sumber](references/module_sources.md) mencatat penambahan terdahulu dari 17 menjadi 28 referensi; QA `build/referensi-modul/qa/verification.json`. Revisi D40 dan EDA menambah empat sitasi sehingga buku penuh kini memuat 32 referensi. |
| Audit istilah teknis Bab I–III | `latex/buku-ta-template/build/terminologi-bab123/changes.json`; salinan sumber/PDF sebelum revisi dan manifest pada folder yang sama; QA terbaru `qa/verification.json` |
| Arsip sebelum revisi alur buku | `latex/buku-ta-template/build/revisi-alur-buku/manifest.json`: pemetaan asal → salinan beserta hash; sumber dan PDF lama dipertahankan; QA revisi di subfolder `qa/` |
| Gambar rancangan arsitektur pada buku | [Opsi B, hlm. 26–27](../latex/buku-ta-template/hasil/Arsitektur_Opsi_B.pdf). Gambar 2.2 menjadi acuan YOLOv8 dan Gambar 3.8 tetap menunjukkan alur deteksi. Gambar 3.9 memakai [YOLOv8-PD](../latex/buku-ta-template/gambar/arsitektur_yolo_pd.png), Gambar 3.10 memakai [YOLO-RD](../latex/buku-ta-template/gambar/arsitektur_yolo_rd.png). Paragraf setelah Gambar 3.10 membandingkan komponen kedua rekonstruksi. [Checkpoint](../latex/buku-ta-template/build/arsitektur-tanpa-tabel/manifest.json) dan [QA](../latex/buku-ta-template/build/arsitektur-tanpa-tabel/qa/verification.json). |
| Source paper | [IEEE-Conference/main.tex](../latex/IEEE-Conference/main.tex); `cd latex/IEEE-Conference && bash compile.sh` |
| FPS final buku, lima putaran di RTX 4070 SUPER | `code/08_fps_benchmark.ipynb`; hasil di `code/fps_benchmark/results/` (berkas RTX 3050 hanya pembanding, tidak dipakai di buku); bobot di `code/fps_benchmark/weights/`; branch GitHub `fps-benchmark` |
| Validasi ulang hasil buku (untuk demo sidang) | `code/09_validasi_hasil.ipynb`; pilih `MODEL` dan `PENGUJIAN` di sel konfigurasi. Mencakup uji sumber, per negara, latih empat kelas, dan Kabupaten Bandung. Keluaran di `runs/validasi_ulang/` |
| Uji tambahan bobot empat kelas pada Kabupaten Bandung (tidak masuk buku) | `code/10_bandung_bobot_4kelas.py`; hasil di `runs/validasi_ulang/bandung_bobot_4kelas/` |
| Camera-ready ISRITI bernama penulis, belum memuat revisi reviewer dan belum diunggah | [ISRITI_Camera_Ready.pdf](../latex/ISRITI-submission/hasil/ISRITI_Camera_Ready.pdf); source `latex/ISRITI-submission/camera-ready.tex`, kompilasi `bash compile-camera-ready.sh`; cadangan di `latex/ISRITI-submission/build/camera-ready/backup-2026-12-30/` |
| Catatan camera-ready ISRITI, FPS belum diperbarui | [CATATAN-CAMERA-READY.md](../latex/ISRITI-submission/CATATAN-CAMERA-READY.md) |
| Submission ISRITI | [README](../latex/ISRITI-submission/README.md); `cd latex/ISRITI-submission && bash compile-review-revised.sh` |
| PDF submission aktif | [ISRITI_Review_Anonymous_Layout_Revised.pdf](../latex/ISRITI-submission/hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf), enam halaman; snapshot dipertahankan |
| Draft arsitektur minimal, belum diunggah | [ISRITI_Review_Anonymous_Architecture_Draft.pdf](../latex/ISRITI-submission/hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf), enam halaman; source `latex/ISRITI-submission/review-architecture.tex`, kompilasi `bash compile-review-architecture.sh`; dua kalimat di paragraf pembuka III.B, gambar dua kolom di bawah halaman 2, Tabel I di bawah halaman 3; caption ringkas dan DOI sumber pada referensi [7] |
| Draft arsitektur dengan label domain "Indonesia", belum diunggah | [ISRITI_Architecture_Draft_Label_Indonesia.pdf](../latex/ISRITI-submission/hasil/ISRITI_Architecture_Draft_Label_Indonesia.pdf); arsip gambar lama dan manifest di `latex/ISRITI-submission/build/label-domain-indonesia/` |
| Posisi Tabel II/III/IV draft ISRITI | [Pemeriksaan PDF](../latex/ISRITI-submission/check-table-layout.py), otomatis saat kompilasi; Tabel II setelah pengantar IV.B halaman 4, III di IV.C halaman 4, IV di IV.D halaman 5, dibatasi per subbagian; [laporan](../latex/ISRITI-submission/build/architecture-draft/table-layout.json) |
| Draft arsitektur dibatalkan | [Manifest arsip](../latex/ISRITI-submission/build/archived-architecture-discussion-2026-11-13/manifest.json); jangan dipulihkan dari petunjuk lama |
| Proposal/naskah terdahulu | [skripsi-telkom/](../latex/skripsi-telkom/) dan [PROPOSAL_TA.md](../latex/PROPOSAL_TA.md) |
| Slide sidang aktif (Canva, 27 Des 2026) | [Salinan kerja](https://www.canva.com/d/D3cSUNVlJmoHsuD), 42 halaman: 33 utama, 9 lampiran; [gambar buku yang dipakai](../outputs/sidang-uji-coba/gambar-buku/) |
| Slide sidang v4 (26 Des 2026, urutan lama) | [PPTX](../outputs/sidang-uji-coba/Sidang-TA-Faaris-Khairrudin-v4.pptx) dan [PDF](../outputs/sidang-uji-coba/Sidang-TA-Faaris-Khairrudin-v4.pdf); 21 slide utama, 13 lampiran; desain dari ekspor Canva 25 Des, FPS lima putaran. v1–v3 versi lama |
| Script lisan sidang | [SCRIPT-SIDANG.md](../outputs/sidang-uji-coba/SCRIPT-SIDANG.md); naskah, kata kunci dan teks slide yang diusulkan. [Chart slide EDA dan pembuatnya](../outputs/sidang-uji-coba/aset-eda/) |
| Referensi | `latex/refference/` dan [hasil riset pustaka](../outputs/yolo-road-damage-references.md) |

Snapshot submission dan source dasar dipertahankan. Draft arsitektur minimal dibuat dan dikompilasi sebagai salinan terpisah atas arahan pengguna. Buku TA dikompilasi ulang setelah revisi editorial Bab I–IV; sumber paper dan pilihan eksperimen tidak berubah. Folder build memuat snapshot dan bukti QA selain intermediates; jangan dibersihkan menyeluruh.

## Kontinuitas dan preservasi

- [Manifest arsip](archive/MANIFEST.json) mencatat 80 pemindahan awal, relokasi Markdown, serta pembaruan isi yang diotorisasi berikutnya.
- Versi sebelum pembaruan isi disimpan di [archive/content-before-update/](archive/content-before-update/). Ringkasan lama dan log [progress/](progress/) tetap sebagai sejarah.
- Kontinuitas berikutnya memakai STATE/MEMORY, tanpa log sesi bertanggal baru.
- Portfolio adalah [repo terpisah](https://github.com/FaarisKhairrudin/road-damage-detection); pembaruan ini hanya untuk repo TA.
