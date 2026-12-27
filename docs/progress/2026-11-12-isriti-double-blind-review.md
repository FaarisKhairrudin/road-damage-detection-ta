# ISRITI — perbaikan PDF review double-blind

## Masalah dan persetujuan

Pengguna melakukan upload sendiri ke EDAS untuk paper #1571383505. Screenshot hasil upload memperlihatkan error merah `authormeta: Upload failed: Doubleblind conference, but author name 'Kosala' is in PDF meta data`. EDAS juga memberi peringatan `authorname` karena dua nama author terlihat di halaman pertama, `bookmarks`, `links`, dan `notcertified`.

Pemeriksaan sebelumnya memastikan ukuran A4 dan layout IEEE, tetapi melewatkan persyaratan anonimitas yang diterapkan pada konfigurasi review EDAS. Status kesiapan upload sebelumnya karena itu belum lengkap. Panduan resmi EDAS menjelaskan bahwa konferensi double-blind meminta nama author tidak dicantumkan pada naskah: https://www.edas.info/doc/authors.html. Instruksi konferensi yang diberikan pengguna menyatakan IEEE PDF eXpress untuk final/camera-ready; sertifikasi ini tidak dipalsukan atau diklaim dalam perbaikan lokal.

Setelah penjelasan masalah dan usulan salinan anonim, pengguna menyetujui: "ya buatin yang sesuai format dong". Otorisasi mencakup salinan review anonim, penghapusan metadata identitas, bookmark dan tautan klik. Agen tidak mengoperasikan EDAS atau mengunggah file.

## Solusi yang diterapkan

- Menambah `latex/ISRITI-submission/compile-review.sh` yang membaca `main.tex` terkini dan menghasilkan source turunan `build/review-anonymous.tex` pada setiap kompilasi; tidak menduplikasi source ilmiah yang perlu disunting terpisah.
- Mengganti hanya blok nama, afiliasi dan email dengan blok IEEE `Anonymous Authors` pada source turunan.
- Menghapus pemakaian `hyperref` pada source turunan agar bookmark dan annotation/link PDF tidak dihasilkan. Package `url` tetap digunakan sehingga teks URL bibliography tetap terbaca.
- Mengganti `hypersetup` dengan metadata PDF yang mempertahankan judul dan mengosongkan `/Author`.
- Mempertahankan seluruh source setelah `\maketitle` byte demi byte, termasuk abstrak, keenam keyword, tabel, angka, caption, gambar, sitasi dan bibliography.
- Mengisolasi intermediates di `build/review-anonymous/` dan menyimpan deliverable di `hasil/ISRITI_Review_Anonymous.pdf`.
- Mempertahankan `main.tex`, `compile.sh`, PDF dengan identitas, serta semua file pendukung dan folder IEEE asal.

Dua referensi karya terdahulu mencantumkan `G. Kosala`. Referensi ini tetap dipertahankan sebagai entri bibliography yang disitasi dalam sudut pandang pihak ketiga, bukan sebagai pernyataan identitas author naskah. Tidak ada penggantian nama pada daftar pustaka atau penghapusan sitasi untuk mengelabui pemeriksaan. Daftar author pada record EDAS tetap berisi kedua author yang sebenarnya.

Penghapusan blok afiliasi mengurangi tinggi header dan menggeser aliran teks/float secara normal, tanpa perubahan isi. Referensi pada halaman terakhir tetap mengisi kolom kiri dahulu sesuai preferensi pengguna; tidak ada penyeimbangan manual baru.

## Verifikasi

| Pemeriksaan | Hasil |
| --- | --- |
| Kompilasi | `bash compile-review.sh` berhasil; log final tanpa warning, overfull/underfull box, undefined citation/reference atau error |
| Source ilmiah | Seluruh byte setelah `\maketitle` identik dengan `main.tex` |
| Isi PDF | Inventaris karakter identik setelah blok identitas dan penggantinya dikecualikan serta whitespace/ligatur/hyphen pemenggalan baris dinormalisasi; pemeriksaan source adalah bukti utama pelestarian |
| Bibliography | Berkas `.bbl` identik byte demi byte, 20 entri |
| Ukuran/jumlah halaman | 6 halaman A4, masing-masing 595.276 × 841.89 pt |
| Identitas | Tidak ada nama lengkap author, afiliasi Telkom atau email author pada teks PDF; nama Kosala tidak ada pada halaman pertama dan hanya muncul sebagai nama bibliografis di referensi |
| Metadata | `/Author` kosong, judul tetap sama, tidak ada metadata XMP atau lampiran |
| Bookmark dan tautan | Nol outline/bookmark dan nol annotation pada seluruh halaman, termasuk nol link aktif |
| Font | Seluruh 14 font tertanam |
| Pelestarian versi sebelumnya | SHA-256 57 file yang dicatat sebelum perubahan tetap cocok, termasuk `main.tex`, script lama dan PDF dengan identitas |
| Folder IEEE asal | Seluruh 251 file cocok dengan snapshot awal |
| Tampilan | Keenam halaman dirender pada 150 dpi dan diperiksa; tidak ada clipping, tumpang tindih baru, header/footer/nomor halaman atau objek keluar margin |

