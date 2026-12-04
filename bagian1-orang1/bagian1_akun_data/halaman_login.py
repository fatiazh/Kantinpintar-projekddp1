"""halaman_login.py - Halaman masuk & daftar.   PIC: Orang 1

Materi DDP 1: fungsi, if/else, form Streamlit, session_state (penyimpan sementara).
"""
import streamlit as st


def tampil(auth):
    st.title("Kantin Pintar")
    st.caption("Masuk dengan akun kampus supaya identitas pemesan jelas.")
    tab_masuk, tab_daftar = st.tabs(["Masuk", "Daftar mahasiswa"])

    with tab_masuk:
        with st.form("form_masuk"):
            identitas = st.text_input("Email kampus / NPM", key="login_id")
            password = st.text_input("Password", type="password", key="login_pw")
            kirim = st.form_submit_button("Masuk", type="primary")
        if kirim:
            user = auth.login(identitas, password)
            if user is None:
                st.error("Email/NPM atau password salah.")
            else:
                st.session_state["user"] = user
                st.rerun()
        st.caption("Akun penjual demo: penjual@kantin.local / kantin123")

    with tab_daftar:
        with st.form("form_daftar"):
            nama = st.text_input("Nama lengkap", key="daftar_nama")
            email = st.text_input("Email kampus", placeholder="nama@ui.ac.id", key="daftar_email")
            npm = st.text_input("NPM (10 digit)", key="daftar_npm")
            pw1 = st.text_input("Password", type="password", key="daftar_pw1")
            pw2 = st.text_input("Ulangi password", type="password", key="daftar_pw2")
            kirim = st.form_submit_button("Daftar")
        if kirim:
            error = auth.daftar(nama, email, npm, pw1, pw2)
            if error:
                for pesan in error:
                    st.error(pesan)
            else:
                st.success("Akun dibuat! Silakan pindah ke tab 'Masuk'.")
