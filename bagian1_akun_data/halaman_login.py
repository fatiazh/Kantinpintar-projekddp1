"""halaman_login.py - Halaman masuk & daftar.   PIC: Orang 1

Materi DDP 1: fungsi, if/else, form Streamlit, session_state (penyimpan sementara).
"""
"""halaman_login.py - Laman awal modern, login terpadu, & pendaftaran ber-OTP.   PIC: Orang 1"""
import streamlit as st  # type: ignore[import-not-found]

from bagian1_akun_data.otp_email import PengelolaOTP
from bagian1_akun_data.tampilan import esc
from bagian2_menu_gacha.katalog import KatalogMenu
from bagian2_menu_gacha.model_menu import Kios


def tampil(auth):
    if "otp_manager" not in st.session_state:
        st.session_state["otp_manager"] = PengelolaOTP()
    otp = st.session_state["otp_manager"]
    katalog = KatalogMenu()

    kios_buka = sum(1 for k in katalog.kios.values() if k.sedang_buka())
    total_kios = len(katalog.kios)

    kol_kiri, kol_kanan = st.columns([1.05, 1.25], gap="large")

    with kol_kiri:
        st.markdown(
            f"""
            <div class="kp-hero-login">
<<<<<<< HEAD
                <span class="kp-hero-pill">Pressto</span>
=======
                <span class="kp-hero-pill">pressto KAMPUS</span>
>>>>>>> 2565190411a56054b873dd39daf92b048161dec4
                <h1>Pesan makan tanpa antre panjang di jam istirahat.</h1>
                <p>Satu pintu masuk untuk Mahasiswa dan Pemilik Kios. Cek jam buka kios secara langsung, acak menu lewat Gacha, dan chat penjual sebelum memesan.</p>
                <div class="kp-hero-box">
                    <strong>Status Kantin Saat Ini:</strong><br>
                    {kios_buka} dari {total_kios} kios sedang <strong>BUKA</strong>.<br>
                    <small style="opacity:0.85;">Kios yang sudah tutup otomatis tidak menerima pesanan.</small>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kol_kanan:
        with st.container(border=True):
            tab_masuk, tab_mhs, tab_penjual = st.tabs([
                "Masuk",
                "Daftar Mahasiswa",
                "Daftar Penjual",
            ])

            with tab_masuk:
                st.caption("Gunakan email atau NPM untuk masuk sebagai Mahasiswa maupun Pemilik Kios.")
                with st.form("form_masuk"):
                    identitas = st.text_input("Email atau NPM (10 digit)", key="login_id")
                    password = st.text_input("Password", type="password", key="login_pw")
                    kirim = st.form_submit_button("Masuk ke Pressto", type="primary")
                if kirim:
                    user = auth.login(identitas, password)
                    if user is None:
                        st.error("Email/NPM atau password salah.")
                    else:
                        st.session_state["user"] = user
                        st.rerun()
                st.caption(
                           "**Akun Demo Siap Pakai:**\n"
                           "- **Penjual:** `penjual@kantin.local` | Password: `kantin123`\n"
                           "- **Mahasiswa:** `mahasiswa@ui.ac.id` | Password: `mahasiswa123`"       
                )

            with tab_mhs:
                nama_mhs = st.text_input("Nama lengkap", key="mhs_nama")
                c_email, c_btn = st.columns([2.2, 1.1])
                email_mhs = c_email.text_input("Email kampus", placeholder="nama@ui.ac.id", key="mhs_email")
                c_btn.markdown("<div style='height:1.72rem'></div>", unsafe_allow_html=True)
                if c_btn.button("Kirim OTP", key="mhs_kirim_otp"):
                    ok, info = otp.kirim(email_mhs, nama_mhs)
                    st.info(info) if ok else st.error(info)

                kode_mhs = st.text_input("Kode OTP 6 digit dari email", max_chars=6, key="mhs_kode_otp")
                npm_mhs = st.text_input("NPM (10 digit)", key="mhs_npm")
                pw1_mhs = st.text_input("Password (min. 6 karakter)", type="password", key="mhs_pw1")
                pw2_mhs = st.text_input("Ulangi password", type="password", key="mhs_pw2")

                if st.button("Verifikasi & Buat Akun Mahasiswa", type="primary", key="mhs_daftar_btn"):
                    ok_otp, pesan_otp = otp.verifikasi(email_mhs, kode_mhs)
                    if not ok_otp:
                        st.error(pesan_otp)
                    else:
                        error = auth.daftar(nama_mhs, email_mhs, npm_mhs, pw1_mhs, pw2_mhs)
                        if error:
                            for pesan in error:
                                st.error(pesan)
                        else:
                            st.success("Akun mahasiswa berhasil dibuat! Silakan masuk di tab 'Masuk'.")

            with tab_penjual:
                kios_kosong = [n for n in sorted(katalog.kios) if not auth.kios_sudah_ada_pemilik(n)]
                nama_p = st.text_input("Nama pemilik kios", key="pj_nama")
                c_ep, c_bp = st.columns([2.2, 1.1])
                email_p = c_ep.text_input("Email penjual", placeholder="pemilik@gmail.com", key="pj_email")
                c_bp.markdown("<div style='height:1.72rem'></div>", unsafe_allow_html=True)
                if c_bp.button("Kirim OTP", key="pj_kirim_otp"):
                    ok, info = otp.kirim(email_p, nama_p)
                    st.info(info) if ok else st.error(info)

                kode_p = st.text_input("Kode OTP 6 digit dari email", max_chars=6, key="pj_kode_otp")
                pilihan_kios = st.selectbox(
                    "Pilih kios atau buat baru",
                    kios_kosong + ["+ Buat kios baru"],
                    key="pj_pilih_kios",
                )
                nama_kios_p = (
                    st.text_input("Nama kios baru", placeholder="Kios 9 (Soto Betawi)", key="pj_kios_baru")
                    if pilihan_kios == "+ Buat kios baru"
                    else pilihan_kios
                )
                kode_undangan = st.text_input("Kode undangan kantin", placeholder="KANTIN2026", key="pj_undangan")
                pw1_p = st.text_input("Password (min. 6 karakter)", type="password", key="pj_pw1")
                pw2_p = st.text_input("Ulangi password", type="password", key="pj_pw2")

                if st.button("Verifikasi & Daftarkan Kios", type="primary", key="pj_daftar_btn"):
                    ok_otp, pesan_otp = otp.verifikasi(email_p, kode_p)
                    if not ok_otp:
                        st.error(pesan_otp)
                    else:
                        error = auth.daftar_penjual(nama_p, email_p, nama_kios_p, kode_undangan, pw1_p, pw2_p)
                        if error:
                            for pesan in error:
                                st.error(pesan)
                        else:
                            if nama_kios_p.strip() not in katalog.kios:
                                katalog.kios[nama_kios_p.strip()] = Kios(nama_kios_p.strip())
                                katalog.simpan()
                            st.success(f"Kios '{esc(nama_kios_p.strip())}' berhasil didaftarkan! Silakan masuk.")