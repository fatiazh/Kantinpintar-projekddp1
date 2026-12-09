"""pembayaran_kios.py - QRIS/GoPay per Kios, Nominal Pas, Kompresi & Auto-Delete Bukti.   PIC: Orang 3"""
import io
import json
import os
import random
import re
from datetime import datetime
import streamlit as st

from bagian1_akun_data import config
from bagian1_akun_data.tampilan import esc
from bagian1_akun_data.util import rupiah


def _path_kios():
    folder = getattr(config, "FOLDER_DATA", "data")
    return getattr(config, "FILE_KIOS", os.path.join(folder, "kios.json"))


def _folder_qris():
    folder = getattr(config, "FOLDER_DATA", "data")
    return os.path.join(folder, "qris_kios")


def _folder_bukti():
    folder = getattr(config, "FOLDER_DATA", "data")
    return os.path.join(folder, "bukti_bayar")


def _slug_kios(nama_kios):
    bersih = re.sub(r"[^a-z0-9]+", "_", (nama_kios or "kios").lower()).strip("_")
    return bersih or "kios"


def _muat_semua_kios(k=None):
    path = _path_kios()
    data = {}
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError):
            data = {}

    if not data and k is not None and hasattr(k, "katalog"):
        for nama, info in k.katalog.kios.items():
            if isinstance(info, dict):
                data[nama] = dict(info)
            else:
                data[nama] = {
                    "buka": getattr(info, "buka", True),
                    "jam": getattr(info, "jam", "07:00 - 17:00"),
                }
    return data


def ambil_info_bayar(k, nama_kios):
    semua = _muat_semua_kios(k)
    info = semua.get(nama_kios, {})
    if not info and k is not None and hasattr(k, "katalog"):
        raw = k.katalog.kios.get(nama_kios, {})
        if isinstance(raw, dict):
            info = raw
        else:
            info = {
                "gopay_nomor": getattr(raw, "gopay_nomor", ""),
                "gopay_nama": getattr(raw, "gopay_nama", ""),
                "qris_path": getattr(raw, "qris_path", ""),
            }
    return {
        "gopay_nomor": str(info.get("gopay_nomor", "") or "").strip(),
        "gopay_nama": str(info.get("gopay_nama", "") or "").strip(),
        "qris_path": str(info.get("qris_path", "") or "").strip(),
    }


def simpan_info_bayar(k, nama_kios, gopay_nomor, gopay_nama, file_qris=None, hapus_qris=False):
    nomor = (gopay_nomor or "").strip()
    pemilik = (gopay_nama or "").strip()
    if not nomor and file_qris is None and not hapus_qris:
        return False, "Isi minimal Nomor GoPay atau unggah foto QRIS kios."

    semua = _muat_semua_kios(k)
    entri = semua.get(nama_kios)
    if not isinstance(entri, dict):
        entri = {"buka": True, "jam": "07:00 - 17:00"}

    entri["gopay_nomor"] = nomor
    entri["gopay_nama"] = pemilik or nama_kios

    qris_lama = entri.get("qris_path", "")
    if hapus_qris:
        if qris_lama and os.path.exists(qris_lama):
            try:
                os.remove(qris_lama)
            except OSError:
                pass
        entri["qris_path"] = ""
    elif file_qris is not None:
        os.makedirs(_folder_qris(), exist_ok=True)
        ext = os.path.splitext(file_qris.name)[1].lower()
        if ext not in (".png", ".jpg", ".jpeg"):
            ext = ".png"
        tujuan = os.path.join(_folder_qris(), f"qris_{_slug_kios(nama_kios)}{ext}")
        if qris_lama and qris_lama != tujuan and os.path.exists(qris_lama):
            try:
                os.remove(qris_lama)
            except OSError:
                pass
        with open(tujuan, "wb") as f:
            f.write(file_qris.getvalue())
        entri["qris_path"] = tujuan.replace("\\", "/")

    semua[nama_kios] = entri
    path = _path_kios()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(semua, f, indent=2, ensure_ascii=False)

    if k is not None and hasattr(k, "katalog") and nama_kios in k.katalog.kios:
        target = k.katalog.kios[nama_kios]
        if isinstance(target, dict):
            target.update(entri)
        else:
            target.gopay_nomor = entri["gopay_nomor"]
            target.gopay_nama = entri["gopay_nama"]
            target.qris_path = entri.get("qris_path", "")

    return True, f"Pengaturan QRIS & GoPay untuk {nama_kios} berhasil disimpan."


