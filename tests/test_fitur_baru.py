"""Tes fitur baru: OTP email, isolasi penjual mandiri, blokir kios tutup, dan chat pembeli-kios."""
from datetime import datetime
import unittest

from tests.helper import siapkan_data_sementara
from bagian1_akun_data.autentikasi import Autentikasi
from bagian1_akun_data.otp_email import PengelolaOTP
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian3_pesanan_bayar.manajer_chat import ManajerChat
from bagian3_pesanan_bayar.manajer_pesanan import ManajerPesanan


class TesFiturBaru(unittest.TestCase):
    def setUp(self):
        siapkan_data_sementara()
        self.auth = Autentikasi()
        self.katalog = KatalogMenu()
        self.mp = ManajerPesanan()
        self.mc = ManajerChat()

    def test_otp_verifikasi_dan_penolakan(self):
        otp = PengelolaOTP(masa_berlaku=60)
        ok, info = otp.kirim("andi@ui.ac.id", "Andi")
        self.assertTrue(ok)
        kode = info.split(": ")[-1]
        self.assertFalse(otp.verifikasi("andi@ui.ac.id", "000000")[0])
        self.assertTrue(otp.verifikasi("andi@ui.ac.id", kode)[0])

    def test_penjual_mandiri_terisolasi_per_kios(self):
        err = self.auth.daftar_penjual(
            "Pak Kumis", "kumis@gmail.com", "Kios 2 (Pak Kumis)", "KANTIN2026", "rahasia1", "rahasia1"
        )
        self.assertEqual(err, [])
        pak_kumis = self.auth.login("kumis@gmail.com", "rahasia1")
        self.assertTrue(pak_kumis.boleh_kelola("Kios 2 (Pak Kumis)"))
        self.assertFalse(pak_kumis.boleh_kelola("Kios 1 (Warteg Bu Tini)"))
        self.assertEqual(self.katalog.kios_milik(pak_kumis), ["Kios 2 (Pak Kumis)"])

        err2 = self.auth.daftar_penjual(
            "Orang Lain", "lain@gmail.com", "Kios 2 (Pak Kumis)", "KANTIN2026", "rahasia1", "rahasia1"
        )
        self.assertTrue(len(err2) > 0)

    def test_blokir_pesanan_saat_kios_tutup(self):
        self.auth.daftar("Budi", "budi@ui.ac.id", "2506123456", "rahasia1", "rahasia1")
        budi = self.auth.login("budi@ui.ac.id", "rahasia1")

        # Set jam buka Kios 1 di luar jam sekarang agar pasti TUTUP
        if datetime.now().hour == 0:
            self.katalog.set_jam_kios("Kios 1 (Warteg Bu Tini)", "12:00", "12:01")
        else:
            self.katalog.set_jam_kios("Kios 1 (Warteg Bu Tini)", "00:00", "00:01")

        pesanan, error = self.mp.buat(
            budi, {1: 1}, self.katalog, "tunai", "Secepatnya", cek_jam_buka=True
        )
        self.assertIsNone(pesanan)
        self.assertIn("TUTUP", error)

    def test_isolasi_pesanan_dan_chat_kios(self):
        self.auth.daftar("Siti", "siti@ui.ac.id", "2506999888", "rahasia1", "rahasia1")
        siti = self.auth.login("siti@ui.ac.id", "rahasia1")
        self.auth.daftar_penjual(
            "Pak Kumis", "kumis@gmail.com", "Kios 2 (Pak Kumis)", "KANTIN2026", "rahasia1", "rahasia1"
        )
        pak_kumis = self.auth.login("kumis@gmail.com", "rahasia1")

        # Pesanan ke Kios 1 tidak boleh dikelola oleh Pak Kumis (Kios 2)
        p, _ = self.mp.buat(siti, {1: 1}, self.katalog, "tunai", "Secepatnya")
        self.assertEqual(self.mp.untuk_penjual(pak_kumis), [])
        self.assertFalse(self.mp.konfirmasi_bayar(p.id, user=pak_kumis)[0])

        # Chat pembeli ke Kios 2
        ok, _ = self.mc.kirim("Kios 2 (Pak Kumis)", siti.email, siti.nama, "pembeli", "Soto ready?")
        self.assertTrue(ok)
        self.assertEqual(len(self.mc.daftar_pembeli_kios("Kios 2 (Pak Kumis)")), 1)
        self.assertEqual(len(self.mc.daftar_pembeli_kios("Kios 1 (Warteg Bu Tini)")), 0)


if __name__ == "__main__":
    unittest.main()