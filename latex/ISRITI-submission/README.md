# Submission ISRITI — source dan snapshot review

Folder ini menyimpan salinan A4 paper beserta versi review anonim. **Versi aktif yang dilaporkan sudah diunggah ulang adalah PDF enam halaman `hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf`.** Source penelitian tidak diganti dengan draft diskusi arsitektur tujuh halaman.

## Versi yang dipertahankan

| Peran | Lokasi |
|---|---|
| Snapshot review revisi layout yang disubmit | [hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf](hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf) |
| Draft lokal tambahan arsitektur, belum diunggah | [hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf](hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf) |
| Snapshot review anonim awal yang sebelumnya berhasil diunggah | [hasil/ISRITI_Review_Anonymous.pdf](hasil/ISRITI_Review_Anonymous.pdf) |
| PDF A4 dengan nama, afiliasi dan email author | [hasil/ISRITI_Submission_A4.pdf](hasil/ISRITI_Submission_A4.pdf) |
| Source dasar salinan ISRITI | [main.tex](main.tex) |
| Sumber paper sebelum penyesuaian submission | [../IEEE-Conference/main.tex](../IEEE-Conference/main.tex) |

Hash SHA-256 snapshot review revisi layout yang dicatat pada peta artefak:

```text
8e00e6dea660c80b9ef28d942d6b9a27358950e42c7cfce6e0ce8b7873f7a690
```

Lihat [peta artefak aktif](../../docs/FINAL_ARTIFACTS.json). Kedua snapshot PDF review adalah bukti versi yang sudah diunggah, sehingga tidak boleh ditimpa hanya untuk menyegarkan build. Draft arsitektur berikut merupakan keluaran lokal terpisah; tidak ada upload ulang konferensi.

## Draft arsitektur minimal yang baru

Atas arahan pengguna, [review-architecture.tex](review-architecture.tex) menambahkan dua kalimat modul PD/RD dan rujukan Fig. 2, menyatu dengan paragraf pembuka III.B, serta satu gambar perbandingan dua kolom. Gambar disalin byte-identik dari `../buku-ta-template/gambar/arsitektur_perbandingan.png` menjadi `gambar/architecture_comparison_user.png`. Caption kini hanya menyebut arsitektur dan sitasi. DOI sumber ditampilkan pada referensi [7] melalui salinan bibliografi khusus draft [references-architecture.bib](references-architecture.bib); bibliografi bersama tetap utuh. Tidak ada gambar yang digambar ulang atau tabel tambahan.

Kompilasi: `bash compile-review-architecture.sh`. Hasil tetap enam halaman A4, dengan Fig. 2 di bawah halaman 2 dan Tabel I di bawah halaman 3, sesuai arahan terbaru pengguna. Deklarasi kedua float ditempatkan lebih awal agar slot dua kolom tersedia; isi tabel tetap sama. Teks ilmiah lama tetap sama setelah tambahan dihapus dan relokasi float/whitespace diabaikan. Ke-440 file pada manifest preservasi, termasuk source asli dan snapshot PDF terunggah, terverifikasi tidak berubah. Pemeriksaan halaman, font tertanam, anonimitas metadata, serta ketiadaan bookmark/link PDF dicatat di [build/architecture-draft/verification.json](build/architecture-draft/verification.json); [approved-additions.json](build/architecture-draft/approved-additions.json) mencatat tambahan yang diperiksa. Detail gambar tetap padat karena aset pengguna dipertahankan sebagai gambaran arsitektur.

Versi sebelum penggabungan paragraf dipertahankan bersama source dan bukti QA di [build/architecture-draft/archive/before-paragraph-merge/manifest.json](build/architecture-draft/archive/before-paragraph-merge/manifest.json). Pada tahap itu, penggabungan hanya menghapus satu baris kosong pada source. Versi sebelum pemendekan caption dan sebelum pengaturan halaman juga dipertahankan dalam `build/architecture-draft/archive/before-caption-shortening/` dan `before-page-layout/`, masing-masing dengan manifest path dan hash.

