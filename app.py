"""app.py - Pintu masuk aplikasi web Kantin Pintar.   PIC: Orang 1

Jalankan:  streamlit run app.py

Materi DDP 1: OOP (class Konteks), fungsi, dictionary, list, if/else.
File ini menyambungkan tiga bagian:
  Bagian 1 (akun/data) + Bagian 2 (menu/gacha) + Bagian 3 (pesanan/pembayaran).
"""

import streamlit as st

from bagian1_akun_data import halaman_kelola, halaman_login, notifikasi
from bagian1_akun_data.autentikasi import Autentikasi
from bagian1_akun_data.tampilan import esc, pasang_tema
from bagian2_menu_gacha import halaman_gacha, halaman_katalog, halaman_kios
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian3_pesanan_bayar import (
    halaman_dashboard,
    halaman_keranjang,
    halaman_pesanan_saya,
)
from bagian3_pesanan_bayar.manajer_pesanan import ManajerPesanan

try:
    from bagian3_pesanan_bayar import halaman_chat
except ImportError:
    halaman_chat = None


class Konteks:
    def __init__(self, user):
        self.user = user
        self.auth = Autentikasi()
        self.katalog = KatalogMenu()
        self.manajer = ManajerPesanan()

    @property
    def keranjang(self):
        return st.session_state.setdefault("keranjang", {})

    def tambah_ke_keranjang(self, item, jumlah=1):
        if not self.kios_buka(item.kios):
            st.error(f"Maaf, {item.kios} sedang TUTUP dan tidak menerima pesanan.")
            return
        self.keranjang[item.id] = self.keranjang.get(item.id, 0) + jumlah
        st.toast(f"{jumlah}x {item.nama} masuk keranjang")

    def kios_buka(self, nama_kios):
        kios = self.katalog.kios.get(nama_kios)
        return False if kios is None else kios.sedang_buka()

    def status_kios(self, nama_kios):
        kios = self.katalog.kios.get(nama_kios)
        if kios is None:
            return ""
        return "BUKA" if kios.sedang_buka() else "TUTUP"

    def info_kios(self, nama_kios):
        kios = self.katalog.kios.get(nama_kios)
        if kios is None:
            return ""
        antre = self.manajer.antrean().get(nama_kios, 0)
        return f"Jam buka {kios.jam_teks()} ({self.status_kios(nama_kios)}) | Antrean: {antre} pesanan"

    def pindah_halaman(self, kunci):
        if kunci in st.session_state.get("_judul", {}):
            st.session_state["_pindah"] = st.session_state["_judul"][kunci]
            st.rerun()
        else:
            st.warning("Halaman tujuan belum tersedia.")


def daftar_halaman(user):
    if user.PERAN == "penjual":
        menu = [
            ("dashboard", "Pesanan Masuk", halaman_dashboard.tampil),
            ("kelola_menu", "Kelola Menu Kios", halaman_kelola.tampil_menu),
            ("kelola_kios", "Jam Buka Kios", halaman_kelola.tampil_kios),
        ]
        if halaman_chat is not None:
            menu.insert(1, ("chat", "Chat Pembeli", halaman_chat.tampil))
        return menu

    menu = [
        ("gacha", "Gacha Menu", halaman_gacha.tampil),
        ("menu", "Katalog Menu", halaman_katalog.tampil),
        ("kios", "Daftar Kios", halaman_kios.tampil),
        ("keranjang", "Keranjang & PO", halaman_keranjang.tampil),
        ("pesanan", "Pesanan Saya", halaman_pesanan_saya.tampil),
    ]
    if halaman_chat is not None:
        menu.insert(3, ("chat", "Chat Kios", halaman_chat.tampil))
    return menu


user = st.session_state.get("user")
st.set_page_config(
    page_title="Kantin Pintar",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)
pasang_tema()

if user is None:
    halaman_login.tampil(Autentikasi())
    st.stop()

k = Konteks(user)
halaman = daftar_halaman(user)
st.session_state["_judul"] = {kunci: judul for kunci, judul, _ in halaman}

if "_pindah" in st.session_state:
    st.session_state["halaman"] = st.session_state.pop("_pindah")
if st.session_state.get("halaman") not in [judul for _, judul, _ in halaman]:
    st.session_state["halaman"] = halaman[0][1]

pilihan = st.session_state["halaman"]

# ---- SIDEBAR NAVIGASI MODEL TAB (TANPA POIN-POIN RADIO) ----
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0.4rem 0.2rem 0.9rem 0.2rem; border-bottom: 1px solid #E2E8F0; margin-bottom: 0.8rem;">
            <div style="font-size: 1.25rem; font-weight: 800; color: #1E3A8A;">Kantin Pintar</div>
            <div style="font-size: 0.78rem; color: #64748B;">Sistem Pre-Order Kuliner Kampus</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for kunci, judul, _ in halaman:
        label_btn = judul
        if kunci == "keranjang" and sum(k.keranjang.values()) > 0:
            label_btn = f"{judul} ({sum(k.keranjang.values())})"
        aktif = judul == pilihan
        if st.button(
            label_btn,
            type="primary" if aktif else "secondary",
            key=f"nav_tab_{kunci}",
        ):
            st.session_state["halaman"] = judul
            st.rerun()

    st.markdown("<div style='height: 1.2rem'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        if user.PERAN == "pembeli":
            st.markdown(f"**{user.nama}**")
            st.caption(f"NPM: {user.npm}")
            st.caption(f"Keranjang: {sum(k.keranjang.values())} item")
        else:
            st.markdown(f"**{user.nama}**")
            st.caption(f"Kios: {getattr(user, 'kios', '-')}")
        if st.button("Keluar Akun", type="primary", key="keluar_sidebar"):
            st.session_state.clear()
            st.rerun()

# ---- TOP BAR STATUS KANTIN ----
kios_buka = sum(1 for item in k.katalog.kios.values() if item.sedang_buka())
total_kios = len(k.katalog.kios)
info_kanan = (
    f'<span class="kp-badge-merah">Keranjang: {sum(k.keranjang.values())} Item</span>'
    if user.PERAN == "pembeli"
    else f'<span class="kp-badge-biru">{esc(getattr(user, "kios", ""))}</span>'
)
st.markdown(
    f"""
    <div class="kp-topbar">
        <div>
            <span class="kp-badge-biru">{kios_buka}/{total_kios} Kios Sedang Buka</span>
            <span class="kp-badge-kuning">Halaman: {esc(pilihan)}</span>
        </div>
        <div>{info_kanan}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

notifikasi.pasang(k)
for _, judul, fungsi in halaman:
    if judul == pilihan:
        fungsi(k)