# Script sidang TA

Sidang Senin, 28 Desember 2026. Presentasi 15 menit.

- **Status:** isi slide 2–8 sudah dibahas. Slide 3, 4, 5, 7, dan 8 sudah diperbarui di Canva. Slide 1 dan 9–22 masih draf.
- **Durasi script:** sekitar 13 menit 5 detik, dihitung dengan tempo 115 kata per menit ditambah 5 detik jeda tiap slide. Belum diuji dengan timer.
- **Cara pakai:** hafalkan kata kuncinya, bukan kalimatnya.
- **"Teks baru"** berarti isi slide di Canva perlu diganti. Slide tanpa bagian itu tetap seperti sekarang.

---

## Pembuka dan latar belakang

### Slide 1. Judul (25 detik, selesai di 0:25)

**Kata kunci:** salam, nama, judul

> Selamat pagi, Bapak dan Ibu dosen penguji dan pembimbing. Saya Faaris Khairrudin dari S1 Sains Data. Hari ini saya akan mempresentasikan tugas akhir berjudul Evaluasi Komparatif dan Uji Generalisasi Lintas Domain Model YOLO untuk Deteksi Kerusakan Jalan.

### Slide 2. Mengapa kerusakan jalan perlu dipantau? (45 detik, selesai di 1:10)

**Teks baru, poin ketiga**
- **Deteksi lewat citra jalan.** Mandal dkk. (2020) menunjukkan potensi YOLO untuk mendeteksi kerusakan jalan. Pengembangannya berlanjut lewat YOLOv8-PD (2024) dan YOLO-RD (2025).

**Kata kunci:** jenis dan lokasi, waktu dan tenaga, sejak 2020 masih dikembangkan

> Kerusakan jalan, terutama lubang, bisa membahayakan pengendara. Supaya bisa ditangani, petugas perlu tahu jenis dan lokasi kerusakannya.
>
> Masalahnya, inspeksi manual butuh waktu dan tenaga. Penilaiannya juga bisa berbeda antarpetugas.
>
> Salah satu pendekatan yang bisa membantu adalah YOLO, yang mengenali jenis kerusakan sekaligus lokasinya dari citra. Pada 2020, Mandal dan rekan sudah menunjukkan potensinya. Sampai sekarang peneliti masih mengembangkannya, misalnya YOLOv8-PD dan YOLO-RD. Pertanyaannya, dari banyak model itu, bagaimana kita memilih yang tepat?

### Slide 3. Celah penelitian dalam studi terdahulu (65 detik, selesai di 2:15)

**Teks slide** (sudah dipasang di Canva)
1. **Perbandingan model pada data yang sama.** Zeng dan Zhong (2024) merancang **YOLOv8-PD**, sedangkan Wang dkk. (2025) merancang **YOLO-RD**. Keduanya memakai data uji berbeda. Bagaimana kinerja kedua model ini dibandingkan dengan **YOLOv12n** dan **YOLO26n** pada data yang sama?
2. **Kemiripan lubang dengan objek lain.** Matouq dkk. (2024) memberi **label terpisah** pada **penutup saluran** dan **tambalan aspal**. Shi (2026) juga memisahkan **penutup saluran**. Apakah kedua label ini membantu model mengenali lubang pada **N-RDD2024**?
3. **Generalisasi model ke domain baru.** Arya dkk. (2021) dan Xing dkk. (2026) melaporkan **penurunan kinerja** di luar wilayah data latih. Model terbaik pada data sumber **belum tentu tetap terbaik** di domain baru.

**Script** (kata tebal sama dengan kata tebal di slide)

> Dari studi yang saya tinjau, ada tiga celah.
>
> Pertama, **perbandingan model pada data yang sama**. Zeng dan Zhong merancang **YOLOv8-PD**, sedangkan Wang dan rekan merancang **YOLO-RD**. Keduanya memakai data uji berbeda, jadi belum bisa dibandingkan langsung, termasuk dengan **YOLOv12n** dan **YOLO26n**.
>
> Kedua, **kemiripan lubang dengan objek lain**. Matouq dan rekan memberi **label terpisah** pada **penutup saluran** dan **tambalan aspal**. Shi juga memisahkan **penutup saluran**, karena sering terdeteksi sebagai lubang. Yang ingin saya lihat, apakah kedua label ini membantu pada **N-RDD2024**.
>
> Ketiga, **generalisasi model ke domain baru**. Arya dan Xing melaporkan **penurunan kinerja** di luar wilayah data latih. Jadi, model terbaik pada data sumber **belum tentu tetap terbaik** di domain baru.
>
> Dari tiga celah ini, saya merumuskan tiga pertanyaan.

