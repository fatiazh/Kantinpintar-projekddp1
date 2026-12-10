"""util.py - Fungsi bantu yang dipakai semua bagian.   PIC: Orang 1

Materi DDP 1: fungsi, f-string.
"""
import base64
import os

_ROOT_PROYEK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PATH_LOGO = os.path.join(_ROOT_PROYEK, "assets", "logo_pressto.svg")


def rupiah(angka):
    """15000 -> 'Rp15.000'"""
    return "Rp" + f"{int(angka):,}".replace(",", ".")


def logo_html(tinggi=72, latar_putih=False):
    """Render assets/logo_pressto.svg utuh sebagai tag <img> base64 yang aman di Streamlit."""
    if not os.path.exists(_PATH_LOGO):
        return '<div style="font-size: 1.25rem; font-weight: 800; color: #1E3A8A;">Pressto</div>'

    with open(_PATH_LOGO, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    img = (
        f'<img src="data:image/svg+xml;base64,{b64}" alt="Logo Pressto" '
        f'style="height: {tinggi}px; width: auto; max-width: 100%; display: block; object-fit: contain;" />'
    )
    if latar_putih:
        return (
            '<div style="display: inline-flex; align-items: center; justify-content: center; '
            'width: fit-content; max-width: 100%; line-height: 0; background: #FFFFFF; '
            'padding: 4px 10px; border-radius: 12px; margin-bottom: 0.75rem; '
            'box-shadow: 0 4px 14px rgba(15, 23, 42, 0.16);">'
            f"{img}</div>"
        )
    return img