"""logika_gacha.py - Mesin gacha: filter, acak berbobot, eliminasi sesi, bobot.   PIC: Orang 2

Materi DDP 1: OOP (class PengacakMenu), for & WHILE loop, if/elif/else,
list, dictionary, tuple, fungsi dengan parameter default dan **kwargs, modul random.
Tidak ada kode GUI di sini -> mudah dites.

Aturan:
  * Acak lagi  -> menu yang barusan muncul tidak muncul lagi di sesi itu.
  * Semua menu sudah muncul -> sesi di-reset (tidak pernah error / buntu).
  * Fix makan ini -> bobot menu itu turun jadi 1, menu lain naik +2 (maks 10).
"""
import random


class PengacakMenu:
    BOBOT_AWAL = 10
    BOBOT_MIN = 1
    BOBOT_MAKS = 10
    TAMBAH = 2

    def __init__(self, bobot=None):
        self.bobot = dict(bobot or {})     # {id_menu (str): bobot}
        self.sudah_muncul = []             # id menu yang sudah tampil di sesi ini

    def reset_sesi(self):
        self.sudah_muncul = []

    # ---- 1. filter ----
    @staticmethod
    def saring(daftar_menu, jenis, harga_min=0, harga_maks=10**9, cuaca=None, **filter_lain):
        """Ambil menu `jenis` yang tersedia dan lolos semua filter.

        filter_lain contoh: berkuah=True, rasa="asin", berat=False, pedas=False,
        cepat_saji=True, karbo="nasi", suhu="dingin".  Nilai None = tidak difilter.
        """
        hasil = []
        for item in daftar_menu:
            if item.jenis != jenis or not item.tersedia:
                continue
            if item.harga < harga_min or item.harga > harga_maks:
                continue
            # menu tanpa info cuaca dianggap cocok untuk semua cuaca
            if cuaca is not None and len(item.cuaca) > 0 and cuaca not in item.cuaca:
                continue
            lolos = True
            for atribut, nilai in filter_lain.items():
                if nilai is not None and getattr(item, atribut) != nilai:
                    lolos = False
                    break
            if lolos:
                hasil.append(item)
        return hasil

    # ---- 2. acak berbobot ----
    def bobot_item(self, item):
        return self.bobot.get(str(item.id), self.BOBOT_AWAL)

    def acak(self, kandidat):
        """Return (item, apakah_sesi_direset). Kandidat kosong -> (None, False)."""
        if len(kandidat) == 0:
            return None, False
        sisa = [m for m in kandidat if m.id not in self.sudah_muncul]
        direset = False
        if len(sisa) == 0:                 # semua sudah tampil -> mulai putaran baru
            self.reset_sesi()
            sisa = list(kandidat)
            direset = True
        # undian: makin besar bobot, makin besar peluang. Pakai WHILE agar jelas prosesnya.
        berat = [self.bobot_item(m) for m in sisa]
        angka = random.uniform(0, sum(berat))
        i = 0
        while i < len(sisa) - 1 and angka > berat[i]:
            angka -= berat[i]
            i += 1
        terpilih = sisa[i]
        self.sudah_muncul.append(terpilih.id)
        return terpilih, direset

    # ---- 3. fix makan ini ----
    def fix(self, item, semua_item):
        """Perbarui bobot setelah pengguna memutuskan makan `item`. Return dict bobot baru."""
        for m in semua_item:
            if m.jenis != item.jenis:
                continue
            kunci = str(m.id)
            if m.id == item.id:
                self.bobot[kunci] = self.BOBOT_MIN
            else:
                lama = self.bobot.get(kunci, self.BOBOT_MAKS)
                self.bobot[kunci] = min(self.BOBOT_MAKS, lama + self.TAMBAH)
        return self.bobot
