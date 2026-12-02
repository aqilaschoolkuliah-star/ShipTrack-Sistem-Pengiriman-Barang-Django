# ShipTrack — Sistem Pengiriman Barang

Project individu Praktikum Rekayasa Perangkat Lunak pertemuan 7–8, tema 3. ShipTrack merupakan aplikasi Django untuk mengelola pelanggan, paket, resi, status, tracking, dan laporan. Pelacakan berdasarkan pembaruan petugas, bukan GPS.

## Teknologi
Python 3.12 (disarankan), Django 5.2 LTS, SQLite, Django ORM, HTML/CSS/JavaScript, Bootstrap 5 dan Chart.js melalui CDN. CSS lokal tetap tersedia tanpa internet; grafik menampilkan daftar nilai bila CDN tidak dapat dimuat. Bahasa Indonesia, Asia/Jakarta, Rupiah, kg.

## Instalasi Windows (VS Code)
1. Ekstrak ZIP hingga folder `ShipTrack_Django` yang berisi `manage.py`. Buka folder tersebut di VS Code.
2. Pastikan Python 3.12 tersedia dengan `py -3.12 --version` (jika belum, instal Python 3.12).
3. Jalankan perintah berikut pada terminal PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe init_env.py
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver
```

Buka http://127.0.0.1:8000/ di browser. Tidak perlu XAMPP, Node.js, atau database server. Perintah di atas tidak membutuhkan aktivasi PowerShell. Alternatif: jalankan `setup.bat`, lalu `run.bat`. File `init_env.py` menghasilkan SECRET_KEY acak dan konfigurasi lokal `.env` jika belum ada. Jangan mengunggah `.env` atau database ke GitHub.

## Akun demonstrasi lokal
| Role | Username | Password |
|---|---|---|
| Administrator | admin | ShipTrackAdmin2026! |
| Petugas | petugas | ShipTrackPetugas2026! |
| Pelanggan | pelanggan | ShipTrackPelanggan2026! |
| Petugas kedua | petugas2 | ShipTrackPetugas2026! |
| Pelanggan kedua | pelanggan2 | ShipTrackPelanggan2026! |

Seed menghasilkan 10 profil pelanggan dan 20 paket simulasi pada instalasi baru. Seed tidak mereset akun lama atau menggandakan paket yang masih ada. Hanya untuk DEBUG=True. Ganti kredensial sebelum penggunaan sungguhan; sistem ditujukan untuk demonstrasi lokal, bukan deployment produksi.

## Fitur dan peran
Admin mengelola pelanggan, paket, akun, tracking dan laporan. Petugas menambah pelanggan/paket, mengedit paket Pending, memperbarui status, dan melihat data operasional. Pelanggan melihat paketnya sendiri. Admin dapat menghapus paket Pending saja. Edit paket dibatasi pada Pending untuk kedua peran staf agar snapshot pengiriman tidak berubah setelah diproses. Status hanya dapat diubah melalui modul status. Nomor resi dibentuk otomatis dengan kode acak dan constraint unik. Status dan riwayat disimpan dalam transaksi yang sama. CSV mengikuti filter laporan.

## Arsitektur dan folder
Browser → URL Django → views/forms/services → models/ORM → SQLite → template HTML.
- `shiptrack/`: konfigurasi dan routing.
- `accounts/`: role, akun, seed.
- `customers/`: model dan CRUD pelanggan.
- `shipments/`: model paket/riwayat, form, status, CRUD, tes.
- `dashboard/`, `tracking/`, `reports/`: statistik, pelacakan, laporan.
- `templates/`, `static/`: antarmuka.
- `docs/`: panduan dan pengujian.
- `screenshots/`: tempat menyimpan tangkapan layar aktual.

## Pengujian
```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test
```
Tes otomatis tersedia, tetapi belum dijalankan karena Django tidak tersedia pada lingkungan penyusunan ZIP. Sintaks Python diperiksa dengan compileall dan berhasil. Verifikasi browser, migration, kinerja, dan fitur secara lokal sebelum dikumpulkan. Lihat `docs/TESTING.md`.

## Troubleshooting
- `py` tidak ditemukan: instal Python dan Python Launcher, atau gunakan interpreter Python yang kompatibel.
- `No module named django`: ulangi instalasi dependency menggunakan interpreter `.venv`.
- `no such table`: jalankan migrate.
- Port 8000 terpakai: jalankan `manage.py runserver 8001` dan buka port 8001.
- Login demo gagal: pastikan seed_demo telah berjalan; akun yang sudah ada tidak direset oleh seed.
- Grafik tidak muncul: periksa internet/CDN; daftar angka fallback tetap ditampilkan.

## GitHub dan pengumpulan
Setelah menguji, simpan screenshot aktual halaman login, dashboard, data pengiriman, detail, tracking dan laporan di `screenshots/`. Buat repository kosong bernama `ShipTrack-Sistem-Pengiriman-Barang-Django`. Dari terminal folder project:
```powershell
git init
git add .
git commit -m "Implementasi ShipTrack Django"
git branch -M main
git remote add origin URL_REPOSITORY_ANDA
git push -u origin main
```
Pastikan `.env`, `.venv` dan database lokal tidak ikut terunggah. Jika repository privat, berikan akses dosen. Rekam demonstrasi layar dengan wajah presenter. Kumpulkan PDF identitas, tema, judul, link GitHub, link video, dan tanggal melalui Classroom. Hosting tidak wajib. Tidak ada repository atau video yang telah diunggah oleh penyusun ZIP.
