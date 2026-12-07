"""notifikasi.py - Cek notifikasi baru tiap 4 detik dan tampilkan sebagai pop-up kecil.   PIC: Orang 1

Materi DDP 1: fungsi, for loop, if/else.
"""
import streamlit as st


@st.fragment(run_every=4)
def _cek(manajer, peran, email):
    """Bagian layar kecil ini menjalankan dirinya sendiri tiap 4 detik."""
    for teks in manajer.ambil_notif(peran, email):
        st.toast(teks, icon="🔔")


def pasang(k):
    peran = "penjual" if k.user.PERAN == "penjual" else "pembeli"
    _cek(k.manajer, peran, k.user.email)
