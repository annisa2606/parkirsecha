# Mengimpor library Streamlit. 
# Streamlit digunakan untuk membuat tampilan web atau antarmuka aplikasi dengan sangat mudah dan cepat tanpa perlu HTML/CSS.
# 'as st' artinya kita memberikan nama panggilan 'st' agar lebih singkat saat diketik.
import streamlit as st

# Mengimpor library Pandas (Opsional tapi sering dipakai).
# Pandas digunakan untuk menyusun data ke dalam bentuk tabel (DataFrame) yang lebih rapi dan interaktif.
import pandas as pd

# Mengimpor library datetime dari Python bawaan (tidak perlu diinstall terpisah).
# Ini digunakan untuk mengambil waktu saat ini (jam dan tanggal) ketika kendaraan masuk.
from datetime import datetime
import math

# ==========================================
# BAGIAN 1: MEMBUAT STRUKTUR DATA LINKED LIST
# ==========================================

# 1. Membuat Class Node
# Node ibarat sebuah "kotak" yang menyimpan data satu kendaraan.
class Node:
    # Fungsi __init__ ini akan otomatis dipanggil saat kita membuat Node baru
    def __init__(self, plat, jenis, pemilik, waktu_masuk):
        self.plat = plat             # Menyimpan plat nomor kendaraan
        self.jenis = jenis           # Menyimpan jenis (Motor/Mobil)
        self.pemilik = pemilik       # Menyimpan nama pemilik kendaraan
        self.waktu_masuk = waktu_masuk # Menyimpan waktu kendaraan mulai parkir
        
        # self.next digunakan untuk menunjuk ke "kotak" (Node) selanjutnya.
        # Awalnya diisi None (kosong) karena belum ada kendaraan di belakangnya.
        self.next = None  


# 2. Membuat Class LinkedList
# LinkedList ibarat "rantai" yang menyambungkan kotak-kotak (Node) kendaraan tadi.
class LinkedList:
    def __init__(self):
        # head adalah kepala atau antrean pertama. Awalnya kosong (None).
        self.head = None  

    # Fungsi untuk menambah kendaraan baru ke dalam parkiran (di antrean paling belakang)
    def tambah_kendaraan(self, plat, jenis, pemilik):
        # Mengambil waktu saat tombol ditekan, misalnya: 2024-05-25 14:30:00
        waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Membuat kotak (Node) baru berisi data kendaraan
        node_baru = Node(plat.upper(), jenis, pemilik, waktu_sekarang)
        
        # Jika parkiran masih kosong (head-nya belum ada)
        if self.head is None:
            self.head = node_baru # Kendaraan ini jadi yang pertama (head)
        else:
            # Jika sudah ada kendaraan lain, kita harus taruh kendaraan baru di paling ujung antrean
            # Maka kita cari kendaraan yang paling belakang dulu
            saat_ini = self.head
            while saat_ini.next is not None: # Selama di belakangnya masih ada kendaraan lain
                saat_ini = saat_ini.next     # Maju terus ke kendaraan selanjutnya
            
            # Setelah sampai di ujung, sambungkan kendaran ujung dengan kendaraan baru kita
            saat_ini.next = node_baru

    # Fungsi untuk mengeluarkan kendaraan dari parkiran
    def hapus_kendaraan(self, plat):
        # Ubah plat jadi huruf besar agar pencariannya gampang dan tidak beda besar kecil
        plat = plat.upper() 
        
        # Mulai pencarian dari urutan pertama (head)
        saat_ini = self.head
        sebelumnya = None # Untuk mengingat kendaraan sebelum kendaraan yang mau dihapus

        # Kasus 1: Jika ternyata kendaraan yang mau keluar ada di urutan PERTAMA (head)
        if saat_ini is not None and saat_ini.plat == plat:
            self.head = saat_ini.next # Kepala parkiran bergeser ke kendaraan urutan kedua
            return saat_ini # Selesai, kembalikan data kendaraan yang berhasil keluar

        # Kasus 2: Mencari kendaraan di urutan kedua sampai akhir
        # Terus berjalan selama kendaraannya ada dan platnya BELUM sama dengan yang dicari
        while saat_ini is not None and saat_ini.plat != plat:
            sebelumnya = saat_ini       # Ingat kendaraan saat ini
            saat_ini = saat_ini.next    # Maju ke kendaraan selanjutnya

        # Jika sudah sampai akhir antrean tapi kendaraannya tetap tidak ada
        if saat_ini is None:
            return None # Kembalikan kosong, tanda mobil/motor tidak ketemu

        # Kasus 3: Kendaraan berhasil ditemukan di tengah antrean atau di akhir antrean
        # Putus tali antrean, kita lewati mobil yang mau keluar ini.
        # Sambungkan mobil 'sebelumnya' langsung menunjuk ke mobil 'setelah' mobil yang keluar.
        sebelumnya.next = saat_ini.next
        return saat_ini # Selesai, kembalikan data kendaraan yang berhasil keluar

    # Fungsi untuk mengubah bentuk Node bersambung ini jadi daftar biasa.
    # Ini supaya datanya gampang ditampilkan ke layar tabel oleh Streamlit nanti.
    def ambil_semua_data(self):
        daftar_data = [] # Siapkan wadah daftar kosong
        saat_ini = self.head # Mulai mengecek dari paling depan
        nomor_urut = 1
        
        # Selama masih ada kendaraan, masukkan satu per satu ke wadah
        while saat_ini is not None:
            # Membuat bentuk 'dictionary' (seperti buku alamat) untuk 1 kendaraan
            data_kendaraan = {
                "No": nomor_urut,
                "Plat Nomor": saat_ini.plat,
                "Jenis": saat_ini.jenis,
                "Pemilik": saat_ini.pemilik,
                "Waktu Masuk": saat_ini.waktu_masuk
            }
            daftar_data.append(data_kendaraan) # Tambahkan data itu ke dalam wadah daftar
            nomor_urut += 1          # Tambah nomor urutnya (1, 2, 3, dst)
            saat_ini = saat_ini.next # Lanjut menunjuk ke kendaraan berikutnya
            
        return daftar_data # Kirim wadah yang sudah terisi data lengkap


