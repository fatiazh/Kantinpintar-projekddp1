"""autentikasi.py - Registrasi & login (email kampus + NPM + password).   PIC: Orang 1

Materi DDP 1: OOP (class Autentikasi), validasi dengan if/elif/else, for loop,
string method (strip, lower, isdigit, endswith), list, try/except, secrets.
Tujuan: identitas pemesan jelas -> mencegah order fiktif.
"""
import secrets

from bagian1_akun_data import config, penyimpanan
from bagian1_akun_data.pengguna import Pengguna, Penjual


def email_kampus_valid(email):
    """True kalau bentuknya nama@domain-kampus."""
    bagian = email.split("@")
    if len(bagian) != 2 or bagian[0] == "":
        return False
    return ("@" + bagian[1]) in config.DOMAIN_KAMPUS


class Autentikasi:
    def __init__(self):
        self.siapkan_penjual()

    # ---- akses data ----
    def _muat(self):
        return [Pengguna.dari_dict(d) for d in penyimpanan.muat_users()]

    def _simpan(self, daftar):
        penyimpanan.simpan_users([u.ke_dict() for u in daftar])

    def siapkan_penjual(self):
        """Buat akun pemilik kantin bawaan kalau belum ada."""
        daftar = self._muat()
        for u in daftar:
            if u.PERAN == "penjual":
                return
        salt = secrets.token_hex(8)
        hash_pw = Pengguna.buat_hash(config.PASSWORD_PENJUAL_AWAL, salt)
        daftar.append(Penjual("Pemilik Kantin", config.EMAIL_PENJUAL, None, salt, hash_pw))
        self._simpan(daftar)

    # ---- registrasi ----
    def validasi_registrasi(self, nama, email, npm, password, ulang, daftar):
        """Kembalikan list pesan error (list kosong = semua valid)."""
        error = []
        email = email.strip().lower()
        npm = npm.strip()
        if nama.strip() == "":
            error.append("Nama wajib diisi.")
        if not email_kampus_valid(email):
            error.append("Gunakan email kampus: " + " / ".join(config.DOMAIN_KAMPUS))
        if not (npm.isdigit() and len(npm) == config.PANJANG_NPM):
            error.append(f"NPM harus {config.PANJANG_NPM} digit angka.")
        if len(password) < config.MIN_PASSWORD:
            error.append(f"Password minimal {config.MIN_PASSWORD} karakter.")
        if password != ulang:
            error.append("Password dan ulangi password tidak sama.")
        for u in daftar:
            if u.email == email:
                error.append("Email sudah terdaftar.")
            if u.npm == npm:
                error.append("NPM sudah terdaftar.")
        return error

    def daftar(self, nama, email, npm, password, ulang):
        """Return list error. Kosong artinya akun berhasil dibuat."""
        daftar = self._muat()
        error = self.validasi_registrasi(nama, email, npm, password, ulang, daftar)
        if error:
            return error
        salt = secrets.token_hex(8)
        pembeli = Pengguna.dari_dict({
            "peran": "pembeli", "nama": nama.strip(), "email": email.strip().lower(),
            "npm": npm.strip(), "salt": salt,
            "hash": Pengguna.buat_hash(password, salt), "bobot": {}})
        daftar.append(pembeli)
        self._simpan(daftar)
        return []

    # ---- login ----
    def login(self, identitas, password):
        """identitas = email ATAU NPM. Return objek Pembeli/Penjual, atau None."""
        identitas = identitas.strip().lower()
        for u in self._muat():
            if identitas == u.email or (u.npm is not None and identitas == u.npm):
                if u.cek_password(password):
                    return u
        return None

    def simpan_bobot(self, email, bobot):
        daftar = self._muat()
        for u in daftar:
            if u.email == email:
                u.bobot = dict(bobot)
        self._simpan(daftar)

    def kios_sudah_ada_pemilik(self, nama_kios):
        target = nama_kios.strip().lower()
        for u in self._muat():
            if u.PERAN == "penjual" and u.kios.strip().lower() == target:
                return True
        return False

    def daftar_penjual(self, nama, email, nama_kios, kode_undangan, password, ulang):
        daftar = self._muat()
        error = []
        email_bersih = email.strip().lower()
        kios_bersih = nama_kios.strip()

        if nama.strip() == "":
            error.append("Nama penjual wajib diisi.")
        if "@" not in email_bersih or email_bersih.startswith("@"):
            error.append("Format email tidak valid.")
        if kios_bersih == "":
            error.append("Nama kios wajib diisi.")
        elif self.kios_sudah_ada_pemilik(kios_bersih):
            error.append(f"Kios '{kios_bersih}' sudah dikelola penjual lain.")
        if kode_undangan.strip() != config.KODE_UNDANGAN_PENJUAL:
            error.append("Kode undangan penjual salah.")
        if len(password) < config.MIN_PASSWORD:
            error.append(f"Password minimal {config.MIN_PASSWORD} karakter.")
        if password != ulang:
            error.append("Password dan ulangi password tidak sama.")
        for u in daftar:
            if u.email == email_bersih:
                error.append("Email sudah terdaftar.")

        if error:
            return error

        salt = secrets.token_hex(8)
        penjual = Penjual(
            nama=nama.strip(), email=email_bersih, npm=None, salt=salt,
            hash_pw=Pengguna.buat_hash(password, salt), kios=kios_bersih,
        )
        daftar.append(penjual)
        self._simpan(daftar)
        return []
