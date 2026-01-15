# 🗑️ AI Trash Counter (SAHI + YOLOv8)

Proyek ini adalah aplikasi berbasis web menggunakan **Streamlit** untuk mendeteksi dan menghitung jumlah sampah pada gambar secara akurat. Proyek ini menggunakan teknik **SAHI (Slicing Aided Hyper Inference)** dikombinasikan dengan model **YOLOv8** yang telah dilatih menggunakan dataset **TACO (Trash Annotations in Context)**.

## 🚀 Fitur Utama
- **High-Resolution Detection**: Menggunakan SAHI untuk memotong gambar menjadi bagian-bagian kecil agar objek sampah yang berukuran kecil tetap terdeteksi.
- **Interactive UI**: Slider pengaturan *Confidence Threshold*, *Slice Size*, dan *Overlap Ratio* secara real-time.
- **Automated Counting**: Menampilkan jumlah total sampah yang berhasil dideteksi oleh AI.

## 🛠️ Prasyarat (Requirements)
Sebelum menjalankan aplikasi, pastikan Anda telah menginstal Python 3.10+ dan library berikut:
- Streamlit
- SAHI
- Ultralytics (YOLOv8)
- OpenCV
- NumPy
- Pillow

## 💻 Cara Instalasi & Menjalankan

1. **Clone Repository**
   ```bash
   git clone [https://github.com/USERNAME_ANDA/NAMA_REPO.git](https://github.com/USERNAME_ANDA/NAMA_REPO.git)
   cd my_trash_app
2. python -m venv env
   source env/bin/activate  # Untuk Linux/Mac
   env\Scripts\activate     # Untuk Windows
3. pip install "numpy<2"
   pip install opencv-python-headless==4.9.0.80 streamlit sahi ultralytics
4.download model taco disini = https://drive.google.com/file/d/1iIMV7RpibAgxD_CfU2fHmHjozzFHXcgX/view?usp=sharing
