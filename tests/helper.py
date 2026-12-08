"""Bantu tes: arahkan semua file data ke folder sementara supaya data asli tidak tersentuh."""
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from bagian1_akun_data import config  # noqa: E402


def siapkan_data_sementara():
    folder = tempfile.mkdtemp()
    for nama in ("menu.csv", "kios.json"):
        shutil.copy(os.path.join(ROOT, "data", nama), folder)
    config.FOLDER_DATA = folder
    config.FILE_MENU = os.path.join(folder, "menu.csv")
    config.FILE_KIOS = os.path.join(folder, "kios.json")
    config.FILE_USERS = os.path.join(folder, "users.json")
    config.FILE_PESANAN = os.path.join(folder, "pesanan.json")
    config.FILE_CHAT = os.path.join(folder, "chat.json")
    return folder