def buat_gambar_qr(teks_payload):
    try:
        import qrcode

        qr = qrcode.QRCode(version=1, box_size=8, border=2)
        qr.add_data(teks_payload)
        qr.make(fit=True)
        img = qr.make_image(fill_color="#0F172A", back_color="#FFFFFF")
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        return buf.getvalue()
    except ImportError:
        return None


def simpan_bukti_terkompresi(bukti_file, nama_kios, kode_ref):
    """Kompres screenshot bukti transfer ke JPEG (~30 KB) agar hemat storage server."""
    os.makedirs(_folder_bukti(), exist_ok=True)
    waktu_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    nama_dasar = f"bukti_{_slug_kios(nama_kios)}_{kode_ref.replace('-', '')}_{waktu_tag}"

    try:
        from PIL import Image

        img = Image.open(io.BytesIO(bukti_file.getvalue()))
        if img.mode in ("RGBA", "P", "LA"):
            latar = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            latar.paste(img, mask=img.split()[-1] if "A" in img.mode else None)
            img = latar
        elif img.mode != "RGB":
            img = img.convert("RGB")

        lebar_maks = 480
        if img.width > lebar_maks:
            rasio = lebar_maks / float(img.width)
            tinggi_baru = max(1, int(img.height * rasio))
            metode = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
            img = img.resize((lebar_maks, tinggi_baru), metode)

        path_tujuan = os.path.join(_folder_bukti(), f"{nama_dasar}.jpg")
        img.save(path_tujuan, format="JPEG", quality=60, optimize=True)
        return path_tujuan.replace("\\", "/")
    except Exception:
        ext = os.path.splitext(bukti_file.name)[1].lower()
        if ext not in (".png", ".jpg", ".jpeg"):
            ext = ".jpg"
        path_tujuan = os.path.join(_folder_bukti(), f"{nama_dasar}{ext}")
        with open(path_tujuan, "wb") as f:
            f.write(bukti_file.getvalue())
        return path_tujuan.replace("\\", "/")


def hapus_bukti_bayar(path_bukti):
    """Hapus otomatis foto bukti bayar setelah diverifikasi atau ditolak penjual."""
    if not path_bukti:
        return False
    folder_aman = os.path.abspath(_folder_bukti())
    target = os.path.abspath(path_bukti)
    if not target.startswith(folder_aman):
        return False
    if os.path.exists(target):
        try:
            os.remove(target)
            return True
        except OSError:
            return False
    return False


def _ambil_kode_ref(nama_kios):
    kunci = f"kode_ref_bayar_{_slug_kios(nama_kios)}"
    if kunci not in st.session_state:
        st.session_state[kunci] = f"KP-{random.randint(100, 999)}"
    return st.session_state[kunci]


