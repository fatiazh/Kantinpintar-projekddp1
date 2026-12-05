"""halaman_pesanan_saya.py - Riwayat & status pesanan, bayar QRIS (QR tampil) atau tunai.   PIC: Orang 3

Materi DDP 1: fungsi, for loop, if/elif/else, OOP (memakai objek Pesanan dan GambarQR).
Halaman memperbarui dirinya sendiri tiap 5 detik, jadi status terbaru muncul otomatis.
"""
import streamlit as st

from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import LABEL_BAYAR
from bagian3_pesanan_bayar.pembayaran import GambarQR


def _bagian_bayar(k, p):
    """Tampilkan cara bayar yang sesuai kondisi pesanan."""
    if p.status == "dibatalkan":
        st.caption("Pesanan dibatalkan.")
    elif p.bayar == "lunas":
        st.success("Pembayaran lunas. Terima kasih!")
    elif p.bayar == "tunggu":
        st.info("Menunggu penjual mengonfirmasi pembayaranmu...")
    elif p.metode == "qris":
        st.image(GambarQR(GambarQR.payload_qris(p)).svg(220))
        st.caption(f"Scan QRIS (simulasi) dan bayar {rupiah(p.total())}")
        if st.button("Saya sudah bayar", type="primary", key=f"bayar_{p.id}"):
            ok, pesan = k.manajer.tandai_sudah_bayar(p.id)
            st.toast(pesan)
            st.rerun(scope="fragment")
    else:
        st.info("Bayar tunai di kasir saat mengambil pesanan.")


@st.fragment(run_every=5)
def _daftar(k):
    pesanan = k.manajer.milik(k.user.email)
    if len(pesanan) == 0:
        st.info("Belum ada pesanan.")
    for p in pesanan:
        with st.container(border=True):
            st.markdown(f"**{p.id}** | {p.waktu} | ambil: {p.slot}")
            st.text(p.ringkasan_item())
            st.write(f"**{rupiah(p.total())}** | {p.metode.upper()} | {LABEL_BAYAR[p.bayar]}")
            st.write(f"Status: **{p.status}**")
            _bagian_bayar(k, p)
            if p.status == "baru" and p.bayar == "belum":
                if st.button("Batalkan pesanan", key=f"batal_{p.id}"):
                    ok, pesan = k.manajer.batalkan(p.id, "pembeli")
                    st.toast(pesan)
                    st.rerun(scope="fragment")


def tampil(k):
    st.header("Pesanan Saya")
    if "flash" in st.session_state:                          # pesan sukses setelah memesan
        st.success(st.session_state.pop("flash"))
    st.caption("Status diperbarui otomatis.")
    _daftar(k)