**Kalau ditanya**
- **Bedanya dengan Xing?** Fokus saya membandingkan peringkat lima model, termasuk YOLOv8-PD dan YOLO-RD, dengan data yang saya rekam sendiri.
- **Ada rujukan lain soal penutup saluran?** Bučko dkk. (2022) juga menambah kelas penutup saluran karena bentuk bundarnya bisa tertukar dengan lubang.

### Slide 4. Pertanyaan penelitian (30 detik, selesai di 2:45)

**Teks slide** (sudah dipasang di Canva)
1. Bagaimana **kinerja** lima model pada data sumber, dan bagaimana label **penutup saluran** dan **tambalan aspal** memengaruhi **deteksi lubang**?
2. Bagaimana keseimbangan **akurasi dan efisiensi** tiap model?
3. Bagaimana **generalisasi** kelima model di **Kabupaten Bandung** tanpa fine-tuning, dan seberapa besar **penurunan mAP**-nya?

**Script** (kata tebal sama dengan kata tebal di slide)

> Pertama, bagaimana **kinerja** kelima model di data sumber, dan bagaimana label **penutup saluran** dan **tambalan aspal** memengaruhi **deteksi lubang**.
>
> Kedua, bagaimana keseimbangan **akurasi dan efisiensi** tiap model.
>
> Ketiga, bagaimana **generalisasi** kelima model di **Kabupaten Bandung** tanpa fine-tuning, dan seberapa besar **penurunan mAP**-nya. Citra dari sini tidak pernah dilihat model saat pelatihan.

**Kalau ditanya**
- **Pengaruh labelnya diukur bagaimana?** Saya melatih tiap model dua kali, dengan dan tanpa kedua label itu, lalu membandingkan AP lubangnya. Bobot kelasnya ikut berubah, jadi yang saya bandingkan dua konfigurasi pelatihan, bukan efek labelnya saja.
- **Kenapa istilahnya beda dengan buku?** Di buku, kedua objek itu saya sebut kelas pengecoh. Istilahnya saya jelaskan di slide 7.

---

## Metodologi

### Slide 5. Alur pelatihan dan pengujian (50 detik, selesai di 3:35)

**Teks slide** (gambar metodologi dari buku, sudah dipasang di Canva)
- Pengumpulan Dua Dataset
- Pelatihan Lima Model
- Pengujian Data Sumber
- Pengujian Zero-Shot Lokal

**Script** (kata tebal sama dengan poin di slide)

> Alurnya saya rangkum menjadi empat tahap. Pertama, **pengumpulan dua dataset**, yaitu N-RDD2024 sebagai data sumber dan citra jalan yang saya rekam sendiri.
>
> Kedua, **pelatihan lima model** dengan pembagian data yang sama. Setiap model saya latih dua kali, dengan enam kelas dan empat kelas. Versi enam kelas memakai label penutup saluran dan tambalan aspal, sedangkan versi empat kelas tidak.
>
> Ketiga, **pengujian data sumber** untuk kedua versi itu.
>
> Keempat, **pengujian zero-shot lokal** di Kabupaten Bandung, hanya untuk versi enam kelas. Citra lokal ini tidak ikut dalam pelatihan.

**Kalau ditanya**
- **Kenapa enam dan empat kelas tidak ada di gambar?** Gambarnya menunjukkan alur utama. Pelatihan empat kelas adalah eksperimen tambahan pada data sumber, dan di buku dijelaskan pada paragraf di bawah gambar ini.
- **Bobotnya dipilih dari mana?** Dari data validasi sumber. Citra Kabupaten Bandung tidak ikut menentukan bobot.

### Slide 6. Data sumber dan data uji lokal (30 detik, selesai di 4:05)

**Kata kunci:** 9.670 citra sumber, 307 citra target, rekam sendiri

> Data sumbernya adalah subset Asia dari N-RDD2024, yaitu China, Jepang, dan India. Setelah penyaringan, ada 9.670 citra, dan 995 di antaranya untuk pengujian.
>
> Data targetnya 307 citra yang saya rekam sendiri dengan ponsel, terutama di Jalan Raya Bojongsoang dan sekitarnya. Ada 39 citra tanpa anotasi, dan semuanya tetap saya pakai dalam pengujian.

