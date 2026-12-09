"""halaman_pesanan_saya.py - Riwayat & status pesanan, bayar QRIS per kios + upload bukti terkompresi.   PIC: Orang 3

Materi DDP 1: fungsi, for loop, if/elif/else, OOP (memakai objek Pesanan dan GambarQR).
"""

import os
import random
from datetime import datetime
import streamlit as st

from bagian1_akun_data.tampilan import banner, esc, karcis
from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import LABEL_BAYAR
from bagian3_pesanan_bayar.pembayaran import GambarQR
from bagian3_pesanan_bayar.pembayaran_kios import (
    ambil_data_verifikasi,
    ambil_info_bayar,
    buat_gambar_qr,
    simpan_bukti_terkompresi,
    simpan_data_verifikasi,
)


def _kode_ref_pesanan(id_pesanan):
    kunci = f"ref_pesanan_{id_pesanan}"
    if kunci not in st.session_state:
        st.session_state[kunci] = f"KP-{random.randint(100, 999)}"
    return st.session_state[kunci]


def _kelompok_item_kios(p):
    kelompok = {}
    for it in getattr(p, "items", []) or []:
        kios = getattr(it, "kios", None) or (it.get("kios") if isinstance(it, dict) else "Kantin")
        nama = getattr(it, "nama", None) or (it.get("nama") if isinstance(it, dict) else "Menu")
        harga = int(getattr(it, "harga", 0) or (it.get("harga", 0) if isinstance(it, dict) else 0))
        qty = int(
            getattr(it, "jumlah", None)
            or getattr(it, "qty", None)
            or (it.get("jumlah") or it.get("qty") if isinstance(it, dict) else 1)
            or 1
        )
        if kios not in kelompok:
            kelompok[kios] = {"items": [], "total": 0}
        kelompok[kios]["items"].append(f"{nama} x{qty}")
        kelompok[kios]["total"] += harga * qty

    if not kelompok:
        daftar_kios = sorted(p.kios_terlibat()) if getattr(p, "items", None) else ["Kantin"]
        kelompok[daftar_kios[0]] = {"items": [], "total": p.total()}
    return kelompok


def _bagian_bayar(k, p):
    if p.status == "dibatalkan":
        st.caption("Pesanan dibatalkan.")
    elif p.bayar == "lunas":
        st.success("Pembayaran lunas. Silakan ambil pesanan sesuai jadwal.")
    elif p.bayar == "tunggu":
        info_verif = ambil_data_verifikasi(p.id)
        ref = info_verif.get("kode_ref", "-")
        pengirim = info_verif.get("nama_pengirim", "-")
        st.info(
            f"Menunggu penjual memverifikasi pembayaranmu (Ref: **{ref}** • Pengirim: **{pengirim}**)..."
        )
    elif p.metode == "qris":
        kelompok = _kelompok_item_kios(p)
        kode_ref = _kode_ref_pesanan(p.id)
        nama_pembeli = getattr(k.user, "nama", "Mahasiswa")
        catatan_tf = f"{kode_ref} {nama_pembeli}"

        if len(kelompok) > 1:
            st.warning(
                f"Pesanan ini terdiri dari **{len(kelompok)} kios**. "
                "Transfer sesuai nominal pas ke QRIS masing-masing kios di bawah ini."
            )

        for idx, (nama_kios, paket) in enumerate(kelompok.items(), start=1):
            info = ambil_info_bayar(k, nama_kios)
            nomor = info.get("gopay_nomor") or "Belum diatur penjual"
            pemilik = info.get("gopay_nama") or nama_kios
            total_kios = paket["total"]

            with st.container(border=True):
                st.markdown(
                    f'<span class="kp-badge-biru">QRIS KIOS #{idx}</span> '
                    f'<span class="kp-badge-kuning">{esc(nama_kios)}</span> '
                    f'<span class="kp-badge-merah">Nominal Pas: {rupiah(total_kios)}</span>',
                    unsafe_allow_html=True,
                )
                kol_info, kol_qr = st.columns([1.45, 1], gap="medium")
                with kol_info:
                    st.markdown(f"**Bayar Pas: {rupiah(total_kios)}**")
                    st.caption(f"Tujuan GoPay: **{nomor}** a.n. **{pemilik}**")
                    if info.get("gopay_nomor"):
                        st.code(info["gopay_nomor"], language=None)
                    st.caption("Tulis di Catatan Transfer:")
                    st.code(catatan_tf, language=None)

                with kol_qr:
                    qris_path = info.get("qris_path", "")
                    if qris_path and os.path.exists(qris_path):
                        st.image(qris_path, caption=f"Scan QRIS {nama_kios}", width=200)
                    elif info.get("gopay_nomor"):
                        qr_bytes = buat_gambar_qr(f"GOPAY|{nama_kios}|{nomor}|TOTAL:{total_kios}|REF:{kode_ref}")
                        if qr_bytes:
                            st.image(qr_bytes, caption=f"QR GoPay ({rupiah(total_kios)})", width=200)
                        else:
                            st.image(GambarQR(GambarQR.payload_qris(p)).svg(200))
                    else:
                        st.image(GambarQR(GambarQR.payload_qris(p)).svg(200))
                        st.caption(f"QR Simulasi ({rupiah(total_kios)})")

        with st.form(f"form_bukti_{p.id}"):
            st.markdown("**Konfirmasi Bukti Pembayaran (Nominal Pas)**")
            c_nama, c_file = st.columns([1.1, 1.3])
            nama_pengirim = c_nama.text_input(
                "Nama Akun GoPay / E-Wallet Pengirim",
                value=nama_pembeli,
                placeholder="Nama sesuai mutasi masuk di HP penjual",
            )
            bukti_file = c_file.file_uploader(
                "Upload Screenshot Bukti Transfer",
                type=["png", "jpg", "jpeg"],
                help="Otomatis dikompres ke ~30 KB dan dihapus setelah penjual memverifikasi.",
            )

            if st.form_submit_button(
                f"Kirim Bukti & Konfirmasi Bayar ({rupiah(p.total())})",
                type="primary",
            ):
                if not nama_pengirim.strip():
                    st.error("Isi nama akun pengirim agar penjual mudah mencocokkan pembayaranmu.")
                elif bukti_file is None:
                    st.error("Unggah screenshot bukti transfer terlebih dahulu.")
                else:
                    kios_utama = sorted(kelompok.keys())[0]
                    path_bukti = simpan_bukti_terkompresi(bukti_file, kios_utama, kode_ref)
                    simpan_data_verifikasi(
                        p.id,
                        {
                            "kode_ref": kode_ref,
                            "total_pas": p.total(),
                            "nama_pengirim": nama_pengirim.strip(),
                            "catatan_transfer": catatan_tf,
                            "bukti_path": path_bukti,
                            "waktu_bayar": datetime.now().strftime("%H:%M:%S"),
                            "rincian_kios": {k_nama: v["total"] for k_nama, v in kelompok.items()},
                        },
                    )
                    ok, pesan = k.manajer.tandai_sudah_bayar(p.id)
                    st.session_state.pop(f"ref_pesanan_{p.id}", None)
                    st.toast(pesan)
                    st.rerun()
    else:
        st.info("Bayar tunai di kasir saat mengambil pesanan.")


