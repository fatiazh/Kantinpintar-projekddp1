"""halaman_chat.py - Chat 2 Panel Pembeli & Kios memakai Tombol Tab (tanpa radio dots).   PIC: Orang 3"""
import streamlit as st

from bagian1_akun_data.tampilan import banner, gelembung_chat
from bagian3_pesanan_bayar.manajer_chat import ManajerChat


@st.fragment(run_every=4)
def _ruang_chat(mc, nama_kios, email_pembeli, nama_pembeli, adalah_penjual):
    riwayat = mc.percakapan(nama_kios, email_pembeli)
    if not riwayat:
        st.info("Belum ada pesan. Mulai percakapan di kolom bawah.")
        return
    for p in riwayat:
        saya = (p.pengirim == "penjual") if adalah_penjual else (p.pengirim == "pembeli")
        label = "Anda" if saya else (nama_pembeli if adalah_penjual else nama_kios)
        gelembung_chat(label, p.waktu, p.isi, adalah_saya=saya)


def tampil(k):
    mc = ManajerChat()
    kol_daftar, kol_chat = st.columns([1, 1.8], gap="large")

    if k.user.PERAN == "pembeli":
        banner("Chat Kios", "Tanyakan ketersediaan stok atau pesanan langsung ke pemilik kios.", "Mahasiswa")
        daftar_kios = sorted(k.katalog.kios)
        if not daftar_kios:
            st.warning("Belum ada kios.")
            return

        if st.session_state.get("chat_kios_tujuan") not in daftar_kios:
            st.session_state["chat_kios_tujuan"] = daftar_kios[0]
        kios_pilih = st.session_state["chat_kios_tujuan"]

        with kol_daftar:
            st.subheader("Pilih Kios")
            for nama in daftar_kios:
                aktif = nama == kios_pilih
                if st.button(
                    f"{nama} ({k.status_kios(nama)})",
                    type="primary" if aktif else "secondary",
                    key=f"tab_chat_kios_{nama}",
                ):
                    st.session_state["chat_kios_tujuan"] = nama
                    st.rerun()

        with kol_chat:
            with st.container(border=True):
                st.markdown(f"#### {kios_pilih}")
                st.caption(k.info_kios(kios_pilih))
                _ruang_chat(mc, kios_pilih, k.user.email, k.user.nama, adalah_penjual=False)
                with st.form("form_chat_pembeli", clear_on_submit=True):
                    teks = st.text_input("Tulis pesan ke penjual...", placeholder="Kak, menunya masih tersedia?")
                    if st.form_submit_button("Kirim Pesan", type="primary"):
                        ok, info = mc.kirim(kios_pilih, k.user.email, k.user.nama, "pembeli", teks)
                        if ok:
                            st.rerun()
                        else:
                            st.error(info)
    else:
        banner(
            "Chat dari Pembeli",
            "Hanya menampilkan pesan yang ditujukan ke kios milik Anda.",
            getattr(k.user, "kios", "") or "Penjual",
        )
        kios_saya = k.katalog.kios_milik(k.user)
        if not kios_saya:
            st.warning("Akun Anda belum terhubung ke kios mana pun.")
            return

        kios_pilih = kios_saya[0]
        with kol_daftar:
            st.subheader(f"Pembeli ({kios_pilih})")
            pembeli_list = mc.daftar_pembeli_kios(kios_pilih)
            if not pembeli_list:
                st.info("Belum ada pesan masuk dari mahasiswa.")
                return

            email_aktif = st.session_state.get("chat_email_pembeli", pembeli_list[0]["email"])
            if email_aktif not in [item["email"] for item in pembeli_list]:
                email_aktif = pembeli_list[0]["email"]
                st.session_state["chat_email_pembeli"] = email_aktif

            target = pembeli_list[0]
            for item in pembeli_list:
                aktif = item["email"] == email_aktif
                if aktif:
                    target = item
                if st.button(
                    f"{item['nama']} ({item['email']})",
                    type="primary" if aktif else "secondary",
                    key=f"tab_chat_mhs_{item['email']}",
                ):
                    st.session_state["chat_email_pembeli"] = item["email"]
                    st.rerun()

        with kol_chat:
            with st.container(border=True):
                st.markdown(f"#### {target['nama']} ({target['email']})")
                st.caption(f"Kios: {kios_pilih}")
                _ruang_chat(mc, kios_pilih, target["email"], target["nama"], adalah_penjual=True)
                with st.form("form_chat_penjual", clear_on_submit=True):
                    balasan = st.text_input("Tulis balasan ke mahasiswa...", placeholder="Masih ready kak, silakan di-PO!")
                    if st.form_submit_button("Kirim Balasan", type="primary"):
                        ok, info = mc.kirim(kios_pilih, target["email"], target["nama"], "penjual", balasan)
                        if ok:
                            st.rerun()
                        else:
                            st.error(info)