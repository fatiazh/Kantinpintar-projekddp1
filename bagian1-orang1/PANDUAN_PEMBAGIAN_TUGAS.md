# Panduan Pembagian Tugas: Kantin Pintar (versi web)

Panduan ini ditulis untuk pemula. Baca pelan-pelan dari atas. Kalau ada kata yang asing, lihat bagian "Kamus mini" di nomor 3.

---

## 1. Apa yang kalian buat?

Sebuah **website kantin kampus** yang bisa dibuka dari HP maupun laptop.

- Mahasiswa bisa **memilih makanan secara acak** (gacha) sesuai selera, melihat **menu per kios**, melihat **jam buka** dan **jumlah antrean** tiap kios, lalu **memesan** (Pre-Order) dan **membayar** pakai QRIS atau tunai.
- Pemilik kantin punya halaman sendiri untuk **melihat pesanan masuk**, mengonfirmasi pembayaran, mengubah status pesanan, dan mengatur menu serta jam buka.
- Untuk masuk, mahasiswa memakai **email kampus dan NPM**, supaya pesanan jelas siapa pemesannya.

Website ini dibuat dengan **Python**, memakai alat bernama **Streamlit** yang mengubah kode Python menjadi halaman web.

---

## 2. Siapa mengerjakan apa?

Bayangkan aplikasi ini seperti kantin sungguhan. Tiap orang memegang satu posisi.

| | Orang 1: penjaga pintu dan admin | Orang 2: pengurus menu dan pengocok undian | Orang 3: kasir dan petugas pesanan |
|---|---|---|---|
| **Apa yang orang lihat dari hasil kerjamu** | Halaman login dan daftar. Halaman penjual untuk mengatur menu dan jam buka kios. | Halaman Gacha, halaman Menu (bisa dicari), dan halaman Kios. | Halaman Keranjang, halaman Pesanan Saya (ada QR), dan Dashboard pemilik kantin. |
| **Apa yang terjadi di balik layar** | Mengecek email kampus dan NPM, menyimpan password dengan aman, menyimpan semua data ke file, menampilkan pop-up pemberitahuan. | Menyaring menu sesuai filter, mengacak dengan adil, mengingat makanan yang baru dimakan, menghitung kios buka atau tutup. | Menghitung total belanja, mengatur status pesanan, mengirim kabar ke penjual dan pembeli, menghitung antrean tiap kios. |
| **Folder milikmu** | `bagian1_akun_data` dan file `app.py` | `bagian2_menu_gacha` dan folder `data` | `bagian3_pesanan_bayar` |
| **Contoh kalimat saat presentasi** | "Bagian saya memastikan hanya mahasiswa asli yang bisa memesan." | "Bagian saya membantu mahasiswa memutuskan makan apa tanpa bingung." | "Bagian saya mengurus pesanan dari dipesan sampai diambil." |
| **Mulai kerja** | Minggu 1 | Minggu 1 | Minggu 2 (lihat jadwal) |

Setiap folder punya file `PANDUAN_BAGIAN_X.md` yang menjelaskan isi folder itu dengan bahasa sederhana. Bacalah punyamu.

**Kenapa pembagiannya begini?** Tiap orang punya file sendiri, jadi kalian hampir tidak pernah mengedit file yang sama dan tidak akan saling menimpa pekerjaan.

---

## 3. Kamus mini

| Kata | Artinya, dengan perumpamaan |
|---|---|
| **GitHub** | Google Drive khusus untuk kode. Semua anggota menyimpan dan mengambil kode dari sini. |
| **Repository (repo)** | Satu folder proyek di GitHub. Isinya semua kode kalian. |
| **Commit** | Menyimpan satu "titik simpan" dengan catatan. Seperti save game yang diberi nama, misalnya "selesai bikin halaman login". |
| **Push** | Mengirim titik simpan dari laptop ke GitHub. |
| **Pull** | Mengambil pembaruan terbaru dari GitHub ke laptop. |
| **Branch** | Salinan kerja pribadi. Kamu bekerja di salinanmu supaya tidak mengacaukan milik teman. |
| **Pull request** | Permintaan "tolong periksa pekerjaanku, lalu gabungkan ke yang utama". Teman satu tim yang memeriksa. |
| **Terminal** | Jendela hitam tempat mengetik perintah ke komputer. |

---

## 4. Persiapan (dilakukan semua anggota)

Lakukan satu per satu.

1. **Pasang Python.** Buka python.org/downloads, unduh, lalu pasang. Di layar pertama, **centang kotak "Add Python to PATH"**, baru klik Install.
2. **Pasang VS Code** (tempat membaca dan mengedit kode). Unduh dari code.visualstudio.com.
3. **Pasang Git.** Unduh dari git-scm.com, lalu pasang dengan menekan Next terus.
4. **Buat akun GitHub** di github.com (gratis). Pakai nama yang mudah dikenali dosen.
5. **Cek Python:** buka Terminal (di Windows: tekan tombol Windows, ketik `cmd`, Enter). Ketik `python --version` lalu Enter. Kalau muncul angka versi, berhasil.

---

