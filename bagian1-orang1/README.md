# Kantin Pintar (versi web, Python + Streamlit)

Website kantin kampus: Gacha Menu, Menu, Kios (jam buka + antrean), Pre-Order, bayar QRIS/tunai, dashboard pemilik kantin.
Bisa dibuka dari HP maupun laptop.

**Mulai dari sini:** baca `PANDUAN_PEMBAGIAN_TUGAS.md` (siapa mengerjakan apa, langkah demi langkah, cara menjalankan dan memasang online).

## Menjalankan cepat
```
pip install -r requirements.txt
streamlit run app.py
```
Akun penjual demo: `penjual@kantin.local` / `kantin123` (ganti di `bagian1_akun_data/config.py`).

## Struktur
```
app.py                       pintu utama                         -> Orang 1
bagian1_akun_data/           akun, login, penyimpanan, admin     -> Orang 1
bagian2_menu_gacha/          menu, kios, jam buka, gacha         -> Orang 2   (+ folder data/)
bagian3_pesanan_bayar/       pesanan, QRIS/tunai, antrean        -> Orang 3
tests/                       tes otomatis tiap bagian
```
Tes: `python -m unittest discover -s tests -t . -v`

## Catatan
- Logika (akun, menu, jam buka, gacha, pesanan, antrean, notifikasi, QR) lolos 26 tes otomatis. Seluruh alur halaman web
  dijalankan dengan Streamlit tiruan; belum dijalankan di Streamlit asli. Kalau ada tampilan aneh, catat dan perbaiki bersama.
- QRIS masih simulasi (QRIS asli butuh merchant/payment gateway). Email kampus baru dicek formatnya.
- Data tersimpan di file. Di hosting gratis, data percobaan bisa hilang saat server restart.