# ==========================================
# BAGIAN 2: TAMPILAN APLIKASI WEB (STREAMLIT)
# ==========================================

# st.set_page_config: digunakan untuk mengatur nama tab di atas browser dan emotikonnya
st.set_page_config(page_title="Parkir Pemula", page_icon="🚗")

# st.title: membuat judul teks paling besar di halaman web
st.title("🚗 Parkir Mall Secha 🚗")

# st.write: menulis teks biasa (paragraf) di layar
st.write("Ini adalah contoh pembuatan aplikasi parkir menggunakan struktur Linked List.")


# ==========================================
# BAGIAN 3: MENYIMPAN DATA (SESSION STATE)
# ==========================================

# Kenapa pakai st.session_state? 
# Karena setiap kali tombol dipencet di aplikasi Streamlit, Streamlit akan membaca ulang/mengulang 
# semua kode dari atas ke bawah. Kalau data (LinkedList) tidak disimpan di kotak session_state ini,
# maka datanya akan selalu ter-reset jadi kosong setiap kali kita nge-klik sesuatu.

# Cek: "Apakah kita sudah bikin wadah bernama 'data_parkir' di session_state?"
# Cek data parkir
if 'data_parkir' not in st.session_state:
    st.session_state.data_parkir = LinkedList()

# Cek riwayat keluar
if 'riwayat_keluar' not in st.session_state:
    st.session_state.riwayat_keluar = []


# ==========================================
# BAGIAN 4: MEMBUAT MENU TAMPILAN
# ==========================================

# st.tabs: Membuat menu yang bisa di-klik seperti tab browser agar tampilannya rapi.
tab1, tab2, tab3, tab4 = st.tabs([
    "➕ Kendaraan Masuk",
    "📋 Lihat Parkiran",
    "🚪 Kendaraan Keluar",
    "📜 Riwayat Keluar"
    ])


# --- MENU 1: KENDARAAN MASUK ---
with tab1:
    # st.subheader: Membuat judul sedang (agak kecil sedikit dari title)
    st.subheader("Catat Kendaraan Baru Masuk")
    
    # st.text_input: Membuat kotak isian untuk mengetik dengan keyboard
    plat_input = st.text_input("Ketik Plat Nomor:")
    pemilik_input = st.text_input("Ketik Nama Pemilik:")
    
    # st.selectbox: Membuat pilihan drop-down (bisa diklik dan turun ke bawah milihnya)
    jenis_input = st.selectbox("Pilih Jenis Kendaraan:", ["Motor", "Mobil"])
    
    # st.button: Membuat tombol yang bisa ditekan
    if st.button("Simpan Kendaraan"):
        # Jika tombol ditekan, periksa dulu apakah kotak plat nomor kosong
        if plat_input == "" or pemilik_input == "":
            # st.error: Menampilkan kotak peringatan berwarna merah jika salah
            st.error("Gagal: Plat nomor dan nama pemilik tidak boleh kosong!")
        else:
            # Jika aman, jalankan perintah nambah kendaraan dari LinkedList yang tadi disimpan di session state
            st.session_state.data_parkir.tambah_kendaraan(plat_input, jenis_input, pemilik_input)
            
            # st.success: Menampilkan kotak centang berwarna hijau karena sukses
            st.success(f"Yey Sukses! Kendaraan {plat_input.upper()} berhasil parkir.")


