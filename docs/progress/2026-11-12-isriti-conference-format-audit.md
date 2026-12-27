# Penetapan format konferensi dan audit PDF ISRITI — 12 November 2026

> Keputusan terakhir pengguna mengembalikan referensi ke alur kolom kiri terlebih dahulu. Penyeimbangan yang dicatat pada tahap awal di bawah sudah dihapus; lihat tindak lanjut pada akhir catatan.

## Izin dan batas pekerjaan

Pengguna menyetujui rekomendasi mengikuti tampilan tabel contoh konferensi: "yaudah tetapkan dan coba cek sekali lagi untuk format nya sebelum kita submit". Instruksi sebelumnya agar isi paper tidak berubah tetap berlaku. Hanya salinan `latex/ISRITI-submission/` disunting; seluruh `latex/IEEE-Conference/` dipertahankan. Tidak ada unggahan atau submission ke EDAS, penggunaan akun eksternal, maupun pembayaran.

## Acuan dan keputusan

- Acuan langsung dari pengguna: `/home/varys/Downloads/conference-latex-template_IEEE(1)/conference_101719.tex` dan `.pdf`. Keduanya sebelumnya terbukti identik byte demi byte dengan file dalam ZIP pada tautan LaTeX situs ISRITI.
- Source referensi memuat `\begin{tabular}{|c|c|c|c|}`, `\hline`, `\cline`, header tebal dan subheader tebal miring. PDF contoh halaman 3 dan template Word sama-sama memakai gaya kotak.
- Panduan pendamping `IEEEtran_HOWTO.pdf` halaman 11 juga memperbolehkan/mencontohkan tabel terbuka. Keputusan memakai kotak adalah pilihan mengikuti contoh venue secara lebih dekat, bukan pernyataan bahwa gaya `booktabs` dilarang IEEE.
- Situs https://isriti.utdi.ac.id/ diperiksa kembali pada tanggal pekerjaan: tersedia template Word/LaTeX dan submission awal melalui EDAS; PDF eXpress ID `74553X` ditujukan untuk proses final. Halaman umum menyebut "blind review" tanpa memperjelas kewajiban anonimisasi, sehingga identitas pada naskah tidak diubah.

## Perubahan format

1. Empat tabel utama dikonversi dari `booktabs` menjadi `tabular` bergaris kotak, termasuk garis pemisah baris, header tebal, dan subheader bertingkat tebal miring pada Tabel III. Perataan kolom terpusat mengikuti contoh. Package `booktabs` dihapus karena tidak dipakai lagi.
2. Teks dan catatan tabel menggunakan ukuran standar `\footnotesize` IEEEtran (8 pt); tidak ada pengecilan font untuk memaksakan muat.
3. Tabel satu kolom dan gambar memakai opsi atas/bawah. Gambar contoh negara diletakkan di bawah kolom agar pembahasannya mendahului gambar. Tabel I dua kolom tetap memakai `table*` di bagian atas halaman dan deklarasinya dipindahkan setelah penyebutan pertama pada teks.
4. `\raggedbottom` menjaga jarak paragraf tetap alami ketika float meninggalkan ruang kosong. Ini mengatasi peregangan jarak sesudah subheading pada hasil kompilasi antara, tanpa mengganti margin, lebar kolom, font atau baseline teks.
5. Halaman akhir bibliography diseimbangkan secara kasar melalui `\IEEEtriggeratref{16}`, mekanisme bawaan IEEEtran yang tidak memecah entri referensi. Selisih sekitar satu baris antarakhir kolom dipertahankan; tidak ada resize atau edit isi referensi.
6. Kelas tetap `\documentclass[conference,a4paper]{IEEEtran}`. File kelas, bibliography style, kedua `.bib`, seluruh gambar, dan source suplemen tetap identik dengan versi asal.

## Masalah saat pemeriksaan dan penyelesaian

