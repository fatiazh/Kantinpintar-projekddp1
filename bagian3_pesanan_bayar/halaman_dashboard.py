"""halaman_dashboard.py - Dashboard pemilik kantin: pesanan masuk, konfirmasi bayar, ubah status.   PIC: Orang 3

Materi DDP 1: fungsi, for loop, if/else, list comprehension, sum(), datetime,
fungsi sebagai argumen (_aksi). Memperbarui dirinya sendiri tiap 5 detik.
"""
from datetime import datetime
import streamlit as st

from bagian1_akun_data.tampilan import banner, karcis
from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import LABEL_BAYAR


def _aksi(fungsi, *argumen):
    """Jalankan satu aksi (konfirmasi bayar / ubah status / batal), tampilkan hasilnya."""
    ok, pesan = fungsi(*argumen)
    st.toast(pesan)
    st.rerun(scope="fragment")


def _kartu(k, p):
    with st.container(border=True):
        karcis("Nomor Pesanan", p.id)
        st.markdown(f"**{p.waktu}** | ambil: **{p.slot}**")
        st.write(f"Pemesan: **{p.nama}** (NPM {p.npm})")
        st.caption(p.email)
        st.text(p.ringkasan_item())
        if p.catatan:
            st.caption(f"Catatan: {p.catatan}")
        st.write(f"**{rupiah(p.total())}** | {p.metode.upper()} | {LABEL_BAYAR[p.bayar]}")
        st.write(f"Status: **{p.status}**")

        if p.bayar != "lunas":
            label = "Konfirmasi QRIS masuk" if p.metode == "qris" else "Terima tunai"
            if st.button(label, type="primary", key=f"lunas_{p.id}"):
                _aksi(k.manajer.konfirmasi_bayar, p.id, k.user)
        berikut = p.status_berikutnya()
        if berikut is not None:
            if st.button(f"Ubah status ke: {berikut}", key=f"status_{p.id}"):
                _aksi(k.manajer.ubah_status, p.id, k.user)
        if st.button("Batalkan pesanan", key=f"batal_{p.id}"):
            _aksi(k.manajer.batalkan, p.id, "penjual", k.user)


@st.fragment(run_every=5)
def _isi(k):
    semua = k.manajer.untuk_penjual(k.user)
    aktif = [p for p in semua if p.aktif()]
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    omzet = sum(
        p.total() for p in semua
        if p.bayar == "lunas" and p.status != "dibatalkan" and p.waktu.startswith(hari_ini)
    )
    a, b, c = st.columns(3)
    a.metric("Pesanan baru", sum(1 for p in aktif if p.status == "baru"))
    b.metric("Cek pembayaran", sum(1 for p in aktif if p.bayar == "tunggu"))
    c.metric("Omzet hari ini", rupiah(omzet))

    st.subheader("Pesanan aktif")
    if len(aktif) == 0:
        st.info("Belum ada pesanan aktif untuk kios Anda.")
    kolom = st.columns(2)
    for i, p in enumerate(aktif):
        with kolom[i % 2]:
            _kartu(k, p)

    with st.expander("Riwayat (selesai / dibatalkan)"):
        riwayat = [
            {
                "ID": p.id, "Waktu": p.waktu, "Pemesan": p.nama, "NPM": p.npm,
                "Total": p.total(), "Bayar": p.metode, "Status": p.status,
            }
            for p in semua if not p.aktif()
        ]
        st.dataframe(riwayat, hide_index=True)


def tampil(k):
    banner(
        "Dashboard Pesanan",
        "Diperbarui otomatis tiap 5 detik. Hanya menampilkan pesanan kios Anda.",
        getattr(k.user, "kios", "") or "Pengelola",
    )
    _isi(k)