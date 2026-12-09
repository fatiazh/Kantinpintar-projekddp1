"""halaman_katalog.py - Katalog Menu dengan Bagan Pilihan Makanan/Minuman Visual.   PIC: Orang 2"""
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc
from bagian1_akun_data.util import rupiah


def _ikon_menu(m):
    nama = m.nama.lower()
    if m.jenis == "minuman":
        if "kopi" in nama:
            return "☕"
        if "jus" in nama or "alpukat" in nama or "mangga" in nama or "jeruk" in nama:
            return "🧃"
        if "air" in nama:
            return "💧"
        return "🧋"
    if "mie" in nama or "bakso" in nama or "soto" in nama or "rawon" in nama:
        return "🍜"
    if "ayam" in nama or "geprek" in nama:
        return "🍗"
    if "nasi" in nama or "katsu" in nama:
        return "🍛"
    return "🍱"


def _render_grid_menu(k, daftar, prefix):
    if len(daftar) == 0:
        st.info("Tidak ada menu yang cocok dengan filter pilihanmu.")
        return

    kolom = st.columns(3)
    for idx, m in enumerate(daftar):
        buka = k.kios_buka(m.kios)
        kelas_cover = "kp-menu-cover-makan" if m.jenis == "makanan" else "kp-menu-cover-minum"
        ikon = _ikon_menu(m)
        badge_status = (
            '<span class="kp-badge-biru"><span class="kp-live-dot"></span>BUKA</span>'
            if buka
            else '<span class="kp-badge-merah">TUTUP</span>'
        )
        label_jenis = "MAKANAN" if m.jenis == "makanan" else "MINUMAN"

        with kolom[idx % 3]:
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="{kelas_cover}">
                        <div>
                            <div style="font-size:0.7rem;font-weight:800;letter-spacing:0.04em;color:#334155;">{label_jenis}</div>
                            <div style="margin-top:0.2rem;">{badge_status}</div>
                        </div>
                        <div class="kp-menu-emoji">{ikon}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(f'<span class="kp-badge-kuning">{esc(m.kios)}</span>', unsafe_allow_html=True)
                st.markdown(f"#### {m.nama}")
                st.caption(" • ".join(m.label()) if m.label() else "Menu favorit kantin kampus")
                st.markdown(f"### {rupiah(m.harga)}")

                c1, c2 = st.columns([1.45, 1])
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
        "Pilih kategori makanan atau minuman lewat bagan interaktif di bawah ini.",
        "Mahasiswa",
    )

    # ---- BAGAN PILIHAN KATEGORI VISUAL (BUKAN POIN-POIN RADIO) ----
    if "kat_kategori_aktif" not in st.session_state:
        st.session_state["kat_kategori_aktif"] = "semua"
    aktif = st.session_state["kat_kategori_aktif"]

    tersedia = [m for m in k.katalog.menu if m.tersedia]
    jml_semua = len(tersedia)
    jml_makan = sum(1 for m in tersedia if m.jenis == "makanan")
    jml_minum = sum(1 for m in tersedia if m.jenis == "minuman")
    jml_hemat = sum(1 for m in tersedia if m.harga < 15000)

    bagan = [
        ("semua", "🍽️", "Semua Menu", f"{jml_semua} pilihan lengkap", "kp-bagan-aktif-semua"),
        ("makanan", "🍛", "Makanan", f"{jml_makan} nasi, mie & camilan", "kp-bagan-aktif-makan"),
        ("minuman", "🥤", "Minuman", f"{jml_minum} es segar, jus & kopi", "kp-bagan-aktif-minum"),
        ("hemat", "🏷️", "Paket Hemat", f"{jml_hemat} menu < Rp15.000", "kp-bagan-aktif-semua"),
    ]

    cols_bagan = st.columns(4)
    for idx, (kode, ikon, judul, sub, kelas_aktif) in enumerate(bagan):
        terpilih = aktif == kode
        kelas_card = f"kp-bagan-card {kelas_aktif}" if terpilih else "kp-bagan-card"
        with cols_bagan[idx]:
            st.markdown(
                f"""
                <div class="{kelas_card}">
                    <div style="display:flex;justify-content:space-between;align-items:center;">
                        <span class="kp-bagan-icon">{ikon}</span>
                        <span class="kp-badge-kuning">{'AKTIF' if terpilih else 'PILIH'}</span>
                    </div>
                    <div style="font-size:1.05rem;font-weight:800;margin-top:0.45rem;">{judul}</div>
                    <div style="font-size:0.78rem;opacity:0.85;">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                f"Tampilkan {judul}",
                type="primary" if terpilih else "secondary",
                key=f"btn_bagan_{kode}",
            ):
                st.session_state["kat_kategori_aktif"] = kode
                st.rerun()

    st.markdown("<div style='height:0.35rem'></div>", unsafe_allow_html=True)

    # ---- BILAH PENCARIAN & FILTER CEPAT ----
    c_cari, c_kios, c_tag = st.columns([1.8, 1.3, 1.3])
    cari = c_cari.text_input("Cari nama menu", placeholder="Ketik nasi goreng, geprek, es teh...", key="kat_cari")
    daftar_kios = ["Semua Kios"] + sorted(k.katalog.kios)
    pilih_kios = c_kios.selectbox("Pilih Kios", daftar_kios, key="kat_kios")
    pilih_sifat = c_tag.selectbox(
        "Ciri Rasa / Suhu",
        ["Semua Ciri", "Hanya Kios Buka", "Pedas", "Berkuah", "Cepat Saji", "Dingin"],
        key="kat_sifat",
    )

    hasil = []
    for m in tersedia:
        if aktif == "makanan" and m.jenis != "makanan":
            continue
        if aktif == "minuman" and m.jenis != "minuman":
            continue
        if aktif == "hemat" and m.harga >= 15000:
            continue
        if pilih_kios != "Semua Kios" and m.kios != pilih_kios:
            continue
        if cari.strip() and cari.strip().lower() not in m.nama.lower():
            continue

        tags = [t.lower() for t in m.label()]
        if pilih_sifat == "Hanya Kios Buka" and not k.kios_buka(m.kios):
            continue
        if pilih_sifat == "Pedas" and not any("pedas" in t for t in tags):
            continue
        if pilih_sifat == "Berkuah" and not any("kuah" in t for t in tags):
            continue
        if pilih_sifat == "Cepat Saji" and not any("cepat" in t for t in tags):
            continue
        if pilih_sifat == "Dingin" and not any("dingin" in t for t in tags):
            continue

        hasil.append(m)

    st.caption(f"Menampilkan **{len(hasil)}** menu sesuai pilihan bagan di atas.")
    _render_grid_menu(k, hasil, f"grid_{aktif}")