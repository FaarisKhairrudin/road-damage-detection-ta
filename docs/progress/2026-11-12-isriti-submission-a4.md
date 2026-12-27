# Salinan submission ISRITI A4 — 12 November 2026

> Catatan ini merekam penyalinan A4 tahap awal. Pengguna kemudian menyetujui penyesuaian tampilan tabel mengikuti contoh konferensi; keadaan format terkini dan pemeriksaannya dicatat di `2026-11-12-isriti-conference-format-audit.md`.

## Permintaan dan izin

Pengguna mengizinkan pembuatan salinan khusus submission dan menegaskan bahwa isi paper tidak boleh berubah: "yaudah coba buatin copyan untuk submission nya, pastikan gaada ngubah isi nya ya bro". Persetujuan ini mencakup salinan mandiri, penyesuaian ukuran kertas ke A4, kompilasi dan pemeriksaan lokal. Tidak ada submission, unggahan, pembayaran, atau komunikasi ke layanan eksternal.

## Masalah dan hasil pembandingan template

- Source asal: `latex/IEEE-Conference/main.tex`; PDF asal terbaru: `latex/IEEE-Conference/hasil/IEEE_Faaris Khairrudin.pdf` (30 Oktober 2026).
- PDF asal berukuran Letter, 612 × 792 pt, dengan 6 halaman. Ketentuan konferensi yang diberikan pengguna meminta A4 dan tanpa nomor halaman, header, atau footer.
- Situs resmi: https://isriti.utdi.ac.id/. Tautan "latex template" pada bagian Submission menuju https://isriti.utdi.ac.id/template/conference-latex-template_IEEE.zip.
- Paket LaTeX resmi berisi `IEEEtran.cls`, `conference_101719.tex`, `IEEEtran_HOWTO.pdf`, `conference_101719.pdf`, dan `fig1.png`. Kelasnya sama dengan kelas lokal setelah normalisasi CRLF/LF. Source contoh dan PDF contoh paket tersebut masih default Letter; A4 perlu dinyatakan eksplisit.
- File Word yang diberikan pengguna cocok byte demi byte dengan https://isriti.utdi.ac.id/template/Conference-template-A4-IEEE.doc. SHA-256 keduanya: `df0808aa38353a8f9c9601f6b7b4a74c3b577d40c3ba051ef6b9e835b06e5794`.
- Detail margin dan jarak kolom versi Word dan LaTeX tidak identik. Penyesuaian ini mengikuti varian LaTeX resmi dengan opsi A4, tanpa mengubah kelas atau meniru margin Word secara manual.

## Solusi diterapkan

Folder mandiri `latex/ISRITI-submission/` berisi `main.tex`, `references.bib`, `IEEEabrv.bib`, `IEEEtran.cls`, `IEEEtran.bst`, `supplementary-zero-shot.tex`, dan seluruh isi `gambar/` yang disalin dari folder asal. Tidak memakai symlink atau hardlink ke source/gambar asal.

Satu-satunya perubahan pada source naskah utama:

```diff
-\documentclass[conference]{IEEEtran}
+\documentclass[conference,a4paper]{IEEEtran}
```

Semua identitas penulis, teks, angka, tabel, sitasi, gambar, sakelar analisis, metadata PDF, dan pengaturan float dipertahankan. Source suplemen disalin tanpa perubahan, tetapi tidak dikompilasi oleh script paper utama.

`compile.sh` khusus salinan bekerja relatif terhadap foldernya sendiri, menyimpan hasil sementara di `build/` dan PDF utama di `hasil/ISRITI_Submission_A4.pdf`. `README.md` menjelaskan tujuan salinan, satu perubahan format, cara kompilasi, acuan template, dan batas pemeriksaan lokal. `docs/INDEX.md` ditambah rute ke folder, script, PDF, dan catatan ini.

## Verifikasi pelestarian isi

- Sebelum penyalinan, SHA-256 seluruh 251 file folder asal direkam di `latex/ISRITI-submission/build/original-directory-sha256.json` untuk memastikan tidak ada file asal yang berubah.
- Pada penyalinan, 54 file pendukung diperiksa identik byte demi byte, termasuk semua gambar, kedua `.bib`, kelas, bibliography style, dan source suplemen.
- `main.tex` salinan harus identik byte demi byte dengan source asal setelah opsi `a4paper` dikembalikan; diff hanya satu baris disimpan di `build/source-only-change.diff`.

## Hasil kompilasi dan pemeriksaan PDF

- `bash compile.sh` berhasil melalui `latexmk`, BibTeX, dan pengulangan pdfLaTeX yang diperlukan. PDF final berada di `latex/ISRITI-submission/hasil/ISRITI_Submission_A4.pdf`.
- Tetap 6 halaman; setiap MediaBox berukuran 595.276 × 841.89 pt, setara A4 210 × 297 mm.
- Teks hasil ekstraksi `pypdf` identik persis pada masing-masing keenam halaman dibandingkan PDF asal terbaru, bukan hanya jumlah kata atau angka.
- Hasil BibTeX `build/main.bbl` identik byte demi byte dengan hasil kompilasi asal; tetap 20 entri bibliography. Judul dan author metadata PDF juga sama.
- Seluruh 15 font PDF tertanam. Log final tidak mengandung warning, undefined reference/citation, overfull/underfull box, atau error. Peringatan sitasi pada pass pertama terselesaikan setelah BibTeX dan pass lanjutan.
- SHA-256 ulang seluruh 251 file pada folder `IEEE-Conference/` cocok dengan snapshot sebelum pekerjaan. Semua 54 file pendukung salinan tetap identik dan merupakan file mandiri, bukan symlink/hardlink.
- PDF dirender pada 150 dpi ke `build/render/page-1.png` sampai `page-6.png`; seluruh halaman diperiksa visual. Tidak ditemukan objek terpotong atau bertumpuk, nomor halaman, header, atau footer. Penempatan gambar/tabel dan halaman akhir bibliography mengikuti source asal; tidak ada penyeimbangan ulang kolom atau perubahan gambar.
- Pemeriksaan tambahan zona tepi atas/bawah dengan `pdfplumber` tidak menemukan teks header/footer. Pemeriksaan ini mendukung inspeksi visual dan tidak diklaim sebagai sertifikasi format EDAS.
- `bash -n compile.sh` dan `git diff --check` lolos. Perubahan pengguna yang sudah ada pada `docs/INDEX.md` dan file lain dipertahankan.

Laporan pemeriksaan tahap awal diarsipkan di `latex/ISRITI-submission/build/before-conference-table-format/verification.json`; diff tahap awal: `build/source-only-change.diff`. Laporan dan daftar font terkini mengikuti catatan pemeriksaan format lanjutan.

## Batas pemeriksaan

Pekerjaan ini hanya menyalin dan menyesuaikan ukuran kertas. Tidak mengaudit ulang validitas ilmiah, angka eksperimen, metadata author, atau semua ketentuan administratif konferensi. Identitas penulis dipertahankan sesuai source asal; ketentuan anonimisasi mengikuti instruksi track EDAS. PDF belum diproses melalui IEEE PDF eXpress dan belum diunggah ke EDAS.
