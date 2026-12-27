# ISRITI — salinan revisi penempatan gambar dan tabel

## Permintaan dan batas perubahan

Pengguna menyetujui revisi: "yaudah coba buatin yang versi bener, bedain sama pdf yang udah dikumpul". Saat pekerjaan berjalan, pengguna menunjukkan susunan judul Materials and Methods, kalimat pengantar, lalu Fig. 1 dan caption secara langsung, serta bertanya "kenapa gabisa gini ya". Contoh ini diperlakukan sebagai arahan penempatan Fig. 1 dalam salinan revisi yang sedang dikerjakan.

PDF yang sudah diunggah pengguna ke EDAS adalah `latex/ISRITI-submission/hasil/ISRITI_Review_Anonymous.pdf`, SHA-256 `73ec38b3aed61e8ae92de54750974288aa10230d253537f111373825ea5af136`. File tersebut tidak ditimpa. `main.tex`, kedua script lama, PDF dengan identitas, semua file pendukung dan folder IEEE asal juga dipertahankan.

Deliverable baru: `latex/ISRITI-submission/hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf`. Agen hanya menyiapkan file lokal; pengguna memutuskan pemakaian dan melakukan upload sendiri.

## Implementasi akhir

Script baru `compile-review-revised.sh` membaca `main.tex` dan menghasilkan source turunan `build/review-revised.tex` pada setiap kompilasi. Anonimisasi sama dengan versi yang sudah diunggah: blok Anonymous Authors, metadata author kosong, dan tanpa pemakaian hyperref agar bookmark serta link aktif tidak dihasilkan.

Perbedaan terhadap source anonim awal hanya:

1. Package `stfloats` untuk mendukung tabel dua kolom pada bagian bawah halaman.
2. Fig. 1 menggunakan `[H]` agar langsung setelah kalimat pengantar, sebelum subbagian Source and Target Data, sesuai contoh pengguna.
3. Table I menggunakan `[!b]` pada `table*` agar muncul pada halaman 3 yang sama dengan pembahasannya, tidak lagi menumpuk bersama ketiga tabel lain di halaman 4.
4. Table IV menggunakan `[!b]` agar muncul setelah rujukan dan pembahasan utama Zero-Shot Transfer di kolom kanan halaman 4.

Pilihan `[H]` pada Fig. 1 merupakan pengecualian lokal sesuai contoh pengguna. Template konferensi secara umum menyarankan atas/bawah kolom dan menghindari posisi tengah kolom; karena itu pilihan ini tidak diklaim sebagai penempatan atas/bawah atau kewajiban IEEE. Gambar/tabel lain tetap menggunakan float atas/bawah. Tidak ada pemaksaan page break, penambahan ruang negatif, perubahan margin, pengecilan font, atau perubahan ukuran gambar.

Seluruh source setelah `\maketitle` identik dengan source anonim awal jika opsi penempatan float diabaikan. Tidak ada perubahan teks ilmiah, angka, isi/desain tabel, caption, gambar, sakelar analisis, maupun referensi.

## Percobaan penempatan dan solusi

- Percobaan awal menambahkan `flafter` kemudian `stfloats` serta memindahkan Table I ke bawah halaman. Table I berhasil berada di halaman 3, tetapi Fig. 1 tetap naik sebelum bagian metodologi. Pemeriksaan source package menunjukkan kedua package mengganti `\@addtocurcol`, sehingga pemuatan `stfloats` sesudah `flafter` menimpa perilaku yang diharapkan. Tidak dilakukan patch internal package.
- `flafter` dilepas; percobaan Fig. 1 `[!b]` berhasil menempatkan diagram setelah rujukan di bawah kolom kiri halaman 2. Versi ini disimpan di `build/review-revised/variant-03-bottom-workflow.{tex,pdf}` sebagai pembanding lokal.
- Setelah Table I dipindah, Table IV sempat naik ke atas pembahasan utama zero-shot dalam kolom yang sama. Opsi `[!b]` pada Table IV mengembalikannya ke bawah pembahasan pada halaman 4. Pembukaan bagian Visual Error Examples masih dapat mendahului Table IV di atas halaman; ini adalah float bawah kolom, bukan penempatan persis di dalam paragraf.
- Arahan gambar terbaru dari pengguna diterapkan dengan `[H]` hanya untuk Fig. 1. Susunan hasil halaman 2 adalah Materials and Methods, kalimat pengantar Fig. 1, diagram, caption, lalu Source and Target Data. Diagram tidak lagi mendahului sisa Related Work.