def tampil_pengaturan_penjual(k, nama_kios):
    """Form di dashboard penjual untuk upload QRIS asli dan atur nomor GoPay kios."""
    info = ambil_info_bayar(k, nama_kios)
    with st.container(border=True):
        st.markdown(
            f'<span class="kp-badge-biru">PENGATURAN PEMBAYARAN</span> '
            f'<span class="kp-badge-kuning">{esc(nama_kios)}</span>',
            unsafe_allow_html=True,
        )
        st.markdown("#### Upload QRIS & Atur Akun GoPay Kios")
        st.caption(
            "Pembeli yang memesan menu dari kios ini akan otomatis melihat QRIS dan nomor GoPay milikmu."
        )

        kol_form, kol_preview = st.columns([1.4, 1], gap="large")
        with kol_form:
            with st.form(f"form_qris_{_slug_kios(nama_kios)}"):
                nomor_in = st.text_input(
                    "Nomor GoPay Kios",
                    value=info["gopay_nomor"],
                    placeholder="Contoh: 081234567890",
                )
                nama_in = st.text_input(
                    "Nama Pemilik Akun GoPay / Merchant QRIS",
                    value=info["gopay_nama"],
                    placeholder="Contoh: Warung Bakso Mas Joko",
                )
                file_qr = st.file_uploader(
                    "Upload Foto QRIS Kios (PNG / JPG)",
                    type=["png", "jpg", "jpeg"],
                    help="Unggah foto QRIS asli kiosmu. Jika kosong, sistem membuatkan QR dari nomor GoPay.",
                )
                hapus_qr = False
                if info["qris_path"] and os.path.exists(info["qris_path"]):
                    hapus_qr = st.checkbox("Hapus foto QRIS saat ini")

                if st.form_submit_button("Simpan QRIS & GoPay", type="primary"):
                    ok, pesan = simpan_info_bayar(k, nama_kios, nomor_in, nama_in, file_qr, hapus_qr)
                    if ok:
                        st.success(pesan)
                        st.rerun()
                    else:
                        st.error(pesan)

        with kol_preview:
            st.markdown("**Pratinjau di Layar Pembeli**")
            if info["qris_path"] and os.path.exists(info["qris_path"]):
                st.image(info["qris_path"], caption=f"QRIS Resmi • {nama_kios}", width=220)
            else:
                nomor_tampil = info["gopay_nomor"] or "BELUM-DIATUR"
                qr_bytes = buat_gambar_qr(f"GOPAY|{nama_kios}|{nomor_tampil}")
                if qr_bytes:
                    st.image(qr_bytes, caption=f"QR Otomatis • {nomor_tampil}", width=220)
                else:
                    st.info(f"GoPay: {nomor_tampil}")

            if info["gopay_nomor"]:
                st.caption(f"Tujuan: **{info['gopay_nomor']}** a.n. **{info['gopay_nama'] or nama_kios}**")
            else:
                st.warning("Nomor GoPay belum diisi.")


def _ekstrak_item(item):
    if isinstance(item, dict):
        menu = item.get("menu")
        qty = int(item.get("qty") or item.get("jumlah") or 1)
        if menu is not None:
            kios = menu["kios"] if isinstance(menu, dict) else getattr(menu, "kios", "Kantin")
            nama = menu["nama"] if isinstance(menu, dict) else getattr(menu, "nama", "Menu")
            harga = int(menu["harga"] if isinstance(menu, dict) else getattr(menu, "harga", 0))
        else:
            kios = item.get("kios", "Kantin")
            nama = item.get("nama", "Menu")
            harga = int(item.get("harga", 0))
    else:
        menu = getattr(item, "menu", None)
        qty = int(getattr(item, "qty", getattr(item, "jumlah", 1)))
        if menu is not None:
            kios = getattr(menu, "kios", "Kantin")
            nama = getattr(menu, "nama", "Menu")
            harga = int(getattr(menu, "harga", 0))
        else:
            kios = getattr(item, "kios", "Kantin")
            nama = getattr(item, "nama", "Menu")
            harga = int(getattr(item, "harga", 0))

    return {
        "raw": item,
        "kios": kios,
        "nama": nama,
        "harga": harga,
        "qty": qty,
        "subtotal": harga * qty,
    }


def pecah_tagihan_per_kios(daftar_item):
    """Kelompokkan isi keranjang berdasarkan kios agar tiap kios dibayar ke QRIS masing-masing."""
    kelompok = {}
    for item in daftar_item or []:
        data = _ekstrak_item(item)
        nama_kios = data["kios"]
        if nama_kios not in kelompok:
            kelompok[nama_kios] = {"items": [], "total": 0}
        kelompok[nama_kios]["items"].append(data)
        kelompok[nama_kios]["total"] += data["subtotal"]
    return kelompok