### Slide 7. Empat kelas kerusakan dan dua kelas pengecoh (30 detik, selesai di 4:35)

**Kata kunci:** empat kerusakan, dua pengecoh, objek tetap terlihat

> Ada empat kelas kerusakan, yaitu retak memanjang, retak melintang, retak buaya, dan lubang. Dua kelas lainnya adalah penutup saluran dan tambalan. Keduanya saya sebut pengecoh karena bisa mirip dengan lubang.
>
> Pada pelatihan empat kelas, label pengecoh saya hapus, tetapi objeknya tetap terlihat di citra.

### Slide 8. Anotasi tidak seimbang antarkelas dan antarnegara (30 detik, selesai di 5:05)

**Teks slide** (sudah dipasang di Canva)
- **Per kelas (data latih).** **Retak memanjang** punya 4.555 anotasi, sedangkan **tambalan** hanya 471.
- **Per negara (seluruh data sumber).** **Jepang** terbanyak di semua kelas, sedangkan **India** hanya punya 35 retak melintang.

**Script** (kata tebal sama dengan kata tebal di slide)

> Sebelum pelatihan, saya melihat sebaran datanya. **Retak memanjang** punya 4.555 anotasi latih, sedangkan **tambalan** hanya 471. Karena itu saya memakai pembobotan kelas.
>
> Sebarannya juga berbeda antarnegara. **Jepang** terbanyak di semua kelas, sedangkan **India** hanya punya 35 anotasi retak melintang. Ini penting saat membaca hasil per negara nanti.

**Kalau ditanya**
- **Bagaimana sebaran data target?** Ada 231 retak memanjang, 132 retak melintang, 48 retak buaya, 70 lubang, dan 21 tambalan. Penutup saluran tidak ada.

### Slide 9. Lima model YOLO skala nano (30 detik, selesai di 5:35)

**Kata kunci:** YOLOv8n acuan, dua khusus jalan, dua generasi baru, rekonstruksi

> Saya membandingkan lima model berukuran nano. YOLOv8n menjadi acuan. YOLOv8-PD dirancang untuk menekan komputasi, sedangkan YOLO-RD dirancang untuk mempertahankan detail kerusakan kecil. Kedua model ini saya rekonstruksi berdasarkan publikasinya.
>
> Dua model lainnya mewakili generasi yang lebih baru. YOLOv12n memakai mekanisme atensi, dan YOLO26n menghasilkan deteksi akhir tanpa tahap NMS.

**Kalau ditanya**
- **Apakah rekonstruksinya sama persis?** Tidak sepenuhnya. Pada YOLO-RD, penggabungan fitur MAF saya sesuaikan menjadi upsample, concatenation, dan konvolusi 1 × 1. Rinciannya ada di slide 25.

### Slide 10. Tiga skenario evaluasi (35 detik, selesai di 6:10)

**Kata kunci:** tiga skenario untuk tiga pertanyaan, empat kelas yang sama

> Tiga skenario ini menjawab tiga pertanyaan tadi. Skenario pertama mengukur deteksi pada data sumber, termasuk perbandingan pelatihan enam dan empat kelas. Skenario kedua mengukur jumlah parameter, GFLOPs, dan estimasi FPS.
>
> Skenario ketiga menguji generalisasi. Bobot enam kelas langsung diuji di Kabupaten Bandung tanpa fine-tuning. Supaya sebanding, skor sumber dan target dihitung pada empat kelas kerusakan yang sama.

---

## Hasil pada data sumber

### Slide 11. YOLO-RD unggul pada enam kelas sumber (30 detik, selesai di 6:40)

**Kata kunci:** 0,661, selisih tipis 0,007, satu seed

> Kita masuk ke pertanyaan pertama. Pada enam kelas, YOLO-RD mencatat mAP tertinggi, yaitu 0,661. Recall dan F1 makronya juga tertinggi.
>
> Namun, selisihnya dengan YOLOv12n hanya 0,007. Pada rentang IoU yang lebih ketat, keduanya sama-sama 0,371 setelah pembulatan. Setiap konfigurasi baru dilatih satu kali, jadi signifikansi selisih ini belum saya uji.

### Slide 12. Skor tertinggi di China dan terendah di India (35 detik, selesai di 7:15)

