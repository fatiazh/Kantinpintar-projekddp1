"""Tes Bagian 3 (Orang 3): pesanan, pembayaran, notifikasi, antrean, QR."""
import unittest

from tests.helper import siapkan_data_sementara
from bagian1_akun_data.autentikasi import Autentikasi
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian3_pesanan_bayar.manajer_pesanan import ManajerPesanan
from bagian3_pesanan_bayar.pembayaran import GambarQR


class TesPesanan(unittest.TestCase):
    def setUp(self):
        siapkan_data_sementara()
        auth = Autentikasi()
        auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1")
        self.budi = auth.login("budi@ui.ac.id", "rahasia1")
        self.penjual = auth.login("penjual@kantin.local", "kantin123")
        self.katalog = KatalogMenu()
        self.m = ManajerPesanan()

    def test_alur_qris_lengkap(self):
        p, err = self.m.buat(self.budi, {3: 2, 23: 1}, self.katalog, "qris", "Secepatnya")
        self.assertEqual(err, "")
        self.assertEqual(p.total(), 13000 * 2 + 4000)
        self.assertEqual(len(self.m.ambil_notif("penjual")), 1)      # notif pesanan baru
        self.assertEqual(self.m.ambil_notif("penjual"), [])          # sudah dibaca
        self.m.tandai_sudah_bayar(p.id)
        self.assertIn("SUDAH BAYAR", self.m.ambil_notif("penjual")[0])
        self.assertTrue(self.m.ubah_status(p.id)[0])                 # baru -> diproses
        self.assertTrue(self.m.ubah_status(p.id)[0])                 # diproses -> siap diambil
        self.assertEqual(self.m.cari(p.id).status, "siap diambil")
        self.assertFalse(self.m.ubah_status(p.id)[0])                # belum lunas -> tidak boleh selesai
        self.m.konfirmasi_bayar(p.id)
        self.assertTrue(self.m.ambil_notif("pembeli", "budi@ui.ac.id"))
        self.assertTrue(self.m.ubah_status(p.id)[0])
        self.assertEqual(self.m.cari(p.id).status, "selesai")

    def test_validasi_pesanan(self):
        self.assertIsNone(self.m.buat(self.budi, {}, self.katalog, "qris", "x")[0])
        self.assertIsNone(self.m.buat(self.budi, {1: 1}, self.katalog, "kartu", "x")[0])
        self.assertIsNone(self.m.buat(self.penjual, {1: 1}, self.katalog, "tunai", "x")[0])
        self.assertIsNone(self.m.buat(self.budi, {999: 1}, self.katalog, "tunai", "x")[0])

    def test_antrean_per_kios(self):
        p, _ = self.m.buat(self.budi, {14: 2, 1: 1}, self.katalog, "tunai", "x")   # Kios 7 & Kios 1
        a = self.m.antrean()
        self.assertEqual(a["Kios 7 (Jajanan)"], 1)                   # 1 pesanan, bukan 2 porsi
        self.assertEqual(a["Kios 1 (Warteg Bu Tini)"], 1)
        self.m.ubah_status(p.id)                                     # diproses: masih antre
        self.assertEqual(self.m.antrean()["Kios 7 (Jajanan)"], 1)
        self.m.ubah_status(p.id)                                     # siap diambil: keluar antrean
        self.assertEqual(self.m.antrean().get("Kios 7 (Jajanan)", 0), 0)

    def test_batal_aturan(self):
        p, _ = self.m.buat(self.budi, {1: 1}, self.katalog, "tunai", "x")
        self.m.ubah_status(p.id)
        self.assertFalse(self.m.batalkan(p.id, "pembeli")[0])        # sudah diproses
        self.assertTrue(self.m.batalkan(p.id, "penjual")[0])
        self.assertEqual(self.m.cari(p.id).status, "dibatalkan")
        self.assertEqual(self.m.antrean(), {})

    def test_qr(self):
        qr = GambarQR("QRIS-SIMULASI|KANTIN|PO-0001|19000")
        n = len(qr.matriks)
        self.assertTrue(all(len(baris) == n for baris in qr.matriks))
        self.assertEqual(GambarQR("abc").matriks, GambarQR("abc").matriks)   # deterministik
        self.assertNotEqual(GambarQR("abc").matriks, GambarQR("abd").matriks)

    def test_qr_svg(self):
        svg = GambarQR("QRIS-SIMULASI|KANTIN|PO-0001|19000").svg(220)
        self.assertTrue(svg.startswith("<svg"))
        self.assertGreater(svg.count("<rect"), 100)


if __name__ == "__main__":
    unittest.main()
