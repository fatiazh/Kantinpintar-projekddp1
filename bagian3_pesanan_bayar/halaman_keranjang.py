"""halaman_keranjang.py - Keranjang & Pre-Order (PO), pilih QRIS atau tunai.   PIC: Orang 3

Materi DDP 1: fungsi, dictionary (keranjang {id_menu: jumlah}), for loop, if/else, f-string.
"""
import streamlit as st

from bagian1_akun_data import config
from bagian1_akun_data.tampilan import banner, esc
from bagian1_akun_data.util import rupiah

try:
    from bagian3_pesanan_bayar.pembayaran_kios import ambil_info_bayar
except ImportError:
    ambil_info_bayar = None


def _kios_sedang_buka(k, nama_kios):
    if hasattr(k, "kios_buka"):
        return k.kios_buka(nama_kios)
    kios = k.katalog.kios.get(nama_kios)
    return False if kios is None else kios.sedang_buka()


def tampil(k):
    banner("Keranjang & Pre-Order", "Periksa item pesanan, pilih jadwal ambil, dan lakukan pembayaran.", "Mahasiswa")
    keranjang = k.keranjang
    if len(keranjang) == 0:
        st.info("Keranjang masih kosong. Pilih menu dari Gacha, Menu, atau Kios dulu ya.")
        return

    total = 0
    ada_kios_tutup = False
    rincian_per_kios = {}

    for id_menu in list(keranjang):
        menu = k.katalog.cari_id(id_menu)
        if menu is None or not menu.tersedia:
            del keranjang[id_menu]
            continue

        qty = keranjang[id_menu]
        subtotal = menu.harga * qty
        total += subtotal
        rincian_per_kios[menu.kios] = rincian_per_kios.get(menu.kios, 0) + subtotal

        buka = _kios_sedang_buka(k, menu.kios)
        if not buka:
            ada_kios_tutup = True

        with st.container(border=True):
            st.markdown(f"**{menu.nama}**")
            st.caption(f"{menu.kios} ({k.status_kios(menu.kios)}) | {rupiah(menu.harga)} x {qty} = {rupiah(subtotal)}")
            if not buka:
                st.error(f"{menu.kios} sedang TUTUP. Hapus item ini dari keranjang untuk melanjutkan.")

            a, b, c = st.columns(3)
            if a.button("Kurang", key=f"kurang_{id_menu}"):
                keranjang[id_menu] -= 1
                if keranjang[id_menu] <= 0:
                    del keranjang[id_menu]
                st.rerun()
            if b.button("Tambah", disabled=not buka, key=f"plus_{id_menu}"):
                keranjang[id_menu] += 1
                st.rerun()
            if c.button("Hapus", key=f"hapus_{id_menu}"):
                del keranjang[id_menu]
                st.rerun()

    st.subheader(f"Total: {rupiah(total)}")

    slot = st.selectbox("Waktu ambil", config.SLOT_AMBIL, key="po_slot")
    catatan = st.text_input("Catatan (boleh kosong)", placeholder="tanpa sambal, dll.", key="po_catatan")
    metode = st.radio(
        "Pembayaran",
        ["qris", "tunai"],
        horizontal=True,
        key="po_metode",
        format_func=lambda x: "QRIS / GoPay Kios" if x == "qris" else "Tunai (bayar di kasir)",
    )

    if metode == "qris" and rincian_per_kios:
        with st.container(border=True):
            st.markdown("**Tujuan Pembayaran QRIS / GoPay per Kios (Nominal Pas)**")
            if len(rincian_per_kios) > 1:
                st.caption(
                    f"Pesanan dari {len(rincian_per_kios)} kios berbeda akan dibayar ke QRIS masing-masing kios di halaman Pesanan."
                )
            for nama_kios, sub_kios in rincian_per_kios.items():
                info = ambil_info_bayar(k, nama_kios) if ambil_info_bayar else {}
                nomor = info.get("gopay_nomor") or "QRIS Kios"
                pemilik = info.get("gopay_nama") or nama_kios
                st.markdown(
                    f"- **{esc(nama_kios)}**: **{rupiah(sub_kios)}** → GoPay/QRIS `{esc(nomor)}` (a.n. {esc(pemilik)})"
                )

    if st.button("Pesan sekarang (PO)", type="primary", disabled=ada_kios_tutup, key="po_pesan"):
        pesanan, error = k.manajer.buat(
            k.user, keranjang, k.katalog, metode, slot, catatan, cek_jam_buka=True
        )
        if error:
            st.error(error)
        else:
            keranjang.clear()
            st.session_state["flash"] = (
                f"Pesanan {pesanan.id} terkirim ke penjual! "
                "Lanjutkan pembayaran di halaman Pesanan."
            )
            k.pindah_halaman("pesanan")