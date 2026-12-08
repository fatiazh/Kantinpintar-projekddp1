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
        for nama, jam in penyimpanan.muat_kios_mentah().items():
            self.kios[nama] = Kios(nama, jam.get("buka", "07:00"), jam.get("tutup", "16:00"))
        for item in self.menu:                 # kios yang belum punya jam -> pakai jam bawaan
            if item.kios not in self.kios:
                self.kios[item.kios] = Kios(item.kios)

    def simpan(self):
        penyimpanan.simpan_menu_mentah([m.ke_baris() for m in self.menu])
        penyimpanan.simpan_kios_mentah({n: k.ke_dict() for n, k in self.kios.items()})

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