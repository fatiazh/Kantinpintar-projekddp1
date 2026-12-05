# Bagian 3 - Kasir dan pesanan (Orang 3)

## Kamu mengurus apa? (bahasa sehari-hari)
Bayangkan kamu adalah **kasir dan petugas pesanan**. Tugasmu mengurus semua yang terjadi setelah mahasiswa memilih makanan:
1. Keranjang dan pemesanan (Pre-Order).
2. Pembayaran: QRIS (QR muncul) atau tunai.
3. Memberi kabar ke penjual dan pembeli (notifikasi).
4. Menghitung jumlah antrean tiap kios.
5. Dashboard untuk pemilik kantin.

## Berkas milikmu
| Berkas | Fungsinya, dengan kata sederhana |
|---|---|
| `model_pesanan.py` | Cetakan data: `ItemPesanan` (satu baris pesanan) dan `Pesanan` (satu struk). |
| `manajer_pesanan.py` | Otak kasir: membuat pesanan, mengubah status, mengonfirmasi bayar, mengirim notifikasi, menghitung antrean. |
| `pembayaran.py` | Membuat gambar QR. |
| `halaman_keranjang.py` | Halaman keranjang dan form pemesanan. |
| `halaman_pesanan_saya.py` | Halaman pembeli melihat status dan membayar. |
| `halaman_dashboard.py` | Halaman pemilik kantin melihat dan mengurus pesanan. |

## Perjalanan satu pesanan
1. Pembeli menekan **Pesan sekarang** -> penjual dapat pop-up "pesanan baru".
2. Kalau QRIS: QR muncul, pembeli bayar lalu menekan **Saya sudah bayar** -> penjual dapat pop-up "sudah bayar".
3. Penjual menekan **Konfirmasi QRIS masuk** (atau **Terima tunai**) -> pembeli dapat pop-up.
4. Penjual mengubah status: baru -> diproses -> siap diambil -> selesai.
   Aturan: pesanan belum boleh selesai kalau belum lunas.
5. Pembeli boleh membatalkan hanya kalau pesanan masih baru dan belum dibayar.

## Soal antrean
Antrean sebuah kios = jumlah pesanan yang berstatus **baru** atau **diproses** dan berisi menu dari kios itu. Satu pesanan dihitung satu kali walaupun isinya 5 porsi. Begitu pesanan **siap diambil**, ia keluar dari antrean.

## Hal yang harus bisa kamu jelaskan saat presentasi
1. Kenapa harga dihitung ulang dari data menu, bukan dari layar? (Supaya tidak bisa dicurangi.)
2. Kenapa pesanan belum bisa selesai kalau belum lunas?
3. Bagaimana antrean dihitung?
4. Bagaimana notifikasi sampai ke penjual? (Disimpan di file, lalu dibaca halaman penjual tiap 4 detik.)

## Cara mengetes bagianmu
```
python -m unittest tests.test_bagian3 -v
```

## Tantangan (pilih satu)
- Perkiraan waktu tunggu (antrean x rata-rata menit per pesanan).
- Batas pesanan: tolak PO kalau antrean satu kios lebih dari 10.
- Riwayat pesanan dengan filter tanggal.