Kalimat panjang kredit di caption dihapus atas permintaan pengguna. [CC BY 4.0 bagian 3(a)(2)](https://creativecommons.org/licenses/by/4.0/legalcode.en) memperbolehkan penyampaian informasi atribusi secara wajar melalui URI ke sumber yang memuat informasi itu; caption tidak harus memuat seluruh informasi lisensi. Draft memakai sitasi panel dan URI DOI sumber pada referensi [7]. Ini menggantikan arahan sebelumnya yang terlalu membatasi penempatan kredit harus di caption.

Tabel II kini setelah paragraf pembuka IV.B di kolom kiri halaman 4; Tabel III di kolom kanan halaman 4, dekat pembahasan IV.C; Tabel IV di kolom kiri halaman 5, setelah paragraf utama IV.D. Batas `\FloatBarrier` sebelum IV.B, IV.C, IV.D dan IV.E menjaga tabel hasil tidak melewati subbagian pembahasannya. Tabel III dideklarasikan lebih awal untuk menyediakan slot bawah kolom; Tabel II/IV memakai `[!htb]` agar dapat muncul langsung setelah paragraf ketika cukup ruang. Isi tabel, caption, angka, dan seluruh kata di naskah tidak diubah pada perbaikan ini.

[check-table-layout.py](check-table-layout.py) dipanggil otomatis oleh script kompilasi, sebelum PDF draft pada `hasil/` diganti. Pemeriksaan membaca nomor tabel dari `.aux` dan posisi teks PDF: caption II/III/IV harus sesudah rujukan dalam subbagian hasilnya, sebelum subbagian berikut, dan paling jauh satu kolom dari rujukan itu. Rujukan Tabel IV pada bagian metode tidak dipakai sebagai patokan kedekatan pembahasan hasil. Perlu `python3` dengan `pypdf`; keduanya tersedia pada lingkungan kerja saat ini. Nomor halaman dapat berubah saat naskah diedit; pemeriksaan tidak mengunci nomor halaman.

Laporan posisi ada di [table-layout.json](build/architecture-draft/table-layout.json). Versi baru lolos; snapshot sebelum perbaikan ditolak oleh pemeriksaan yang sama untuk kedua tabel. Source/PDF/QA versi sebelumnya dipertahankan di [archive/before-table-section-boundaries/manifest.json](build/architecture-draft/archive/before-table-section-boundaries/manifest.json). Render halaman 4-6 diperiksa; halaman 1-3 identik piksel dengan versi sebelumnya, dan total tetap enam halaman.

Perbaikan berikutnya menempatkan Tabel II sesudah pengantar IV.B. Versi sebelumnya dipertahankan di [archive/before-country-table-boundary/manifest.json](build/architecture-draft/archive/before-country-table-boundary/manifest.json). Pemeriksaan baru menolak posisi lama Tabel II yang mendahului judul B dan meloloskan versi terkini untuk II/III/IV. Hanya render halaman 4 berubah; lima halaman lain identik piksel, dan total tetap enam halaman.

Pengguna kemudian menjelaskan dataset target tidak diberi nama "RDD-Indo". Pada draft ini saja, pengantar diubah dari `The target set, RDD-Indo, was collected` menjadi `The target set was collected`. Seluruh kata lain, angka, gambar dan caption dipertahankan; tidak ada perubahan nama file/folder dataset. Versi sebelum koreksi disimpan di [archive/before-target-name-removal/manifest.json](build/architecture-draft/archive/before-target-name-removal/manifest.json). Halaman 2-3 dirender dan diperiksa; halaman 1 dan 4-6 identik piksel. Total enam halaman dan pemeriksaan posisi tabel tetap lolos.

## Draft arsitektur sudah dibatalkan

Draft diskusi tujuh halaman dibuat sebagai bahan bimbingan, kemudian **dibatalkan atas permintaan pengguna pada 13 November 2026**. Source `discussion/`, `compile-discussion.sh`, generator diagram ringkas, PDF dan bukti QA-nya dipindahkan bersama ke:

[build/archived-architecture-discussion-2026-11-13/](build/archived-architecture-discussion-2026-11-13/)

[manifest.json](build/archived-architecture-discussion-2026-11-13/manifest.json) mencatat alasan pembatalan, path asli dan hash arsip, serta snapshot review aktif yang dipertahankan. Perintah `bash compile-discussion.sh` bukan perintah aktif pada folder ini. Jangan memulihkan draft tersebut berdasarkan petunjuk historis.

## Kompilasi yang sudah tersedia

Jalankan dari folder ini hanya ketika memang diperlukan. **Skrip-skrip berikut menyalin hasil build ke `hasil/` dan dapat menimpa PDF dengan nama yang sama.** Amankan snapshot terunggah lebih dahulu dan verifikasi hasil baru sebagai versi terpisah.

| Perintah | Keluaran | Peran |
|---|---|---|
| `bash compile-review-revised.sh` | `hasil/ISRITI_Review_Anonymous_Layout_Revised.pdf` | Review anonim dengan revisi layout |
| `bash compile-review-architecture.sh` | `hasil/ISRITI_Review_Anonymous_Architecture_Draft.pdf` | Draft anonim terpisah dengan dua kalimat dan gambar arsitektur |
| `bash compile-review.sh` | `hasil/ISRITI_Review_Anonymous.pdf` | Review anonim awal |
| `bash compile.sh` | `hasil/ISRITI_Submission_A4.pdf` | Versi dengan identitas author |

Skrip anonim awal dan revisi layout membaca `main.tex` dan membuat source turunan dalam `build/`; blok author dan metadata author dihapus, bookmark/link PDF dimatikan. Revisi layout menambahkan `stfloats`, membuat workflow inline sesuai contoh pengguna, serta menempatkan tabel source lebar dan tabel transfer di bawah halaman/kolom yang ditetapkan. Kedua skrip tersebut memiliki assertion untuk memastikan teks ilmiah sesudah `\maketitle` tetap sama setelah opsi float diabaikan. Draft arsitektur memakai source terpisah dan pemeriksaan posisi tabel yang dijelaskan di atas.

Review dan versi beridentitas harus dibedakan untuk proses double-blind. Pemeriksaan lokal tidak menggantikan pemeriksaan EDAS atau proses PDF eXpress bila diminta pada tahap berikutnya.

## Cakupan ilmiah dan rujukan hasil

Hasil pada paper mengacu target final **RDD-Indo-Crop versi 4: 307 gambar, 502 anotasi dan 39 gambar tanpa anotasi**. Empat kelas kerusakan memiliki 481 anotasi; 21 anotasi patchy road menjadi kategori tambahan. Perbandingan transfer utama memakai empat kelas yang sama di source dan target; hasil lima kelas bersama adalah analisis tambahan.

[docs/RESULTS_TABLE.md](../../docs/RESULTS_TABLE.md), [narasi analisis](../../docs/draft-analisis-rapih.md), dan [peta artefak](../../docs/FINAL_ARTIFACTS.json) membantu menelusuri angka. Pembaruan dokumentasi/analisis tidak otomatis mengubah `main.tex`, asset gambar paper atau PDF snapshot yang sudah disubmit.

Bagian feature-viz pada source paper dinonaktifkan. Gambar UMAP/statistik dari ekspor Indonesia 308 gambar yang lebih lama tidak boleh dilabeli ulang sebagai bukti V4. Gunakan status bundle analisis terbaru pada peta artefak sebelum mempertimbangkan perubahan naskah yang terpisah.

## Bukti historis dan file build

Catatan awal A4, audit format, anonimisasi dan revisi layout tetap tersedia di [docs/progress/](../../docs/progress/). Petunjuk historis yang menyebut draft arsitektur aktif telah digantikan oleh status pembatalan di atas.

Folder `build/` juga menyimpan snapshot sebelum perubahan format/keyword dan bukti pemeriksaan. Ia bukan seluruhnya cache yang boleh dibersihkan. `IEEEtran.cls`, style bibliografi, kedua database `.bib`, source suplemen dan gambar tetap dipertahankan pada lokasi yang dipakai source.

README sebelum pembaruan disimpan byte-identik di [arsip konten](../../docs/archive/content-before-update/latex/ISRITI-submission/README.md). Dokumentasi terkini tidak menyatakan bahwa naskah sudah diterima atau dipublikasikan.
