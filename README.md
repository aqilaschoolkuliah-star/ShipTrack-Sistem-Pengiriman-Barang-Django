
# ShipTrack - Sistem Pengiriman Barang

## Deskripsi Project

ShipTrack merupakan aplikasi berbasis web yang dikembangkan untuk memenuhi tugas individu Praktikum Rekayasa Perangkat Lunak Pertemuan 7 dan 8, Tema 3: Sistem Pengiriman Barang.

Aplikasi ini digunakan untuk mengelola data pelanggan, pengiriman barang, nomor resi, pembaruan status, pelacakan paket, riwayat pengiriman, dan laporan operasional.

Pelacakan barang dilakukan berdasarkan pembaruan status oleh petugas, bukan menggunakan GPS secara real-time.

## Identitas Mahasiswa

| Keterangan | Identitas |
|---|---|
| Nama | Arsyad Widad Aqila |
| NIM | G.231.24.0086 |
| Kelas | A2 |
| Program Studi | Teknik Informatika |
| Universitas | Universitas Semarang |
| Mata Kuliah | Rekayasa Perangkat Lunak |
| Praktikum | Pertemuan 7 dan 8 |
| Tema | Sistem Pengiriman Barang |

## Teknologi yang Digunakan

| Teknologi | Versi / Keterangan |
|---|---|
| Python | 3.14.4 |
| Django | 5.2.19 LTS |
| Database | SQLite |
| ORM | Django ORM |
| Frontend | HTML, CSS, JavaScript |
| CSS Framework | Bootstrap 5.3.3 |
| Grafik | Chart.js 4.4.8 |
| Code Editor | Visual Studio Code |
| Terminal | PowerShell |
| Version Control | Git dan GitHub |
| Arsitektur | Model-Template-View (MTV) |

Bootstrap dan Chart.js dimuat melalui CDN. CSS lokal tetap tersedia dan grafik memiliki tampilan alternatif berupa daftar nilai.

## Fitur Utama

- Login dan logout.
- Autentikasi dan pembatasan hak akses.
- Dashboard Administrator.
- Dashboard Petugas.
- Dashboard Pelanggan.
- CRUD data pelanggan.
- CRUD data pengiriman.
- Pembuatan nomor resi otomatis.
- Pembaruan status pengiriman.
- Tracking nomor resi.
- Riwayat perjalanan paket.
- Pencarian dan filter data.
- Laporan pengiriman.
- Export laporan CSV.
- Manajemen akun pengguna.
- Validasi formulir.

## Hak Akses Pengguna

| Fitur | Administrator | Petugas | Pelanggan |
|---|---|---|---|
| Login dan Logout | Ya | Ya | Ya |
| Dashboard | Ya | Ya | Ya |
| Melihat pelanggan | Ya | Ya | Tidak |
| Tambah pelanggan | Ya | Ya | Tidak |
| Edit dan hapus pelanggan | Ya | Tidak | Tidak |
| Tambah pengiriman | Ya | Ya | Tidak |
| Edit paket Pending | Ya | Ya | Tidak |
| Hapus paket Pending | Ya | Tidak | Tidak |
| Pembaruan status | Ya | Ya | Tidak |
| Tracking dan riwayat | Semua paket | Semua paket | Paket sendiri |
| Laporan | Ya | Tidak | Tidak |
| Manajemen pengguna | Ya | Tidak | Tidak |

## Alur Status Pengiriman

```text
Pending
   |
Barang Diterima
   |
Dalam Proses
   |
Dalam Pengiriman
   |
Barang Tiba di Tujuan
   |
Berhasil Diterima
```

Sistem juga mendukung status Pengiriman Gagal, pengiriman ulang, dan Dikembalikan sesuai aturan transisi yang tersedia.

## Arsitektur Sistem

ShipTrack menggunakan arsitektur Model-Template-View (MTV).

```text
Browser
   |
URL Routing Django
   |
View / Form / Service
   |
Model / Django ORM
   |
SQLite Database
```

Template Django digunakan untuk menyajikan halaman HTML berdasarkan data yang diproses oleh View.

## Struktur Folder Project

```text
ShipTrack_Django/
├── accounts/
├── customers/
├── dashboard/
├── docs/
├── reports/
├── screenshots/
├── shipments/
├── shiptrack/
├── static/
├── templates/
├── tracking/
├── .env.example
├── .gitignore
├── init_env.py
├── manage.py
├── README.md
├── requirements.txt
├── run.bat
└── setup.bat
```

