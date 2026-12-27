# Diagram arsitektur YOLO-RD

Diagram baru mengikuti gaya blok pada contoh YOLOv8/YOLOv8-PD yang diberikan
pengguna: batas merah putus-putus untuk Backbone, Neck dan Head, modul berwarna,
serta koneksi fitur ortogonal. **PNG aktif adalah versi edit yang dipilih dan
dikirim pengguna.** SVG/PDF tetap memakai versi vektor sebelumnya sesuai instruksi
pengguna, sehingga tampilannya tidak identik dengan PNG. Belum disisipkan ke bab
buku TA atau menggantikan gambar pada paper.

## Berkas

- [PNG pilihan pengguna, 1200 × 1215](../../../latex/buku-ta-template/gambar/arsitektur_yolo_rd_yaml.png)
- [PDF vektor versi sebelumnya](../../../latex/buku-ta-template/gambar/arsitektur_yolo_rd_yaml.pdf)
- [SVG versi sebelumnya yang bisa diedit](../../../latex/buku-ta-template/gambar/arsitektur_yolo_rd_yaml.svg)
- [Manifest pemilihan PNG, arsip, dan hash vektor](yolo_rd_assets.json)
- [Arsip PNG hasil generator sebelumnya](../../archive/architecture-figures/arsitektur_yolo_rd_yaml.generated.png)
- [Graf dan provenance](yolo_rd_graph.json)
- [Script pembuat](../../../scripts/paper/thesis_yolo_rd_architecture.py)

## Makna diagram

- Sumbernya [YAML lokal](../../../code/models/yolo-rd.yaml) dan aturan parser di
  [custom_modules.py](../../../code/models/custom_modules.py), dengan skala nano
  `depth=0.33`, `width=0.25`, input `640 × 640 × 3`.
- Ini diagram **implementasi lokal** yang digunakan penelitian. Pilihan
  rekonstruksi terhadap paper dijelaskan di [README model](../../../code/models/README.md).
- Label modul mengikuti YAML, termasuk `SOM`, `ARM`, `nn.Upsample`, dan `WTHead`.
  `[i]` mengacu ke indeks layer; `xN` adalah jumlah pengulangan setelah scaling
  nano. SOM dengan pengulangan dasar 8/5 menjadi 3/2; C2f dengan dasar 6 menjadi 2.
- Dimensi backbone ditulis `H × W × C`. Neck menampilkan nama modul saja agar
  alurnya mudah dibaca. Seluruh dimensi tetap dicatat pada graf JSON.
- Fusion tambahan pada layer 15–20 tetap ditampilkan sebagai
  `nn.Upsample → Concat → Conv 1×1`, sesuai implementasi lokal.
- Tiga kotak `WTHead` menggambarkan tiga cabang dari **satu layer [33]**, yang
  menerima layer `[26, 29, 32]` pada P3/8, P4/16, P5/32. Bukan tiga head terpisah
  yang ditambahkan ke YAML.
- Titik hitam menunjukkan percabangan fitur bersama. Internal SOM, ARM dan
  WTHead tetap dikemas sebagai modul; tidak ada operasi internal yang dikarang.

## Regenerasi dan pemeriksaan

Untuk meregenerasi desain awal di lokasi terpisah, jalankan dari akar repo:

```bash
python3.12 scripts/paper/thesis_yolo_rd_architecture.py \
  --output latex/buku-ta-template/build/architecture-qa/rd-generated \
  --graph-output latex/buku-ta-template/build/architecture-qa/rd-generated-graph.json
```

Dependensi: PyYAML, ReportLab, Poppler (`pdftoppm`), dan font Liberation Serif
yang sudah tersedia pada workstation ini. Script membaca YAML tanpa training
atau menjalankan inferensi model, lalu menghasilkan PDF, SVG, PNG dan graf JSON.
Layout disusun untuk YAML saat ini: jika koneksi berubah, perbarui routing;
script menolak koneksi yang hilang/berlebih atau melewati kotak modul lain.
Output default dilindungi agar regenerasi tidak menimpa PNG pilihan pengguna
maupun vektor yang dipertahankan. Generator tidak mereproduksi edit visual
manual pada PNG pilihan pengguna.

Pemeriksaan pembuatan diagram awal:

- Seluruh **34 layer dan 41 koneksi** tercakup dan cocok dengan graf YAML.
- Definisi backbone/head dan pengulangan semua layer cocok dengan checkpoint
  final source enam kelas di
  `runs/rdd_yolov8n_local/experiments/yolo_rd_class_weight/weights/best.pt`.
- Input channel ketiga cabang WTHead: `[64, 128, 256]`.
- PDF satu halaman dirender dengan Poppler dan diperiksa secara visual. PNG
  hasil render awal kini diarsipkan; SVG menyimpan objek vektor yang sama.
- Naskah dan gambar terdahulu dipertahankan. Tidak dilakukan training,
  evaluasi model, eksekusi notebook, atau kompilasi buku/paper.

Pembaruan PNG pilihan pengguna dilakukan dengan salinan byte persis dari
lampiran, tanpa resampling. Hash lampiran/PNG aktif identik, arsip PNG awal
terverifikasi, dan hash SVG/PDF tetap sama. Catatan original-path → destination
ada pada manifest aset di atas. Ukuran PNG aktif adalah 1200 × 1215.

Contoh caption bila nantinya digunakan dalam buku:

> Arsitektur implementasi lokal YOLO-RD pada skala nano. Backbone menggunakan
> SOM, neck menggunakan ARM dan fusi fitur sebelum PAN, sedangkan WTHead
> menerima fitur pada tiga skala. Diagram mengikuti konfigurasi YAML dan
> pengulangan modul setelah penskalaan nano.
