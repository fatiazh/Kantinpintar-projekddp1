"""manajer_chat.py - Logika OOP percakapan pembeli dan kios.   PIC: Orang 3"""
from datetime import datetime
from bagian1_akun_data import penyimpanan


class PesanChat:
    def __init__(self, nama_kios, email_pembeli, nama_pembeli, pengirim, isi, waktu=None):
        self.nama_kios = nama_kios
        self.email_pembeli = email_pembeli.strip().lower()
        self.nama_pembeli = nama_pembeli
        self.pengirim = pengirim
        self.isi = isi
        self.waktu = waktu or datetime.now().strftime("%d/%m %H:%M")

    def ke_dict(self):
        return {
            "nama_kios": self.nama_kios,
            "email_pembeli": self.email_pembeli,
            "nama_pembeli": self.nama_pembeli,
            "pengirim": self.pengirim,
            "isi": self.isi,
            "waktu": self.waktu,
        }

    @classmethod
    def dari_dict(cls, d):
        return cls(
            d["nama_kios"], d["email_pembeli"], d["nama_pembeli"],
            d["pengirim"], d["isi"], d.get("waktu"),
        )


class ManajerChat:
    def _muat(self):
        return [PesanChat.dari_dict(d) for d in penyimpanan.muat_chat_file()]

    def _simpan(self, daftar):
        penyimpanan.simpan_chat_file([p.ke_dict() for p in daftar])

    def kirim(self, nama_kios, email_pembeli, nama_pembeli, pengirim, isi):
        teks = str(isi).strip()
        if not nama_kios:
            return False, "Kios tujuan belum dipilih."
        if teks == "":
            return False, "Pesan tidak boleh kosong."
        if pengirim not in ("pembeli", "penjual"):
            return False, "Pengirim tidak valid."
        daftar = self._muat()
        daftar.append(PesanChat(nama_kios, email_pembeli, nama_pembeli, pengirim, teks))
        self._simpan(daftar)
        return True, "Pesan terkirim."

    def percakapan(self, nama_kios, email_pembeli):
        target = email_pembeli.strip().lower()
        return [p for p in self._muat() if p.nama_kios == nama_kios and p.email_pembeli == target]

    def daftar_pembeli_kios(self, nama_kios):
        ringkasan = {}
        for p in self._muat():
            if p.nama_kios == nama_kios:
                ringkasan[p.email_pembeli] = {
                    "email": p.email_pembeli,
                    "nama": p.nama_pembeli,
                    "terakhir": p.isi,
                }
        return list(ringkasan.values())