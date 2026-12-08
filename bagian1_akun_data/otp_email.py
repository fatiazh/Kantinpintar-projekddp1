"""otp_email.py - Kirim & verifikasi kode OTP 6 digit ke email pendaftar.   PIC: Orang 1"""
import random
import smtplib
import time
from email.message import EmailMessage

from bagian1_akun_data import config


class PengelolaOTP:
    def __init__(self, masa_berlaku=300):
        self.masa_berlaku = masa_berlaku
        self.daftar_otp = {}

    def buat_kode(self, email):
        kunci = email.strip().lower()
        kode = str(random.randint(100000, 999999))
        self.daftar_otp[kunci] = {"kode": kode, "kedaluwarsa": time.time() + self.masa_berlaku}
        return kode

    def kirim(self, email_tujuan, nama):
        email_bersih = email_tujuan.strip().lower()
        if "@" not in email_bersih or email_bersih.startswith("@"):
            return False, "Format email belum valid."

        kode = self.buat_kode(email_bersih)
        pengirim = getattr(config, "EMAIL_PENGIRIM_OTP", "")
        sandi = getattr(config, "SANDI_APP_OTP", "")

        if not pengirim or not sandi:
            return True, f"[Mode Simulasi] Kode verifikasi untuk {email_bersih}: {kode}"

        pesan = EmailMessage()
        pesan["Subject"] = "Kode Verifikasi Akun - Kantin Pintar"
        pesan["From"] = pengirim
        pesan["To"] = email_bersih
        pesan.set_content(
            f"Halo {nama or 'Pengguna'},\n\n"
            f"Kode verifikasi pendaftaran Kantin Pintar kamu: {kode}\n"
            f"Kode berlaku selama 5 menit."
        )
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as server:
                server.login(pengirim, sandi)
                server.send_message(pesan)
            return True, f"Kode OTP 6 digit sudah dikirim ke {email_bersih}."
        except Exception as err:
            return False, f"Gagal mengirim email OTP: {err}"

    def verifikasi(self, email, kode_input):
        kunci = email.strip().lower()
        catatan = self.daftar_otp.get(kunci)
        if catatan is None:
            return False, "Klik 'Kirim OTP' terlebih dahulu."
        if time.time() > catatan["kedaluwarsa"]:
            del self.daftar_otp[kunci]
            return False, "Kode OTP kedaluwarsa. Minta kode baru."
        if str(kode_input).strip() != catatan["kode"]:
            return False, "Kode OTP salah."
        del self.daftar_otp[kunci]
        return True, "Email berhasil diverifikasi."