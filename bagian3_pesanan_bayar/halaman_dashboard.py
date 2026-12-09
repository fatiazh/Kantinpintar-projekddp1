"""halaman_dashboard.py - Dashboard pemilik kantin: QRIS kios, pesanan masuk, verifikasi bukti.   PIC: Orang 3

Materi DDP 1: fungsi, for loop, if/else, list comprehension, sum(), datetime,
fungsi sebagai argumen (_aksi). Memperbarui dirinya sendiri tiap 5 detik.
"""
import os
from datetime import datetime
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc, karcis
from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import LABEL_BAYAR
from bagian3_pesanan_bayar.pembayaran_kios import (
    ambil_data_verifikasi,
    ambil_info_bayar,
    hapus_foto_verifikasi,
    tampil_pengaturan_penjual,
)


def _aksi(fungsi, *argumen, id_pesanan_hapus=None, status_hapus="terverifikasi"):
    """Jalankan satu aksi (konfirmasi bayar / ubah status / batal) dan bersihkan foto bukti jika perlu."""
    ok, pesan = fungsi(*argumen)
    if ok and id_pesanan_hapus is not None:
        dihapus = hapus_foto_verifikasi(id_pesanan_hapus, status_akhir=status_hapus)
        if dihapus:
            pesan = f"{pesan} (Foto bukti transfer otomatis dihapus dari server)"
    st.toast(pesan)
    st.rerun(scope="fragment")


def _tampil_info_bukti_qris(k, p):
    if p.metode != "qris":
        return

    info_verif = ambil_data_verifikasi(p.id)
    if not info_verif:
        if p.bayar == "belum":
            st.caption("Pembeli belum mengunggah bukti transfer QRIS.")
        return

    kode_ref = info_verif.get("kode_ref", "-")
    pengirim = info_verif.get("nama_pengirim", "-")
    waktu_tf = info_verif.get("waktu_bayar", "-")
    bukti_path = info_verif.get("bukti_path", "")
    rincian_kios = info_verif.get("rincian_kios") or {}
    kios_penjual = getattr(k.user, "kios", "")

    st.markdown(
        f'<span class="kp-badge-kuning">Ref: {esc(kode_ref)}</span> '
        f'<span class="kp-badge-biru">Pengirim: {esc(pengirim)}</span> '
        f'<span class="kp-badge-merah">Jam: {esc(waktu_tf)}</span>',
        unsafe_allow_html=True,
    )

    if len(rincian_kios) > 1 and kios_penjual in rincian_kios:
        st.info(
            f"Pesanan multi-kios — nominal yang masuk ke GoPay/QRIS **{kios_penjual}**: "
            f"**{rupiah(rincian_kios[kios_penjual])}**"
        )

    if bukti_path and os.path.exists(bukti_path):
        st.image(
            bukti_path,
            caption=f"Bukti Transfer {kode_ref} (otomatis dihapus usai konfirmasi)",
            width=210,
        )
    elif p.bayar == "lunas":
        st.caption(f"Bukti transfer ({kode_ref} • a.n. {pengirim}) telah diverifikasi & foto dihapus otomatis.")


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

        _tampil_info_bukti_qris(k, p)

        if p.bayar != "lunas":
            label = "Konfirmasi QRIS masuk" if p.metode == "qris" else "Terima tunai"
            if st.button(label, type="primary", key=f"lunas_{p.id}"):
                _aksi(
                    k.manajer.konfirmasi_bayar,
                    p.id,
                    k.user,
                    id_pesanan_hapus=p.id if p.metode == "qris" else None,
                    status_hapus="terverifikasi",
                )
        berikut = p.status_berikutnya()
        if berikut is not None:
            if st.button(f"Ubah status ke: {berikut}", key=f"status_{p.id}"):
                _aksi(k.manajer.ubah_status, p.id, k.user)
        if st.button("Batalkan pesanan", key=f"batal_{p.id}"):
            _aksi(
                k.manajer.batalkan,
                p.id,
                "penjual",
                k.user,
                id_pesanan_hapus=p.id if p.metode == "qris" else None,
                status_hapus="dibatalkan",
            )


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
    kios_penjual = getattr(k.user, "kios", "") or ""
    banner(
        "Dashboard Pesanan",
        "Diperbarui otomatis tiap 5 detik. Hanya menampilkan pesanan kios Anda.",
        kios_penjual or "Pengelola",
    )

    if kios_penjual:
        info_bayar = ambil_info_bayar(k, kios_penjual)
        belum_diatur = not info_bayar.get("gopay_nomor") and not info_bayar.get("qris_path")
        with st.expander("Pengaturan QRIS & Akun GoPay Kios", expanded=belum_diatur):
            tampil_pengaturan_penjual(k, kios_penjual)

    _isi(k)