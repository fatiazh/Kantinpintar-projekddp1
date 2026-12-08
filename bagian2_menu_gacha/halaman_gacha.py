"""halaman_gacha.py - Halaman Gacha Menu (filter, acak, porsi, Fix = masuk keranjang).   PIC: Orang 2

Materi DDP 1: fungsi, dictionary (peta pilihan), if/else, OOP (memakai PengacakMenu),
session_state untuk mengingat hasil, f-string.
"""
import streamlit as st

from bagian1_akun_data.tampilan import esc, karcis
from bagian1_akun_data.util import rupiah
from bagian2_menu_gacha.logika_gacha import PengacakMenu

# dictionary: tulisan di layar -> nilai untuk filter (None = bebas)
PILIHAN = {
    "cuaca": {"Bebas": None, "Hujan": "hujan", "Panas": "panas"},
    "kuah": {"Bebas": None, "Berkuah": True, "Tidak berkuah": False},
    "rasa": {"Bebas": None, "Asin": "asin", "Manis": "manis"},
    "porsi": {"Bebas": None, "Makanan berat": True, "Snack": False},
    "pedas": {"Bebas": None, "Pedas": True, "Tidak pedas": False},
    "karbo": {"Bebas": None, "Nasi": "nasi", "Non-nasi": "non-nasi"},
    "suhu": {"Bebas": None, "Dingin": "dingin", "Hangat": "hangat"},
    "kategori": {"Bebas": None, "Manis": "manis", "Segar/asam": "segar",
                 "Kopi & susu": "kopi_susu", "Air mineral": "air"},
}


def _pilih(label, kunci):
    """Kotak pilihan; kembalikan nilai yang dipetakan dari dictionary PILIHAN."""
    return PILIHAN[kunci][st.selectbox(label, list(PILIHAN[kunci]), key=f"g_filter_{kunci}")]


def _filter(jenis):
    """Baca semua filter dari layar, kembalikan dictionary untuk PengacakMenu.saring()."""
    filter_ = {"harga_maks": st.slider("Harga maksimal (Rp)", 3000, 25000, 25000, step=1000, key="g_harga")}
    if jenis == "makanan":
        kiri, kanan = st.columns(2)
        with kiri:
            filter_["cuaca"] = _pilih("Cuaca", "cuaca")
            filter_["berkuah"] = _pilih("Kuah", "kuah")
            filter_["rasa"] = _pilih("Rasa", "rasa")
        with kanan:
            filter_["berat"] = _pilih("Porsi makanan", "porsi")
            filter_["pedas"] = _pilih("Kepedasan", "pedas")
            filter_["karbo"] = _pilih("Karbohidrat", "karbo")
        if st.checkbox("Hanya yang cepat saji", key="g_cepat"):
            filter_["cepat_saji"] = True
    else:
        kiri, kanan = st.columns(2)
        with kiri:
            filter_["suhu"] = _pilih("Suhu", "suhu")
        with kanan:
            filter_["kategori_minum"] = _pilih("Jenis", "kategori")
    return filter_


def tampil(k):
    st.header("Gacha Menu")
    s = st.session_state
    if "g_pengacak" not in s:                                  # pertama kali membuka halaman
        s.update(g_pengacak=PengacakMenu(k.user.bobot), g_hasil=None, g_minuman=None,
                 g_fix=False, g_tanda=None, g_porsi=1)
    pengacak = s["g_pengacak"]

    jenis = st.radio("Mau cari apa?", ["makanan", "minuman"], horizontal=True,
                     format_func=str.capitalize, key="g_jenis")
    filter_ = _filter(jenis)
    kandidat = PengacakMenu.saring(k.katalog.menu, jenis, **filter_)
    st.caption(f"{len(kandidat)} menu cocok dengan filter")

    tanda = (jenis, str(sorted(filter_.items())))              # filter berubah -> mulai sesi baru
    if s["g_tanda"] != tanda:
        pengacak.reset_sesi()
        s.update(g_tanda=tanda, g_hasil=None, g_minuman=None, g_fix=False, g_porsi=1)

    if len(kandidat) == 0:
        st.warning("Tidak ada menu yang cocok. Coba longgarkan filter.")
        return
    if st.button("Acak lagi" if s["g_hasil"] is not None else "Acak!", type="primary", key="g_acak"):
        item, direset = pengacak.acak(kandidat)
        if direset:
            st.toast("Semua pilihan sudah tampil, mengulang dari awal.")
        s.update(g_hasil=item.id, g_minuman=None, g_fix=False, g_porsi=1)

    hasil = k.katalog.cari_id(s["g_hasil"]) if s["g_hasil"] is not None else None
    if hasil is None:
        return
    _kartu_hasil(k, hasil, pengacak, filter_)


def _kartu_hasil(k, hasil, pengacak, filter_):
    s = st.session_state
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="kp-card">
                <span class="kp-badge-biru">{esc(hasil.kios)}</span>
                <h4 style="margin:0.35rem 0;">{esc(hasil.nama)}</h4>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write(" - ".join(esc(item) for item in hasil.label()))
        st.caption(esc(k.info_kios(hasil.kios)))
        karcis("Harga", rupiah(hasil.harga))
        porsi = st.number_input("Mau berapa porsi?", min_value=1, max_value=20, step=1,
                                key="g_porsi", disabled=s["g_fix"])
        if s["g_fix"]:
            st.success(f"Sip! {porsi} porsi sudah masuk keranjang.")
            if st.button("Lihat keranjang", type="primary", key="g_lihat"):
                k.pindah_halaman("keranjang")
        else:
            kiri, kanan = st.columns(2)
            if kiri.button("Fix makan ini!", type="primary", key="g_fix_btn"):
                pengacak.fix(hasil, k.katalog.menu)                    # bobot menu ini turun
                k.auth.simpan_bobot(k.user.email, pengacak.bobot)
                k.user.bobot = dict(pengacak.bobot)
                k.tambah_ke_keranjang(hasil, int(porsi))               # fix = langsung masuk keranjang
                s["g_fix"] = True
                st.rerun()
            if kanan.button("Tambah ke keranjang", key="g_tambah"):
                k.tambah_ke_keranjang(hasil, int(porsi))

    if hasil.jenis == "makanan":                                       # kombo minuman
        if st.button("Sekalian acak minumannya?", key="g_kombo"):
            daftar = PengacakMenu.saring(k.katalog.menu, "minuman")
            minuman, _ = PengacakMenu(pengacak.bobot).acak(daftar)
            s["g_minuman"] = minuman.id if minuman is not None else None
        minuman = k.katalog.cari_id(s["g_minuman"]) if s["g_minuman"] is not None else None
        if minuman is not None:
            total = (hasil.harga + minuman.harga) * int(porsi)
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="kp-card">
                        <span class="kp-badge-biru">{esc(minuman.kios)}</span>
                        <h5 style="margin:0.35rem 0;">{esc(minuman.nama)}</h5>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                karcis(f"Total paket {int(porsi)} porsi", rupiah(total))
                st.caption("Masih masuk budget" if total <= filter_["harga_maks"] * int(porsi)
                           else "Sedikit melewati budget")
                if st.button("Tambah minuman ke keranjang" if s["g_fix"] else "Tambah paket ke keranjang",
                             key="g_paket"):
                    if not s["g_fix"]:
                        k.tambah_ke_keranjang(hasil, int(porsi))
                    k.tambah_ke_keranjang(minuman, int(porsi))