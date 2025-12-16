import streamlit as st
import cv2
import numpy as np
import logic  # import file logic.py

# ==========================================
# 1. SETUP HALAMAN WEB
# ==========================================
st.set_page_config(
    page_title="Fruit RLE Compressor",
    page_icon="🍒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. SIDEBAR (PANEL KIRI)
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3194/3194591.png", width=100)
    st.title("Panel Kontrol")
    st.info("Aplikasi ini menggunakan metode **Run Length Encoding (RLE)**.")
    
    st.write("---")
    # Widget upload file gambar (JPG/PNG)
    uploaded_file = st.file_uploader("📂 Upload Gambar Buah", type=["jpg", "jpeg", "png", "bmp"])
    st.write("---")

# ==========================================
# 3. KONTEN UTAMA
# ==========================================
st.title("🍇🍎 Aplikasi Kompresi Citra Buah")
st.markdown("---")

# Cek apakah user sudah mengupload gambar?
if uploaded_file is not None:
    
    # A. MEMBACA GAMBAR
    # Ubah file upload menjadi array agar bisa diproses OpenCV
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)

    if image is not None:
        # B. PRE-PROCESSING
        # Ubah gambar ke Grayscale (Abu-abu)
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Thresholding: Ubah jadi Hitam-Putih (Biner)
        # Pixel > 128 jadi Hitam (0), sisanya Putih (255) -> Inverse
        _, binary_image = cv2.threshold(gray_image, 128, 255, cv2.THRESH_BINARY_INV)
        
        # Simpan ukuran asli untuk keperluan dekompresi nanti
        original_shape = binary_image.shape 
        
        # C. PROSES ALGORITMA (PANGGIL FILE LOGIC.PY)
        # Ratakan matriks gambar jadi 1 baris (1D Array)
        flat_pixels = binary_image.flatten()
        
        # 1. Kompresi RLE
        data_rle = logic.kompresi_rle_manual(flat_pixels)
        
        # 2. Dekompresi (Untuk Validasi)
        decompressed_image = logic.dekompresi_rle(data_rle, original_shape)
        
        # 3. Siapkan Text untuk Download
        text_download = logic.format_text_download(data_rle)
        
        # D. HITUNG STATISTIK
        ukuran_asli = len(flat_pixels)
        ukuran_rle = len(data_rle) * 2 
        rasio = ukuran_asli / ukuran_rle if ukuran_rle > 0 else 0

        # E. TAMPILAN HASIL (TABS)
        tab1, tab2 = st.tabs(["🖼️ Visualisasi Gambar", "📊 Data & Statistik"])

        # --- TAB 1: GAMBAR ---
        with tab1:
            st.success("✅ Gambar berhasil diproses!")
            
            # Baris 1: Gambar Asli vs Threshold
            c1, c2 = st.columns(2)
            c1.image(image, channels="BGR", caption="Gambar Asli", use_container_width=True)
            c2.image(binary_image, caption="Hasil Thresholding (Siap Dikompres)", use_container_width=True)
            
            st.markdown("---")
            
            # Baris 2: Validasi Lossless
            st.write("### Validasi Kompresi")
            c3, c4 = st.columns(2)
            c3.image(binary_image, caption="Input (Sebelum Kompresi)", use_container_width=True)
            c4.image(decompressed_image, caption="Output (Setelah Dekompresi)", use_container_width=True)
            
            # Cek kesamaan data secara matematika
            if np.array_equal(binary_image, decompressed_image):
                st.info("**VALID:** Gambar hasil dekompresi identik 100% dengan gambar input.")
            else:
                st.error("⚠️ ERROR: Data korup.")

        # --- TAB 2: STATISTIK ---
        with tab2:
            st.subheader("Statistik Efisiensi")
            
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Pixel", f"{ukuran_asli:,}", help="Jumlah total pixel")
            c2.metric("Data RLE", f"{len(data_rle):,}", help="Jumlah pasangan data")
            c3.metric("Rasio", f"{rasio:.2f}x", "Lebih Hemat")

            st.write("---")
            
            # Fitur intip data
            with st.expander("🔍 Lihat Sampel Data"):
                st.code(str(data_rle[:10]) + " ...", language="python")

            # Tombol Download
            st.write("### 📥 Download")
            st.download_button("Download .TXT", text_download, "hasil_rle.txt", "text/plain")

    else:
        st.error("Gagal membaca file gambar.")
else:
    # Tampilan awal kosong
    st.info("👋 Silakan upload gambar melalui sidebar.")