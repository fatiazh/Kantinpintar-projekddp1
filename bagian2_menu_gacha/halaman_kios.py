"""halaman_kios.py - Halaman Kios: daftar kios (jam buka + antrean) -> buka kios -> menu di kios itu.   PIC: Orang 2

Materi DDP 1: fungsi, for loop, if/else, list, tuple (rentang harga), session_state.
Halaman ini memperbarui dirinya sendiri tiap 5 detik supaya jumlah antrean selalu terbaru.
"""
import streamlit as st

from bagian1_akun_data.tampilan import esc, karcis
from bagian1_akun_data.util import rupiah


@st.fragment(run_every=5)
def tampil_isi(k):
    s = st.session_state
    daftar = k.katalog.daftar_kios()
    if s.get("kios_aktif") not in daftar:
        s["kios_aktif"] = None

    if s["kios_aktif"] is None:                                   # --- daftar semua kios ---
        st.caption("Pilih kios untuk melihat menu-menunya.")
        antrean_semua = k.manajer.antrean()
        for nama in daftar:
            termurah, termahal = k.katalog.rentang_harga(nama)
            jumlah = len(k.katalog.menu_di_kios(nama))
            jumlah_antrean = antrean_semua.get(nama, 0)
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="kp-card">
                        <span class="kp-badge-biru">Kios Kampus</span>
                        <h4 style="margin:0.35rem 0;">{esc(nama)}</h4>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.caption(
                    f"{jumlah} menu | {rupiah(termurah)} - {rupiah(termahal)}  \n"
                    f"{esc(k.info_kios(nama))}"
                )
                karcis("Antrean Saat Ini", f"{jumlah_antrean} pesanan")

                if st.button("Buka kios", key=f"buka_{nama}"):
                    s["kios_aktif"] = nama
                    st.rerun(scope="fragment")
                if st.button(f"Chat dengan {nama}", key=f"btn_chat_{nama}"):
                    s["chat_kios_terpilih"] = nama
                    k.pindah_halaman("chat")
        return

    nama = s["kios_aktif"]                                        # --- isi satu kios ---
    if st.button("Kembali ke semua kios", key="kios_kembali"):
        s["kios_aktif"] = None
        st.rerun(scope="fragment")
    st.subheader(nama)
    st.write(k.info_kios(nama))
    if not k.katalog.kios[nama].sedang_buka():
        st.caption("Kios sedang tutup. Kamu tetap bisa PO untuk nanti.")
    for m in k.katalog.menu_di_kios(nama):
        with st.container(border=True):
            kiri, kanan = st.columns([3, 1])
            kiri.markdown(f"**{esc(m.nama)}**")
            kiri.caption(" - ".join(esc(item) for item in m.label()))
            kanan.markdown(f"**{rupiah(m.harga)}**")
            if kanan.button("Tambah", key=f"kios_tambah_{m.id}"):
                k.tambah_ke_keranjang(m, 1)


def tampil(k):
    st.header("Katalog Kios")
    tampil_isi(k)