## Persyaratan Sistem

- Windows 10 atau Windows 11.
- Python 3.14.
- Visual Studio Code.
- Git.
- Browser.
- Koneksi internet untuk instalasi library.

Project tidak membutuhkan XAMPP, MySQL, PostgreSQL, atau Node.js.

## Instalasi Project Baru

Clone repository:

```powershell
git clone https://github.com/aqilaschoolkuliah-star/ShipTrack-Sistem-Pengiriman-Barang-Django.git
cd ShipTrack-Sistem-Pengiriman-Barang-Django
```

Pastikan Python tersedia:

```powershell
py -3.14 --version
```

Buat virtual environment di dalam folder repository:

```powershell
py -3.14 -m venv .venv
```

Instal library:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Konfigurasi environment:

```powershell
.\.venv\Scripts\python.exe init_env.py
```

Migration database:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

Buat data demonstrasi:

```powershell
.\.venv\Scripts\python.exe manage.py seed_demo
```

Periksa konfigurasi:

```powershell
.\.venv\Scripts\python.exe manage.py check
```

Jalankan server:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Buka alamat berikut melalui browser:

http://127.0.0.1:8000/

## Konfigurasi Aktual Komputer Pengembang

Pada komputer pengembang, virtual environment berada satu tingkat di atas folder source code.

```text
ShipTrack_Django_Prak7-8RPL/
├── .venv/
└── ShipTrack_Django/
    └── manage.py
```

Lokasi project:

```powershell
cd D:\ShipTrack_Django_Prak7-8RPL\ShipTrack_Django
```

Menjalankan kembali website:

```powershell
..\.venv\Scripts\python.exe manage.py runserver
```

Metode manual tersebut telah digunakan dalam implementasi dan pengujian lokal.


## Instalasi dan Menjalankan Website Secara Otomatis

File setup.bat dan run.bat telah diperbarui untuk mendukung Python 3.14 serta mendeteksi lokasi virtual environment secara otomatis, baik di dalam folder project maupun pada direktori induk.

### Menjalankan setup otomatis

```powershell
.\setup.bat
```

Setup otomatis mencakup pemeriksaan Python, instalasi dependency, konfigurasi environment, migration database, pemeriksaan sistem Django, dan pemeriksaan dependency.

Seed otomatis dilewati untuk mempertahankan data yang sudah tersedia. Untuk instalasi baru, jalankan seed_demo secara manual menggunakan interpreter virtual environment yang sesuai.

### Menjalankan website secara otomatis

```powershell
.\run.bat
```

Buka website melalui browser:

http://127.0.0.1:8000/

### Hasil Pengujian Script Otomatis

| Pemeriksaan | Hasil |
|---|---|
| Python | 3.14.4 |
| Django | 5.2.19 |
| Eksekusi setup.bat | Berhasil |
| Eksekusi run.bat | Berhasil |
| Django System Check | No issues (0 silenced) |
| Dependency Check | No broken requirements found |
| Migration | No migrations to apply |
| Akses website | HTTP 200 |

Kedua script berhasil diuji pada lingkungan pengembangan lokal tanggal 4 Desember 2026. Pengujian instalasi baru dari repository belum dilakukan secara terpisah.


## Akun Demonstrasi Lokal

| Role | Username | Password Demo |
|---|---|---|
| Administrator | admin | ShipTrackAdmin2026! |
| Petugas | petugas | ShipTrackPetugas2026! |
| Petugas kedua | petugas2 | ShipTrackPetugas2026! |
| Pelanggan | pelanggan | ShipTrackPelanggan2026! |
| Pelanggan kedua | pelanggan2 | ShipTrackPelanggan2026! |

Akun tersebut hanya digunakan untuk demonstrasi lokal.

Seed menghasilkan data awal berupa:

- 5 akun pengguna.
- 10 profil pelanggan.
- 20 data pengiriman simulasi.

Jumlah data dapat berubah setelah operasi CRUD.

Seed hanya dijalankan pada DEBUG=True dan tidak mereset akun yang telah tersedia.

## Pengujian Sistem

Pengujian dilakukan menggunakan Python 3.14.4 dan Django 5.2.19.

Perintah pengujian pada komputer pengembang:

```powershell
..\.venv\Scripts\python.exe manage.py check
..\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
..\.venv\Scripts\python.exe manage.py test
```

