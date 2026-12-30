# Status proyek TA

## Tujuan besar
Menyelesaikan penelitian dan buku Tugas Akhir program Data Science Telkom
University sebagai bagian dari persyaratan kelulusan. Pertahankan tujuan ini
lintas sesi; pekerjaan satu sesi adalah bagian dari tujuan tersebut.

## Tahap sekarang
- Pengguna mengonfirmasi paper ISRITI 2027 diterima dengan revisi dari tiga reviewer.
  Tahap perencanaan camera-ready. Belum ada konfirmasi publikasi atau unggah final.
- Fokus buku TA di `latex/buku-ta-template/` sesuai arahan pembimbing dan pedoman.
- Judul di `metadata.tex` dan tanda tangan orisinalitas 10 Desember 2026 disetujui pengguna.
  QA di `build/judul-buku-ta/` dan `build/tanda-tangan-orisinalitas/`.
- Bab I memakai enam subbab sesuai `docs/proposal.pdf`. Rumusan, tujuan, dan
  kegiatan mengikuti eksperimen final. Tabel 1.1 mencatat rencana enam bulan.
  Cakupan §1.4 dipulihkan. Cadangan dan QA di `build/batasan-masalah-bab1/`.
- Naskah aktif (76 hlm., FPS baru) ada di `latex/buku-ta-template/hasil/Draft_Sidang_Faaris Khairrudin.pdf`, identik dengan `build/main.pdf`. Nama `Template_Buku_TA_FIF.pdf` di `hasil/` sudah tidak ada; `compile.sh` akan membuatnya lagi.
  Opsi B tanpa tabel §3.3.1 di `hasil/Arsitektur_Opsi_B.pdf` (hlm. 26–27), checkpoint dan QA di `build/arsitektur-tanpa-tabel/`.
  Pratinjau ada di `hasil/Bab_I-III_Buku_TA.pdf`. Checkpoint 129 berkas dengan SHA-256
  dan pemetaan asal → salinan di `build/revisi-komparatif/manifest.json`.
- Slide sidang 28 Des 2026: versi kerja ada di Canva `DAHe033bxyU` (42 halaman per 27 Desember): 33 utama termasuk penutup, lampiran 34–38, cadangan tanya jawab 39–41 (penutup saluran, India, bobot empat kelas di Bandung), dan slide alur versi lama di 42 (menunggu keputusan pengguna). Desain asli `DAHdv_SMqRU` tidak diubah dan masih memuat FPS lama.
  Pengguna menyatakan tidak ada batas waktu dan meminta semua gambar Bab II–IV masuk, memakai berkas gambar buku. Salinannya di `outputs/sidang-uji-coba/gambar-buku/`. Kurva Lampiran D tidak dimasukkan. Slide baru: 8, 9, 11, 12. Slide 10 dan 15 kini memakai gambar buku. Urutan 7 kelas, 8 sebaran. Pengguna akan mengedit sendiri, jadi baca deck terbaru sebelum mengubahnya; nomor halaman diketik manual.
  Script `outputs/sidang-uji-coba/SCRIPT-SIDANG.md` masih 22 slide dengan nomor lama (13:05, belum diuji timer); isi slide 2–8 sudah dibahas. Istilah "pengecoh" baru dikenalkan di slide 7. "Alokasi waktu" di catatan pembicara juga masih lama. PPTX v4 masih urutan lama.
- Paket sidang 78 halaman (surat 2 hlm. dan buku 76 hlm.) di `hasil/Buku_TA_dengan_Surat_Sidang_Faaris_Khairrudin.pdf`.
- Draft_buku_ta, PDF kompresi, dan paket pra-sidang 66 halaman tetap versi lama.
- Abstrak hlm. iv–v direvisi (188/189 kata). Lihat `hasil/Abstrak_TA.pdf` dan `build/abstrak-konfigurasi/qa/`.
- Bab II §2.4 memuat empat persamaan class weighting dan BCE. Metrik di §3.5. Tabel 2.2 di §2.6.
- Bab III §3.1.1 membahas pemilihan dan anotasi bingkai dengan kategori RDD.
  §3.4.2 menjelaskan penerapan bobot dan pemilihan model pada validasi sumber.

## Progres penting
- Riwayat arsip ada di `docs/REORGANIZATION.md` dan `docs/archive/MANIFEST.json`.
- Domain V4 eksploratif memakai 995 citra sumber dan 307 target (1.302 × 256).
- Lihat `docs/RESULTS_TABLE.md` dan `docs/draft-analisis-rapih.md` untuk hasil akhir.
- Kedua PDF ISRITI cocok dengan hash peta artefak. Pengguna menunjuk draft arsitektur,
  catatan unggah menyebut Layout Revised. Versi di EDAS belum diverifikasi langsung.