## 5. Hari pertama: menyiapkan tempat kerja bersama

### Dilakukan Orang 1

1. Buka github.com, klik tanda **+** di pojok kanan atas, pilih **New repository**.
2. Beri nama, misalnya `kantin-pintar`. Pilih **Public**. Centang **Add a README file**. Klik **Create repository**.
3. Klik **Settings**, lalu **Collaborators**, lalu **Add people**. Masukkan nama akun GitHub Orang 2 dan Orang 3. Mereka akan menerima undangan lewat email. Minta mereka menerimanya.
4. Unduh file `bagian1-orang1.zip`, lalu ekstrak (klik kanan, **Extract All**).
5. Buka repo di GitHub, klik **Add file**, lalu **Upload files**. Seret seluruh isi folder hasil ekstrak ke halaman itu. Klik **Commit changes**.

Selesai. Kode Orang 1 sudah ada di GitHub.

### Dilakukan Orang 2 dan Orang 3

Tunggu Orang 1 selesai dan kamu sudah menerima undangan. Lalu lakukan langkah di bagian 6.

---

## 6. Cara memasukkan bagianmu ke GitHub

Ada dua cara. Pilih salah satu. **Cara A paling mudah.**

### Cara A: lewat tombol (tanpa mengetik perintah)

1. Ekstrak file zip bagianmu (misalnya `bagian2-orang2.zip`).
2. Buka repo kalian di GitHub (alamat: `github.com/akun-orang-1/kantin-pintar`).
3. Klik **Add file**, lalu **Upload files**.
4. Seret isi folder hasil ekstrak (folder bagianmu, `tests`, dan `data` kalau ada) ke halaman itu.
5. Di kotak bawah, tulis catatan singkat, misalnya `Menambah bagian menu dan gacha`.
6. Pilih **Create a new branch for this commit**, beri nama misalnya `bagian-menu-gacha`, lalu klik **Propose changes**.
7. Klik **Create pull request**. Minta satu teman memeriksanya, lalu klik **Merge pull request** (gabungkan).

### Cara B: lewat Terminal (lebih rapi, hasilnya sama)

Ganti `akun-orang-1` dan `nama-branch-mu` dengan yang sesuai.

```
git clone https://github.com/akun-orang-1/kantin-pintar.git
cd kantin-pintar
git checkout -b nama-branch-mu
```
Lalu salin isi zip bagianmu ke dalam folder `kantin-pintar` ini. Setelah itu:

```
git add .
git commit -m "Menambah bagian menu dan gacha"
git push -u origin nama-branch-mu
```
Buka GitHub, akan muncul tombol hijau **Compare & pull request**. Klik, minta teman memeriksa, lalu gabungkan.

**Tips:**
- Commit **sering dan kecil**. Misalnya satu commit setiap selesai satu file. Catatan commit bisa kalian lihat di folder panduan masing-masing bagian ("Saran urutan commit").
- Jangan pernah mengubah file milik temanmu tanpa memberi tahu dia.
- Kontribusi tiap orang akan terlihat di GitHub, jadi dosen bisa melihat pembagian kerja kalian.

---

## 7. Jadwal 4 minggu

| Minggu | Orang 1 | Orang 2 | Orang 3 |
|---|---|---|---|
| **1** | Siapkan repo. Kerjakan penyimpanan data, akun, dan login. | Siapkan data menu dan kios. Kerjakan cetakan menu, katalog, dan mesin gacha. | Baca panduan. Pahami alur pesanan. Siapkan cetakan pesanan. |
| **2** | Halaman login. Halaman kelola menu dan jam buka. | Halaman Gacha, Menu, dan Kios. | Mesin pesanan: buat pesanan, ubah status, bayar, notifikasi, antrean. |
| **3** | `app.py`, notifikasi, gabungkan semua. | Rapikan, tambah tantangan. | Halaman Keranjang, Pesanan Saya, dan Dashboard. |
| **4** | Coba bersama dari HP, pasang online, perbaiki masalah. | Siapkan bahan presentasi bagianmu. | Siapkan bahan presentasi bagianmu. |

Orang 2 dan 3 bisa mulai lebih awal karena kode contohnya sudah ada. Tugas kalian: **baca, pahami, jalankan, ubah sedikit (kerjakan satu tantangan), lalu commit sendiri**.

---

## 8. Cara menjalankan website

### a. Di laptop sendiri
1. Buka Terminal di folder proyek. Cara mudah: buka folder di File Explorer, klik kolom alamat di atas, ketik `cmd`, tekan Enter.
2. Ketik (cukup sekali di awal):
   ```
   pip install -r requirements.txt
   ```
3. Jalankan:
   ```
   streamlit run app.py
   ```
4. Browser terbuka sendiri. Kalau tidak, buka alamat `http://localhost:8501`.
5. Untuk mencoba **pemilik kantin**, login dengan `penjual@kantin.local` dan password `kantin123`.
6. Untuk berhenti, tekan `Ctrl` dan `C` bersamaan di Terminal.

