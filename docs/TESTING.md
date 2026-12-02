# Pengujian dan status aktual
- `python -m compileall -q .` — berhasil, pemeriksaan sintaks Python.
- Instalasi Django — gagal karena paket tidak tersedia di lingkungan penyusunan.
- `python manage.py check` — terblokir ModuleNotFoundError: django.
- Migration, Django TestCase, browser Chrome/Firefox, respons 360px, target pencarian 2 detik/1.000 paket — belum diuji.
- Screenshot aktual — belum tersedia; jangan menganggap wireframe sebagai screenshot.

Jalankan perintah pada README setelah setup. Catat hasil aktual dan status lulus/gagal. Jangan mengisi hasil sebelum diuji.

| ID | Skenario | Hasil diharapkan | Aktual |
|---|---|---|---|
| T01 | Login benar | Masuk dashboard | Belum diuji |
| T02 | Login salah | Ditolak | Belum diuji |
| T03 | Logout | Sesi berakhir | Belum diuji |
| T04 | Akses tanpa login | Dialihkan login | Belum diuji |
| T05 | Hak akses | Ditolak jika tidak berwenang | Belum diuji |
| T06 | Tambah pelanggan | Data tersimpan | Belum diuji |
| T07 | Edit pelanggan | Data berubah | Belum diuji |
| T08 | Hapus pelanggan | Profil tanpa paket terhapus | Belum diuji |
| T09 | Tambah pengiriman | Resi dan riwayat awal dibuat | Belum diuji |
| T10 | Edit Pending | Data berubah, resi tetap | Belum diuji |
| T11 | Hapus Pending | Paket terhapus | Belum diuji |
| T12 | Kolom kosong | Validasi menolak | Belum diuji |
| T13 | Resi unik | Tidak ada duplikat | Belum diuji |
| T14 | Tracking resi valid | Detail tampil | Belum diuji |
| T15 | Resi tidak valid | Pesan tidak ditemukan | Belum diuji |
| T16 | Update status | Status dan riwayat berubah | Belum diuji |
| T17 | Riwayat | Urutan kronologis | Belum diuji |
| T18 | Dashboard | Angka sesuai database | Belum diuji |
| T19 | Filter laporan | Data mengikuti filter | Belum diuji |
| T20 | Responsif 360px | Menu dan formulir dapat digunakan | Belum diuji |
| T21 | Akses paket pelanggan lain | Ditolak | Belum diuji |
| T22 | Transisi ilegal | Ditolak | Belum diuji |
| T23 | Hapus paket aktif | Ditolak | Belum diuji |
