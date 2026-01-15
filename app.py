import os
import sys

# Jalur paksa agar Python melihat folder library di env Anda
env_path = r"C:\Naufal\TugasSemester7\Ai\my_trash_app\env\Lib\site-packages"
if env_path not in sys.path:
    sys.path.insert(0, env_path)

# Fix WinError 1114 & DLL issues
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from PIL import Image
import numpy as np
import cv2

# Judul Utama
st.set_page_config(page_title="AI Trash Counter", layout="wide")
st.title("🗑️ AI Trash Counter (SAHI + YOLOv8)")

# --- FUNGSI LOAD MODEL (VERSI PERBAIKAN) ---
@st.cache_resource
def load_model_sahi():
    # 1. Kita impor kelas dasarnya dulu
    from sahi.models.yolov8 import Yolov8DetectionModel
    
    # 2. Kita inisialisasi secara manual tanpa memanggil AutoDetectionModel
    model = Yolov8DetectionModel(
        model_path='model_taco.pt',
        confidence_threshold=0.25,
        device='cpu' # Memastikan pakai CPU untuk menghindari WinError 1114
    )
    return model
    # Jika Yolov8DetectionModel berhasil diimpor
    return Yolov8DetectionModel(
        model_path='model_taco.pt',
        confidence_threshold=0.25,
        device='cpu'
    )

# Cek apakah model bisa dimuat
try:
    detection_model = load_model_sahi()
    st.sidebar.success("✅ Model Siap!")
except Exception as e:
    st.sidebar.error(f"❌ Masih ada masalah: {e}")
    st.sidebar.info("Coba tekan tombol 'C' di keyboard untuk clear cache.")

uploaded_file = st.file_uploader("Pilih foto sampah...", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    
    col1, col2 = st.columns(2)
    with col1:
        st.image(image, caption="Gambar Asli", use_container_width=True)
    
    if st.button("Mulai Deteksi"):
        # Impor fungsi prediksi di sini
        try:
            from sahi.predict import get_sliced_prediction
        except ImportError:
            st.error("Gagal memuat fungsi prediksi SAHI.")
        
        with st.spinner('Sedang memproses...'):
            result = get_sliced_prediction(
                img_array,
                detection_model,
                slice_height=512,
                slice_width=512,
                overlap_height_ratio=0.2,
                overlap_width_ratio=0.2
            )
            
            # Buat visualisasi
            result.export_visuals(export_dir=".", file_name="hasil")
            
            with col2:
                if os.path.exists("hasil.png"):
                    st.image("hasil.png", caption="Hasil Deteksi", use_container_width=True)
                st.success(f"Ditemukan {len(result.object_prediction_list)} sampah!")