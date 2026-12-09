"""tampilan.py - Tema Merah-Putih-Kuning-Biru + Animasi Mikro & Bagan Visual.   PIC: Orang 1"""
import html
import streamlit as st


def esc(teks):
    return html.escape("" if teks is None else str(teks))


def pasang_tema():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        /* ---- KEYFRAMES ANIMASI HALUS & INTERAKTIF ---- */
        @keyframes kpSpringUp {
            0% {
                opacity: 0;
                transform: translateY(14px) scale(0.97);
            }
            70% {
                opacity: 1;
                transform: translateY(-2px) scale(1.005);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }
        @keyframes kpBubbleIn {
            from {
                opacity: 0;
                transform: translateY(8px) scale(0.96);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }
        @keyframes kpFloat {
            0%, 100% { transform: translateY(0px) rotate(0deg); }
            50% { transform: translateY(-4px) rotate(2deg); }
        }
        @keyframes kpPulseDot {
            0% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.55); }
            70% { box-shadow: 0 0 0 7px rgba(34, 197, 94, 0); }
            100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0); }
        }
        @keyframes kpShimmer {
            0% { transform: translateX(-120%) skewX(-20deg); }
            100% { transform: translateX(220%) skewX(-20deg); }
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
            scroll-behavior: smooth;
        }

        /* Latar utama & teks kontras tinggi */
        .stApp, [data-testid="stAppViewContainer"] {
            background-color: #EEF2F6 !important;
            color: #0F172A !important;
        }
        [data-testid="stHeader"],
        header[data-testid="stHeader"] {
            background: transparent !important;
            box-shadow: none !important;
        }
        .block-container,
        [data-testid="stMainBlockContainer"] {
            padding: 4.25rem 1.5rem 3rem 1.5rem !important;
            max-width: 1280px;
        }
        @media (max-width: 768px) {
            .block-container,
            [data-testid="stMainBlockContainer"] {
                padding: 3.85rem 0.9rem 2.5rem 0.9rem !important;
            }
        }

        /* Sidebar Putih Bersih */
        [data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 1px solid #CBD5E1 !important;
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
            color: #0F172A !important;
        }

        /* Kunci semua teks agar tetap tajam meski OS/Browser Dark Mode */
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

        /* Kartu Putih dengan Pantulan Masuk & Hover Lift */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1.5px solid #CBD5E1 !important;
            border-radius: 20px !important;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04) !important;
            transition: transform 0.26s cubic-bezier(0.34, 1.56, 0.64, 1),
                        box-shadow 0.24s ease,
                        border-color 0.24s ease !important;
            animation: kpSpringUp 0.38s cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        [data-testid="stVerticalBlockBorderWrapper"]:hover {
            transform: translateY(-4px);
            box-shadow: 0 14px 28px rgba(29, 78, 216, 0.10) !important;
            border-color: #60A5FA !important;
        }

        /* Header Visual Ilustrasi di Atas Kartu Menu (Makanan vs Minuman) */
        .kp-menu-cover-makan {
            background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 55%, #FCA5A5 100%);
            border-radius: 14px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.65rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border: 1px solid #FCD34D;
            position: relative;
            overflow: hidden;
        }
        .kp-menu-cover-minum {
            background: linear-gradient(135deg, #DBEAFE 0%, #BFDBFE 55%, #A5F3FC 100%);
            border-radius: 14px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.65rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border: 1px solid #93C5FD;
            position: relative;
            overflow: hidden;
        }
        .kp-menu-emoji {
            font-size: 2rem;
            line-height: 1;
            display: inline-block;
            animation: kpFloat 3.2s ease-in-out infinite;
            transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
        }
        [data-testid="stVerticalBlockBorderWrapper"]:hover .kp-menu-emoji {
            transform: scale(1.18) rotate(-6deg);
        }

        /* Bagan Pilihan Kategori Makanan / Minuman (Bukan Poin-Poin) */
        .kp-bagan-card {
            border-radius: 18px;
            padding: 1rem 1.05rem;
            margin-bottom: 0.45rem;
            border: 2px solid #CBD5E1;
            background: #FFFFFF;
            position: relative;
            overflow: hidden;
            transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1),
                        box-shadow 0.22s ease,
                        border-color 0.22s ease;
            animation: kpSpringUp 0.35s cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        .kp-bagan-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 22px rgba(15, 23, 42, 0.08);
        }
        .kp-bagan-aktif-makan {
            background: linear-gradient(135deg, #DC2626 0%, #EA580C 100%) !important;
            border-color: #FACC15 !important;
            box-shadow: 0 10px 24px rgba(220, 38, 38, 0.25) !important;
        }
        .kp-bagan-aktif-minum {
            background: linear-gradient(135deg, #1E3A8A 0%, #1D4ED8 100%) !important;
            border-color: #FACC15 !important;
            box-shadow: 0 10px 24px rgba(29, 78, 216, 0.25) !important;
        }
        .kp-bagan-aktif-semua {
            background: linear-gradient(135deg, #1E3A8A 0%, #DC2626 100%) !important;
            border-color: #FACC15 !important;
            box-shadow: 0 10px 24px rgba(30, 58, 138, 0.24) !important;
        }
        .kp-bagan-aktif-makan *, .kp-bagan-aktif-minum *, .kp-bagan-aktif-semua * {
            color: #FFFFFF !important;
        }
        .kp-bagan-icon {
            font-size: 1.9rem;
            display: inline-block;
            animation: kpFloat 3s ease-in-out infinite;
        }

        /* Input & Selectbox Kontras + Focus Ring Halus */
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            border-radius: 12px !important;
            border: 1.5px solid #94A3B8 !important;
            background-color: #FFFFFF !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.18s ease !important;
        }
        div[data-baseweb="input"] > div:focus-within,
        div[data-baseweb="textarea"] > div:focus-within,
        div[data-baseweb="select"] > div:focus-within {
            border-color: #1D4ED8 !important;
            box-shadow: 0 0 0 3.5px rgba(29, 78, 216, 0.15) !important;
            transform: translateY(-1px);
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea {
            color: #0F172A !important;
            -webkit-text-fill-color: #0F172A !important;
        }
        div[data-baseweb="select"] span,
        ul[role="listbox"] li {
            color: #0F172A !important;
            background-color: #FFFFFF !important;
        }

        /* Tab Horizontal dengan Transisi Warna Mulus */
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
            transition: background-color 0.22s ease, transform 0.18s ease !important;
        }
        button[data-baseweb="tab"]:hover {
            background-color: #EFF6FF !important;
            transform: translateY(-1px);
        }
        button[data-baseweb="tab"] p {
            color: #334155 !important;
            transition: color 0.2s ease !important;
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
            position: relative;
            overflow: hidden;
            transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1),
                        background-color 0.2s ease,
                        box-shadow 0.2s ease,
                        border-color 0.2s ease !important;
        }
        .stButton > button:active, .stFormSubmitButton > button:active {
            transform: translateY(1px) scale(0.975) !important;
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
            transform: translateY(-2px);
            box-shadow: 0 8px 18px rgba(220, 38, 38, 0.34);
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
            border-color: #60A5FA !important;
            transform: translateY(-1.5px);
        }

        /* Tombol Navigasi Sidebar */
        [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            box-shadow: 0 4px 14px rgba(29, 78, 216, 0.28) !important;
            text-align: left !important;
        }
        [data-testid="stSidebar"] div.stButton > button[kind="primary"]:hover {
            background-color: #1E40AF !important;
            transform: translateX(3px);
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
            border-color: #CBD5E1 !important;
            transform: translateX(4px);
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
            animation: kpSpringUp 0.28s cubic-bezier(0.22, 1, 0.36, 1);
        }

        /* Hero Banner Biru-Merah dengan Efek Kilau Shimmer saat Hover */
        .kp-banner {
            background: linear-gradient(115deg, #1E3A8A 0%, #1D4ED8 65%, #DC2626 100%);
            color: #FFFFFF !important;
            padding: 1.35rem 1.6rem;
            border-radius: 20px;
            box-shadow: 0 10px 24px rgba(30, 58, 138, 0.18);
            margin-bottom: 1rem;
            position: relative;
            overflow: hidden;
            animation: kpSpringUp 0.34s cubic-bezier(0.22, 1, 0.36, 1);
        }
        .kp-banner::after {
            content: "";
            position: absolute;
            top: 0; left: 0;
            width: 45%; height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.16), transparent);
            transform: translateX(-140%) skewX(-20deg);
            pointer-events: none;
        }
        .kp-banner:hover::after {
            animation: kpShimmer 0.85s ease;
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
            animation: kpSpringUp 0.38s cubic-bezier(0.22, 1, 0.36, 1);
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
            transition: background-color 0.2s ease, transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1);
        }
        .kp-hero-box:hover {
            background: rgba(15, 23, 42, 0.38);
            transform: translateY(-2px);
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
            padding: 0.24rem 0.3rem;
            border-radius: 6px;
            border-bottom: 1px dashed #E2E8F0;
            color: #0F172A !important;
            transition: background-color 0.18s ease, padding-left 0.18s ease;
        }
        .kp-unggulan-row:hover {
            background-color: #EFF6FF;
            padding-left: 0.55rem;
        }
        .kp-unggulan-row:last-child {
            border-bottom: none;
        }

        /* Pulse Dot Live */
        .kp-live-dot {
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: #22C55E;
            margin-right: 5px;
            vertical-align: middle;
            animation: kpPulseDot 2s infinite;
        }

        /* Badge Kontras Merah, Kuning, Biru */
        .kp-karcis, .kp-badge-kuning, .kp-badge-biru, .kp-badge-merah {
            display: inline-block;
            border-radius: 999px;
            padding: 0.22rem 0.74rem;
            font-weight: 800;
            font-size: 0.75rem;
            margin: 0.12rem 0.25rem 0.12rem 0;
            transition: transform 0.18s cubic-bezier(0.34, 1.56, 0.64, 1);
        }
        .kp-karcis:hover, .kp-badge-kuning:hover, .kp-badge-biru:hover, .kp-badge-merah:hover {
            transform: scale(1.05);
        }
        .kp-karcis, .kp-badge-kuning {
            background-color: #FACC15 !important;
            color: #0F172A !important;
            border: 1px solid #EAB308;
        }
        .kp-badge-biru {
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
        }
        .kp-badge-merah {
            background-color: #DC2626 !important;
            color: #FFFFFF !important;
        }

        /* Gelembung Chat */
        .kp-chat-kanan {
            background-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            padding: 0.75rem 1rem;
            border-radius: 16px 16px 4px 16px;
            margin: 0.35rem 0 0.35rem 20%;
            box-shadow: 0 3px 10px rgba(29, 78, 216, 0.16);
            animation: kpBubbleIn 0.26s cubic-bezier(0.34, 1.56, 0.64, 1);
            transition: transform 0.18s ease;
        }
        .kp-chat-kanan:hover { transform: translateY(-1.5px); }
        .kp-chat-kanan div { color: #FFFFFF !important; }

        .kp-chat-kiri {
            background-color: #F8FAFC !important;
            color: #0F172A !important;
            border: 1px solid #CBD5E1;
            padding: 0.75rem 1rem;
            border-radius: 16px 16px 16px 4px;
            margin: 0.35rem 20% 0.35rem 0;
            animation: kpBubbleIn 0.26s cubic-bezier(0.34, 1.56, 0.64, 1);
            transition: transform 0.18s ease;
        }
        .kp-chat-kiri:hover { transform: translateY(-1.5px); }
        .kp-chat-kiri div { color: #0F172A !important; }
        .kp-chat-meta { font-size: 0.72rem; font-weight: 700; opacity: 0.85; margin-bottom: 0.2rem; }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
            }
        }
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