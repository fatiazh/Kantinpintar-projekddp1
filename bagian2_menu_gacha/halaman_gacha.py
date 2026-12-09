"""halaman_gacha.py - Gacha Rekomendasi Menu dengan Bagan Pilihan Visual.   PIC: Orang 2"""
import random
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc
from bagian1_akun_data.util import rupiah


def _skor_item(user, item):
    bobot = getattr(user, "bobot", {}) or {}
    skor = 1.0
    for tag in item.label():
        skor += bobot.get(tag, 0.0) * 0.25
    return max(0.15, skor)


def tampil(k):
    banner(
        "Gacha Menu Kantin",
        "Bingung mau makan atau minum apa? Pilih bagan kategori di bawah dan biarkan sistem memilihkan untukmu!",
        "Mahasiswa",
    )

    if "gacha_jenis" not in st.session_state:
        st.session_state["gacha_jenis"] = "semua"
    jenis_pilih = st.session_state["gacha_jenis"]

    opsi_bagan = [
        ("semua", "🎲", "Acak Semua", "Makanan atau minuman bebas", "kp-bagan-aktif-semua"),
        ("makanan", "🍛", "Khusus Makanan", "Nasi, mie, ayam, & camilan", "kp-bagan-aktif-makan"),
        ("minuman", "🥤", "Khusus Minuman", "Es segar, kopi susu, & jus", "kp-bagan-aktif-minum"),
    ]

    cols = st.columns(3)
    for idx, (kode, ikon, judul, desk, kelas_aktif) in enumerate(opsi_bagan):
        aktif = jenis_pilih == kode
        kelas_card = f"kp-bagan-card {kelas_aktif}" if aktif else "kp-bagan-card"
        with cols[idx]:
            st.markdown(
                f"""
                <div class="{kelas_card}">
                    <div style="display:flex;justify-content:space-between;align-items:center;">
                        <span class="kp-bagan-icon">{ikon}</span>
                        <span class="kp-badge-kuning">{'TERPILIH' if aktif else 'PILIH'}</span>
                    </div>
                    <div style="font-size:1.08rem;font-weight:800;margin-top:0.45rem;">{judul}</div>
                    <div style="font-size:0.8rem;opacity:0.86;">{desk}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                f"Pilih {judul}",
                type="primary" if aktif else "secondary",
                key=f"gacha_bagan_{kode}",
            ):
                st.session_state["gacha_jenis"] = kode
                st.rerun()

    c_budget, c_buka = st.columns([2, 1])
    maks_harga = c_budget.slider(
        "Batas maksimal harga (Rp)", min_value=5000, max_value=50000, value=25000, step=1000, key="gacha_budget"
    )
    hanya_buka = c_buka.checkbox("Hanya kios yang sedang buka", value=True, key="gacha_buka")

    kandidat = []
    for m in k.katalog.menu:
        if not m.tersedia or m.harga > maks_harga:
            continue
        if jenis_pilih != "semua" and m.jenis != jenis_pilih:
            continue
        if hanya_buka and not k.kios_buka(m.kios):
            continue
        kandidat.append(m)

    if st.button(f"Putar Gacha Sekarang ({len(kandidat)} kandidat)", type="primary", key="btn_putar_gacha"):
        if not kandidat:
            st.warning("Tidak ada menu yang memenuhi kriteria. Coba naikkan batas harga atau ubah kategori.")
        else:
            bobot_list = [_skor_item(k.user, m) for m in kandidat]
            terpilih = random.choices(kandidat, weights=bobot_list, k=1)[0]
            st.session_state["gacha_hasil_id"] = terpilih.id
            st.rerun()

    hasil_id = st.session_state.get("gacha_hasil_id")
    if hasil_id is not None:
        item = k.katalog.cari_id(hasil_id)
        if item is not None:
            buka = k.kios_buka(item.kios)
            ikon = "🍛" if item.jenis == "makanan" else "🥤"
            kelas_cover = "kp-menu-cover-makan" if item.jenis == "makanan" else "kp-menu-cover-minum"
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="{kelas_cover}">
                        <div>
                            <span class="kp-badge-merah">REKOMENDASI GACHA</span>
                            <div style="font-size:1.35rem;font-weight:800;margin-top:0.35rem;">{esc(item.nama)}</div>
                            <div style="font-size:0.85rem;font-weight:600;color:#334155;">{esc(item.kios)} &bull; {rupiah(item.harga)}</div>
                        </div>
                        <div class="kp-menu-emoji" style="font-size:2.8rem;">{ikon}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.caption("Tag menu: " + (" • ".join(item.label()) if item.label() else "Menu spesial kantin"))

                b1, b2, b3 = st.columns([1.6, 1, 1])
                if buka:
                    if b1.button("+ Pre-Order Menu Ini", type="primary", key="gacha_po_hasil"):
                        k.tambah_ke_keranjang(item, 1)
                else:
                    b1.button("Kios Sedang Tutup", disabled=True, key="gacha_tutup_hasil")

                if b2.button("Suka (+Bobot)", type="secondary", key="gacha_suka"):
                    if hasattr(k.user, "tambah_bobot"):
                        k.user.tambah_bobot(item.label(), 0.5)
                    st.toast("Preferensi disimpan! Menu serupa akan lebih sering muncul.")

                if b3.button("Kurang Cocok", type="secondary", key="gacha_tidak"):
                    if hasattr(k.user, "tambah_bobot"):
                        k.user.tambah_bobot(item.label(), -0.5)
                    st.toast("Dicatat! Sistem akan mengurangi rekomendasi serupa.")