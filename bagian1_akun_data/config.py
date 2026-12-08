"""config.py - Konfigurasi bersama seluruh aplikasi.   PIC: Orang 1

Materi DDP 1: variabel, konstanta, tuple, list, modul `os`.
Semua bagian lain membaca nilai di sini, jadi mengubah satu angka di sini
cukup untuk mengubah perilaku seluruh aplikasi.
"""
import os

# ---- lokasi file data ------------------------------------------------------
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER_DATA = os.path.join(BASE, "data")
FILE_MENU = os.path.join(FOLDER_DATA, "menu.csv")
FILE_KIOS = os.path.join(FOLDER_DATA, "kios.json")
FILE_USERS = os.path.join(FOLDER_DATA, "users.json")
FILE_PESANAN = os.path.join(FOLDER_DATA, "pesanan.json")
FILE_CHAT = os.path.join(FOLDER_DATA, "chat.json")

# ---- aturan akun -----------------------------------------------------------
DOMAIN_KAMPUS = ("@ui.ac.id", "@office.ui.ac.id")   # GANTI sesuai kampus kalian
PANJANG_NPM = 10
MIN_PASSWORD = 6
EMAIL_PENJUAL = "penjual@kantin.local"
PASSWORD_PENJUAL_AWAL = "kantin123"                 # GANTI sebelum dipakai sungguhan
KODE_UNDANGAN_PENJUAL = "KANTIN2026"
EMAIL_PENGIRIM_OTP = ""
SANDI_APP_OTP = ""

# ---- pesanan ---------------------------------------------------------------
SLOT_AMBIL = ["Secepatnya", "Pukul 10.00", "Pukul 12.00", "Pukul 13.00", "Pukul 15.00"]
INTERVAL_REFRESH_MS = 3000        # layar & notifikasi dicek tiap 3 detik
