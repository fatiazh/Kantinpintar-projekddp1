"""manajer_pesanan.py - Pre-Order, status, pembayaran, notifikasi, ANTREAN.   PIC: Orang 3

Materi DDP 1: OOP (class ManajerPesanan), fungsi sebagai argumen (callback),
for loop, if/elif/else, list, dictionary, tuple (return ganda), validasi input.
Setiap operasi: baca file -> ubah -> simpan file (jadi dua jendela aplikasi di komputer
yang sama saling melihat perubahan).

Notifikasi = daftar {"untuk": "penjual" / email_pembeli, "kios": [...], "teks": "..."} di file pesanan.
Notifikasi "diambil" (dibaca lalu dihapus untuk penerima terkait) oleh aplikasi yang sedang terbuka.
"""
from bagian1_akun_data import penyimpanan
from bagian1_akun_data.util import rupiah
from bagian3_pesanan_bayar.model_pesanan import ItemPesanan, Pesanan


class ManajerPesanan:
    # ---- akses file ----
    def _muat(self):
        data = penyimpanan.muat_pesanan_file()
        return [Pesanan.dari_dict(d) for d in data["pesanan"]], data["notif"]

    def _simpan(self, daftar, notif):
        penyimpanan.simpan_pesanan_file({"pesanan": [p.ke_dict() for p in daftar], "notif": notif})

    @staticmethod
    def _tambah_notif_penjual(notif, pesanan, teks):
        """Tambahkan 1 entri notifikasi penjual yang ditarget ke kios-kios dalam pesanan."""
        kios_target = sorted(k.strip() for k in pesanan.kios_terlibat() if (k or "").strip())
        notif.append({
            "untuk": "penjual",
            "kios": kios_target,
            "teks": teks,
        })

    def semua(self):
        """Semua pesanan, TERBARU di atas."""
        daftar, _ = self._muat()
        return list(reversed(daftar))

    def milik(self, email):
        return [p for p in self.semua() if p.email == email]

    def untuk_penjual(self, user):
        """Filter pesanan yang melibatkan kios milik penjual yang sedang login."""
        return [
            p for p in self.semua()
            if any(user.boleh_kelola(kios) for kios in p.kios_terlibat())
        ]

    def cari(self, id_pesanan):
        for p in self.semua():
            if p.id == id_pesanan:
                return p
        return None

    # ---- buat pesanan ----
    def buat(self, user, keranjang, katalog, metode, slot, catatan="", cek_jam_buka=False):
        """keranjang = {id_menu: jumlah}. Return (pesanan, pesan_error)."""
        if user.PERAN != "pembeli":
            return None, "Hanya akun mahasiswa yang bisa memesan."
        if metode not in Pesanan.METODE:
            return None, "Metode pembayaran tidak valid."

        items = []
        for id_menu, qty in keranjang.items():
            menu = katalog.cari_id(id_menu)
            if menu is None or not menu.tersedia:
                return None, f"Menu #{id_menu} sedang tidak tersedia."
            if cek_jam_buka:
                kios_obj = katalog.kios.get(menu.kios)
                if kios_obj is not None and not kios_obj.sedang_buka():
                    return None, f"Maaf, {menu.kios} sedang TUTUP dan tidak menerima pesanan."
            if qty >= 1:
                items.append(ItemPesanan(menu.id, menu.nama, menu.kios, menu.harga, qty))

        if len(items) == 0:
            return None, "Keranjang masih kosong."

        daftar, notif = self._muat()
        nomor = len(daftar) + 1
        pesanan = Pesanan(
            f"PO-{nomor:04d}", user.email, user.npm, user.nama,
            items, metode, slot, catatan.strip(),
        )
        daftar.append(pesanan)
        self._tambah_notif_penjual(
            notif,
            pesanan,
            f"Pesanan baru {pesanan.id} dari {user.nama} ({user.npm}) - "
            f"{rupiah(pesanan.total())} via {metode.upper()}",
        )
        self._simpan(daftar, notif)
        return pesanan, ""

    # ---- pola umum: cari pesanan lalu jalankan aksi ----
    def _ubah(self, id_pesanan, aksi, user=None):
        """aksi(pesanan, notif) -> (ok, pesan). Disimpan hanya kalau ok."""
        daftar, notif = self._muat()
        for p in daftar:
            if p.id == id_pesanan:
                if user is not None and not any(user.boleh_kelola(k) for k in p.kios_terlibat()):
                    return False, "Anda tidak punya hak mengelola pesanan kios lain."
                ok, pesan = aksi(p, notif)
                if ok:
                    self._simpan(daftar, notif)
                return ok, pesan
        return False, "Pesanan tidak ditemukan."

    def tandai_sudah_bayar(self, id_pesanan):
        """Pembeli menekan 'Saya sudah bayar' (QRIS) -> penjual kios terkait mendapat notifikasi."""
        def aksi(p, notif):
            if p.metode != "qris" or p.bayar != "belum" or p.status == "dibatalkan":
                return False, "Pesanan ini tidak bisa ditandai sudah bayar."
            p.bayar = "tunggu"
            self._tambah_notif_penjual(
                notif,
                p,
                f"{p.nama} ({p.npm}) SUDAH BAYAR QRIS {p.id} - "
                f"{rupiah(p.total())}. Cek & konfirmasi!",
            )
            return True, "Menunggu konfirmasi penjual."
        return self._ubah(id_pesanan, aksi)

    def konfirmasi_bayar(self, id_pesanan, user=None):
        """Penjual memastikan uang QRIS masuk / menerima tunai."""
        def aksi(p, notif):
            if p.bayar == "lunas" or p.status == "dibatalkan":
                return False, "Tidak ada yang perlu dikonfirmasi."
            p.bayar = "lunas"
            notif.append({"untuk": p.email, "teks": f"Pembayaran {p.id} dikonfirmasi penjual."})
            return True, f"{p.id} lunas."
        return self._ubah(id_pesanan, aksi, user=user)

    def ubah_status(self, id_pesanan, user=None):
        """Naikkan status ke tahap berikutnya. 'selesai' hanya boleh kalau sudah lunas."""
        def aksi(p, notif):
            berikut = p.status_berikutnya()
            if berikut is None:
                return False, "Pesanan sudah di tahap akhir."
            if berikut == "selesai" and p.bayar != "lunas":
                return False, "Konfirmasi pembayaran dulu sebelum menyelesaikan pesanan."
            p.status = berikut
            notif.append({"untuk": p.email, "teks": f"Pesanan {p.id} sekarang: {berikut}."})
            return True, f"{p.id} -> {berikut}"
        return self._ubah(id_pesanan, aksi, user=user)

    def batalkan(self, id_pesanan, oleh, user=None):
        """oleh = 'pembeli' (hanya jika masih baru & belum bayar) atau 'penjual'."""
        def aksi(p, notif):
            if not p.aktif():
                return False, "Pesanan sudah selesai/dibatalkan."
            if oleh == "pembeli" and not (p.status == "baru" and p.bayar == "belum"):
                return False, "Sudah diproses/dibayar. Hubungi penjual untuk membatalkan."
            p.status = "dibatalkan"
            if oleh == "pembeli":
                self._tambah_notif_penjual(notif, p, f"{p.nama} membatalkan {p.id}.")
            else:
                notif.append({"untuk": p.email, "teks": f"Pesanan {p.id} dibatalkan oleh penjual."})
            return True, f"{p.id} dibatalkan."
        return self._ubah(id_pesanan, aksi, user=user if oleh == "penjual" else None)

    # ---- notifikasi ----
    def ambil_notif(self, peran, email=None, kios=""):
        """Ambil lalu hapus notifikasi milik penjual (terisolasi per kios) atau pembeli."""
        daftar, notif = self._muat()
        email_bersih = (email or "").strip().lower()
        kios_bersih = (kios or "").strip().lower()

        milik, sisa = [], []
        berubah = False

        for n in notif:
            if peran == "penjual":
                if n.get("untuk") != "penjual":
                    sisa.append(n)
                    continue

                target_raw = n.get("kios")
                if isinstance(target_raw, list):
                    daftar_kios = [str(k).strip() for k in target_raw if str(k).strip()]
                elif isinstance(target_raw, str) and target_raw.strip():
                    daftar_kios = [target_raw.strip()]
                else:
                    daftar_kios = []

                if kios_bersih == "" or not daftar_kios:
                    milik.append(n["teks"])
                    berubah = True
                else:
                    cocok = any(k.lower() == kios_bersih for k in daftar_kios)
                    if cocok:
                        milik.append(n["teks"])
                        berubah = True
                        sisa_kios = [k for k in daftar_kios if k.lower() != kios_bersih]
                        if sisa_kios:
                            salinan = dict(n)
                            salinan["kios"] = sisa_kios
                            sisa.append(salinan)
                    else:
                        sisa.append(n)
            else:
                if email_bersih != "" and (n.get("untuk") or "").strip().lower() == email_bersih:
                    milik.append(n["teks"])
                    berubah = True
                else:
                    sisa.append(n)

        if berubah:
            self._simpan(daftar, sisa)
        return milik

    # ---- ANTREAN per kios ----
    def antrean(self):
        """{nama_kios: jumlah pesanan yang masih antre (status baru/diproses)}."""
        hasil = {}
        for p in self.semua():
            if p.masuk_antrean():
                for kios in p.kios_terlibat():
                    hasil[kios] = hasil.get(kios, 0) + 1
        return hasil