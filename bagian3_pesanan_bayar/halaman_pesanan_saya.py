"""halaman_pesanan_saya.py - Riwayat & status pesanan, bayar QRIS (QR tampil) atau tunai.   PIC: Orang 3

Materi DDP 1: fungsi, for loop, if/elif/else, OOP (memakai objek Pesanan dan GambarQR).
Halaman memperbarui dirinya sendiri tiap 5 detik, jadi status terbaru muncul otomatis.
"""

import streamlit as st

from bagian1_akun_data.tampilan import banner, karcis
from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import LABEL_BAYAR
from bagian3_pesanan_bayar.pembayaran import GambarQR


def _bagian_bayar(k, p):
    if p.status == "dibatalkan":
        st.caption("Pesanan dibatalkan.")
    elif p.bayar == "lunas":
        st.success("Pembayaran lunas. Silakan ambil pesanan sesuai jadwal.")
    elif p.bayar == "tunggu":
        st.info("Menunggu penjual mengonfirmasi pembayaranmu...")
    elif p.metode == "qris":
        st.image(GambarQR(GambarQR.payload_qris(p)).svg(200))
        st.caption(f"Scan QRIS (simulasi) sebesar {rupiah(p.total())}")
        if st.button("Saya sudah bayar", type="primary", key=f"bayar_{p.id}"):
            ok, pesan = k.manajer.tandai_sudah_bayar(p.id)
            st.toast(pesan)
            st.rerun(scope="fragment")
    else:
        st.info("Bayar tunai di kasir saat mengambil pesanan.")


def _render_list_pesanan(k, daftar, prefix):
    if len(daftar) == 0:
        st.info("Belum ada pesanan di kategori ini.")
        return
    for p in daftar:
        with st.container(border=True):
            karcis("Nomor Pesanan", p.id)
            st.markdown(f"**{p.waktu}** | Jadwal Ambil: **{p.slot}**")
            st.text(p.ringkasan_item())
            st.write(f"Total: **{rupiah(p.total())}** | {p.metode.upper()} | {LABEL_BAYAR[p.bayar]}")
            st.write(f"Status: **{p.status.upper()}**")
            _bagian_bayar(k, p)

            kios_pertama = sorted(p.kios_terlibat())[0] if p.items else ""
            c1, c2 = st.columns(2)
            if kios_pertama and c1.button(f"Chat {kios_pertama}", type="secondary", key=f"{prefix}_chat_{p.id}"):
                st.session_state["chat_kios_tujuan"] = kios_pertama
                k.pindah_halaman("chat")
            if p.status == "baru" and p.bayar == "belum":
                if c2.button("Batalkan pesanan", type="primary", key=f"{prefix}_batal_{p.id}"):
                    ok, pesan = k.manajer.batalkan(p.id, "pembeli")
                    st.toast(pesan)
                    st.rerun(scope="fragment")


@st.fragment(run_every=5)
def _daftar(k):
    pesanan = k.manajer.milik(k.user.email)
    aktif = [p for p in pesanan if p.aktif()]
    riwayat = [p for p in pesanan if not p.aktif()]

    tab_aktif, tab_riwayat = st.tabs([
        f"Pesanan Berlangsung ({len(aktif)})",
        f"Riwayat Selesai / Batal ({len(riwayat)})",
    ])
    with tab_aktif:
        _render_list_pesanan(k, aktif, "akt")
    with tab_riwayat:
        _render_list_pesanan(k, riwayat, "riw")


def tampil(k):
    banner(
        "Pesanan Saya",
        "Pantau status Pre-Order kamu secara real-time atau hubungi penjual lewat Chat.",
        "Mahasiswa",
    )
    if "flash" in st.session_state:
        st.success(st.session_state.pop("flash"))
    _daftar(k)