- Percobaan awal script pemindah tabel memakai anchor "source-test" sementara source aktual berbunyi "source test". Assertion/pencarian berhenti sebelum penulisan file; anchor diperbaiki ke label penyebutan tabel yang spesifik. Tidak ada isi naskah yang berubah akibat kegagalan ini.
- Setelah float hanya di atas/bawah, LaTeX melaporkan dua `Underfull \vbox` dan render menunjukkan jarak subheading/paragraf meregang. `\raggedbottom` mengembalikan jarak normal; log final bersih.
- Kolom bibliography terakhir awalnya hanya terisi di kiri. Trigger referensi bawaan kelas digunakan untuk membagi referensi [11]–[15] dan [16]–[20] pada halaman terakhir.
- Versi A4 sebelum perubahan disimpan di `latex/ISRITI-submission/build/before-conference-table-format/`, termasuk source, PDF dan laporan pemeriksaan awal.

## Pemeriksaan pelestarian isi

- Seluruh teks source di luar float sama setelah opsi/perintah format yang diizinkan diabaikan.
- Seluruh isi sel, header, caption, catatan, dan label keempat tabel sama setelah markup font, garis, dan perataan diabaikan.
- Seluruh blok gambar, path, ukuran dan caption sama; hanya opsi penempatan float yang berubah. Keenam blok source diperiksa, termasuk dua yang tidak aktif pada PDF submission.
- Inventaris seluruh karakter PDF, setelah urutan dan whitespace diabaikan, sama dengan PDF A4 sebelum perubahan. Pembandingan source digunakan sebagai pemeriksaan utama agar perubahan urutan float tidak menutupi perubahan isi.
- `main.bbl` tetap identik byte demi byte dan memuat 20 entri. Judul dan author metadata PDF tetap sama.
- SHA-256 seluruh 251 file pada folder IEEE asal cocok dengan snapshot sebelum penyalinan. Sebanyak 54 file pendukung salinan tetap identik byte demi byte.

## Hasil audit format final

| Aspek | Hasil |
| --- | --- |
| Ukuran kertas | A4 pada seluruh 6 halaman, 595.276 × 841.89 pt |
| Layout dasar | IEEEtran conference dua kolom, isi 10 pt dan judul 24 pt dari kelas bawaan |
| Tabel | Empat tabel kotak, caption di atas, penomoran Romawi, font isi/catatan 8 pt |
| Gambar | Empat gambar aktif; caption di bawah; penempatan kelompok float atas/bawah kolom |
| Margin dan lebar kolom | Bawaan kelas IEEEtran A4; tidak dipaksa menyerupai ukuran margin Word secara manual |
| Header/footer/nomor halaman | Tidak ditemukan melalui inspeksi visual semua halaman dan pemeriksaan zona tepi |
| Font PDF | Seluruh 14 font tertanam; berkurang satu varian setelah ukuran catatan tabel diseragamkan |
| Referensi/cross-reference | 20 entri bibliography; tanpa undefined reference/citation |
| Log kompilasi | Tanpa warning, overfull/underfull box, atau error pada pass final |
| Pemeriksaan visual | Keenam halaman dirender pada 150 dpi dan diperiksa; tidak ada objek halaman keluar margin atau tumpang tindih baru |
| Pelestarian isi | Pemeriksaan source, tabel, gambar, bibliography, metadata dan inventaris karakter PDF lolos |

PDF terkini: `latex/ISRITI-submission/hasil/ISRITI_Submission_A4.pdf`.

Bukti lokal: `build/conference-format-verification.json`, `build/font-audit.txt`, `build/source-vs-original.diff`, `build/conference-table-format.diff`, `build/conference-table-compile.log`, serta `build/render-final-conference/page-1.png` sampai `page-6.png` di folder submission.

## Catatan keterbacaan dan batas audit

Beberapa label kecil di dalam diagram alur dan panel prediksi tetap padat pada skala satu kolom, seperti gambar asal. Gambar tidak digambar ulang atau diubah isinya dalam pekerjaan ini. Tidak diklaim bahwa ukuran setiap label raster telah tersertifikasi 8 pt atau seluruh gambar sudah ideal untuk cetak.

