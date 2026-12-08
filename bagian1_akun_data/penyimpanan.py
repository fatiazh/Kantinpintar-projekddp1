"""penyimpanan.py - Baca/tulis file (CSV untuk menu, JSON untuk lainnya).   PIC: Orang 1

Materi DDP 1: file handling (open/with), modul csv & json, try/except,
list, dictionary, for loop.
Fungsi di sini hanya mengurus FILE; mengubah dict menjadi objek dilakukan
oleh kelas di masing-masing bagian.
"""
import csv
import json
import os

from bagian1_akun_data import config

KOLOM_MENU = ["id", "jenis", "nama", "kios", "harga", "berat", "berkuah", "rasa",
              "pedas", "cepat_saji", "cuaca", "karbo", "suhu", "kategori_minum",
              "tersedia"]


def baca_json(path, bawaan):
    """Baca JSON. Kalau file belum ada / rusak -> kembalikan `bawaan`."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return bawaan


def tulis_json(path, data):
    """Tulis ke file sementara dulu lalu ganti, supaya file tidak rusak di tengah jalan."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    sementara = path + ".tmp"
    with open(sementara, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(sementara, path)


# ---- menu (CSV) ------------------------------------------------------------
def muat_menu_mentah():
    """Return list of dict (semua nilai masih string, persis isi CSV)."""
    try:
        with open(config.FILE_MENU, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def simpan_menu_mentah(daftar_baris):
    os.makedirs(os.path.dirname(config.FILE_MENU), exist_ok=True)
    with open(config.FILE_MENU, "w", newline="", encoding="utf-8") as f:
        penulis = csv.DictWriter(f, fieldnames=KOLOM_MENU)
        penulis.writeheader()
        for baris in daftar_baris:
            penulis.writerow(baris)


# ---- kios, akun, pesanan (JSON) -------------------------------------------
def muat_kios_mentah():
    """{'Kios 1 (Warteg)': {'buka': '07:00', 'tutup': '15:00'}, ...}"""
    return baca_json(config.FILE_KIOS, {})


def simpan_kios_mentah(data):
    tulis_json(config.FILE_KIOS, data)


def muat_users():
    return baca_json(config.FILE_USERS, [])


def simpan_users(daftar):
    tulis_json(config.FILE_USERS, daftar)


def muat_pesanan_file():
    """{'pesanan': [...], 'notif': [...]}"""
    data = baca_json(config.FILE_PESANAN, {})
    data.setdefault("pesanan", [])
    data.setdefault("notif", [])
    return data


def simpan_pesanan_file(data):
    tulis_json(config.FILE_PESANAN, data)


def muat_chat_file():
    return baca_json(config.FILE_CHAT, [])


def simpan_chat_file(daftar):
    tulis_json(config.FILE_CHAT, daftar)
