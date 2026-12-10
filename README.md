<p align="center">
  <img src="assets/logo_pressto.svg" alt="Logo Pressto" height="88" />
</p>

<h1 align="center">Pressto — Sistem Pre-Order Kuliner Kampus</h1>

<p align="center">
  Aplikasi web berbasis <strong>Python + Streamlit</strong> untuk memesan makanan dan minuman kantin kampus secara pre-order tanpa antre panjang di jam istirahat. Responsif untuk dibuka dari laptop maupun HP.
</p>

---

## Fitur Utama

### Mahasiswa (Pembeli)
- **Registrasi & Login Terpadu:** Daftar menggunakan email kampus (`@ui.ac.id` / `@office.ui.ac.id`) dan NPM 10 digit dengan verifikasi kode OTP, serta masuk menggunakan email maupun NPM.
- **Gacha Menu Kantin:** Rekomendasi acak makanan/minuman berdasarkan kategori, batas anggaran, dan status buka kios. Dilengkapi sistem bobot preferensi (*Suka* / *Kurang Cocok*).
- **Katalog & Info Kios Real-Time:** Pencarian menu, filter kategori, pengecekan jam operasional kios secara langsung, serta jumlah antrean aktif per kios.
- **Keranjang & Pre-Order Multi-Kios:** Pemesanan lintas kios sekaligus dengan pilihan slot pengambilan (`Secepatnya`, `Pukul 10.00`, `12.00`, `13.00`, `15.00`) dan catatan pesanan. Kios yang tutup otomatis tidak dapat dipesan.
- **Pembayaran QRIS / GoPay & Tunai:** Pemisahan tagihan otomatis per kios, tampilan QRIS/nomor GoPay masing-masing kios, unggah bukti pembayaran, dan pelacakan status (`baru` → `diproses` → `siap diambil` → `selesai`).
- **Chat Kios & Notifikasi:** Kirim pesan langsung ke penjual sebelum atau sesudah memesan, serta terima notifikasi *toast* otomatis saat status pesanan diperbarui.

### Pemilik Kios (Penjual)
- **Akun Kios Mandiri & Terisolasi:** Pendaftaran penjual menggunakan kode undangan kantin (`KANTIN2026`) sehingga pesanan, menu, chat, dan notifikasi terisolasi khusus untuk kios masing-masing.
- **Dashboard Pesanan & Antrean:** Pantau antrean aktif, verifikasi pembayaran QRIS/tunai, perbarui tahap pesanan, atau batalkan pesanan.
- **Kelola Menu, Jam Buka & QRIS Kios:** Tambah/hapus menu, atur status stok tersedia, ubah jam buka–tutup kios, serta atur nomor GoPay dan foto QRIS kios.

---

## Menjalankan Cepat

1. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Jalankan aplikasi web:**
   ```bash
   streamlit run app.py
   ```

3. **Jalankan seluruh unit test:**
   ```bash
   python -m unittest discover -s tests -t . -v
   ```

### Akun Demo Siap Pakai
| Peran | Email / NPM | Password | Keterangan |
| :--- | :--- | :--- | :--- |
| **Mahasiswa** | `mahasiswa@ui.ac.id` / `2406123456` | `mahasiswa123` | Akun pembeli bawaan |
| **Penjual (Kios 1)** | `penjual@kantin.local` | `kantin123` | Pemilik *Kios 1 (Warteg Bu Tini)* |

- **Kode Undangan Pendaftaran Penjual Baru:** `KANTIN2026` *(dapat diubah di `bagian1_akun_data/config.py`)*.

---

## Struktur Proyek

```text
Kantinpintar-projekddp1/
├── app.py                       # Pintu utama aplikasi Streamlit & navigasi  -> Orang 1
├── requirements.txt             # Daftar library Python
├── assets/
│   └── logo_pressto.svg         # Logo resmi Pressto                           -> Orang 3
├── bagian1_akun_data/           # Akun, login, OTP, penyimpanan data & tema  -> Orang 1
├── bagian2_menu_gacha/          # Katalog menu, kios, jam buka & logika gacha  -> Orang 2
├── bagian3_pesanan_bayar/       # Pre-order, QRIS/tunai, antrean, notif & chat -> Orang 3
├── data/                        # Penyimpanan data lokal (menu.csv & file JSON)
└── tests/                       # 30 unit test otomatis untuk seluruh bagian
```

---

## Catatan Teknis
- **Pengujian:** Seluruh logika inti (autentikasi, OTP, isolasi penjual per kios, jam buka kios, gacha berbobot, alur pesanan, antrean, notifikasi, QR, dan chat) telah teruji dengan **30 unit test otomatis** serta dijalankan langsung pada antarmuka web Streamlit.
- **OTP & Pembayaran:** Jika kredensial SMTP di `bagian1_akun_data/config.py` dikosongkan, kode OTP 6 digit otomatis ditampilkan di layar untuk memudahkan pengujian. Penjual dapat mengunggah foto QRIS asli atau menggunakan QR simulasi dari nomor GoPay kios.
- **Penyimpanan Data:** Data disimpan secara lokal di folder `data/` dalam format CSV dan JSON. Pada layanan *cloud hosting* gratis dengan penyimpanan sementara (*ephemeral*), perubahan data dapat kembali ke kondisi awal saat server mengalami *restart*.

---

## Tim Pengembang (DDP 1)

| Bagian | Cakupan Modul | Nama | NPM |

| **Orang 1** | Akun, Autentikasi, Penyimpanan Data, & Tampilan | Fatia Zahra Harahap | 2606805664 |
| **Orang 2** | Katalog Menu, Jam Buka Kios, & Gacha Menu | Viki Alhakim | 2606749064 |
| **Orang 3** | Pre-Order, Pembayaran QRIS/Tunai, Antrean, Chat, & Desain Logo | Jeremi Alfredo Hutapea | 2606806484 |