Audit ini menilai format lokal dan pelestarian isi, bukan validasi ulang ilmiah/angka eksperimen atau bukti lolos pemeriksaan EDAS/IEEE PDF eXpress. Tidak ada pernyataan bahwa PDF identik piksel dengan contoh Word; acuan layout adalah varian LaTeX resmi dengan A4 sesuai ketentuan konferensi.

## Tindak lanjut — referensi mengisi kolom kiri terlebih dahulu

Pengguna meminta: "bisa dibuat normal aja ga? jadi referensi nya ke bawah kiri? itu gpapa kan?". Dijelaskan bahwa penyeimbangan adalah anjuran IEEEtran, bukan ketentuan khusus ISRITI yang ditemukan dalam instruksi konferensi. Preferensi eksplisit pengguna diterapkan dengan menghapus hanya `\IEEEtriggeratref{16}` dan komentar penyeimbangannya pada salinan submission.

Source dan PDF sebelumnya diarsipkan di `latex/ISRITI-submission/build/before-natural-references/`. Kompilasi ulang tetap menghasilkan 6 halaman A4. Seluruh teks hasil ekstraksi pada setiap halaman identik dengan versi sebelumnya; content stream halaman 1–5 juga identik byte demi byte. Pada halaman 6, referensi [11]–[20] kini mengalir ke bawah kolom kiri, sementara kanan kosong karena seluruh sisanya muat di kiri. Tidak ada perubahan isi, entri atau urutan referensi.

Log final bersih dari warning, overfull/underfull box, undefined reference/citation dan error. Halaman 6 dirender ulang pada 150 dpi dan diperiksa visual; tidak ada objek terpotong atau bertumpuk. Bukti: `build/natural-references-verification.json`, `build/natural-references-compile.log` dan `build/render-natural-references/page-6.png`. PDF aktif tetap `hasil/ISRITI_Submission_A4.pdf`.

## Tindak lanjut — penajaman keyword keenam

Pengguna meminta mengganti keyword keenam menjadi `label-set ablation` apabila lebih tepat, tanpa mengikuti preferensi pengguna semata. Pertimbangannya adalah eksperimen membandingkan himpunan label training enam kelas dan empat kelas. Frasa ini mendeskripsikan faktor yang diablasi dengan lebih jelas; tidak disimpulkan bahwa `class-label ablation` merupakan istilah salah atau bahwa frekuensi pemakaiannya telah dibuktikan. Perubahan terbatas pada `IEEEkeywords` di salinan submission; lima keyword pertama tetap sama.

Source, PDF, dan bibliography sebelum perubahan disimpan di `latex/ISRITI-submission/build/before-keyword-label-set/`. Pemeriksaan byte memastikan source hanya berubah dari `class-label ablation` menjadi `label-set ablation` satu kali. Seluruh 251 file pada folder IEEE asal tetap cocok dengan snapshot SHA-256. Bibliography hasil kompilasi tetap identik dan memuat 20 entri.

PDF dikompilasi ulang melalui `compile.sh` dan tetap 6 halaman A4 dengan seluruh 14 font tertanam. Teks hasil ekstraksi seluruh halaman sama setelah satu penggantian keyword diperhitungkan; content stream halaman 2–6 identik byte demi byte, termasuk tata letak referensi di kiri pada halaman 6. Log final tanpa warning, overfull/underfull box, undefined reference/citation, atau error. Halaman 1 dirender pada 150 dpi dan diperiksa visual; keyword terbaca dan tidak ada clipping atau tumpang tindih baru.

Bukti terbaru di folder submission: `build/keyword-update-verification.json`, `build/keyword-update.diff`, `build/keyword-update-fonts.txt`, `build/keyword-update-compile.log`, dan `build/render-keyword-update/page-1.png`. `README.md` menjelaskan pengecualian keyword terhadap pelestarian isi awal. PDF aktif tetap `hasil/ISRITI_Submission_A4.pdf`; tidak ada unggahan eksternal.