def tampil_pembayaran_per_kios(k, daftar_item, on_konfirmasi_kios=None):
    """Checkout pembeli: Nominal pas, kode catatan singkat, nama pengirim & bukti terkompresi."""
    kelompok = pecah_tagihan_per_kios(daftar_item)
    if not kelompok:
        st.info("Keranjang masih kosong.")
        return

    if len(kelompok) > 1:
        st.warning(
            f"Pesananmu berasal dari **{len(kelompok)} kios berbeda**. "
            "Tagihan dan QRIS dipisah otomatis agar dana masuk langsung ke tiap kios."
        )

    for idx, (nama_kios, paket) in enumerate(kelompok.items(), start=1):
        info = ambil_info_bayar(k, nama_kios)
        nomor = info["gopay_nomor"] or "Belum diatur penjual"
        pemilik = info["gopay_nama"] or nama_kios
        total_pas = paket["total"]
        kode_ref = _ambil_kode_ref(nama_kios)
        catatan_transfer = f"{kode_ref} {getattr(k.user, 'nama', 'Mhs')}"

        with st.container(border=True):
            st.markdown(
                f'<span class="kp-badge-biru">TAGIHAN #{idx}</span> '
                f'<span class="kp-badge-kuning">{esc(nama_kios)}</span> '
                f'<span class="kp-badge-merah">NOMINAL PAS • {rupiah(total_pas)}</span>',
                unsafe_allow_html=True,
            )
            st.markdown(f"#### Pembayaran ke {nama_kios}")

            kol_rincian, kol_qr = st.columns([1.45, 1], gap="large")
            with kol_rincian:
                for it in paket["items"]:
                    st.markdown(f"- **{it['nama']}** x{it['qty']} — {rupiah(it['subtotal'])}")
                st.markdown(f"### Total Bayar (Pas): {rupiah(total_pas)}")
                st.info(
                    f"Bayar **nominal pas {rupiah(total_pas)}** ke QRIS / GoPay "
                    f"**{nomor}** a.n. **{pemilik}** tanpa biaya tambahan."
                )

                c_copy1, c_copy2 = st.columns(2)
                with c_copy1:
                    st.caption("Nomor GoPay Kios:")
                    st.code(info["gopay_nomor"] or "-", language=None)
                with c_copy2:
                    st.caption("Tulis di Catatan Transfer:")
                    st.code(catatan_transfer, language=None)

            with kol_qr:
                if info["qris_path"] and os.path.exists(info["qris_path"]):
                    st.image(info["qris_path"], caption=f"Scan QRIS {nama_kios}", width=220)
                else:
                    payload = f"GOPAY|{nama_kios}|{nomor}|TOTAL:{total_pas}|REF:{kode_ref}"
                    qr_bytes = buat_gambar_qr(payload)
                    if qr_bytes:
                        st.image(qr_bytes, caption=f"Scan QR GoPay ({rupiah(total_pas)})", width=220)
                    else:
                        st.info(f"GoPay {nama_kios}: {nomor}")

            st.markdown("---")
            with st.form(f"form_bayar_{_slug_kios(nama_kios)}"):
                st.markdown("**Konfirmasi Pembayaran (Foto Otomatis Dikompres & Dihapus Usai Verifikasi)**")
                f1, f2 = st.columns([1.1, 1.3])
                nama_pengirim = f1.text_input(
                    "Nama Akun GoPay / E-Wallet Pengirim",
                    value=getattr(k.user, "nama", ""),
                    placeholder="Sesuai nama yang muncul di mutasi penjual",
                )
                bukti_file = f2.file_uploader(
                    "Upload Screenshot Bukti Transfer",
                    type=["png", "jpg", "jpeg"],
                    help="Otomatis dikompres ke ~30 KB dan dihapus setelah penjual memverifikasi.",
                )

                if st.form_submit_button(
                    f"Kirim Bukti & Konfirmasi ({rupiah(total_pas)})",
                    type="primary",
                ):
                    if not nama_pengirim.strip():
                        st.error("Isi nama akun pengirim agar penjual mudah mencocokkan pembayaranmu.")
                    elif bukti_file is None:
                        st.error("Unggah screenshot bukti transfer terlebih dahulu.")
                    else:
                        path_bukti = simpan_bukti_terkompresi(bukti_file, nama_kios, kode_ref)
                        st.session_state.pop(f"kode_ref_bayar_{_slug_kios(nama_kios)}", None)
                        detail_verifikasi = {
                            "kode_ref": kode_ref,
                            "total_pas": total_pas,
                            "nama_pengirim": nama_pengirim.strip(),
                            "catatan_transfer": catatan_transfer,
                            "bukti_path": path_bukti,
                            "waktu_bayar": datetime.now().strftime("%H:%M:%S"),
                        }
                        if callable(on_konfirmasi_kios):
                            on_konfirmasi_kios(nama_kios, paket["items"], total_pas, detail_verifikasi)
                        else:
                            st.success(
                                f"Bukti pembayaran {rupiah(total_pas)} ({kode_ref} • a.n. {nama_pengirim.strip()}) "
                                f"terkirim ke {nama_kios} untuk diverifikasi!"
                            )


