"""pengguna.py - Kelas-kelas pengguna (OOP).   PIC: Orang 1

Materi DDP 1: OOP -> class, __init__, atribut, method, inheritance (pewarisan),
overriding, @classmethod, @staticmethod; hashing password dengan hashlib.

        Pengguna  (kelas induk)
        /       \\
   Pembeli     Penjual   (kelas anak: mewarisi semua isi Pengguna)
"""
import hashlib


class Pengguna:
    PERAN = "pengguna"

    def __init__(self, nama, email, npm, salt, hash_pw, bobot=None):
        self.nama = nama
        self.email = email
        self.npm = npm
        self._salt = salt           # awalan _ = "jangan diakses dari luar kelas"
        self._hash = hash_pw
        self.bobot = dict(bobot or {})   # bobot gacha per menu {id_menu(str): bobot}

    @staticmethod
    def buat_hash(password, salt):
        """Password tidak pernah disimpan polos, hanya hash-nya."""
        return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

    def cek_password(self, password):
        return self._hash == Pengguna.buat_hash(password, self._salt)

    def sapaan(self):
        return f"Halo, {self.nama}"

    def ke_dict(self):
        return {"peran": self.PERAN, "nama": self.nama, "email": self.email,
                "npm": self.npm, "salt": self._salt, "hash": self._hash,
                "bobot": self.bobot}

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

    def sapaan(self):                      # overriding: isi berbeda dari induknya
        return f"Halo, {self.nama} (NPM {self.npm})"


class Penjual(Pengguna):
    PERAN = "penjual"

    def __init__(self, nama, email, npm, salt, hash_pw, bobot=None, kios=""):
        super().__init__(nama, email, npm, salt, hash_pw, bobot)
        self.kios = (kios or "").strip()

    def adalah_pengelola(self):
        return self.kios == ""

    def boleh_kelola(self, nama_kios):
        if self.adalah_pengelola():
            return True
        return self.kios == (nama_kios or "").strip()

    def sapaan(self):
        if self.adalah_pengelola():
            return f"Pemilik kantin: {self.nama}"
        return f"Penjual {self.kios}: {self.nama}"

    def ke_dict(self):
        data = super().ke_dict()
        data["kios"] = self.kios
        return data
