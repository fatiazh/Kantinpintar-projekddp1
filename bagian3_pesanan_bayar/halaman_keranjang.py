"""halaman_keranjang.py - Keranjang & Pre-Order (PO), pilih QRIS atau tunai.   PIC: Orang 3

Materi DDP 1: fungsi, dictionary (keranjang {id_menu: jumlah}), for loop, if/else, f-string.
"""
import streamlit as st

from bagian1_akun_data import config
from bagian1_akun_data.util import rupiah


def tampil(k):
    st.header("Keranjang & Pre-Order")
    keranjang = k.keranjang
    if len(keranjang) == 0:
        st.info("Keranjang masih kosong. Pilih menu dari Gacha, Menu, atau Kios dulu ya.")
        return

    total = 0
    for id_menu in list(keranjang):                          # list(...) agar boleh menghapus saat looping
        menu = k.katalog.cari_id(id_menu)
        if menu is None or not menu.tersedia:                # menu dihapus / habis -> keluarkan
            del keranjang[id_menu]
            continue
        qty = keranjang[id_menu]
        total += menu.harga * qty
        with st.container(border=True):
            st.markdown(f"**{menu.nama}**")
            st.caption(f"{menu.kios} | {rupiah(menu.harga)} x {qty} = {rupiah(menu.harga * qty)}")
            a, b, c = st.columns(3)
            if a.button("Kurang", key=f"kurang_{id_menu}"):
                keranjang[id_menu] -= 1
                if keranjang[id_menu] <= 0:
                    del keranjang[id_menu]
                st.rerun()
            if b.button("Tambah", key=f"plus_{id_menu}"):
                keranjang[id_menu] += 1
                st.rerun()
            if c.button("Hapus", key=f"hapus_{id_menu}"):
                del keranjang[id_menu]
                st.rerun()
    st.subheader(f"Total: {rupiah(total)}")

    slot = st.selectbox("Waktu ambil", config.SLOT_AMBIL, key="po_slot")
    catatan = st.text_input("Catatan (boleh kosong)", placeholder="tanpa sambal, dll.", key="po_catatan")
    metode = st.radio("Pembayaran", ["qris", "tunai"], horizontal=True, key="po_metode",
                      format_func=lambda x: "QRIS" if x == "qris" else "Tunai (bayar di kasir)")
    if st.button("Pesan sekarang (PO)", type="primary", key="po_pesan"):
        pesanan, error = k.manajer.buat(k.user, keranjang, k.katalog, metode, slot, catatan)
        if error:
            st.error(error)
        else:
            keranjang.clear()
            st.session_state["flash"] = (f"Pesanan {pesanan.id} terkirim ke penjual! "
                                         "Lanjutkan pembayaran di halaman Pesanan.")
            k.pindah_halaman("pesanan")
