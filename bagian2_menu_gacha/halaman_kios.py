"""halaman_kios.py - Daftar kios, jam buka, antrean, menu kios, dan tombol Chat Kios.   PIC: Orang 2"""
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc, karcis
from bagian1_akun_data.util import rupiah


@st.fragment(run_every=5)
def tampil_isi(k):
    s = st.session_state
    daftar = k.katalog.daftar_kios()
    if s.get("kios_aktif") not in daftar:
        s["kios_aktif"] = None

    if s["kios_aktif"] is None:
        st.caption("Pilih kios untuk melihat menu atau mulai chat dengan penjual.")
        for nama in daftar:
            termurah, termahal = k.katalog.rentang_harga(nama)
            jumlah = len(k.katalog.menu_di_kios(nama))
            status = k.status_kios(nama)
            badge = "kp-badge-biru" if status == "BUKA" else "kp-badge-merah"
            antre = k.manajer.antrean().get(nama, 0)

            st.markdown(
                f'<div class="kp-card"><span class="{badge}">{esc(status)}</span> '
                f'<strong style="font-size:1.05rem;">{esc(nama)}</strong><br>'
                f'<small>{jumlah} menu | {rupiah(termurah)} - {rupiah(termahal)} | '
                f'Jam {esc(k.katalog.kios[nama].jam_teks())}</small></div>',
                unsafe_allow_html=True,
            )
            karcis("Antrean", f"{antre} pesanan")
            c1, c2 = st.columns(2)
            if c1.button("Buka Menu Kios", type="primary", key=f"buka_{nama}"):
                s["kios_aktif"] = nama
                st.rerun(scope="fragment")
            if c2.button("Chat Kios", key=f"chat_kios_{nama}"):
                s["chat_kios_tujuan"] = nama
                k.pindah_halaman("chat")
        return

    nama = s["kios_aktif"]
    nav1, nav2 = st.columns(2)
    if nav1.button("Kembali ke semua kios", key="kios_kembali"):
        s["kios_aktif"] = None
        st.rerun(scope="fragment")
    if nav2.button(f"Chat dengan {nama}", type="primary", key="kios_chat_detail"):
        s["chat_kios_tujuan"] = nama
        k.pindah_halaman("chat")

    st.subheader(nama)
    st.write(k.info_kios(nama))
    if not k.katalog.kios[nama].sedang_buka():
        st.warning("Kios sedang tutup. Kamu tetap bisa PO untuk jadwal ambil berikutnya.")

    for m in k.katalog.menu_di_kios(nama):
        with st.container(border=True):
            kiri, kanan = st.columns([3, 1])
            kiri.markdown(f"**{m.nama}**")
            kiri.caption(" - ".join(m.label()))
            kanan.markdown(f"**{rupiah(m.harga)}**")
            if kanan.button("Tambah", type="primary", key=f"kios_tambah_{m.id}"):
                k.tambah_ke_keranjang(m, 1)


def tampil(k):
    banner("Katalog Kios", "Cek jam buka, antrean langsung, dan hubungi kios.", "Pembeli")
    tampil_isi(k)