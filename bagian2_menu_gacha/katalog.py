"""katalog.py - KatalogMenu: kumpulan menu + kios, pencarian, simpan ke file.   PIC: Orang 2

Materi DDP 1: OOP (class dengan banyak method), list, dictionary, set,
for loop, list comprehension, sorted + lambda, if/else.
Kelas ini jadi "sumber kebenaran" menu untuk seluruh aplikasi.
"""
from bagian1_akun_data import penyimpanan
from bagian2_menu_gacha.model_menu import Kios, MenuItem


class KatalogMenu:
    def __init__(self):
        self.menu = []        # list of MenuItem
        self.kios = {}        # dict: nama kios -> objek Kios
        self.muat()

    # ---- file ----
    def muat(self):
        self.menu = [MenuItem.dari_baris(b) for b in penyimpanan.muat_menu_mentah()]
        self.kios = {}
        for nama, info in penyimpanan.muat_kios_mentah().items():
            if not isinstance(info, dict):
                info = {}
            self.kios[nama] = Kios(
                nama,
                info.get("buka", "07:00"),
                info.get("tutup", "16:00"),
                ekstra=info,
            )
        for item in self.menu:                 # kios yang belum punya jam -> pakai jam bawaan
            if item.kios not in self.kios:
                self.kios[item.kios] = Kios(item.kios)

    def simpan(self):
        penyimpanan.simpan_menu_mentah([m.ke_baris() for m in self.menu])
        data_disk = penyimpanan.muat_kios_mentah()
        gabungan = {}
        for nama, kios in self.kios.items():
            lama = data_disk.get(nama, {})
            if not isinstance(lama, dict):
                lama = {}
            # Pertahankan field pembayaran terbaru dari disk (qris_path, gopay_nomor, gopay_nama, dll.)
            entri = dict(kios.ekstra)
            entri.update({k: v for k, v in lama.items() if k not in ("buka", "tutup")})
            entri["buka"] = kios.buka
            entri["tutup"] = kios.tutup
            kios.ekstra = {k: v for k, v in entri.items() if k not in ("buka", "tutup")}
            kios.gopay_nomor = str(entri.get("gopay_nomor", "") or "")
            kios.gopay_nama = str(entri.get("gopay_nama", "") or "")
            kios.qris_path = str(entri.get("qris_path", "") or "")
            gabungan[nama] = entri
        penyimpanan.simpan_kios_mentah(gabungan)

    # ---- pencarian ----
    def cari_id(self, id_menu):
        for item in self.menu:
            if item.id == int(id_menu):
                return item
        return None

    def menu_tersedia(self, jenis=None):
        return [m for m in self.menu if m.tersedia and (jenis is None or m.jenis == jenis)]

    def cari(self, kata, jenis=None):
        """Cocokkan kata di nama menu ATAU nama kios (tidak peduli huruf besar/kecil)."""
        kata = kata.strip().lower()
        return [m for m in self.menu_tersedia(jenis)
                if kata in m.nama.lower() or kata in m.kios.lower()]

    def daftar_kios(self):
        """Nama kios yang masih punya menu tersedia, urut abjad (pakai set agar unik)."""
        return sorted({m.kios for m in self.menu_tersedia()})

    def menu_di_kios(self, nama_kios):
        isi = [m for m in self.menu_tersedia() if m.kios == nama_kios]
        return sorted(isi, key=lambda m: m.harga)          # termurah dulu

    def rentang_harga(self, nama_kios):
        harga = [m.harga for m in self.menu_di_kios(nama_kios)]
        if not harga:
            return (0, 0)
        return (min(harga), max(harga))                    # tuple

    # ---- ubah data (dipakai penjual) ----
    def kios_milik(self, user):
        """Daftar kios yang boleh dikelola oleh user."""
        return sorted(nama for nama in self.kios if user.boleh_kelola(nama))

    def menu_milik(self, user):
        """Daftar menu yang boleh dikelola oleh user."""
        return [m for m in self.menu if user.boleh_kelola(m.kios)]

    def id_baru(self):
        terbesar = 0
        for m in self.menu:
            if m.id > terbesar:
                terbesar = m.id
        return terbesar + 1

    def tambah(self, item):
        self.menu.append(item)
        if item.kios not in self.kios:
            self.kios[item.kios] = Kios(item.kios)
        self.simpan()

    def hapus(self, id_menu):
        self.menu = [m for m in self.menu if m.id != int(id_menu)]
        self.simpan()

    def set_jam_kios(self, nama_kios, buka, tutup):
        """ValueError kalau jam tidak valid (biar GUI bisa menampilkan pesan)."""
        self.kios[nama_kios].set_jam(buka, tutup)
        self.simpan()