def _render_list_pesanan(k, daftar, prefix):
    if len(daftar) == 0:
        st.info("Belum ada pesanan di kategori ini.")
        return
    for p in daftar:
        with st.container(border=True):
            karcis("Nomor Pesanan", p.id)
            st.markdown(f"**{p.waktu}** | Jadwal Ambil: **{p.slot}**")
            st.text(p.ringkasan_item())
            st.write(f"Total: **{rupiah(p.total())}** | {p.metode.upper()} | {LABEL_BAYAR[p.bayar]}")
            st.write(f"Status: **{p.status.upper()}**")
            _bagian_bayar(k, p)

            kios_pertama = sorted(p.kios_terlibat())[0] if p.items else ""
            c1, c2 = st.columns(2)
            if kios_pertama and c1.button(f"Chat {kios_pertama}", type="secondary", key=f"{prefix}_chat_{p.id}"):
                st.session_state["chat_kios_tujuan"] = kios_pertama
                k.pindah_halaman("chat")
            if p.status == "baru" and p.bayar == "belum":
                if c2.button("Batalkan pesanan", type="primary", key=f"{prefix}_batal_{p.id}"):
                    ok, pesan = k.manajer.batalkan(p.id, "pembeli")
                    st.toast(pesan)
                    st.rerun()


def _isi_daftar(k, aktif, riwayat):
    tab_aktif, tab_riwayat = st.tabs([
        f"Pesanan Berlangsung ({len(aktif)})",
        f"Riwayat Selesai / Batal ({len(riwayat)})",
    ])
    with tab_aktif:
        _render_list_pesanan(k, aktif, "akt")
    with tab_riwayat:
        _render_list_pesanan(k, riwayat, "riw")


@st.fragment(run_every=5)
def _daftar_live(k):
    pesanan = k.manajer.milik(k.user.email)
    aktif = [p for p in pesanan if p.aktif()]
    riwayat = [p for p in pesanan if not p.aktif()]
    _isi_daftar(k, aktif, riwayat)


def tampil(k):
    banner(
        "Pesanan Saya",
        "Pantau status Pre-Order kamu secara real-time atau hubungi penjual lewat Chat.",
        "Mahasiswa",
    )
    if "flash" in st.session_state:
        st.success(st.session_state.pop("flash"))

    pesanan = k.manajer.milik(k.user.email)
    ada_form_upload_aktif = any(
        p.aktif() and p.metode == "qris" and p.bayar == "belum" for p in pesanan
    )

    if ada_form_upload_aktif:
        # Jeda auto-refresh 5 detik saat pembeli sedang memilih foto bukti transfer agar form tidak ter-reset
        if st.button("Segarkan Status Pesanan", type="secondary", key="refresh_manual_pesanan"):
            st.rerun()
        aktif = [p for p in pesanan if p.aktif()]
        riwayat = [p for p in pesanan if not p.aktif()]
        _isi_daftar(k, aktif, riwayat)
    else:
        _daftar_live(k)