## Posisi hasil akhir

| Objek | Posisi akhir | Hubungan terhadap pembahasan |
| --- | --- | --- |
| Fig. 1 | Halaman 2, kiri, langsung setelah kalimat pengantar | Setelah judul metode dan rujukan pertama; sebelum subbagian data |
| Fig. 2 | Halaman 3, kanan, di atas Table I pada kelompok float bawah | Setelah rujukan dalam Country-Labeled Source Subsets di halaman yang sama |
| Fig. 3 | Halaman 4, kiri di bawah Table II | Setelah rujukan halaman 3; lebih tinggi pada halaman 4 dibanding versi terunggah, masih pada kelanjutan pembahasan country/source-target |
| Fig. 4 | Halaman 5, kiri atas | Setelah rujukan serta pembukaan Visual Error Examples di halaman 4 |
| Table I | Halaman 3, bawah melintasi dua kolom | Pada halaman yang sama dengan pembahasan Source-Domain Detection |
| Table II | Halaman 4, kiri atas | Setelah pembahasan/rujukan country pada halaman 3; tetap ada perpindahan satu halaman |
| Table III | Halaman 4, kanan atas | Setelah rujukan di bawah kolom kiri halaman 4 dalam urutan baca dua kolom |
| Table IV | Halaman 4, kanan bawah | Setelah pembahasan utama zero-shot di kolom yang sama |

Pemisahan satu halaman untuk beberapa float tetap ada dan tidak diperlakukan sebagai error otomatis. Tidak diklaim semua gambar/tabel menempel pada paragraf pembahasannya. Referensi halaman 6 tetap mengalir ke bawah kolom kiri sesuai preferensi pengguna.

## Pemeriksaan akhir

- Kompilasi `bash compile-review-revised.sh` berhasil; log final tanpa warning, overfull/underfull box, undefined citation/reference atau error.
- Semua 6 halaman A4, 595.276 × 841.89 pt; seluruh 14 font tertanam.
- Metadata author kosong, nol bookmark, nol annotation/link, tidak ada metadata XMP maupun lampiran.
- Blok identitas author, afiliasi dan email tidak ada pada PDF. Nama bibliografis pada referensi karya terdahulu dipertahankan.
- Source ilmiah identik setelah tiga opsi penempatan float diabaikan. Inventaris karakter seluruh PDF sama dengan PDF terunggah setelah normalisasi whitespace, ligatur dan hyphen pemenggalan baris. Pemeriksaan source menjadi bukti utama pelestarian isi.
- Bibliography `.bbl` identik byte demi byte dan memuat 20 entri.
- SHA-256 59 file yang dicatat sebelum revisi tetap cocok, termasuk PDF terunggah dan PDF dengan identitas; seluruh 251 file pada folder IEEE asal tetap cocok dengan snapshot awal.
- Keenam halaman final dirender pada 150 dpi dan diperiksa visual. Tidak ada clipping, tumpang tindih baru, header/footer/nomor halaman atau objek keluar margin baru.
- `bash -n` script baru lolos. README dan INDEX menjelaskan file terunggah serta file revisi secara terpisah.

Bukti di folder submission: `build/review-revised-verification.json`, `build/review-revised-baseline-sha256.json`, `build/review-revised-vs-submitted-source.diff`, `build/review-revised-source.diff`, `build/review-revised-compile.log`, `build/review-revised-fonts.txt`, dan `build/render-review-revised/page-1.png` sampai `page-6.png`.

Pemeriksaan ini bersifat lokal; tidak diklaim bahwa revisi baru sudah diunggah/lolos pemeriksaan EDAS, disertifikasi IEEE PDF eXpress, atau memperoleh nilai similarity tertentu.
