# Bagian 1 - Pintu masuk dan pengatur (Orang 1)

## Kamu mengurus apa? (bahasa sehari-hari)
Bayangkan kamu adalah **penjaga pintu sekaligus admin kantin**. Tugasmu:
1. Memastikan hanya mahasiswa yang punya email kampus dan NPM yang boleh masuk.
2. Menyimpan semua data (akun, menu, pesanan) ke file supaya tidak hilang.
3. Membuat halaman untuk pemilik kantin mengatur menu dan jam buka kios.
4. Menyambungkan semua bagian menjadi satu aplikasi (`app.py`).

## Berkas milikmu
| Berkas | Fungsinya, dengan kata sederhana |
|---|---|
| `config.py` | Buku pengaturan. Semua angka dan aturan ditulis di sini (domain email kampus, panjang NPM, jam ambil pesanan). |
| `util.py` | Alat kecil. Contohnya mengubah 15000 menjadi "Rp15.000". |
| `penyimpanan.py` | Tukang arsip. Membaca dan menulis file CSV (menu) dan JSON (akun, pesanan). |
| `pengguna.py` | Cetakan data orang: `Pengguna`, lalu `Pembeli` dan `Penjual` yang menurunkan sifatnya. |
| `autentikasi.py` | Penjaga pintu. Mengecek pendaftaran dan login. |
| `halaman_login.py` | Halaman masuk dan daftar yang dilihat orang. |
| `halaman_kelola.py` | Halaman penjual: ubah harga, tandai habis, tambah menu, atur jam buka kios. |
| `notifikasi.py` | Pemberi kabar. Memunculkan pop-up kalau ada pesanan baru. |
| `../app.py` | Pintu utama yang menyambungkan semuanya. |

## Hal yang harus bisa kamu jelaskan saat presentasi
1. Kenapa password tidak disimpan apa adanya? (Disimpan dalam bentuk acak yang tidak bisa dibalik.)
2. Apa bedanya `Pembeli` dan `Penjual`, dan apa yang sama dari keduanya? (Sama-sama turunan `Pengguna`.)
3. Apa saja yang dicek saat mahasiswa mendaftar? (Nama, email kampus, NPM 10 angka, password, belum terdaftar.)
4. Bagaimana data disimpan ke file dan dibaca lagi?

## Cara mengetes bagianmu
```
python -m unittest tests.test_bagian1 -v
```
Kalau semua tertulis `OK`, bagianmu aman.

## Tantangan (pilih satu supaya ini benar-benar karyamu)
- Fitur ganti password.
- Batas salah login (misalnya 5 kali salah, tunggu 1 menit).
- Tombol "lihat password" di halaman login.
