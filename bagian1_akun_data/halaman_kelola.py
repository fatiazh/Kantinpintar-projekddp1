"""halaman_kelola.py - Halaman penjual: Kelola Menu dan Kios & Jam Buka.   PIC: Orang 1

Materi DDP 1: fungsi, if/else, for loop, list comprehension, dictionary,
try/except (jam salah), OOP (memakai objek MenuItem dan KatalogMenu).
"""
from datetime import datetime
import streamlit as st

from bagian1_akun_data.tampilan import banner
from bagian2_menu_gacha.model_menu import MenuItem


def _adalah_pengelola(user):
    if hasattr(user, "adalah_pengelola"):
        return user.adalah_pengelola()
    return getattr(user, "kios", "") == ""


def _boleh_kelola(user, nama_kios):
    if hasattr(user, "boleh_kelola"):
        return user.boleh_kelola(nama_kios)
    kios_user = getattr(user, "kios", "")
    return kios_user == "" or kios_user == (nama_kios or "").strip()


def _menu_milik(k):
    if hasattr(k.katalog, "menu_milik"):
        return k.katalog.menu_milik(k.user)
    return [m for m in k.katalog.menu if _boleh_kelola(k.user, m.kios)]


def _kios_milik(k):
    if hasattr(k.katalog, "kios_milik"):
        return k.katalog.kios_milik(k.user)
    return sorted(nama for nama in k.katalog.kios if _boleh_kelola(k.user, nama))


def tampil_menu(k):
    banner(
        "Kelola Menu Kios",
        "Anda hanya dapat mengubah dan menambah menu untuk kios milik Anda sendiri.",
        getattr(k.user, "kios", "") or "Pengelola",
    )
    menu_saya = _menu_milik(k)

    tab_ubah, tab_tambah = st.tabs(["Ubah / hapus menu saya", "Tambah menu baru"])

    with tab_ubah:
        if len(menu_saya) == 0:
            st.info("Belum ada menu di kios Anda.")
        else:
            pilihan = {f"#{m.id} {m.nama} ({m.kios})": m for m in menu_saya}
            m = pilihan[st.selectbox("Pilih menu", list(pilihan), key="kelola_pilih_menu")]
            harga = st.number_input(
                "Harga (Rp)", min_value=500, max_value=200000, value=m.harga,
                step=500, key=f"kelola_harga_{m.id}",
            )
            ada = st.checkbox("Tersedia hari ini", value=m.tersedia, key=f"kelola_ada_{m.id}")
            kiri, kanan = st.columns(2)
            if kiri.button("Simpan perubahan", type="primary", key="kelola_simpan_menu"):
                if not _boleh_kelola(k.user, m.kios):
                    st.error("Anda tidak punya hak akses untuk kios ini.")
                else:
                    m.harga, m.tersedia = int(harga), ada
                    k.katalog.simpan()
                    st.success("Perubahan menu tersimpan.")
            if kanan.button("Hapus menu", key="kelola_hapus_menu"):
                if not _boleh_kelola(k.user, m.kios):
                    st.error("Anda tidak punya hak akses untuk kios ini.")
                else:
                    k.katalog.hapus(m.id)
                    st.rerun()

    with tab_tambah:
        jenis = st.radio("Jenis", ["makanan", "minuman"], horizontal=True, key="kelola_tambah_jenis")
        nama = st.text_input("Nama menu", key="kelola_tambah_nama")

        if _adalah_pengelola(k.user):
            opsi_kios = sorted(k.katalog.kios) + ["(kios baru)"]
            kios = st.selectbox("Kios", opsi_kios, key="kelola_tambah_kios_select")
            if kios == "(kios baru)":
                kios = st.text_input(
                    "Nama kios baru", placeholder="Kios 9 (Bu Ani)", key="kelola_tambah_kios_baru"
                )
        else:
            kios = getattr(k.user, "kios", "")
            st.text_input("Kios Anda", value=kios, disabled=True, key="kelola_tambah_kios_lock")

        harga = st.number_input(
            "Harga (Rp)", min_value=500, max_value=200000, value=10000,
            step=500, key="kelola_tambah_harga",
        )
        if jenis == "makanan":
            berat = st.checkbox("Makanan berat (bukan snack)", value=True, key="kelola_tambah_berat")
            berkuah = st.checkbox("Berkuah", key="kelola_tambah_kuah")
            pedas = st.checkbox("Pedas", key="kelola_tambah_pedas")
            cepat = st.checkbox("Cepat saji", key="kelola_tambah_cepat")
            rasa = st.selectbox("Rasa", ["asin", "manis"], key="kelola_tambah_rasa")
            karbo = st.selectbox("Karbohidrat", ["nasi", "non-nasi"], key="kelola_tambah_karbo")
            cuaca = st.multiselect("Cocok untuk cuaca", ["hujan", "panas"], key="kelola_tambah_cuaca")
        else:
            suhu = st.selectbox("Suhu", ["dingin", "hangat"], key="kelola_tambah_suhu")
            kategori = st.selectbox(
                "Jenis minuman", ["manis", "segar", "kopi_susu", "air"], key="kelola_tambah_kategori"
            )

        if st.button("Tambah menu", type="primary", key="kelola_tambah_btn"):
            if nama.strip() == "" or kios.strip() == "":
                st.error("Nama menu dan kios wajib diisi.")
            elif not _boleh_kelola(k.user, kios):
                st.error("Anda hanya boleh menambah menu ke kios milik Anda sendiri.")
            else:
                id_baru = k.katalog.id_baru()
                if jenis == "makanan":
                    item = MenuItem(
                        id_baru, "makanan", nama.strip(), kios.strip(), int(harga),
                        berat=berat, berkuah=berkuah, rasa=rasa, pedas=pedas,
                        cepat_saji=cepat, cuaca=cuaca, karbo=karbo,
                    )
                else:
                    item = MenuItem(
                        id_baru, "minuman", nama.strip(), kios.strip(), int(harga),
                        suhu=suhu, kategori_minum=kategori,
                    )
                k.katalog.tambah(item)
                st.success(f"'{item.nama}' ditambahkan ke {kios}.")


