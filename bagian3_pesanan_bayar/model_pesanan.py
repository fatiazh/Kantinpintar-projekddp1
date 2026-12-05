"""model_pesanan.py - Kelas ItemPesanan dan Pesanan.   PIC: Orang 3

Materi DDP 1: OOP (class, __init__, method, @classmethod), list, dictionary,
set, tuple, for loop, if/else, modul datetime, sum() + generator/list comprehension.
"""
from datetime import datetime

LABEL_BAYAR = {"belum": "belum bayar", "tunggu": "menunggu konfirmasi", "lunas": "LUNAS"}


class ItemPesanan:
    def __init__(self, id_menu, nama, kios, harga, qty):
        self.id_menu = id_menu
        self.nama = nama
        self.kios = kios
        self.harga = harga
        self.qty = qty

    def subtotal(self):
        return self.harga * self.qty

    def ke_dict(self):
        return {"id_menu": self.id_menu, "nama": self.nama, "kios": self.kios,
                "harga": self.harga, "qty": self.qty}

    @classmethod
    def dari_dict(cls, d):
        return cls(d["id_menu"], d["nama"], d["kios"], d["harga"], d["qty"])


class Pesanan:
    ALUR_STATUS = ("baru", "diproses", "siap diambil", "selesai")   # tuple: urutan tetap
    STATUS_ANTREAN = ("baru", "diproses")        # status yang dihitung sebagai ANTREAN
    METODE = ("qris", "tunai")

    def __init__(self, id, email, npm, nama, items, metode, slot, catatan="",
                 bayar="belum", status="baru", waktu=None):
        self.id = id
        self.email = email
        self.npm = npm
        self.nama = nama
        self.items = items                  # list of ItemPesanan
        self.metode = metode
        self.slot = slot
        self.catatan = catatan
        self.bayar = bayar                  # belum / tunggu / lunas
        self.status = status                # baru / diproses / siap diambil / selesai / dibatalkan
        self.waktu = waktu or datetime.now().strftime("%Y-%m-%d %H:%M")

    def total(self):
        return sum(item.subtotal() for item in self.items)

    def kios_terlibat(self):
        return {item.kios for item in self.items}        # set: tiap kios dihitung sekali

    def aktif(self):
        return self.status not in ("selesai", "dibatalkan")

    def masuk_antrean(self):
        return self.status in self.STATUS_ANTREAN

    def status_berikutnya(self):
        """'baru' -> 'diproses' -> 'siap diambil' -> 'selesai' -> None."""
        if self.status not in self.ALUR_STATUS:
            return None
        urutan = self.ALUR_STATUS.index(self.status)
        if urutan + 1 < len(self.ALUR_STATUS):
            return self.ALUR_STATUS[urutan + 1]
        return None

    def ringkasan_item(self):
        return "\n".join(f"- {i.qty}x {i.nama} ({i.kios})" for i in self.items)

    def ke_dict(self):
        return {"id": self.id, "email": self.email, "npm": self.npm, "nama": self.nama,
                "items": [i.ke_dict() for i in self.items], "metode": self.metode,
                "slot": self.slot, "catatan": self.catatan, "bayar": self.bayar,
                "status": self.status, "waktu": self.waktu}

    @classmethod
    def dari_dict(cls, d):
        return cls(d["id"], d["email"], d["npm"], d["nama"],
                   [ItemPesanan.dari_dict(i) for i in d["items"]], d["metode"], d["slot"],
                   d.get("catatan", ""), d.get("bayar", "belum"), d.get("status", "baru"),
                   d.get("waktu"))
