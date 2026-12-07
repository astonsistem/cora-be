# Panduan Singkat CORA: Admin dan Branch Manager

Admin = Operasional Manager (OM). BM = Branch Manager.

## Menu yang bisa dipakai

| Menu | Admin | BM |
|------|:-----:|:--:|
| Dashboard | ya | ya |
| Master Data (Users, Sources, Categories, Companies, Branches) | ya | tidak |
| Customer (daftar, post ASIS) | ya | ya |
| Customer: Sync ASIS, Reset Data, Hapus | ya | tidak |
| Customer Visit | ya | ya |
| Voucher (buat dan atur voucher) | ya | tidak |
| Redeem Voucher | ya | ya |
| Laporan | ya | ya |
| Activity Log | ya | sesuai izin |

---

## A. Login (semua)

1. Buka halaman login, isi username dan password.
2. Klik kotak **persetujuan**. Syarat akan terbuka, baca sampai selesai lalu setujui.
3. Kotak persetujuan tercentang, tombol **Login** aktif. Klik **Login**.

---

## B. Panduan Branch Manager

### B1. Melihat customer visit
1. Sidebar **Customer** > **Customer Visit**.
2. Pakai kotak cari (nama, telepon, atau kode voucher) dan filter source, kategori, status, atau tanggal.
3. Kolom **Kode Voucher** berisi "-" kalau customer belum mengklaim voucher. Itu normal.

### B2. Memposting customer ke ASIS
1. Sidebar **Customer** > **Customer**.
2. Cari customer yang statusnya **Belum Posted**.
3. **Satu customer:** klik **Post ASIS** di barisnya, lalu **Post ke ASIS**.
4. **Banyak customer:** centang kotak di baris customer (atau **Pilih semua di halaman ini**), klik **Post terpilih ke ASIS**, konfirmasi. Tunggu sampai selesai, jangan tutup halaman.
5. Kalau ada yang gagal, alasannya muncul dan customer itu tetap terpilih untuk dicoba lagi.
6. Posting gagal dengan pesan "Branch/Category belum tersinkron": minta admin menjalankan **Sync ASIS**.

### B3. Mengklaim voucher di outlet (Redeem Voucher)
1. Sidebar **Redeem Voucher**.
2. Masukkan **kode voucher** customer.
3. Kolom **Outlet** otomatis terkunci ke cabang akunmu. Kamu tidak perlu memilih.
4. Klik klaim, lalu konfirmasi.
5. Muncul "Voucher ini tidak berlaku di outlet kamu": voucher itu memang tidak berlaku di cabangmu, jangan dilayani.
6. Salah klaim? Selama voucher belum digunakan, klaim bisa dibatalkan dari halaman yang sama.

### B4. Menandai voucher sudah digunakan
1. Di halaman **Customer Visit**, klik **Klaim Voucher** di bagian atas.
2. Cari nama, kode, atau outlet di kotak cari.
3. Klik tombol centang hijau pada klaim berstatus **CLAIMED**, lalu **Ya, tandai**. Setelah itu klaim tidak bisa dibatalkan.
4. Klaim bertanda peringatan (misalnya "No. HP sudah terdaftar atas nama lain") tidak bisa kamu setujui. Teruskan ke OM.

---

## C. Panduan Admin (OM)

Admin bisa semua langkah di bagian B, ditambah:

### C1. Menyiapkan master data
1. Sidebar **Master Data**: isi **Companies**, **Branches**, **Categories**, **Sources**, lalu **Users**.
2. Urutan ini penting: branch butuh company, user butuh company dan branch.

### C2. Sync data dari ASIS
1. Sidebar **Customer** > **Customer** > **Sync ASIS**.
2. Klik **Mulai Sync**. Prosesnya berjalan di background dan bisa lama, jangan tutup halaman sampai selesai.
3. Ringkasan (Created, Updated, Linked, Missing, Skipped) tampil di akhir.
4. Customer berstatus **Missing di ASIS** bisa dicek ulang dengan tombol refresh di barisnya.

### C3. Membuat QR customer
1. Buka **Customer Visit** > tombol **QR**.
2. **Isi cabang (branch) QR.** Ini penting: tanpa cabang, customer baru dari QR tidak otomatis masuk Master Customer kalau company punya lebih dari satu cabang. Gunakan satu QR per cabang.
3. Pilih source, kategori, dan voucher (satu atau beberapa), lalu simpan.
4. Aktifkan QR, cetak atau bagikan. Kunci QR bila sudah final supaya tidak berubah tidak sengaja.

### C4. Mengatur voucher
1. Sidebar **Voucher**, buat voucher (nama, kuota, masa berlaku, cabang yang berlaku).
2. Kuota berkurang saat kode diterbitkan ke customer, bukan saat ditukar.
3. Voucher yang sudah tidak dipakai bisa diarsipkan.

### C5. Menyetujui klaim yang bertanda peringatan
1. **Customer Visit** > **Klaim Voucher**.
2. Periksa klaim berperingatan: pastikan nomor dan nama benar milik customer itu.
3. Kalau benar, klik tombol centang hijau lalu **Ya, tandai**.

### C6. Menghapus atau mereset customer
- **Hapus** (ikon tempat sampah di baris): customer pindah ke halaman Deleted. Kalau masih punya visit, ada konfirmasi tambahan untuk ikut menghapus visit secara permanen.
- **Reset Data**: menghapus semua customer pada cabang yang dipilih, lalu diisi ulang lewat Sync ASIS. Customer yang belum diposting tidak akan kembali. Gunakan hanya bila benar-benar perlu.

---

## D. Masalah umum

| Gejala | Penyebab dan tindakan |
|--------|----------------------|
| Kotak persetujuan tidak tercentang | Buka syarat dulu sampai selesai, lalu setujui. Kalau masih gagal, refresh halaman. |
| Halaman lama lalu "Failed to fetch" | Tunggu sebentar dan muat ulang. Kalau sering, laporkan ke admin teknis. |
| Kode voucher "-" di Customer Visit | Customer belum mengklaim voucher. |
| Visit tidak punya data customer | QR belum diset cabangnya. Admin perlu mengisi cabang QR. |
| Posting ASIS gagal: belum tersinkron | Admin menjalankan **Sync ASIS**, lalu coba posting lagi. |
