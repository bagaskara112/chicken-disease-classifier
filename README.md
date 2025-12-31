# 🐔 ChickenHealth AI

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-ff6f00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![Accuracy](https://img.shields.io/badge/Accuracy-90%25+-22c55e?style=for-the-badge)

**Sistem Klasifikasi Penyakit Ayam Berbasis Deep Learning CNN**

_Dikembangkan oleh Mahasiswa UNISBA_

</div>

---

## 📋 Deskripsi

ChickenHealth AI adalah aplikasi web yang menggunakan teknologi **Deep Learning** untuk mendeteksi penyakit ayam berdasarkan analisis gambar feses. Sistem ini memanfaatkan arsitektur **MobileNetV2** yang telah di-fine-tune untuk mengklasifikasikan 4 kondisi kesehatan ayam.

## 🎯 Penyakit yang Dapat Dideteksi

| Kondisi                  | Ciri Feses                 | Tingkat Bahaya | Keterangan                              |
| ------------------------ | -------------------------- | -------------- | --------------------------------------- |
| ✅ **Sehat**             | Coklat normal, urate putih | -              | Ayam dalam kondisi sehat                |
| 🔴 **Coccidiosis**       | Berdarah, berlendir        | ⚠️ Tinggi      | Infeksi parasit Eimeria, menyerang usus |
| 🟡 **Salmonella**        | Encer kekuningan           | ⚠️ Sedang      | Infeksi bakteri, zoonosis               |
| 🟠 **Newcastle Disease** | Hijau keputihan            | 🚨 Kritis      | Virus sangat menular, mortalitas tinggi |

## 📊 Dataset

| Kelas       | Jumlah Gambar |
| ----------- | ------------- |
| Coccidiosis | 2.476         |
| Healthy     | 2.404         |
| Salmonella  | 2.625         |
| Newcastle   | 562           |
| **Total**   | **8.067**     |

## ✨ Fitur Utama

- 🧠 **CNN Analysis** - Klasifikasi gambar menggunakan MobileNetV2
- 📋 **Dual Validation** - Validasi tambahan berdasarkan gejala klinis
- 🛡️ **Image Validation** - Penolakan otomatis gambar non-feses (kartun, ayam, dll)
- 💊 **Treatment Recommendations** - Rekomendasi pengobatan per penyakit
- 💰 **Cost Estimation** - Estimasi biaya pengobatan
- ⏱️ **Recovery Duration** - Perkiraan waktu pemulihan
- 🖨️ **Print Report** - Cetak hasil dalam format laporan formal
- 📱 **Responsive Design** - Tampilan modern dengan glassmorphism

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone <repository-url>
cd klasifikasi_ayam
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Jalankan Aplikasi

```bash
python app.py
```

### 4. Buka Browser

```
http://localhost:5000
```

## 🏗️ Struktur Proyek

```
klasifikasi_ayam/
├── app.py                      # Flask server utama
├── requirements.txt            # Dependencies
├── README.md                   # Dokumentasi
│
├── config/
│   ├── __init__.py
│   └── settings.py             # Konfigurasi (class names, colors, icons)
│
├── src/
│   ├── __init__.py
│   ├── feces_detector.py       # CNN predictor + image validation
│   └── treatment.py            # Rekomendasi pengobatan + biaya
│
├── training/
│   ├── __init__.py
│   └── train_cnn.py            # Script training MobileNetV2
│
├── models/
│   ├── disease_cnn_model.h5    # Model CNN terlatih
│   ├── class_indices.pkl       # Mapping class indices
│   └── training_history.pkl    # Riwayat training
│
├── dataset/
│   └── images/                 # Dataset gambar feses
│       ├── coccidiosis/
│       ├── healthy/
│       ├── salmonella/
│       └── newcastle/
│
├── templates/
│   ├── index.html              # Halaman utama
│   ├── hasil.html              # Halaman hasil analisis
│   └── invalid_image.html      # Halaman error gambar tidak valid
│
└── uploads/                    # Folder upload sementara
```

## 🔧 Tech Stack

| Kategori         | Teknologi                               |
| ---------------- | --------------------------------------- |
| Backend          | Python 3.8+, Flask 2.x                  |
| Deep Learning    | TensorFlow/Keras, MobileNetV2           |
| Image Processing | OpenCV, Pillow                          |
| Frontend         | HTML5, CSS3 (Glassmorphism), JavaScript |
| Visualization    | Chart.js                                |
| Typography       | Plus Jakarta Sans, Font Awesome 6       |

## 📈 Model Performance

| Metrik            | Nilai                                          |
| ----------------- | ---------------------------------------------- |
| Arsitektur        | MobileNetV2 (fine-tuned)                       |
| Input Size        | 224 x 224 px                                   |
| Accuracy          | ~90%+                                          |
| Training Strategy | 2-phase (head only → fine-tune last 50 layers) |

## 💰 Estimasi Biaya Pengobatan

| Penyakit    | Biaya (Rp)       | Durasi Pemulihan |
| ----------- | ---------------- | ---------------- |
| Coccidiosis | 25.000 - 75.000  | 7-14 hari        |
| Salmonella  | 30.000 - 100.000 | 10-21 hari       |
| Newcastle   | 50.000 - 200.000 | 2-4 minggu       |

## 🛡️ Validasi Gambar

Sistem akan menolak gambar yang bukan feses ayam:

- ❌ Gambar kartun/anime
- ❌ Foto ayam
- ❌ Wallpaper/pemandangan
- ❌ Gambar dengan warna non-feses (biru, pink, ungu)

## ⚠️ Disclaimer

> Hasil analisis yang diberikan oleh sistem ini bersifat **rekomendasi** dan **tidak menggantikan diagnosis profesional**. Untuk penanganan yang tepat, selalu **konsultasikan dengan dokter hewan**.

## � License

MIT License © 2024

---

<div align="center">

**Developed with ❤️ by UNISBA Student**

_Powered by TensorFlow & MobileNetV2_

</div>
