"""Tes Bagian 2 (Orang 2): model menu/kios (jam buka), katalog, gacha."""
import unittest
from datetime import datetime

from tests.helper import siapkan_data_sementara
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian2_menu_gacha.logika_gacha import PengacakMenu
from bagian2_menu_gacha.model_menu import Kios, MenuItem, ke_menit


class TesModel(unittest.TestCase):
    def test_ke_menit(self):
        self.assertEqual(ke_menit("07:30"), 450)
        with self.assertRaises(ValueError):
            ke_menit("25:00")
        with self.assertRaises(ValueError):
            ke_menit("abc")

    def test_kios_buka_tutup(self):
        k = Kios("Kios X", "07:00", "16:00")
        self.assertTrue(k.sedang_buka(datetime(2026, 1, 1, 12, 0)))
        self.assertFalse(k.sedang_buka(datetime(2026, 1, 1, 6, 59)))
        self.assertFalse(k.sedang_buka(datetime(2026, 1, 1, 16, 0)))     # tepat tutup = sudah tutup

    def test_set_jam_tolak_tutup_sebelum_buka(self):
        k = Kios("Kios X")
        with self.assertRaises(ValueError):
            k.set_jam("10:00", "09:00")
        k.set_jam("06:00", "10:00")
        self.assertEqual(k.jam_teks(), "06:00-10:00")


class TesKatalog(unittest.TestCase):
    def setUp(self):
        siapkan_data_sementara()
        self.katalog = KatalogMenu()

    def test_muat_dan_kios(self):
        self.assertEqual(len(self.katalog.menu), 31)
        self.assertEqual(len(self.katalog.daftar_kios()), 10)
        self.assertEqual(self.katalog.kios["Kios 7 (Jajanan)"].jam_teks(), "07:00-17:00")

    def test_cari_dan_menu_di_kios(self):
        self.assertTrue(all("soto" in m.nama.lower() or "soto" in m.kios.lower()
                            for m in self.katalog.cari("soto")))
        isi = self.katalog.menu_di_kios("Kios 7 (Jajanan)")
        self.assertEqual([m.harga for m in isi], sorted(m.harga for m in isi))
        self.assertEqual(self.katalog.rentang_harga("Kios 7 (Jajanan)"), (5000, 11000))

    def test_tambah_hapus_tersimpan(self):
        baru = MenuItem(self.katalog.id_baru(), "makanan", "Nasi Uduk", "Kios 9", 11000,
                        berat=True, berkuah=False, rasa="asin", pedas=False, cepat_saji=True,
                        cuaca=["panas"], karbo="nasi")
        self.katalog.tambah(baru)
        ulang = KatalogMenu()
        self.assertIsNotNone(ulang.cari_id(baru.id))
        self.assertIn("Kios 9", ulang.kios)
        ulang.hapus(baru.id)
        self.assertIsNone(KatalogMenu().cari_id(baru.id))

    def test_ubah_jam_kios_tersimpan(self):
        self.katalog.set_jam_kios("Kios 7 (Jajanan)", "06:00", "12:00")
        self.assertEqual(KatalogMenu().kios["Kios 7 (Jajanan)"].jam_teks(), "06:00-12:00")
        with self.assertRaises(ValueError):
            self.katalog.set_jam_kios("Kios 7 (Jajanan)", "12:00", "06:00")


class TesGacha(unittest.TestCase):
    def setUp(self):
        siapkan_data_sementara()
        self.menu = KatalogMenu().menu

    def test_filter(self):
        hasil = PengacakMenu.saring(self.menu, "makanan", harga_maks=13000, berkuah=True)
        self.assertTrue(hasil)
        self.assertTrue(all(m.harga <= 13000 and m.berkuah for m in hasil))
        hujan = PengacakMenu.saring(self.menu, "makanan", cuaca="hujan")
        self.assertTrue(all("hujan" in m.cuaca for m in hujan))

    def test_acak_tanpa_ulang_lalu_reset(self):
        kandidat = PengacakMenu.saring(self.menu, "minuman", suhu="hangat")
        p = PengacakMenu()
        id_muncul = []
        for _ in range(len(kandidat)):
            item, reset = p.acak(kandidat)
            id_muncul.append(item.id)
            self.assertFalse(reset)
        self.assertEqual(len(set(id_muncul)), len(kandidat))
        _, reset = p.acak(kandidat)
        self.assertTrue(reset)                                  # habis -> reset, tidak error

    def test_acak_kosong(self):
        self.assertEqual(PengacakMenu().acak([]), (None, False))

    def test_fix_mengubah_bobot(self):
        p = PengacakMenu()
        makanan = [m for m in self.menu if m.jenis == "makanan"]
        p.fix(makanan[2], self.menu)
        self.assertEqual(p.bobot[str(makanan[2].id)], 1)
        self.assertEqual(p.bobot[str(makanan[0].id)], 10)
        p.fix(makanan[0], self.menu)
        self.assertEqual(p.bobot[str(makanan[2].id)], 3)        # 1 + 2

    def test_bobot_kecil_jarang_terpilih(self):
        a, b = [m for m in self.menu if m.jenis == "makanan"][:2]
        p = PengacakMenu({str(a.id): 1, str(b.id): 10})
        n_a = 0
        for _ in range(2000):
            p.reset_sesi()
            item, _ = p.acak([a, b])
            if item.id == a.id:
                n_a += 1
        self.assertLess(n_a, 500)


if __name__ == "__main__":
    unittest.main()