def tampil_verifikasi_penjual(id_pesanan, detail_verifikasi, on_verifikasi=None, on_tolak=None):
    """Panel verifikasi untuk dashboard penjual dengan fitur auto-delete foto bukti."""
    detail = detail_verifikasi or {}
    kode_ref = detail.get("kode_ref", "-")
    pengirim = detail.get("nama_pengirim", "-")
    waktu = detail.get("waktu_bayar", "-")
    path_bukti = detail.get("bukti_path", "")

    with st.container(border=True):
        st.markdown(
            f'<span class="kp-badge-kuning">REF: {esc(kode_ref)}</span> '
            f'<span class="kp-badge-biru">Pengirim: {esc(pengirim)}</span> '
            f'<span class="kp-badge-merah">Jam: {esc(waktu)}</span>',
            unsafe_allow_html=True,
        )

        if path_bukti and os.path.exists(path_bukti):
            st.image(path_bukti, caption=f"Bukti Transfer {kode_ref} (otomatis terhapus usai verifikasi)", width=210)
            c1, c2 = st.columns(2)
            if c1.button("Verifikasi & Masak", type="primary", key=f"verif_ok_{id_pesanan}"):
                hapus_bukti_bayar(path_bukti)
                if callable(on_verifikasi):
                    on_verifikasi(id_pesanan)
                st.toast("Pesanan diverifikasi & foto bukti otomatis dihapus dari server.")
                st.rerun()
            if c2.button("Tolak / Tidak Cocok", type="secondary", key=f"verif_no_{id_pesanan}"):
                hapus_bukti_bayar(path_bukti)
                if callable(on_tolak):
                    on_tolak(id_pesanan)
                st.toast("Pesanan ditolak & foto bukti dihapus.")
                st.rerun()
        else:
            st.caption("Bukti transfer sudah diverifikasi dan foto telah dihapus otomatis untuk menghemat penyimpanan.")

def _path_verifikasi():
    folder = getattr(config, "FOLDER_DATA", "data")
    return os.path.join(folder, "verifikasi_bayar.json")


def _muat_semua_verifikasi():
    path = _path_verifikasi()
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError):
            return {}
    return {}


def simpan_data_verifikasi(id_pesanan, detail):
    semua = _muat_semua_verifikasi()
    semua[str(id_pesanan)] = dict(detail)
    path = _path_verifikasi()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(semua, f, indent=2, ensure_ascii=False)


def ambil_data_verifikasi(id_pesanan):
    return _muat_semua_verifikasi().get(str(id_pesanan), {})


def hapus_foto_verifikasi(id_pesanan, status_akhir="terverifikasi"):
    semua = _muat_semua_verifikasi()
    entri = semua.get(str(id_pesanan))
    if not entri:
        return False
    dihapus = hapus_bukti_bayar(entri.get("bukti_path", ""))
    entri["bukti_path"] = ""
    entri["status_verifikasi"] = status_akhir
    semua[str(id_pesanan)] = entri
    path = _path_verifikasi()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(semua, f, indent=2, ensure_ascii=False)
    return dihapus