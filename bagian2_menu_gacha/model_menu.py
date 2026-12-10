"""model_menu.py - Kelas MenuItem dan Kios (termasuk JAM BUKA & metadata QRIS/GoPay).   PIC: Orang 2

Materi DDP 1: OOP (class, __init__, method, @classmethod, __str__),
if/else, list, try/except (ValueError), string split & format, modul datetime.
"""
from datetime import datetime


def ke_menit(teks):
    """'07:30' -> 450 (menit sejak tengah malam). Salah format -> ValueError."""
    jam, menit = teks.strip().split(":")
    jam, menit = int(jam), int(menit)
    if not (0 <= jam <= 23 and 0 <= menit <= 59):
        raise ValueError("jam di luar rentang")
    return jam * 60 + menit


class MenuItem:
    """Satu menu (makanan atau minuman)."""

    def __init__(self, id, jenis, nama, kios, harga, berat=None, berkuah=None,
                 rasa="", pedas=None, cepat_saji=None, cuaca=None, karbo="",
                 suhu="", kategori_minum="", tersedia=True):
        self.id = id
        self.jenis = jenis                    # "makanan" / "minuman"
        self.nama = nama
        self.kios = kios
        self.harga = harga
        self.berat = berat                    # True = makanan berat, False = snack
        self.berkuah = berkuah
        self.rasa = rasa                      # "asin" / "manis"
        self.pedas = pedas
        self.cepat_saji = cepat_saji
        self.cuaca = cuaca or []              # list: ["hujan", "panas"]
        self.karbo = karbo                    # "nasi" / "non-nasi"
        self.suhu = suhu                      # minuman: "dingin" / "hangat"
        self.kategori_minum = kategori_minum  # manis / segar / kopi_susu / air
        self.tersedia = tersedia

    # ---- konversi dari/ke baris CSV (semua nilai string) ----
    @staticmethod
    def _bool(teks):
        return None if teks == "" else teks == "ya"

    @staticmethod
    def _teks_bool(nilai):
        if nilai is None:
            return ""
        return "ya" if nilai else "tidak"

    @classmethod
    def dari_baris(cls, b):
        return cls(
            id=int(b["id"]), jenis=b["jenis"], nama=b["nama"], kios=b["kios"],
            harga=int(b["harga"]), berat=cls._bool(b["berat"]), berkuah=cls._bool(b["berkuah"]),
            rasa=b["rasa"], pedas=cls._bool(b["pedas"]), cepat_saji=cls._bool(b["cepat_saji"]),
            cuaca=[c for c in b["cuaca"].split("|") if c], karbo=b["karbo"],
            suhu=b["suhu"], kategori_minum=b["kategori_minum"],
            tersedia=b["tersedia"] != "tidak")

    def ke_baris(self):
        return {
            "id": self.id, "jenis": self.jenis, "nama": self.nama, "kios": self.kios,
            "harga": self.harga, "berat": self._teks_bool(self.berat),
            "berkuah": self._teks_bool(self.berkuah), "rasa": self.rasa,
            "pedas": self._teks_bool(self.pedas), "cepat_saji": self._teks_bool(self.cepat_saji),
            "cuaca": "|".join(self.cuaca), "karbo": self.karbo, "suhu": self.suhu,
            "kategori_minum": self.kategori_minum, "tersedia": "ya" if self.tersedia else "tidak"}

    def label(self):
        """Daftar label singkat, mis. ['Berat', 'Berkuah', 'Asin', 'Nasi']."""
        if self.jenis == "minuman":
            return [self.suhu.capitalize(), self.kategori_minum.replace("_", " & ").capitalize()]
        hasil = ["Berat" if self.berat else "Snack"]
        if self.berkuah:
            hasil.append("Berkuah")
        hasil.append(self.rasa.capitalize())
        if self.pedas:
            hasil.append("Pedas")
        if self.cepat_saji:
            hasil.append("Cepat saji")
        hasil.append(self.karbo.replace("-", " ").capitalize())
        return hasil

    def __str__(self):
        return f"{self.nama} - {self.kios} (Rp{self.harga:,})".replace(",", ".")


class Kios:
    """Satu kios di kantin: punya jam buka, jam tutup, & metadata pembayaran (QRIS/GoPay)."""

    def __init__(self, nama, buka="07:00", tutup="16:00", ekstra=None):
        self.nama = nama
        self.buka = buka
        self.tutup = tutup
        ekstra = ekstra or {}
        self.ekstra = {
            k: v for k, v in ekstra.items()
            if k not in ("buka", "tutup")
        }
        self.gopay_nomor = str(self.ekstra.get("gopay_nomor", "") or "")
        self.gopay_nama = str(self.ekstra.get("gopay_nama", "") or "")
        self.qris_path = str(self.ekstra.get("qris_path", "") or "")

    def set_jam(self, buka, tutup):
        """Ubah jam buka/tutup. ValueError kalau format salah atau tutup <= buka."""
        if ke_menit(buka) >= ke_menit(tutup):
            raise ValueError("Jam tutup harus setelah jam buka.")
        self.buka, self.tutup = buka.strip(), tutup.strip()

    def sedang_buka(self, sekarang=None):
        """True kalau jam `sekarang` ada di antara buka dan tutup.
        `sekarang` boleh diisi objek datetime (berguna untuk tes); default: waktu saat ini."""
        if sekarang is None:
            sekarang = datetime.now()
        menit = sekarang.hour * 60 + sekarang.minute
        return ke_menit(self.buka) <= menit < ke_menit(self.tutup)

    def jam_teks(self):
        return f"{self.buka}-{self.tutup}"

    def ke_dict(self):
        data = dict(self.ekstra)
        data["buka"] = self.buka
        data["tutup"] = self.tutup
        if self.gopay_nomor or "gopay_nomor" in data:
            data["gopay_nomor"] = self.gopay_nomor
        if self.gopay_nama or "gopay_nama" in data:
            data["gopay_nama"] = self.gopay_nama
        if self.qris_path or "qris_path" in data:
            data["qris_path"] = self.qris_path
        return data