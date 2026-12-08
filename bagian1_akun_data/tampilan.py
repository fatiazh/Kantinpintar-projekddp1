"""tampilan.py - Tema modern Merah, Putih, Kuning, Biru.   PIC: Orang 1"""
import html

import streamlit as st  # type: ignore[import-not-found]


def esc(teks):
    return html.escape("" if teks is None else str(teks))


def pasang_tema():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        .stApp {
            background-color: #F4F6FB;
            color: #0F172A;
        }
        .block-container {
            padding: 1.5rem 1.25rem 3rem 1.25rem;
        }

        /* Tombol luwes membulat */
        .stButton > button, .stFormSubmitButton > button {
            width: 100%;
            min-height: 2.7rem;
            border-radius: 14px;
            font-weight: 700;
            border: 1px solid #E2E8F0;
            transition: all 0.18s ease;
        }
        div.stButton > button[kind="primary"], div.stFormSubmitButton > button[kind="primary"] {
            background-color: #1D4ED8;
            color: #FFFFFF;
            border: none;
            box-shadow: 0 6px 16px rgba(29, 78, 216, 0.18);
        }
        div.stButton > button[kind="primary"]:hover, div.stFormSubmitButton > button[kind="primary"]:hover {
            background-color: #1E40AF;
            transform: translateY(-1px);
        }

        /* Input & Selectbox lebih lembut */
        div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
            border-radius: 14px !important;
            border-color: #E2E8F0 !important;
            background-color: #F8FAFC !important;
        }

        /* Tab Pill */
        button[data-baseweb="tab"] {
            border-radius: 12px !important;
            font-weight: 700 !important;
            padding: 0.45rem 0.9rem !important;
        }

        /* Hero Card Laman Awal (Kiri) */
        .kp-hero-login {
            background: linear-gradient(155deg, #1E3A8A 0%, #1D4ED8 100%);
            color: #FFFFFF;
            padding: 2rem 1.8rem;
            border-radius: 26px;
            box-shadow: 0 18px 38px rgba(29, 78, 216, 0.18);
            margin-bottom: 1rem;
        }
        .kp-hero-pill {
            display: inline-block;
            background-color: #FACC15;
            color: #0F172A;
            font-size: 0.74rem;
            font-weight: 800;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.85rem;
        }
        .kp-hero-login h1 {
            color: #FFFFFF;
            font-size: 1.85rem;
            font-weight: 800;
            line-height: 1.2;
            margin: 0 0 0.6rem 0;
        }
        .kp-hero-login p {
            color: #DBEAFE;
            font-size: 0.92rem;
            line-height: 1.55;
            margin: 0 0 1.2rem 0;
        }
        .kp-hero-box {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 18px;
            padding: 0.95rem 1.1rem;
            font-size: 0.85rem;
            color: #EFF6FF;
        }

        /* Header Halaman Dalam */
        .kp-banner {
            background-color: #FFFFFF;
            color: #0F172A;
            padding: 1.25rem 1.5rem;
            border-radius: 22px;
            border: 1px solid #E2E8F0;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
            margin-bottom: 1rem;
        }
        .kp-banner h2 {
            margin: 0.25rem 0 0 0;
            color: #0F172A;
            font-size: 1.4rem;
            font-weight: 800;
        }
        .kp-banner p {
            margin: 0.25rem 0 0 0;
            color: #64748B;
            font-size: 0.88rem;
        }

        /* Kartu Putih Mengambang */
        .kp-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 20px;
            padding: 1.05rem 1.2rem;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
        }

        /* Karcis Kuning */
        .kp-karcis {
            display: inline-block;
            background-color: #FEF9C3;
            color: #854D0E;
            border: 1px solid #FDE047;
            border-radius: 999px;
            padding: 0.22rem 0.75rem;
            font-weight: 800;
            font-size: 0.8rem;
            margin: 0.15rem 0.25rem 0.15rem 0;
        }

        /* Badge Status */
        .kp-badge-biru {
            display: inline-block; background: #DBEAFE; color: #1D4ED8;
            padding: 0.22rem 0.7rem; border-radius: 999px; font-size: 0.75rem; font-weight: 800;
        }
        .kp-badge-kuning {
            display: inline-block; background: #FACC15; color: #0F172A;
            padding: 0.22rem 0.7rem; border-radius: 999px; font-size: 0.75rem; font-weight: 800;
        }
        .kp-badge-merah {
            display: inline-block; background: #FEE2E2; color: #DC2626;
            padding: 0.22rem 0.7rem; border-radius: 999px; font-size: 0.75rem; font-weight: 800;
        }

        /* Gelembung Chat */
        .kp-chat-kanan {
            background-color: #1D4ED8; color: #FFFFFF;
            padding: 0.75rem 1rem; border-radius: 18px 18px 4px 18px;
            margin: 0.35rem 0 0.35rem 22%;
            box-shadow: 0 4px 12px rgba(29, 78, 216, 0.15);
        }
        .kp-chat-kiri {
            background-color: #FFFFFF; color: #0F172A;
            border: 1px solid #E2E8F0;
            padding: 0.75rem 1rem; border-radius: 18px 18px 18px 4px;
            margin: 0.35rem 22% 0.35rem 0;
        }
        .kp-chat-meta { font-size: 0.72rem; opacity: 0.8; font-weight: 700; margin-bottom: 0.2rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def banner(judul, subjudul, peran=""):
    badge = f'<span class="kp-badge-kuning">{esc(peran)}</span>' if peran else ""
    st.markdown(
        f'<div class="kp-banner">{badge}<h2>{esc(judul)}</h2><p>{esc(subjudul)}</p></div>',
        unsafe_allow_html=True,
    )


def karcis(label, nilai):
    st.markdown(f'<span class="kp-karcis">{esc(label)}: {esc(nilai)}</span>', unsafe_allow_html=True)


def gelembung_chat(pengirim, waktu, isi, adalah_saya=False):
    kelas = "kp-chat-kanan" if adalah_saya else "kp-chat-kiri"
    st.markdown(
        f'<div class="{kelas}"><div class="kp-chat-meta">{esc(pengirim)} &bull; {esc(waktu)}</div>'
        f'<div>{esc(isi)}</div></div>',
        unsafe_allow_html=True,
    )