- Diagram RD dan pemetaan aset tercantum di INDEX dan MEMORY.
- Bab IV memiliki empat tabel dan dua belas gambar. Tabel 4.3 memuat AP D40 dan
  hitungan kotak pada pengecoh. Gambar 4.6 menyajikan TP, FP, F1 D40 dari arsip
  pada ambang tetap. Gambar 4.7 membahas efisiensi. Gambar 4.8–4.9 membandingkan
  transfer empat kelas dengan bobot enam kelas. Gambar 4.11 adalah UMAP V4.
- §4.4 mencatat kemiripan adegan latih dan uji India. Dampak pada AP belum diukur.
- Lampiran A–D hlm. 57–65 di `hasil/Lampiran_TA.pdf`. Lampiran D memakai lima halaman potret. Teks hlm. 57 dan 59 diringkas. QA di `build/lampiran-ringkas/qa/`.

## Pekerjaan tersisa dan hal yang perlu dipantau
- Anotasi India belum diverifikasi secara independen.
- Review ISRITI mencakup kebaruan, reproduksi, seed, transfer bobot, pergeseran domain,
  metrik per kelas, ablasi, pembanding, istilah dan sitasi. Pertahankan kedua PDF.
- Kurva PD empat kelas `results.csv` belum ditemukan. Jangan mengganti dengan run lain.
- Notebook 07 memiliki perubahan lokal yang sudah ada sebelumnya; pertahankan.

## Acuan dan pemeriksaan
- Mulai dari `docs/INDEX.md`, `.agents/MEMORY.md` dan `docs/FINAL_ARTIFACTS.json`.
- Pedoman penulisan: `latex/buku-ta-template/PEDOMAN-PENULISAN.md`.
- Detail diagram, aset terlindungi dan QA paper ada di INDEX dan MEMORY.
- Buku 76 halaman PDF. Nomor cetak Bab I 1–7, II 8–17, III 18–34, IV 35–52, V 53–54.
  Pratinjau I–III 40 halaman. Kompilasi kedua PDF berhasil, tanpa referensi tak
  terdefinisi atau kotak meluber. Pustaka penuh 32 sitasi, pratinjau 29.
- QA dan perbandingan teks di `latex/buku-ta-template/build/revisi-komparatif/qa/`.
  Gambar 4.6 cocok dengan 30 nilai arsip. QA caption satu baris di `build/caption-d40/qa/`.