**Kata kunci:** pola sama di lima model, bukan soal jumlah citra saja

> Kalau dipecah per negara, polanya sama pada kelima model. Skor tertinggi ada di China, lalu Jepang, dan terendah di India.
>
> Menariknya, data latih Jepang jauh lebih banyak daripada China, tetapi skornya tidak lebih tinggi. Komposisi objek dan cara pengambilan gambarnya memang berbeda. Khusus India, retak melintang hanya punya enam anotasi uji, jadi skornya perlu dibaca hati-hati.

### Slide 13. AP lubang terendah di antara empat kelas kerusakan (35 detik, selesai di 7:50)

**Kata kunci:** lubang paling sulit, penutup saluran paling mudah, ukuran saja belum cukup

> Sekarang per kelas. Di antara empat kelas kerusakan, lubang selalu paling rendah, sekitar 0,53 sampai 0,54. Sebaliknya, penutup saluran paling tinggi, di atas 0,8.
>
> Apakah karena lubangnya kecil? Ternyata ukuran saja belum cukup menjelaskan. Kotak penutup saluran justru lebih kecil, tetapi lebih mudah dikenali. Bentuknya yang lebih teratur mungkin membantu, tetapi pengaruhnya belum saya uji secara terpisah.

### Slide 14. AP lubang naik saat model dilatih dengan empat kelas (55 detik, selesai di 8:45)

**Teks baru, kalimat bawah**
- AP lubang naik pada kelima model saat label pengecoh dihilangkan, terbesar pada YOLO-RD. Manfaat label pengecoh belum terbukti pada penelitian ini.

**Kata kunci:** kiri enam kelas, kanan empat kelas, naik di kelima model, belum terbukti membantu

> Lalu, apakah label pengecoh membantu? Angka kiri adalah pelatihan enam kelas, dan angka kanan empat kelas. Keduanya diuji pada empat kelas kerusakan yang sama.
>
> Hasilnya, AP lubang justru naik pada kelima model saat label pengecoh dihilangkan. Kenaikan terbesar ada pada YOLO-RD, dari 0,527 menjadi 0,582. mAP juga naik pada empat model, kecuali YOLO26n yang turun sangat tipis.
>
> Prediksi lubang yang mengenai pengecoh juga hanya beberapa kotak, dan perubahannya tidak konsisten. Jadi, pada penelitian ini, manfaat label pengecoh belum terbukti. Perlu dicatat, bobot kelasnya ikut berubah, sehingga yang saya bandingkan adalah dua konfigurasi secara keseluruhan.

**Kalau ditanya**
- **Hitungan tumpang tindihnya stabil?** Hitungannya sangat kecil dan bisa bergeser antarproses inferensi. Pada hitungan ulang, rentangnya 0 sampai 4 kotak. Karena itu saya tidak menyimpulkan label pengecoh efektif.

---

## Efisiensi

### Slide 15. YOLO26n mencatat estimasi FPS tertinggi (40 detik, selesai di 9:25)

**Kata kunci:** makin kanan makin cepat, makin atas makin akurat, ada timbal balik

> Pertanyaan kedua, soal efisiensi. Di grafik ini, makin ke kanan makin cepat, dan makin ke atas makin akurat.
>
> YOLO26n paling cepat dan paling ringan, dengan rata-rata 629 FPS, tetapi akurasinya paling rendah. YOLO-RD kebalikannya, paling akurat tetapi paling lambat, sekitar 257 FPS.
>
> YOLOv8-PD juga menarik. Parameternya lebih sedikit daripada YOLOv8n, tetapi tidak lebih cepat. Jadi, model yang lebih ringan belum tentu lebih cepat.

**Kalau ditanya**
- **Bagaimana FPS diukur?** Lima putaran di RTX 4070 SUPER dengan batch 16 dan urutan model diacak. Waktunya mencakup praproses, inferensi, dan pascaproses, tetapi belum mencakup pengambilan video.

---

## Generalisasi di Kabupaten Bandung

### Slide 16. YOLOv12n memimpin di Kabupaten Bandung (45 detik, selesai di 10:10)

**Kata kunci:** semua turun, peringkat berubah, 0,413, turun 34,1%

