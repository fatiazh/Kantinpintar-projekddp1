"""util.py - Fungsi bantu yang dipakai semua bagian.   PIC: Orang 1

Materi DDP 1: fungsi, f-string.
"""


def rupiah(angka):
    """15000 -> 'Rp15.000'"""
    return "Rp" + f"{int(angka):,}".replace(",", ".")
