# Matriks keterlacakan

Implementasi source tersedia; seluruh tes runtime masih belum dijalankan. Routing terpusat di shiptrack/urls.py.

| FR | Fitur | Modul/model | Template | Tes | Status |
|---|---|---|---|---|---|---|
| FR-01 | Login | accounts / Django auth | login.html | T01–T02 | Kode tersedia; belum diuji |
| FR-02 | Logout | Django auth | base.html | T03 | Kode tersedia; belum diuji |
| FR-03 | Dashboard | dashboard.views.index | dashboard.html | T18 | Kode tersedia; belum diuji |
| FR-04 | Pelanggan | customers.views / Customer | customers.html, form.html | T06–T08 | Kode tersedia; belum diuji |
| FR-05 | Pengiriman | shipments.views / Shipment | shipments.html, detail.html, form.html | T09–T12,T23 | Kode tersedia; belum diuji |
| FR-06 | Resi | shipments.services.create_shipment | detail.html | T13 | Kode tersedia; belum diuji |
| FR-07 | Status | shipments.services.change_status / TrackingHistory | form.html | T16,T22 | Kode tersedia; belum diuji |
| FR-08 | Tracking | tracking.views.track | tracking.html | T14,T15,T21 | Kode tersedia; belum diuji |
| FR-09 | Pencarian | shipments.views.filtered | filters.html | T19 | Kode tersedia; belum diuji |
| FR-10 | Riwayat | shipments.views.listing/detail | timeline.html | T17 | Kode tersedia; belum diuji |
| FR-11 | Laporan | reports.views.index | reports.html | T19 | Kode tersedia; belum diuji |
| FR-12 | Hak akses | accounts.access / User, Group | users.html | T04,T05,T21 | Kode tersedia; belum diuji |

## NFR
- NFR-01: login, checks role/object dan CSRF; belum diuji.
- NFR-02: sidebar konsisten; belum diuji visual.
- NFR-03: index, pagination, select_related; waktu pencarian belum diukur.
- NFR-04: transaction.atomic dan update bersyarat status; belum diuji.
- NFR-05: Django Forms dan constraints; belum diuji.
- NFR-06: Chrome/Firefox belum diuji.
- NFR-07: CSS media query tersedia; 360px belum diuji.
- NFR-08: enam modul fitur; routing terpusat.

Keputusan: edit paket hanya Pending untuk kedua peran staf, konfirmasi hapus menggunakan dialog browser, Bootstrap dan Chart.js melalui CDN dengan fallback CSS/data lokal. Versi patch Django akan diselesaikan pip pada instalasi; belum dapat dikunci karena paket tidak tersedia.