def tampil_kios(k):
    banner(
        "Kios & Jam Buka",
        "Atur jam operasional kios milik Anda.",
        getattr(k.user, "kios", "") or "Pengelola",
    )
    antrean = k.manajer.antrean()
    kios_saya = _kios_milik(k)

    if not kios_saya:
        st.warning("Belum ada kios yang terhubung ke akun Anda.")
        return

    baris = []
    for nama in kios_saya:
        kios = k.katalog.kios[nama]
        baris.append({
            "Kios": nama,
            "Buka": kios.buka,
            "Tutup": kios.tutup,
            "Status": k.status_kios(nama),
            "Antrean": antrean.get(nama, 0),
        })
    st.dataframe(baris, hide_index=True)

    st.subheader("Ubah jam buka")
    nama = st.selectbox("Pilih kios", kios_saya, key="kelola_jam_kios")
    kios = k.katalog.kios[nama]
    kiri, kanan = st.columns(2)
    buka = kiri.time_input(
        "Jam buka", value=datetime.strptime(kios.buka, "%H:%M").time(),
        step=300, key=f"kelola_jam_buka_{nama}",
    )
    tutup = kanan.time_input(
        "Jam tutup", value=datetime.strptime(kios.tutup, "%H:%M").time(),
        step=300, key=f"kelola_jam_tutup_{nama}",
    )
    if st.button("Simpan jam", type="primary", key="kelola_simpan_jam"):
        if not _boleh_kelola(k.user, nama):
            st.error("Anda tidak punya hak akses untuk mengubah kios ini.")
        else:
            try:
                k.katalog.set_jam_kios(nama, buka.strftime("%H:%M"), tutup.strftime("%H:%M"))
                st.success("Jam buka tersimpan.")
            except ValueError as e:
                st.error(f"Jam tidak valid: {e}")