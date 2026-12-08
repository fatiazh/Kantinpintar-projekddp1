"""halaman_kelola.py - Halaman penjual: Kelola Menu dan Kios & Jam Buka.   PIC: Orang 1

Materi DDP 1: fungsi, if/else, for loop, list comprehension, dictionary,
try/except (jam salah), OOP (memakai objek MenuItem dan KatalogMenu).
"""
from datetime import datetime

import streamlit as st  # type: ignore[import-not-found]

from bagian1_akun_data.util import rupiah
from bagian2_menu_gacha.model_menu import MenuItem


def tampil_menu(k):
    st.header("Kelola Menu")
    tab_ubah, tab_tambah = st.tabs(["Ubah / hapus", "Tambah menu"])
    menu = k.katalog.menu_milik(k.user)

    with tab_ubah:
        if len(menu) == 0:
            st.info("Belum ada menu.")
        else:
            pilihan = {f"#{m.id} {m.nama} ({m.kios})": m for m in menu}
            m = pilihan[st.selectbox("Pilih menu", list(pilihan))]
            harga = st.number_input("Harga (Rp)", min_value=500, max_value=200000, value=m.harga,
                                    step=500, key=f"harga_{m.id}")
            ada = st.checkbox("Tersedia hari ini", value=m.tersedia, key=f"ada_{m.id}")
            kiri, kanan = st.columns(2)
            if kiri.button("Simpan perubahan", key="simpan_menu"):
                m.harga, m.tersedia = int(harga), ada
                k.katalog.simpan()
                st.success("Tersimpan.")
            if kanan.button("Hapus menu", key="hapus_menu"):
                k.katalog.hapus(m.id)
                st.rerun()

    with tab_tambah:
        jenis = st.radio("Jenis", ["makanan", "minuman"], horizontal=True, key="tambah_jenis")
        nama = st.text_input("Nama menu", key="tambah_nama")
        daftar_kios = sorted(k.katalog.kios) + ["(kios baru)"]
        kios = st.selectbox("Kios", daftar_kios, key="tambah_kios")
        if not k.user.adalah_pengelola():
            kios = k.user.kios
            st.text_input("Kios", value=kios, disabled=True, key="tambah_kios_kunci")
        else:
            daftar_kios = sorted(k.katalog.kios) + ["(kios baru)"]
            kios = st.selectbox("Kios", daftar_kios, key="tambah_kios")
        if kios == "(kios baru)":
            kios = st.text_input("Nama kios baru", placeholder="Kios 9 (Bu Ani)", key="tambah_kios_baru")
        harga = st.number_input("Harga (Rp)", min_value=500, max_value=200000, value=10000,
                                step=500, key="tambah_harga")
        if jenis == "makanan":
            berat = st.checkbox("Makanan berat (bukan snack)", value=True, key="tambah_berat")
            berkuah = st.checkbox("Berkuah", key="tambah_kuah")
            pedas = st.checkbox("Pedas", key="tambah_pedas")
            cepat = st.checkbox("Cepat saji", key="tambah_cepat")
            rasa = st.selectbox("Rasa", ["asin", "manis"], key="tambah_rasa")
            karbo = st.selectbox("Karbohidrat", ["nasi", "non-nasi"], key="tambah_karbo")
            cuaca = st.multiselect("Cocok untuk cuaca", ["hujan", "panas"], key="tambah_cuaca")
        else:
            suhu = st.selectbox("Suhu", ["dingin", "hangat"], key="tambah_suhu")
            kategori = st.selectbox("Jenis minuman", ["manis", "segar", "kopi_susu", "air"],
                                    key="tambah_kategori")
        if st.button("Tambah menu", key="tambah_menu"):
            if nama.strip() == "" or kios.strip() == "":
                st.error("Nama menu dan kios wajib diisi.")
            else:
                id_baru = k.katalog.id_baru()
                if jenis == "makanan":
                    item = MenuItem(id_baru, "makanan", nama.strip(), kios.strip(), int(harga),
                                    berat=berat, berkuah=berkuah, rasa=rasa, pedas=pedas,
                                    cepat_saji=cepat, cuaca=cuaca, karbo=karbo)
                else:
                    item = MenuItem(id_baru, "minuman", nama.strip(), kios.strip(), int(harga),
                                    suhu=suhu, kategori_minum=kategori)
                k.katalog.tambah(item)
                st.success(f"'{item.nama}' ditambahkan.")


def tampil_kios(k):
    st.header("Kios, jam buka & antrean")
    antrean = k.manajer.antrean()
    baris = []
    for nama in sorted(k.katalog.kios_milik(k.user)):
        kios = k.katalog.kios[nama]
        baris.append({"Kios": nama, "Buka": kios.buka, "Tutup": kios.tutup,
                      "Status": k.status_kios(nama), "Antrean": antrean.get(nama, 0)})
    st.dataframe(baris, hide_index=True)

    st.subheader("Ubah jam buka")
    nama = st.selectbox("Pilih kios", sorted(k.katalog.kios_milik(k.user)), key="jam_kios")
    kios = k.katalog.kios[nama]
    kiri, kanan = st.columns(2)
    buka = kiri.time_input("Jam buka", value=datetime.strptime(kios.buka, "%H:%M").time(),
                           step=300, key=f"jam_buka_{nama}")
    tutup = kanan.time_input("Jam tutup", value=datetime.strptime(kios.tutup, "%H:%M").time(),
                             step=300, key=f"jam_tutup_{nama}")
    if st.button("Simpan jam", key="simpan_jam"):
        try:
            k.katalog.set_jam_kios(nama, buka.strftime("%H:%M"), tutup.strftime("%H:%M"))
            st.success("Jam tersimpan.")
        except ValueError as e:
            st.error(f"Jam tidak valid: {e}")
