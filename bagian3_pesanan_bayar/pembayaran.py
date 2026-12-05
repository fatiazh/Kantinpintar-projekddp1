"""pembayaran.py - Gambar QR pembayaran (QRIS) untuk web (format SVG).   PIC: Orang 3

Materi DDP 1: OOP, list 2 dimensi (matriks), nested for loop, while loop,
try/except ImportError, modul hashlib.
Kalau library `qrcode` terpasang -> QR sungguhan. Kalau tidak -> QR SIMULASI
(pola dari hash, tampil mirip QR) supaya tetap bisa didemokan.
Catatan: QRIS asli butuh merchant/payment gateway; di sini hanya simulasi.
"""
import hashlib


class GambarQR:
    UKURAN_MODUL = 25          # QR simulasi 25 x 25 kotak

    def __init__(self, payload):
        self.payload = payload
        self.sumber = "simulasi"
        self.matriks = self._buat_matriks()

    @staticmethod
    def payload_qris(pesanan):
        return f"QRIS-SIMULASI|KANTIN|{pesanan.id}|{pesanan.total()}"

    def _buat_matriks(self):
        try:
            import qrcode
            qr = qrcode.QRCode(border=0)
            qr.add_data(self.payload)
            qr.make(fit=True)
            self.sumber = "qrcode"
            return [list(baris) for baris in qr.get_matrix()]
        except Exception:                       # library tidak ada / gagal -> simulasi
            return self._matriks_simulasi()

    def _matriks_simulasi(self):
        n = self.UKURAN_MODUL
        bit = []
        digest = hashlib.sha256(self.payload.encode("utf-8")).digest()
        while len(bit) < n * n:                 # while: perpanjang bit sampai cukup
            for byte in digest:
                for k in range(8):
                    bit.append((byte >> k) & 1)
            digest = hashlib.sha256(digest).digest()
        grid = [[bool(bit[r * n + c]) for c in range(n)] for r in range(n)]
        for r0, c0 in ((0, 0), (0, n - 7), (n - 7, 0)):      # 3 kotak penanda sudut
            for r in range(7):
                for c in range(7):
                    tepi = r in (0, 6) or c in (0, 6)
                    tengah = 2 <= r <= 4 and 2 <= c <= 4
                    grid[r0 + r][c0 + c] = tepi or tengah
        return grid

    def svg(self, ukuran=220):
        """Kembalikan teks SVG (gambar QR) yang bisa ditampilkan st.image()."""
        n = len(self.matriks)
        sisi = ukuran / (n + 2)                   # sisakan 1 kotak margin tiap sisi
        kotak = []
        for r in range(n):                        # nested for: baris lalu kolom
            for c in range(n):
                if self.matriks[r][c]:
                    kotak.append(f'<rect x="{(c + 1) * sisi:.1f}" y="{(r + 1) * sisi:.1f}" '
                                 f'width="{sisi:.1f}" height="{sisi:.1f}"/>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
                f'viewBox="0 0 {ukuran} {ukuran}"><rect width="100%" height="100%" fill="white"/>'
                f'<g fill="black">{"".join(kotak)}</g></svg>')