## Tindakan berikutnya
Versi ISRITI bernama penulis dibuat 30 Desember: `latex/ISRITI-submission/camera-ready.tex` → `hasil/ISRITI_Camera_Ready.pdf` (enam halaman, `compile-camera-ready.sh`, perlu `pypdf`). Basisnya draft arsitektur; teks hanya berbeda di blok penulis, posisi Tabel III dan judul IV.C disesuaikan. Cadangan dan hash di `build/camera-ready/backup-2026-12-30/`. Revisi reviewer dan koreksi FPS belum masuk; tunggu persetujuan lingkup, termasuk pelaporan hasil bobot 4 kelas di Bandung. Belum diunggah.
Sidang Senin 28 Desember 2026. Review simulasi penguji (Opus 5.6, GPT-6.3 Astra) selesai 25 Desember; naskah belum diubah, menunggu persetujuan pengguna.
Terverifikasi: RD 4 kelas anomali setelah resume epoch 186 (mAP validasi jadi 0 mulai epoch 209; terbaik pra-resume 0,31656 di epoch 184, terpilih 0,31797 di 186).
Overlap pengecoh dari `predictions.json` berbeda dari Tabel 4.3 (6→4: 8n 2→3, 12n 1→4, 26n 0→3, PD 1→4, RD 4→2). Dihitung ulang 26 Desember, hasilnya sama dan semuanya D70. Tabel 4.3 memakai CSV `fp_overlap_6cls_vs_4cls_test.csv`, sedangkan Gambar 4.6 memakai `predictions.json`. Slide 13 mengikuti Tabel 4.3; slide dan buku belum diubah.
FPS YOLOv8n tidak stabil (inferensi 2,0 ms validasi, 3,7 ms uji). Pengukuran ulang belum dijalankan.
Label "Indonesia V4" di panel domain (Gambar 4.10 buku dan ISRITI) menjadi "Indonesia" pada 25 Desember. Buku terbaru `hasil/Template_Buku_TA_FIF.pdf`; `Submit_TA_Faaris.pdf` dan paket sidang masih label lama. Arsip di `build/label-domain-indonesia/` masing-masing.
Kalimat klaim rancangan di akhir §4.3.3 (hlm. 52) dilunakkan pada 25 Desember atas pilihan pengguna; cadangan di `latex/buku-ta-template/build/klaim-rancangan/before/`. Revisi krusial lain (FPS, catatan RD 4 kelas, revisi anotasi) belum dikerjakan.
Notebook `code/08_fps_benchmark.ipynb` dan lima bobot enam kelas dipush ke branch `fps-benchmark` pada 25 Desember. Uji satu putaran di RTX 3050 lulus dan mAP cocok dengan buku; peringkatnya 26n > 8n > PD > 12n > RD, berbeda dari Tabel 4.4. Menunggu hasil RTX 4070 SUPER sebelum mengubah angka buku.
Hasil FPS RTX 4070 SUPER diterima 25 Desember (5 putaran, batch 16, lingkungan sama dengan Tabel 3.2, mAP cocok), rata-rata ± SD: 26n 629,3 ± 18,5; 8n 479,9 ± 29,4; PD 440,1 ± 5,9; 12n 409,2 ± 7,4; RD 256,9 ± 3,6. Peringkat sama pada kelima putaran. Klaim "PD tercepat" di buku dan ISRITI tidak didukung lagi. Data di `code/fps_benchmark/results/`. Buku sudah diperbarui (abstrak, §3.5.4, §4.2, hlm. 52, §4.4, Bab V); cadangan di `latex/buku-ta-template/build/fps-lima-putaran/before/`. ISRITI ditunda, lihat `latex/ISRITI-submission/CATATAN-CAMERA-READY.md`. `Abstrak_TA.pdf`, `Submit_TA_Faaris.pdf` dan paket sidang masih versi lama.
Notebook demo `code/09_validasi_hasil.ipynb` dibuat 26 Desember. Uji penuh di RTX 3050 (Ultralytics 8.4.115): 40 dari 40 nilai mAP/AP cocok dengan buku, selisih terbesar 0,0007, sekitar 3 menit. Hitungan tumpang tindih pengecoh dan FPS tidak termasuk. Belum di-commit.
Uji tambahan 27 Desember, tidak masuk buku atas pilihan pengguna: bobot 4 kelas pada 307 citra Bandung (`code/10_bandung_bobot_4kelas.py`, hasil di `runs/validasi_ulang/bandung_bobot_4kelas/`). mAP@0,5 4 kelas vs 6 kelas: 8n 0,346/0,303; 12n 0,337/0,413; 26n 0,306/0,301; PD 0,355/0,342; RD 0,332/0,359. Kontrol 6 kelas cocok dengan buku. Dengan bobot 4 kelas, YOLOv12n turun ke peringkat 3 dan PD tertinggi; keunggulan YOLOv12n hanya berlaku untuk bobot 6 kelas (satu seed). Jangan lagi menjawab "belum diuji".
Tabel 4.4: nilai terbaik (baris YOLO26n) ditebalkan 27 Desember; `Draft_Sidang_Faaris Khairrudin.pdf` dirender ulang, hanya hlm. 44 berubah. Cadangan di `latex/buku-ta-template/build/tabel44-bold/before/`.
Contoh salah prediksi untuk slide lampiran dibuat 27 Desember di `outputs/sidang-uji-coba/contoh-salah-prediksi/` (`slide-lengkap.png`, `gambar-saja.png`, `buat_gambar.py`), dipasang di Canva sebagai slide 39–40. Hitung ulang dengan metode `scripts/fp_overlap_table.py` cocok persis dengan Tabel 4.3 untuk 10 bobot: 23 kotak (11 enam kelas, 12 empat kelas), semuanya D70, di enam foto. Perbedaan yang tercatat sebelumnya hanya muncul jika memakai `predictions.json`. Contoh India: `india-1..3.png`, `india-slide-lengkap.png` (YOLOv12n enam kelas). Hitungan baru, tidak ada di buku: YOLOv12n melewatkan 157 dari 233 anotasi India pada conf 0,25/IoU 0,5; kelima model 150–158.
Contoh prediksi YOLO-RD enam kelas 3x3 (China, Jepang, India) dibuat 27 Desember di `outputs/sidang-uji-coba/contoh-prediksi-yolo-rd/` (`yolo-rd-3x3.png`, `prediksi.py`, `buat_gambar.py`), conf 0,25/IoU NMS 0,6. Foto dipilih dari yang semua prediksinya cocok dengan anotasi (IoU 0,5): 112/180 China, 197/705 Jepang, 22/110 India. Versi per negara (9 foto lain, tidak mengulang) untuk lampiran PPT: `lampiran-{china,jepang,india}-3x3.png`. Versi per negara dipasang di Canva `DAHe033bxyU` sebagai slide 43–45 (judul dan gambar saja, tanpa nomor halaman). Gambar 3x3 gabungan belum dipasang. Belum di-commit.
