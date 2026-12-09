"""pengguna.py - Kelas-kelas pengguna (OOP).   PIC: Orang 1

Materi DDP 1: OOP -> class, __init__, atribut, method, inheritance (pewarisan),
overriding, @classmethod, @staticmethod; hashing password dengan hashlib.

        Pengguna  (kelas induk)
        /       \\
   Pembeli     Penjual   (kelas anak: mewarisi semua isi Pengguna)
"""

import hashlib

from bagian1_akun_data import config


class Pengguna:
    PERAN = "pengguna"

    def __init__(self, nama, email, npm, salt, hash_pw, bobot=None):
        self.nama = nama
        self.email = email
        self.npm = npm
        self.salt = salt
        self.hash_pw = hash_pw
        self.bobot = bobot or {}

    @staticmethod
    def buat_hash(password, salt):
        return hashlib.sha256((salt + password).encode()).hexdigest()

    def cek_password(self, password):
        return self.buat_hash(password, self.salt) == self.hash_pw

    def sapaan(self):
        return f"Halo, {self.nama}!"

    def ke_dict(self):
        return {
            "peran": self.PERAN,
            "nama": self.nama,
            "email": self.email,
            "npm": self.npm,
            "salt": self.salt,
            "hash": self.hash_pw,
            "bobot": self.bobot,
        }

    @classmethod
    def dari_dict(cls, d):
        if d.get("peran") == "penjual":
            return Penjual(
                d["nama"], d["email"], d.get("npm"), d["salt"], d["hash"],
                d.get("bobot"), d.get("kios", ""),
            )
        return Pembeli(d["nama"], d["email"], d.get("npm"), d["salt"], d["hash"], d.get("bobot"))


class Pembeli(Pengguna):
    PERAN = "pembeli"

    def sapaan(self):
        return f"Halo, {self.nama} (NPM {self.npm})"

    def tambah_bobot(self, daftar_tag, nilai):
        for tag in daftar_tag:
            baru = self.bobot.get(tag, 0.0) + nilai
            self.bobot[tag] = max(-config.BATAS_BOBOT, min(config.BATAS_BOBOT, baru))


class Penjual(Pengguna):
    PERAN = "penjual"

    def __init__(self, nama, email, npm, salt, hash_pw, bobot=None, kios=""):
        super().__init__(nama, email, npm, salt, hash_pw, bobot)
        kios_bersih = (kios or "").strip()
        email_default = getattr(config, "PENJUAL_EMAIL", "penjual@kantin.local").strip().lower()
        if kios_bersih == "" and email.strip().lower() == email_default:
            kios_bersih = "Kios 1 (Warteg Bu Tini)"
        self.kios = kios_bersih

    def adalah_pengelola(self):
        return False

    def boleh_kelola(self, nama_kios):
        if not self.kios:
            return False
        return self.kios.strip().lower() == (nama_kios or "").strip().lower()

    def sapaan(self):
        return f"Pemilik {self.kios or 'Kios'}: {self.nama}"

    def ke_dict(self):
        data = super().ke_dict()
        data["kios"] = self.kios
        return data