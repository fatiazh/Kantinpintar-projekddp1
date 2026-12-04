# Bagian 2 - Dapur menu dan gacha (Orang 2)

## Kamu mengurus apa? (bahasa sehari-hari)
Bayangkan kamu adalah **pengurus daftar menu kantin dan si pengocok undian**. Tugasmu:
1. Menyiapkan data menu dan kios (termasuk jam buka).
2. Membuat fitur pencarian menu.
3. Membuat "gacha": memilihkan makanan secara acak sesuai selera (filter).
4. Membuat halaman Kios: pilih kios, lalu terlihat menu di kios itu, lengkap dengan jam buka dan jumlah antrean.

## Berkas milikmu
| Berkas | Fungsinya, dengan kata sederhana |
|---|---|
| `../data/menu.csv` | Daftar menu contoh (31 menu). Bisa dibuka di Excel. |
| `../data/kios.json` | Jam buka dan tutup tiap kios. |
| `model_menu.py` | Cetakan data: `MenuItem` (satu menu) dan `Kios` (satu kios, bisa menjawab "sedang buka atau tutup?"). |
| `katalog.py` | Buku besar menu: mencari, menambah, menghapus, mengelompokkan menu per kios. |
| `logika_gacha.py` | Mesin undian: menyaring menu, mengacak dengan bobot, tidak mengulang menu yang sama. |
| `halaman_gacha.py` | Halaman Gacha. Fix makan ini langsung memasukkan ke keranjang. |
| `halaman_katalog.py` | Halaman Menu dengan kotak pencarian. |
| `halaman_kios.py` | Halaman Kios. |

## Cara kerja gacha, mudah dibayangkan
- Setiap menu seperti punya **tiket undian**. Awalnya semua punya 10 tiket.
- Saat kamu menekan **Fix makan ini**, tiket menu itu jadi 1 (jarang muncul lagi), sedangkan tiket menu lain naik 2. Jadi kamu tidak bosan.
- Saat menekan **Acak lagi**, menu yang baru muncul tidak muncul lagi. Kalau semua sudah muncul, putaran dimulai dari awal. Aplikasi tidak pernah macet.

## Hal yang harus bisa kamu jelaskan saat presentasi
1. Beda `MenuItem` (satu menu) dan `KatalogMenu` (kumpulan menu).
2. Cara jam buka dihitung (jam sekarang dibandingkan dengan jam buka dan tutup).
3. Kenapa ada dua aturan: tidak mengulang saat acak lagi, dan tiket yang berubah saat Fix.

## Cara mengetes bagianmu
```
python -m unittest tests.test_bagian2 -v
```

## Tantangan (pilih satu)
- Filter "hanya kios yang sedang buka".
- Tombol urutkan menu (termurah atau termahal).
- Tombol "kejutkan aku" yang mengabaikan filter harga.