> Ini temuan utama saya. Apakah peringkat tadi bertahan di domain baru?
>
> Titik biru adalah skor sumber, dan titik oranye skor di Kabupaten Bandung. Semua model turun, dan peringkatnya berubah. YOLO-RD yang memimpin di sumber dengan 0,633 turun ke posisi kedua dengan 0,359.
>
> YOLOv12n menjadi yang tertinggi dengan 0,413. Penurunannya juga paling kecil, yaitu 34,1 persen dari skor sumbernya. Skor sumber di sini dihitung pada empat kelas, jadi angkanya berbeda dari tabel enam kelas tadi.

### Slide 17. Selisih AP terbesar ada pada deteksi lubang (25 detik, selesai di 10:35)

**Kata kunci:** hampir sama di sumber, 0,260 banding 0,107 di target

> Kenapa YOLOv12n bisa menyalip? Selisih terbesarnya ada pada lubang.
>
> Di data sumber, AP lubang kedua model hampir sama. Di Kabupaten Bandung, YOLOv12n mencapai 0,260, sedangkan YOLO-RD hanya 0,107. YOLOv12n juga unggul pada retak memanjang dan retak buaya. YOLO-RD tetap unggul pada retak melintang.

### Slide 18. Perbedaan sudut kamera dan tekstur jalan (30 detik, selesai di 11:05)

**Kata kunci:** sudut kamera, permukaan kasar, contoh terpilih

> Untuk memahami penurunannya, saya melihat karakteristik citranya. Contoh China menyorot langsung ke aspal. Contoh Jepang dan India lebih banyak menampilkan lingkungan sekitar.
>
> Di sekitar Bojongsoang, permukaannya terlihat terang, kasar, dan punya banyak cekungan kecil. Ini contoh terpilih, jadi saya tidak menyimpulkannya sebagai penyebab penurunan skor.

### Slide 19. Fitur citra lokal mengelompok pada proyeksi UMAP (25 detik, selesai di 11:30)

**Kata kunci:** satu titik satu citra, merah di atas, eksploratif

> Perbedaan itu juga terlihat pada fitur model. Setiap titik mewakili satu citra, dan segitiga merah adalah citra Kabupaten Bandung.
>
> Banyak citra lokal mengelompok di bagian atas, dan sebagian bertumpang tindih dengan Jepang. Analisis ini bersifat eksploratif. Jarak antartitik tidak mengukur besarnya penurunan mAP.

### Slide 20. Prediksi keliru dan retak yang terlewat (30 detik, selesai di 12:00)

**Kata kunci:** baris atas salah deteksi, baris bawah retak terlewat

> Ini dua contoh kesalahannya. Kolom paling kiri adalah anotasi acuan. Pada baris atas tidak ada anotasi, tetapi YOLOv12n memprediksi tambalan dan YOLOv8-PD memprediksi lubang.
>
> Pada baris bawah ada retak melintang, tetapi ketiga model melewatkannya di lokasi acuan. Permukaan yang berbintik mungkin menyamarkan garis retaknya. Dari dua contoh ini, penyebabnya belum bisa dipastikan.

---

## Penutup

### Slide 21. Pilihan model bergantung pada kondisi pengujian (50 detik, selesai di 12:50)

**Teks baru, bagian "Deteksi sumber"**
- YOLO-RD unggul pada enam kelas dengan mAP@0,5 sebesar 0,661. AP lubang naik pada kelima model saat dilatih tanpa label pengecoh.

**Kata kunci:** RD akurat di sumber, 26n paling cepat, v12n terbaik di Bandung

> Jadi, tiga pertanyaan tadi terjawab. Pertama, YOLO-RD paling akurat di data sumber, dan manfaat label pengecoh belum terbukti. Kedua, YOLO26n paling cepat dan ringan, tetapi akurasi sumbernya terendah. Ketiga, YOLOv12n menjadi kandidat utama untuk ruas jalan yang diuji di Kabupaten Bandung.
>
> Intinya, model terbaik di data sumber belum tentu terbaik di domain baru. Karena itu, pengujian lokal penting sebelum memilih model.
>
> Hasil ini masih terbatas pada satu seed dan ruas jalan tertentu. Langkah berikutnya adalah memakai beberapa seed, melakukan fine-tuning dengan data lokal, dan mengukur latensi di perangkat tujuan.

### Slide 22. Penutup (15 detik, selesai di 13:05)

**Kata kunci:** terima kasih, siap berdiskusi

> Sekian presentasi dari saya. Terima kasih atas perhatian Bapak dan Ibu. Saya siap menerima pertanyaan dan masukan.
