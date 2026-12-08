"""app.py - Pintu masuk aplikasi web Kantin Pintar.   PIC: Orang 1

Jalankan:  streamlit run app.py

Materi DDP 1: OOP (class Konteks), fungsi, dictionary, list, if/else.
File ini menyambungkan tiga bagian:
  Bagian 1 (akun/data) + Bagian 2 (menu/gacha) + Bagian 3 (pesanan/pembayaran).
"""

import streamlit as st  # type: ignore[reportMissingImports]


from bagian1_akun_data import halaman_kelola, halaman_login, notifikasi
from bagian1_akun_data.autentikasi import Autentikasi
from bagian2_menu_gacha import halaman_gacha, halaman_katalog, halaman_kios
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian3_pesanan_bayar import halaman_dashboard, halaman_keranjang, halaman_pesanan_saya
from bagian3_pesanan_bayar.manajer_pesanan import ManajerPesanan
from bagian1_akun_data.tampilan import pasang_tema


class Konteks:
    """'Tas perlengkapan' yang dibawa ke setiap halaman: siapa yang login, data menu,
    manajer pesanan, dan keranjang belanja."""

    def __init__(self, user):
        self.user = user
        self.auth = Autentikasi()
        self.katalog = KatalogMenu()
        self.manajer = ManajerPesanan()

    @property
    def keranjang(self):
        """{id_menu: jumlah}, disimpan di session_state supaya tidak hilang saat halaman dimuat ulang."""
        return st.session_state.setdefault("keranjang", {})

    def tambah_ke_keranjang(self, item, jumlah=1):
        self.keranjang[item.id] = self.keranjang.get(item.id, 0) + jumlah
        st.toast(f"{jumlah}x {item.nama} masuk keranjang")

    def status_kios(self, nama_kios):
        kios = self.katalog.kios.get(nama_kios)
        if kios is None:
            return ""
        return "BUKA" if kios.sedang_buka() else "TUTUP"

    def info_kios(self, nama_kios):
        """Contoh: 'Jam buka 07:00-16:00 (BUKA) | Antrean: 3 pesanan'."""
        kios = self.katalog.kios.get(nama_kios)
        if kios is None:
            return ""
        antre = self.manajer.antrean().get(nama_kios, 0)
        return f"Jam buka {kios.jam_teks()} ({self.status_kios(nama_kios)}) | Antrean: {antre} pesanan"

    def pindah_halaman(self, kunci):
        st.session_state["_pindah"] = st.session_state["_judul"][kunci]
        st.rerun()

    def kios_buka(self, nama_kios):
        kios = self.katalog.kios.get(nama_kios)
        return False if kios is None else kios.sedang_buka()


def daftar_halaman(user):
    """List of (kunci, judul di menu, fungsi halaman) sesuai peran."""
    if user.PERAN == "penjual":
        return [("dashboard", "Pesanan", halaman_dashboard.tampil),
                ("kelola_menu", "Kelola menu", halaman_kelola.tampil_menu),
                ("kelola_kios", "Kios & jam", halaman_kelola.tampil_kios),
                ("chat", "Chat Pembeli", halaman_chat.tampil)]
    return [("gacha", "Gacha", halaman_gacha.tampil),
            ("menu", "Menu", halaman_katalog.tampil),
            ("kios", "Kios", halaman_kios.tampil),
            ("keranjang", "Keranjang", halaman_keranjang.tampil),
            ("pesanan", "Pesanan", halaman_pesanan_saya.tampil),
            ("chat", "Chat Kios", halaman_chat.tampil)]


user = st.session_state.get("user")
st.set_page_config(
    page_title="Kantin Pintar",
    page_icon="🍱", # sesuaikan dengan icon bawaanmu
    layout="wide"
)
pasang_tema()
st.markdown("""<style>
.stButton>button,.stFormSubmitButton>button{width:100%;min-height:2.6rem;}
.block-container{padding:1.2rem 1rem 3rem 1rem;}
</style>""", unsafe_allow_html=True)

if user is None:
    halaman_login.tampil(Autentikasi())
    st.stop()

k = Konteks(user)
halaman = daftar_halaman(user)
st.session_state["_judul"] = {kunci: judul for kunci, judul, _ in halaman}
if "_pindah" in st.session_state:                       # perpindahan halaman dari tombol lain
    st.session_state["halaman"] = st.session_state.pop("_pindah")

kiri, kanan = st.columns([3, 1])
kiri.markdown(f"**{user.sapaan()}**")
if user.PERAN == "pembeli":
    kiri.caption(f"Keranjang: {sum(k.keranjang.values())} item")
if kanan.button("Keluar", key="keluar"):
    st.session_state.clear()
    st.rerun()

pilihan = st.radio("Halaman", [judul for _, judul, _ in halaman], horizontal=True,
                   key="halaman", label_visibility="collapsed")
notifikasi.pasang(k)
for _, judul, fungsi in halaman:
    if judul == pilihan:
        fungsi(k)
