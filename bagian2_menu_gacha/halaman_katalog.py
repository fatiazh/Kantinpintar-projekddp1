"""halaman_katalog.py - Halaman Menu: semua menu + kotak pencarian.   PIC: Orang 2

Materi DDP 1: fungsi, for loop, list, sorted + lambda, string method, if/else.
"""
import streamlit as st

from bagian1_akun_data.util import rupiah


def tampil(k):
    st.header("Katalog Menu")
    kata = st.text_input("Cari menu atau kios", placeholder="mis. soto atau kios 2", key="kat_cari")
    tab_makan, tab_minum = st.tabs(["Makanan", "Minuman"])
    for tab, jenis in ((tab_makan, "makanan"), (tab_minum, "minuman")):
        with tab:
            daftar = sorted(k.katalog.cari(kata, jenis), key=lambda m: m.harga)
            if len(daftar) == 0:
                st.info("Menu tidak ditemukan.")
            for m in daftar:
                with st.container(border=True):
                    kiri, kanan = st.columns([3, 1])
                    kiri.markdown(f"**{m.nama}**")
                    kiri.caption(f"{m.kios} ({k.status_kios(m.kios)})  \n" + " - ".join(m.label()))
                    kanan.markdown(f"**{rupiah(m.harga)}**")
                    if kanan.button("Tambah", key=f"kat_{m.id}"):
                        k.tambah_ke_keranjang(m, 1)
