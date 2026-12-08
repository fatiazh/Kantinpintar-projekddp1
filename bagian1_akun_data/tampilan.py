"""tampilan.py - Tema kontras tinggi Merah, Putih, Kuning, Biru + Sidebar Tab.   PIC: Orang 1"""
import html
import streamlit as st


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

        /* Latar utama abu-abu sejuk & teks gelap kontras tinggi */
        .stApp, [data-testid="stAppViewContainer"] {
            background-color: #EEF2F6 !important;
            color: #0F172A !important;
        }
        [data-testid="stHeader"] {
            background-color: rgba(238, 242, 246, 0.92) !important;
        }
        .block-container {
            padding: 1.25rem 1.5rem 3rem 1.5rem;
            max-width: 1280px;
        }

        /* Sidebar Putih Bersih seperti referensi */
        [data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 1px solid #CBD5E1 !important;
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
            color: #0F172A !important;
        }

        /* Kunci semua teks konten agar tetap tajam di Dark Mode OS/Browser */
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li,
        [data-testid="stMarkdownContainer"] span,
        [data-testid="stMarkdownContainer"] strong,
        [data-testid="stMarkdownContainer"] h1,
        [data-testid="stMarkdownContainer"] h2,
        [data-testid="stMarkdownContainer"] h3,
        [data-testid="stMarkdownContainer"] h4,
        label,
        [data-testid="stWidgetLabel"] p,
        [data-testid="stCheckbox"] label p {
            color: #0F172A !important;
        }
        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {
            color: #475569 !important;
        }

        /* Kartu Putih dengan Border Jelas */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 18px !important;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04) !important;
        }

        /* Input & Selectbox Kontras */
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div {
            border-radius: 12px !important;
            border: 1.5px solid #94A3B8 !important;
            background-color: #FFFFFF !important;
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea {
            color: #0F172A !important;
            -webkit-text-fill-color: #0F172A !important;
        }
        div[data-baseweb="select"] > div {
            border-radius: 12px !important;
            border: 1.5px solid #94A3B8 !important;
            background-color: #FFFFFF !important;
            color: #0F172A !important;
        }
        div[data-baseweb="select"] span,
        ul[role="listbox"] li {
            color: #0F172A !important;
            background-color: #FFFFFF !important;
        }

        /* Tab Horizontal (Pengganti Poin-Poin Radio) */
        div[data-baseweb="tab-list"] {
            gap: 0.45rem;
            background-color: #FFFFFF;
            padding: 0.4rem;
            border-radius: 14px;
            border: 1px solid #CBD5E1;
            margin-bottom: 0.75rem;
        }
        button[data-baseweb="tab"] {
            border-radius: 10px !important;
            font-weight: 700 !important;
            padding: 0.45rem 1rem !important;
            border: none !important;
        }
        button[data-baseweb="tab"] p {
            color: #334155 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            background-color: #1D4ED8 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] p {
            color: #FFFFFF !important;
        }

        /* Tombol Utama MERAH (#DC2626) & Tombol Sekunder PUTIH/BIRU */
        .stButton > button, .stFormSubmitButton > button {
            width: 100%;
            min-height: 2.6rem;
            border-radius: 12px;
            font-weight: 700;
            transition: all 0.16s ease;
        }
        div.stButton > button[kind="primary"],
        div.stFormSubmitButton > button[kind="primary"] {
            background-color: #DC2626 !important;
            color: #FFFFFF !important;
            border: none !important;
            box-shadow: 0 4px 12px rgba(220, 38, 38, 0.24);
        }
        div.stButton > button[kind="primary"] p,
        div.stFormSubmitButton > button[kind="primary"] p {
            color: #FFFFFF !important;
        }
        div.stButton > button[kind="primary"]:hover,
        div.stFormSubmitButton > button[kind="primary"]:hover {
            background-color: #B91C1C !important;
        }

        div.stButton > button[kind="secondary"],
        div.stFormSubmitButton > button[kind="secondary"] {
            background-color: #EFF6FF !important;
            color: #1D4ED8 !important;
            border: 1.5px solid #BFDBFE !important;
        }
        div.stButton > button[kind="secondary"] p {
            color: #1D4ED8 !important;
        }
        div.stButton > button[kind="secondary"]:hover {
            background-color: #DBEAFE !important;
        }

        /* Tombol Navigasi Sidebar: Aktif BIRU TUA (#1D4ED8), Non-aktif Putih Bersih */
        [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            box-shadow: 0 4px 12px rgba(29, 78, 216, 0.25) !important;
            text-align: left !important;
        }
        [data-testid="stSidebar"] div.stButton > button[kind="primary"] p {
            color: #FFFFFF !important;
        }
        [data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
            background-color: #FFFFFF !important;
            color: #1E293B !important;
            border: 1px solid #E2E8F0 !important;
        }
        [data-testid="stSidebar"] div.stButton > button[kind="secondary"] p {
            color: #1E293B !important;
        }
        [data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
            background-color: #F1F5F9 !important;
        }

        /* Top Status Bar */
        .kp-topbar {
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 16px;
            padding: 0.7rem 1.1rem;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }

        /* Hero Banner Biru-Merah seperti dashboard referensi */
        .kp-banner {
            background: linear-gradient(115deg, #1E3A8A 0%, #1D4ED8 65%, #DC2626 100%);
            color: #FFFFFF !important;
            padding: 1.35rem 1.6rem;
            border-radius: 20px;
            box-shadow: 0 10px 24px rgba(30, 58, 138, 0.18);
            margin-bottom: 1rem;
        }
        [data-testid="stMarkdownContainer"] .kp-banner h2 {
            margin: 0.3rem 0 0 0;
            color: #FFFFFF !important;
            font-size: 1.45rem;
            font-weight: 800;
        }
        [data-testid="stMarkdownContainer"] .kp-banner p {
            margin: 0.25rem 0 0 0;
            color: #F1F5F9 !important;
            font-size: 0.9rem;
        }

        /* Hero Login */
        .kp-hero-login {
            background: linear-gradient(145deg, #1E3A8A 0%, #1D4ED8 62%, #DC2626 100%);
            color: #FFFFFF !important;
            padding: 2rem 1.8rem;
            border-radius: 24px;
            box-shadow: 0 16px 34px rgba(30, 58, 138, 0.22);
            margin-bottom: 1rem;
        }
        [data-testid="stMarkdownContainer"] .kp-hero-login h1 {
            color: #FFFFFF !important;
            font-size: 1.85rem;
            font-weight: 800;
            line-height: 1.22;
            margin: 0.6rem 0;
        }
        [data-testid="stMarkdownContainer"] .kp-hero-login p {
            color: #F8FAFC !important;
            font-size: 0.92rem;
            line-height: 1.55;
        }
        .kp-hero-box {
            background: rgba(15, 23, 42, 0.28);
            border: 1px solid rgba(255, 255, 255, 0.28);
            border-radius: 16px;
            padding: 0.95rem 1.1rem;
            margin-top: 1rem;
            color: #FFFFFF !important;
        }
        [data-testid="stMarkdownContainer"] .kp-hero-box strong,
        [data-testid="stMarkdownContainer"] .kp-hero-box small {
            color: #FFFFFF !important;
        }

        /* Menu Unggulan Box di Kartu Kios */
        .kp-unggulan {
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 0.65rem 0.85rem;
            margin: 0.6rem 0;
            font-size: 0.83rem;
        }
        .kp-unggulan-row {
            display: flex;
            justify-content: space-between;
            padding: 0.2rem 0;
            border-bottom: 1px dashed #E2E8F0;
            color: #0F172A !important;
        }
        .kp-unggulan-row:last-child {
            border-bottom: none;
        }

        /* Badge Kontras Merah, Kuning, Biru */
        .kp-karcis, .kp-badge-kuning {
            display: inline-block;
            background-color: #FACC15 !important;
            color: #0F172A !important;
            border: 1px solid #EAB308;
            border-radius: 999px;
            padding: 0.2rem 0.72rem;
            font-weight: 800;
            font-size: 0.76rem;
            margin: 0.12rem 0.25rem 0.12rem 0;
        }
        .kp-badge-biru {
            display: inline-block;
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            border-radius: 999px;
            padding: 0.2rem 0.72rem;
            font-weight: 800;
            font-size: 0.76rem;
            margin: 0.12rem 0.25rem 0.12rem 0;
        }
        .kp-badge-merah {
            display: inline-block;
            background-color: #DC2626 !important;
            color: #FFFFFF !important;
            border-radius: 999px;
            padding: 0.2rem 0.72rem;
            font-weight: 800;
            font-size: 0.76rem;
            margin: 0.12rem 0.25rem 0.12rem 0;
        }

        /* Gelembung Chat */
        .kp-chat-kanan {
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            padding: 0.75rem 1rem;
            border-radius: 16px 16px 4px 16px;
            margin: 0.35rem 0 0.35rem 20%;
        }
        .kp-chat-kanan div { color: #FFFFFF !important; }
        .kp-chat-kiri {
            background-color: #F8FAFC !important;
            color: #0F172A !important;
            border: 1px solid #CBD5E1;
            padding: 0.75rem 1rem;
            border-radius: 16px 16px 16px 4px;
            margin: 0.35rem 20% 0.35rem 0;
        }
        .kp-chat-kiri div { color: #0F172A !important; }
        .kp-chat-meta { font-size: 0.72rem; font-weight: 700; opacity: 0.85; margin-bottom: 0.2rem; }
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