# 2026-11-06 — Publikasi portfolio ke GitHub

## Izin dan cakupan

Pengguna secara eksplisit meminta mengunggah portfolio setelah menyatakan GitHub CLI sudah login. Yang dipublikasikan hanya repository portfolio terpisah, bukan workspace TA lengkap.

## Hasil publikasi

- Akun aktif: `FaarisKhairrudin`.
- Repository public: https://github.com/FaarisKhairrudin/road-damage-detection
- Default branch: `main`, dengan upstream `origin/main`.
- Commit portfolio awal yang berhasil diunggah: `a0495af026af4620981d2c24b0641d892a704af6`.
- Kode, konfigurasi, notebook, CSV, dan gambar portfolio disertakan; dataset lengkap, bobot, dan LaTeX tidak disertakan.
- Identitas commit menggunakan email noreply GitHub yang disetel secara lokal pada repository ini; konfigurasi global tidak diubah.

## Pemeriksaan dan keputusan

- Memeriksa daftar file dan pola credential sebelum publikasi; tidak ada kecocokan pola credential atau file besar yang tidak diharapkan.
- Sebagian CSV arsip memakai CRLF. `.gitattributes` mempertahankan byte CSV dan hash provenance, serta mengenali CR pada akhir baris sebagai line ending.
- Push awal berhasil dan GitHub mengonfirmasi visibility PUBLIC serta default branch main.
- Tidak ada perubahan kode, data, checkpoint, notebook, atau LaTeX pada workspace TA sumber; log publikasi ini juga disalin ke docs/progress workspace tersebut.
