"""Tes Bagian 1 (Orang 1): akun, login, penyimpanan, util."""
import unittest

from tests.helper import siapkan_data_sementara
from bagian1_akun_data import penyimpanan
from bagian1_akun_data.autentikasi import Autentikasi, email_kampus_valid
from bagian1_akun_data.pengguna import Pembeli, Penjual, Pengguna
from bagian1_akun_data.util import rupiah


class TesBagian1(unittest.TestCase):
    def setUp(self):
        siapkan_data_sementara()
        self.auth = Autentikasi()

    def test_rupiah(self):
        self.assertEqual(rupiah(15000), "Rp15.000")

    def test_email_kampus(self):
        self.assertTrue(email_kampus_valid("budi@ui.ac.id"))
        self.assertFalse(email_kampus_valid("budi@gmail.com"))
        self.assertFalse(email_kampus_valid("@ui.ac.id"))

    def test_daftar_login_email_dan_npm(self):
        self.assertEqual(self.auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1"), [])
        u = self.auth.login("budi@ui.ac.id", "rahasia1")
        self.assertIsInstance(u, Pembeli)
        self.assertIsNotNone(self.auth.login("2506123456", "rahasia1"))
        self.assertIsNone(self.auth.login("budi@ui.ac.id", "salah"))

    def test_validasi(self):
        error = self.auth.daftar("", "x@gmail.com", "123", "a", "b")
        self.assertEqual(len(error), 5)

    def test_duplikat(self):
        self.auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1")
        self.assertTrue(self.auth.daftar("B2", "budi@ui.ac.id", "2506123457", "rahasia1", "rahasia1"))
        self.assertTrue(self.auth.daftar("B3", "b3@ui.ac.id", "2506123456", "rahasia1", "rahasia1"))

    def test_penjual_bawaan_dan_pewarisan(self):
        p = self.auth.login("penjual@kantin.local", "kantin123")
        self.assertIsInstance(p, Penjual)
        self.assertIsInstance(p, Pengguna)                     # pewarisan
        self.assertIn("Pemilik", p.sapaan())

    def test_password_tidak_disimpan_polos(self):
        self.auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1")
        mentah = str(penyimpanan.muat_users())
        self.assertNotIn("rahasia1", mentah)

    def test_simpan_bobot(self):
        self.auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1")
        self.auth.simpan_bobot("budi@ui.ac.id", {"3": 1})
        self.assertEqual(self.auth.login("budi@ui.ac.id", "rahasia1").bobot, {"3": 1})


if __name__ == "__main__":
    unittest.main()
