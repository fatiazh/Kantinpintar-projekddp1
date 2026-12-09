"""halaman_kios.py - Direktori Kios dengan Tab Status, Menu Unggulan, & Tombol Pre-Order.   PIC: Orang 2"""
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc
from bagian1_akun_data.util import rupiah


def _detail_kios(k, nama):
    buka = k.kios_buka(nama)
    badge = (
        '<span class="kp-badge-biru">BUKA SEKARANG</span>'
        if buka
        else '<span class="kp-badge-merah">SEDANG TUTUP</span>'
    )
    c_back, c_chat = st.columns([1, 1])
    if c_back.button("<- Kembali ke Daftar Kios", type="secondary", key="kios_back"):
        st.session_state["kios_aktif"] = None
        st.rerun()
    if c_chat.button(f"Chat {nama}", type="primary", key="kios_detail_chat"):
        st.session_state["chat_kios_tujuan"] = nama
        k.pindah_halaman("chat")

    st.markdown(f"{badge} &nbsp; **{k.info_kios(nama)}**", unsafe_allow_html=True)
    if not buka:
        st.error("Kios ini sedang TUTUP sehingga tombol pemesanan dinonaktifkan.")

    menu_kios = k.katalog.menu_di_kios(nama)
    kolom = st.columns(3)
    for idx, m in enumerate(menu_kios):
        with kolom[idx % 3]:
            with st.container(border=True):
                st.markdown(f"#### {m.nama}")
                st.caption(" • ".join(m.label()) if m.label() else "Menu andalan kios")
                st.markdown(f"### {rupiah(m.harga)}")
                if buka:
                    if st.button("+ Pre-Order", type="primary", key=f"kd_po_{m.id}"):
                        k.tambah_ke_keranjang(m, 1)
                else:
                    st.button("Tutup", disabled=True, key=f"kd_tutup_{m.id}")


def _grid_kios(k, daftar_nama, antrean, prefix):
    if not daftar_nama:
        st.info("Tidak ada kios pada tab ini.")
        return

    kolom = st.columns(3)
    for idx, nama in enumerate(daftar_nama):
        kios = k.katalog.kios[nama]
        buka = k.kios_buka(nama)
        jml_antre = antrean.get(nama, 0)
        unggulan = k.katalog.menu_di_kios(nama)[:3]

        badge_buka = (
            '<span class="kp-badge-biru">BUKA</span>'
            if buka
            else '<span class="kp-badge-merah">TUTUP</span>'
        )
        badge_antre = (
            f'<span class="kp-badge-kuning">Antrean: {jml_antre}</span>'
            if jml_antre <= 2
            else f'<span class="kp-badge-merah">Ramai: {jml_antre} antrean</span>'
        )

        baris_menu = "".join(
            f'<div class="kp-unggulan-row"><span>{esc(m.nama)}</span><strong>{esc(rupiah(m.harga))}</strong></div>'
            for m in unggulan
        ) or '<div class="kp-unggulan-row"><span>Belum ada menu</span></div>'

        with kolom[idx % 3]:
            with st.container(border=True):
                st.markdown(f"{badge_buka} {badge_antre}", unsafe_allow_html=True)
                st.markdown(f"#### {nama}")
                st.caption(f"Jam Operasional: {kios.jam_teks()} WIB")
                st.markdown(
                    f'<div class="kp-unggulan"><div style="font-size:0.72rem;font-weight:800;color:#64748B;margin-bottom:0.25rem;">MENU UNGGULAN</div>{baris_menu}</div>',
                    unsafe_allow_html=True,
                )
                b1, b2 = st.columns(2)
                if b1.button("Lihat Menu", type="primary" if buka else "secondary", key=f"{prefix}_lihat_{nama}"):
                    st.session_state["kios_aktif"] = nama
                    st.rerun()
                if b2.button("Chat Kios", type="secondary", key=f"{prefix}_chat_{nama}"):
                    st.session_state["chat_kios_tujuan"] = nama
                    k.pindah_halaman("chat")


def tampil(k):
    banner(
        "Daftar Kios Kantin",
        "Jelajahi stan resmi kantin kampus, cek antrean secara langsung, dan pesan lebih awal.",
        "Mahasiswa",
    )

    if st.session_state.get("kios_aktif") in k.katalog.kios:
        _detail_kios(k, st.session_state["kios_aktif"])
        return

    antrean = k.manajer.antrean()
    semua = sorted(k.katalog.kios)
    buka_list = [n for n in semua if k.kios_buka(n)]
    tutup_list = [n for n in semua if not k.kios_buka(n)]

    tab1, tab2, tab3 = st.tabs([
        f"Semua Kios ({len(semua)})",
        f"Sedang Buka ({len(buka_list)})",
        f"Sedang Tutup ({len(tutup_list)})",
    ])

    with tab1:
        _grid_kios(k, semua, antrean, "semua")
    with tab2:
        _grid_kios(k, buka_list, antrean, "buka")
    with tab3:
        _grid_kios(k, tutup_list, antrean, "tutup")