`README.md` dan `docs/INDEX.md` diarahkan ke PDF anonim sebagai file upload review untuk menghindari pemilihan ulang versi dengan identitas.

## File dan batas pemeriksaan

- Deliverable: `latex/ISRITI-submission/hasil/ISRITI_Review_Anonymous.pdf`.
- Bukti: `build/review-anonymous-verification.json`, `build/review-anonymous-input-sha256.json`, `build/review-anonymous-source.diff`, `build/review-anonymous-compile.log`, `build/review-anonymous-fonts.txt`, serta `build/render-review-anonymous/page-1.png` sampai `page-6.png` di folder submission.
- Hasil di atas merupakan pemeriksaan lokal. Pengguna perlu mengunggah ulang PDF anonim pada record paper yang sama dan membaca hasil pemeriksaan EDAS. Tidak diklaim telah lolos EDAS, sertifikasi IEEE PDF eXpress, atau pemeriksaan similarity iThenticate.

## Tindak lanjut — upload berhasil dan audit posisi float

Pengguna kemudian mengirim screenshot EDAS dengan pesan hijau `The file has been uploaded` dan status `Active (has manuscript)` untuk paper #1571383505. Peringatan yang terlihat tersisa adalah `notcertified`; ini tidak menghalangi upload tersebut. Bukti keberhasilan berasal dari screenshot pengguna, bukan akses agen ke akun EDAS.

Setelah melihat diagram metodologi muncul sebelum judul bagian metodologi, pengguna meminta pemeriksaan penempatan gambar/tabel. Audit ini hanya membaca source dan PDF; tidak mengubah source atau PDF. SHA-256 PDF tetap `73ec38b3aed61e8ae92de54750974288aa10230d253537f111373825ea5af136`, cocok dengan render yang diperiksa. Keenam halaman diperiksa ulang secara visual dan posisi caption dibandingkan dengan rujukan teks menggunakan koordinat PDF serta urutan baca kolom kiri lalu kanan.

| Objek | Posisi pada PDF anonim | Penilaian |
| --- | --- | --- |
| Fig. 1 | Halaman 2, atas kolom kiri; caption pada sekitar 221.4 pt dari atas, penyebutan pertama sekitar 312.1 pt | Prioritas perbaikan: gambar terangkat mendahului judul Materials and Methods dan rujukan pertamanya, dengan sisa paragraf Related Work di antaranya |
| Fig. 2 | Halaman 3, bawah kolom kanan; dirujuk lebih dahulu pada bagian Country-Labeled Source Subsets di halaman yang sama | Penempatan float wajar, meskipun gambar berada di bawah teks subbagian berikutnya |
| Fig. 3 | Halaman 4, kolom kiri di bawah Table II dalam kelompok float atas; dirujuk pada halaman 3 | Setelah rujukan, tetapi cukup jauh dari paragraf konteksnya; perbaikan kedekatan bersifat opsional |
| Fig. 4 | Halaman 5, atas kolom kiri; rujukan dan awal pembahasannya di halaman 4 | Penempatan wajar setelah rujukan, dengan pembahasan berlanjut di bawah gambar |
| Table I | Halaman 4, atas melintasi dua kolom; dirujuk halaman 3 | Urutan benar; tabel lebar tertunda satu halaman, kedekatan dapat dioptimalkan |
| Table II | Halaman 4, kiri dalam kelompok float atas; dirujuk halaman 3 | Urutan benar, tetapi terpisah dari awal pembahasan negaranya |
| Table III | Halaman 4, kanan dalam kelompok float atas; dirujuk halaman 3 | Setelah rujukan dan pada halaman kelanjutan pembahasan ablation |
| Table IV | Halaman 4, kanan di bawah Table III; sudah disebut dalam Methods halaman 3, pembahasan utamanya di kolom kiri halaman 4 | Setelah rujukan; urutan baca kolom kiri kemudian kanan sesuai |

Tidak ditemukan gambar/tabel tumpang tindih atau terpotong. Persoalan yang perlu dibedakan dari pemeriksaan awal adalah kedekatan dan urutan visual terhadap pembahasan, bukan integritas file atau perubahan isi. Source Fig. 1 sudah dideklarasikan setelah rujukannya; opsi float atas memungkinkan LaTeX mengangkatnya pada PDF. Template konferensi menyarankan penempatan atas/bawah kolom dan setelah dirujuk; ini menjadi acuan perbaikan keterbacaan, bukan klaim bahwa seluruh float yang berpindah kolom/halaman merupakan pelanggaran.

Rekomendasi: utamakan mencegah Fig. 1 muncul sebelum bagian metodologi dan rujukan pertama; jika tata letak memungkinkan, dekatkan Table I–II dan Fig. 3 ke pembahasannya. Fig. 2–4 tidak perlu dipaksa menempel pada paragraf dengan penempatan tengah kolom. Pemeriksaan sebelumnya yang menyebut layout tanpa cacat hanya mencakup clipping/overlap dan format dasar; penilaian itu tidak cukup untuk menyimpulkan semua kedekatan float sudah optimal.

Bukti audit posisi: `latex/ISRITI-submission/build/review-float-placement-audit.json`. Belum ada revisi penempatan atau kompilasi PDF baru pada audit ini.