Untuk instalasi baru dengan virtual environment di dalam repository, gunakan .\.venv sebagai pengganti ..\.venv.

### Hasil Pengujian Aktual

| Pemeriksaan | Hasil |
|---|---|
| Django System Check | No issues (0 silenced) |
| Migration Check | No changes detected |
| Total pengujian otomatis | 26 |
| Pengujian berhasil | 26 |
| Pengujian gagal | 0 |
| Persentase keberhasilan otomatis | 100% |
| Status akhir | OK |

Pengujian mencakup autentikasi, hak akses, CRUD, nomor resi, tracking, pembaruan status, riwayat pengiriman, dashboard, dan filter laporan.

Pengujian antarmuka dilakukan melalui Google Chrome. Tampilan dashboard mobile telah diperiksa, sedangkan pengujian responsivitas menyeluruh, Firefox, dan target kinerja masih memerlukan verifikasi tambahan.

## Screenshot Website

Sebanyak 18 tangkapan layar aktual tersedia pada folder [screenshots](screenshots/).

### Halaman Login

![Halaman Login](screenshots/01_Login.png)

### Dashboard Administrator

![Dashboard Administrator](screenshots/02_Dashboard_Administrator.png)

### Data Pengiriman

![Data Pengiriman](screenshots/04_Data_Pengiriman.png)

### Hasil Tambah Pengiriman

![Tambah Pengiriman](screenshots/05b_Hasil_Tambah_Pengiriman.png)

### Tracking Barang

![Tracking Barang](screenshots/12_Tracking_Barang.png)

### Laporan Pengiriman

![Laporan Pengiriman](screenshots/14_Laporan_Pengiriman.png)

### Tampilan Mobile

![Tampilan Mobile](screenshots/17_Tampilan_Mobile.png)

Dokumentasi lengkap tersedia pada [README Screenshot](screenshots/README.md).

## Keamanan Aplikasi

- Django Authentication.
- Pemeriksaan hak akses berdasarkan peran.
- CSRF Protection.
- Password hashing.
- Validasi input.
- Pembatasan akses paket pelanggan.
- Nomor resi unik.
- Transaksi database untuk pembaruan status dan riwayat.
- Konfigurasi rahasia melalui file .env.

File .env, db.sqlite3, dan virtual environment tidak boleh diunggah ke repository publik.

Project ditujukan untuk demonstrasi lokal. Konfigurasi dan kredensial demonstrasi tidak boleh digunakan langsung pada lingkungan produksi.

## Troubleshooting

| Masalah | Solusi |
|---|---|
| Python tidak ditemukan | Periksa py --version |
| Django tidak ditemukan | Instal requirements.txt menggunakan interpreter virtual environment |
| manage.py tidak ditemukan | Masuk ke folder source code |
| No such table | Jalankan manage.py migrate |
| Port 8000 digunakan | Jalankan manage.py runserver 8001 |
| Login gagal | Periksa akun dan hasil seed_demo |
| Grafik tidak tampil | Periksa koneksi CDN |
| Aktivasi PowerShell diblokir | Gunakan interpreter virtual environment secara langsung |

## Dokumentasi Project

- [Source Code GitHub](https://github.com/aqilaschoolkuliah-star/ShipTrack-Sistem-Pengiriman-Barang-Django)
- [Screenshot Website](screenshots/)
- [Dokumentasi Pengujian](docs/TESTING.md)
- [Panduan Pengguna](docs/USER_GUIDE.md)
- [Dokumentasi Database](docs/DATABASE.md)

## Video Demonstrasi

Video demonstrasi project tersedia melalui tautan berikut:

[Video Demonstrasi ShipTrack](https://drive.google.com/file/d/1SxmP3qLDKQIlo7lkTySkkxVcebBCqyAd/view?usp=sharing)

## Kesimpulan

ShipTrack berhasil diimplementasikan dan dijalankan secara lokal menggunakan Python 3.14.4, Django 5.2.19, serta SQLite.

Sistem menyediakan pengelolaan pelanggan, pengiriman barang, pelacakan nomor resi, pembaruan status, dan laporan berdasarkan hak akses pengguna.

Sebanyak 26 pengujian otomatis berhasil dijalankan. Source code dan dokumentasi screenshot telah diunggah ke GitHub sebagai bagian dari pengumpulan tugas praktikum.

## Pengembang

Arsyad Widad Aqila

G.231.24.0086 - A2

Teknik Informatika

Universitas Semarang

2026