# --- MENU 2: LIHAT PARKIRAN ---
with tab2:
    st.subheader("Daftar Kendaraan Terparkir")
    
    # Ambil dulu datanya. Minta tolong fungsi ambil_semua_data() mengubah Linked List jadi daftar biasa.
    semua_kendaraan = st.session_state.data_parkir.ambil_semua_data()
    
    # Hitung isinya pakai fungsi bawaan Python (len) yang kepanjangannya 'length' / panjangnya data
    if len(semua_kendaraan) == 0:
        # st.info: Menampilkan pesan info berwarna biru
        st.info("Area parkiran saat ini sedang kosong.")
    else:
        # Mengubah data dari List biasa menjadi bentuk tabel (DataFrame) menggunakan library Pandas.
        # DataFrame membuat tampilan tabel lebih interaktif (bisa diklik untuk mengurutkan data).
        df_parkir = pd.DataFrame(semua_kendaraan)
        
        # Menampilkan tabel DataFrame ke layar. 
        # hide_index=True digunakan agar angka urutan bawaan pandas disembunyikan (karena kita sudah punya kolom 'No').
        st.dataframe(df_parkir, hide_index=True, use_container_width=True)
        
        st.write(f"**Total mobil/motor yang parkir:** {len(semua_kendaraan)}")


# --- MENU 3: KENDARAAN KELUAR ---
with tab3:
    st.subheader("Proses Kendaraan Keluar Parkir")
    
    plat_keluar = st.text_input("Ketik Plat Nomor yang Mau Keluar:")
    
    if st.button("Keluarkan"):
        if plat_keluar == "":
            st.error("Gagal: Ketik dulu plat nomornya!")
        else:
            # Panggil fungsi mencabut Node kendaraan tadi dari antrean (hapus_kendaraan)
            hasil = st.session_state.data_parkir.hapus_kendaraan(plat_keluar)
            
            # Cek apakah fungsinya berhasil me-return data atau tidak
            if hasil is not None:
                
                # Menyimpan waktu sekarang
                waktu_keluar_obj = datetime.now()
                waktu_keluar = waktu_keluar_obj.strftime("%Y-%m-%d %H:%M:%S")
                
                # Ubah waktu masuk dari text menjadi format datetime
                waktu_masuk_obj = datetime.strptime(
                    hasil.waktu_masuk,
                    "%Y-%m-%d %H:%M:%S"
                )

                # Hitung lama aprkir dalam jam
                selisih_waktu = waktu_keluar_obj - waktu_masuk_obj
                lama_jam = math.ceil(selisih_waktu.total_seconds() / 3600)

                # Minimal 1 jam
                if lama_jam == 0:
                    lama_jam = 1

                # Perhitungan tarif parkir
                if hasil.jenis == "Motor":
                    # 1 jam pertama
                    total_bayar = 3000
                    
                    # Jika lebih dari 1 jam
                    if lama_jam > 1:
                        total_bayar += (lama_jam - 1) * 2000
                else:
                    # Tarif 1 jam pertama mobil
                    total_bayar = 5000

                    # Tambahan jam berikutnya
                    if lama_jam > 1:
                        total_bayar += (lama_jam - 1) * 3000                        

                # Simpan ke riwayat kendaraan keluar
                data_keluar = {
                    "Plat Nomor": hasil.plat,
                    "Jenis": hasil.jenis,
                    "Pemilik": str(hasil.pemilik),
                    "Waktu Masuk": hasil.waktu_masuk,
                    "Waktu Keluar": waktu_keluar,
                    "Lama Parkir (Jam)": lama_jam,
                    "Total Bayar": f"Rp {total_bayar:,}" 
                }

                

                st.session_state.riwayat_keluar.append(data_keluar)

                st.success(
                    f"""
                    Kendaraan {hasil.plat} berhasil keluar.

                    Lama Parkir : {lama_jam} jam
                    Total Bayar : Rp {total_bayar:,}
                    """
                )

            else:
                # Jika me-return kosong (None) berarti tidak ada kendaraan dengan plat itu
                st.error("Gagal: Mobil/Motor tidak ditemukan di parkiran!")

# --- MENU 4: RIWAYAT KENDARAAN KELUAR ---
with tab4:
    st.subheader("Riwayat Kendaraan Keluar")

    if len(st.session_state.riwayat_keluar) == 0:
        st.info("Belum ada kendaraan yang keluar.")
    else:
        df_keluar = pd.DataFrame(st.session_state.riwayat_keluar)

        st.dataframe(
            df_keluar,
            hide_index=True,
            use_container_width=True
        )

        st.write(f"Total kendaraan keluar: {len(st.session_state.riwayat_keluar)}")