### b. Dibuka dari HP (satu Wi-Fi dengan laptop)
1. Jalankan website di laptop seperti di atas.
2. Lihat tulisan **Network URL** di Terminal, misalnya `http://192.168.1.5:8501`.
3. Ketik alamat itu di browser HP. HP dan laptop harus memakai **Wi-Fi yang sama**.
4. Kalau tidak terbuka, kemungkinan Windows memblokir. Saat Windows bertanya soal izin Python, pilih **Allow**.

### c. Dipasang online supaya semua orang bisa membuka (paling bagus untuk demo)
1. Pastikan seluruh kode sudah ada di GitHub (repo `Public`).
2. Buka **share.streamlit.io**, lalu klik **Continue with GitHub** dan masuk.
3. Klik **Create app**. Pilih repo `kantin-pintar`, pilih branch `main`, pada **Main file path** ketik `app.py`.
4. Klik **Deploy**. Tunggu beberapa menit.
5. Kalian dapat satu alamat web. Alamat itu bisa dibuka dari HP siapa pun.

**Hal yang perlu diketahui tentang cara c:**
- Data (akun dan pesanan) tersimpan di server selama website menyala. Penjual di laptop dan pembeli di HP **bisa saling terhubung** karena memakai server yang sama.
- Kalau website tertidur (lama tidak dipakai) atau dipasang ulang, **data akun dan pesanan yang dibuat selama demo akan hilang**. Menu dan jam kios tetap ada.
- Jadi sebelum demo, **buka alamatnya dulu** supaya website bangun, lalu buat akun demo.

---

## 9. Daftar cek akhir

**Orang 1**
- [ ] Mahasiswa dengan email Gmail ditolak saat mendaftar.
- [ ] NPM yang bukan 10 angka ditolak.
- [ ] Login dengan email maupun NPM berhasil.
- [ ] Penjual bisa mengubah harga, menandai menu habis, dan menambah menu.
- [ ] Penjual bisa mengubah jam buka kios.
- [ ] `python -m unittest tests.test_bagian1` hasilnya OK.

**Orang 2**
- [ ] Gacha menampilkan menu sesuai filter.
- [ ] Menekan "Acak lagi" tidak memunculkan menu yang sama berturut-turut.
- [ ] "Fix makan ini" langsung memasukkan ke keranjang sesuai jumlah porsi.
- [ ] Halaman Kios menampilkan jam buka, status buka atau tutup, dan antrean.
- [ ] `python -m unittest tests.test_bagian2` hasilnya OK.

**Orang 3**
- [ ] Pesanan berhasil dibuat dari keranjang.
- [ ] QR muncul untuk pembayaran QRIS.
- [ ] Penjual mendapat pop-up saat ada pesanan baru dan saat pembeli menekan "Saya sudah bayar".
- [ ] Pesanan tidak bisa diselesaikan sebelum dikonfirmasi lunas.
- [ ] Antrean kios bertambah saat ada pesanan baru dan berkurang saat pesanan siap diambil.
- [ ] `python -m unittest tests.test_bagian3` hasilnya OK.

**Bersama**
- [ ] Coba dari HP: pembeli memesan, penjual (di laptop) melihat dan mengurus pesanan.
- [ ] Semua anggota sudah melakukan minimal beberapa commit atas namanya sendiri.

---

## 10. Kalau ada masalah

| Yang terjadi | Yang perlu dilakukan |
|---|---|
| Muncul tulisan `'python' is not recognized` | Python belum terpasang dengan benar. Pasang ulang dan centang "Add Python to PATH". Atau coba ketik `py` sebagai pengganti `python`. |
| Muncul tulisan `'streamlit' is not recognized` | Jalankan dulu `pip install -r requirements.txt`. |
| Muncul `ModuleNotFoundError` | Sama: jalankan `pip install -r requirements.txt`. |
| Terminal tidak berada di folder proyek | Tutup, lalu buka lagi dengan cara di bagian 8a langkah 1. |
| Ingin mengulang dari nol (hapus akun dan pesanan percobaan) | Hentikan website, hapus file `data/users.json` dan `data/pesanan.json`, lalu jalankan lagi. |
| Tombol di Streamlit tampak aneh atau terpotong | Tekan tombol refresh browser. Kalau masih aneh, catat dan tanyakan ke asisten dengan menyertakan tangkapan layar. |
| Bingung dengan GitHub | Pakai Cara A (lewat tombol) di bagian 6. Hasilnya sama. |

---

## 11. Saat presentasi

Setiap orang menjelaskan bagiannya sendiri, sekitar 2 sampai 3 menit.

1. Tunjukkan layarnya (halaman yang kamu buat).
2. Jelaskan apa yang terjadi di balik layar, dengan 3 pertanyaan di panduan bagianmu (bagian "Hal yang harus bisa kamu jelaskan").
3. Tunjukkan kodenya sedikit: pilih satu fungsi atau satu class, jelaskan baris demi baris.
4. Sebutkan satu tantangan yang kamu kerjakan sendiri.

Yang dinilai biasanya: apakah kalian **paham kode yang dikumpulkan**. Karena itu jangan hanya menjalankan, **baca dan coba ubah sedikit** supaya kalian bisa menjelaskannya.
