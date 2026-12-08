"""halaman_katalog.py - Halaman Menu: semua menu + kotak pencarian.   PIC: Orang 2

Materi DDP 1: fungsi, for loop, list, sorted + lambda, string method, if/else.
"""

import streamlit as st

from bagian1_akun_data.tampilan import banner, esc
from bagian1_akun_data.util import rupiah


def _render_grid_menu(k, daftar, prefix):
    if len(daftar) == 0:
        st.info("Tidak ada menu di kategori ini.")
        return

    kolom = st.columns(3)
    for idx, m in enumerate(daftar):
        buka = k.kios_buka(m.kios)
        badge_status = (
            '<span class="kp-badge-biru">BUKA</span>'
            if buka
            else '<span class="kp-badge-merah">TUTUP</span>'
        )
        with kolom[idx % 3]:
            with st.container(border=True):
                st.markdown(
                    f'{badge_status} <span class="kp-badge-kuning">{esc(m.kios)}</span>',
                    unsafe_allow_html=True,
                )
                st.markdown(f"#### {m.nama}")
                st.caption(" • ".join(m.label()) if m.label() else "Menu kantin kampus")
                st.markdown(f"### {rupiah(m.harga)}")

                c1, c2 = st.columns([1.4, 1])
                if buka:
                    if c1.button("+ Pre-Order", type="primary", key=f"{prefix}_po_{m.id}"):
                        k.tambah_ke_keranjang(m, 1)
                else:
                    c1.button("Kios Tutup", disabled=True, key=f"{prefix}_tutup_{m.id}")

                if c2.button("Chat", type="secondary", key=f"{prefix}_chat_{m.id}"):
                    st.session_state["chat_kios_tujuan"] = m.kios
                    k.pindah_halaman("chat")


def tampil(k):
    banner(
        "Katalog Menu Kantin",
        "Pilih menu favoritmu berdasarkan kategori tab di bawah. Kios tutup otomatis terkunci.",
        "Mahasiswa",
    )

    c_cari, c_kios, c_buka = st.columns([2, 1.4, 1])
    cari = c_cari.text_input("Cari nama menu", placeholder="Contoh: ayam geprek, soto, es teh...", key="kat_cari")
    daftar_kios = ["Semua Kios"] + sorted(k.katalog.kios)
    pilih_kios = c_kios.selectbox("Filter Kios", daftar_kios, key="kat_kios")
    hanya_buka = c_buka.checkbox("Hanya kios buka", value=False, key="kat_buka")

    hasil = []
    for m in k.katalog.menu:
        if not m.tersedia:
            continue
        if pilih_kios != "Semua Kios" and m.kios != pilih_kios:
            continue
        if hanya_buka and not k.kios_buka(m.kios):
            continue
        if cari.strip() and cari.strip().lower() not in m.nama.lower():
            continue
        hasil.append(m)

    tab_semua, tab_makan, tab_minum, tab_hemat = st.tabs([
        f"Semua Menu ({len(hasil)})",
        f"Makanan ({sum(1 for m in hasil if m.jenis == 'makanan')})",
        f"Minuman ({sum(1 for m in hasil if m.jenis == 'minuman')})",
        f"Hemat < Rp15rb ({sum(1 for m in hasil if m.harga < 15000)})",
    ])

    with tab_semua:
        _render_grid_menu(k, hasil, "all")
    with tab_makan:
        _render_grid_menu(k, [m for m in hasil if m.jenis == "makanan"], "mkn")
    with tab_minum:
        _render_grid_menu(k, [m for m in hasil if m.jenis == "minuman"], "mnm")
    with tab_hemat:
        _render_grid_menu(k, [m for m in hasil if m.harga < 15000], "hmt")