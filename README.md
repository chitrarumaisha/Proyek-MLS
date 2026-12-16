# StatML Studio

<p align="center">
    <img src="assets/Logo_UNY.png" width="300" height = "300">
</p>

<h1 align="center">PROYEK MACHINE LEARNING</h1>

<p align="center">
    Universitas Negeri Yogyakarta
</p>

Aplikasi web interaktif untuk analisis **Supervised Learning** (Klasifikasi dan Regresi) serta **Unsupervised Learning** (Baseline dan Advanced Clustering) berbasis **Python Streamlit**. Proyek ini dikembangkan untuk memenuhi tugas *Project-Based Learning: Machine Learning Model Deployment* pada mata kuliah Pembelajaran Mesin Statistika, Program Sarjana Statistika, FMIPA Universitas Negeri Yogyakarta (UNY).

## Tautan Pengumpulan

- **URL Aplikasi Ter-deploy**: https://maksumsindet.github.io/proyek-statmul/
- **URL Repository GitHub**: https://github.com/maksumsindet/proyek-statmul

## Anggota Kelompok (Tim E)

Daftar anggota diurutkan menaik berdasarkan NIM:

| NIM | Nama Anggota | Pembagian Tugas |
| :--- | :--- | :--- |
| `24031030001` | Muhammad Dahron Mustofa Maksum | Arsitektur Aplikasi, Modul Fuzzy C-Means, Pipeline Unsupervised, dan Integrasi Deployment |
| `24031030002` | Chitra Rumaisha Ulfa | Modul Graph-Based Louvain Clustering, Validasi Dataset, dan Dokumentasi Pengguna |
| `24031030009` | Muhammad Ridlolloh | Modul Supervised Learning Klasifikasi dan Pipeline Preprocessing Data |
| `24031030028` | Jesica Meilia Mutiara Anjani | Modul Gaussian Mixture Model (GMM - EM) dan Visualisasi Evaluasi Model |
| `24031030029` | Sakti Mahamboro | Modul Supervised Learning Regresi, Ekspor Hasil CSV, dan Pengujian Dataset serta malkukan deployment |

## Fitur Utama Aplikasi

1. **Beranda (`01 Beranda`)**: Menampilkan deskripsi singkat aplikasi, alur kerja analisis, spesifikasi batasan sistem, daftar metode yang didukung, identitas anggota kelompok Tim E, serta tombol navigasi cepat ke seluruh modul.
2. **Unggah Data (`02 Unggah Data`)**: Mendukung unggah dataset berformat `.csv` (deteksi otomatis pemisah koma atau titik koma) maupun pemuatan dataset contoh bawaan. Menampilkan jumlah observasi, jumlah variabel, komposisi tipe variabel, ringkasan *missing values*, dan statistik deskriptif.
3. **Supervised Learning (`03 Supervised Learning`)**: Pemilihan variabel target dan fitur, deteksi rekomendasi tugas (Klasifikasi atau Regresi), pemilihan algoritma melalui dropdown, pengaturan parameter dasar algoritma, proporsi data latih dan data uji, penanganan *missing value*, standardisasi fitur, metrik evaluasi, grafik interaktif, serta tabel prediksi.
4. **Unsupervised Learning (`04 Unsupervised Learning`)**: Pemilihan fitur numerik, pemilihan algoritma clustering (Baseline dan Advanced Clustering), pengaturan parameter dasar, scaling fitur, metrik evaluasi internal (Silhouette Score, Davies-Bouldin Index, Calinski-Harabasz Index) serta metrik khusus algoritma (PC/PE/XB pada FCM, AIC/BIC pada GMM, Modularity pada Louvain, jumlah noise pada DBSCAN), visualisasi proyeksi 2D, profil cluster, dan grafik diagnostik.
5. **Hasil dan Unduh (`05 Hasil dan Unduh`)**: Konsolidasi hasil model Supervised dan Unsupervised, riwayat perbandingan eksperimen dalam satu sesi, serta tombol unduh hasil prediksi, keanggotaan cluster, dan ringkasan evaluasi dalam format CSV.

## Algoritma yang Diimplementasikan

### Supervised Learning (Klasifikasi)
- Random Forest Classifier
- Decision Tree Classifier
- Support Vector Machine (SVC)
- AdaBoost Classifier
- Bagging Classifier
- Gradient Boosting Classifier
- Logistic Regression

### Supervised Learning (Regresi)
- Random Forest Regressor
- Decision Tree Regressor
- Support Vector Regression (SVR)
- Regresi Nonlinear (Polinomial / B-Spline)
- AdaBoost Regressor
- Bagging Regressor
- Gradient Boosting Regressor

### Unsupervised Learning (Baseline & Advanced Clustering)
- K-Means (Baseline)
- Agglomerative Clustering (Hierarchical)
- **Fuzzy C-Means / FCM (Advanced Clustering)**
- **Gaussian Mixture Model / GMM - EM (Advanced Clustering)**
- **DBSCAN (Advanced Clustering)**
- **Graph-Based Louvain Clustering (Advanced Clustering)**
- **Mean-Shift / Seeking Clustering (Advanced Clustering)**

## Dataset Contoh untuk Pengujian

Enam berkas CSV tersedia pada folder `data/` untuk menguji berbagai kondisi data:
1. `data/iris_klasifikasi_clustering.csv` (150 baris x 5 kolom): data bersih untuk Klasifikasi multikelas (`Species`) maupun Clustering 4 fitur morfologi.
2. `data/kelulusan_mahasiswa_klasifikasi.csv` (200 baris x 5 kolom): data bersih untuk Klasifikasi biner (`lulus`).
3. `data/diabetes_regresi.csv` (442 baris x 11 kolom): data terstandar (mengandung nilai negatif) untuk Regresi (`progression`) maupun Clustering (cocok untuk Yeo-Johnson).
4. `data/deteksi_fraud_imbalanced_missing.csv` (250 baris x 6 kolom): data *imbalanced* (~90% vs ~10%), fitur kategorik, dan *missing value* untuk menguji SMOTE, Oversampling, Class Weight, serta imputasi.
5. `data/harga_rumah_regresi_skewed.csv` (220 baris x 6 kolom): fitur numerik positif *skewed* ke kanan, fitur kategorik, dan *missing value* untuk menguji Regresi, Box-Cox, dan Log1p.
6. `data/pelanggan_clustering_outlier.csv` (240 baris x 4 kolom): data 3 cluster dengan *outlier* dan *missing value* untuk menguji DBSCAN, FCM, GMM, Louvain, dan Mean-Shift.

## Batasan Teknis

- Format dataset: CSV (maksimal 5 MB)
- Jumlah observasi maksimal: 5.000 baris
- Jumlah variabel maksimal: 30 kolom
- Komputasi dijalankan sepenuhnya di CPU tanpa database, autentikasi, atau backend API terpisah

## Petunjuk Penggunaan Aplikasi

1. Buka aplikasi melalui tautan ter-deploy pada web browser (`https://maksumsindet.github.io/proyek-statmul/`).
2. Pada halaman **01 Beranda**, periksa ringkasan modul dan gunakan menu navigasi di sidebar kiri atau tombol navigasi cepat untuk berpindah halaman.
3. Buka modul **02 Unggah Data** untuk mengunggah berkas CSV milik Anda (maksimal 5 MB, 5.000 baris, dan 30 variabel) atau klik **Muat Dataset Contoh** untuk menguji dataset bawaan. Periksa pratinjau data, ringkasan *missing values*, dan statistik deskriptif.
4. Pilih modul analisis yang diinginkan:
   - **03 Supervised Learning**: pilih variabel target dan fitur, tentukan jenis tugas (Klasifikasi atau Regresi), pilih algoritma dari dropdown, atur parameter dasar dan proporsi data training/testing, lalu klik **Jalankan Analisis Supervised**.
   - **04 Unsupervised Learning**: pilih fitur numerik, pilih algoritma clustering (Baseline atau Advanced Clustering), atur parameter dasar dan metode scaling, lalu klik **Jalankan Analisis Clustering**.
5. Buka modul **05 Hasil dan Unduh** untuk meninjau ringkasan evaluasi, tabel perbandingan model dalam satu sesi, serta mengunduh hasil prediksi maupun keanggotaan cluster dalam format CSV.

Untuk menjalankan secara lokal dari source code: `pip install -r requirements.txt` lalu `streamlit run app.py`.

## Struktur Folder

```text
proyek/
├── app.py                  # Entrypoint Streamlit & navigasi sidebar
├── index.html              # Manifest stlite untuk deployment GitHub Pages
├── requirements.txt
├── data/                   # Dataset contoh (.csv)
├── tests/                  # Pengujian unit & integrasi
└── src/
    ├── ui/                 # Tema Plotly, CSS, dan komponen tata letak
    ├── data/               # Validasi CSV, dataset contoh, dan ringkasan variabel
    ├── model/
    │   ├── supervised/     # Katalog, estimator, preprocessing, evaluasi, dan plot
    │   └── unsupervised/   # Katalog, FCM, graf Louvain, metrik, model, dan diagnostik
    └── views/              # Halaman UI Streamlit per modul (01–05)
```

## Daftar File untuk Pengecekan

### Model & Preprocessing (`src/model/`)

| File | Isi / Fungsi Utama |
| :--- | :--- |
| `src/model/__init__.py` | Serialisasi model `.pkl` (`serialize_model`, `model_filename`) |
| `src/model/transforms.py` | Imputasi (Median, Mean, Modus, KNN) & transformasi (Box-Cox, Yeo-Johnson, Log1p) |
| `src/model/supervised/algorithms.py` | Daftar algoritma Klasifikasi & Regresi + catatan metode |
| `src/model/supervised/estimators.py` | Instansiasi seluruh model Supervised (`CLASSIFIER_FACTORIES`, `REGRESSOR_FACTORIES`) |
| `src/model/supervised/preprocessing.py` | Pembersihan baris, validasi target, split train/test, `ColumnTransformer` |
| `src/model/supervised/evaluation.py` | Metrik evaluasi Klasifikasi & Regresi serta *feature importance* |
| `src/model/supervised/pipeline.py` | Alur utama `run_supervised_analysis()` |
| `src/model/supervised/plots.py` | Grafik Confusion Matrix, ROC, Aktual vs Prediksi, Residual, Feature Importance |
| `src/model/unsupervised/algorithms.py` | Daftar algoritma Clustering + catatan metode |
| `src/model/unsupervised/fcm.py` | Implementasi Fuzzy C-Means (`FuzzyCMeans`) & indeks validitas (PC, PE, XB) |
| `src/model/unsupervised/graph.py` | Graf kemiripan k-NN & Graph-Based Louvain (`fit_louvain`) |
| `src/model/unsupervised/metrics.py` | Scaling fitur, estimasi `eps` DBSCAN, Silhouette, Davies-Bouldin, Calinski-Harabasz |
| `src/model/unsupervised/models.py` | Pemanggilan model K-Means, Agglomerative, FCM, GMM, DBSCAN, Louvain, Mean-Shift |
| `src/model/unsupervised/pipeline.py` | Alur utama `run_unsupervised_analysis()` & profil cluster |
| `src/model/unsupervised/plots.py` | Scatter 2D cluster, distribusi ukuran, heatmap profil |
| `src/model/unsupervised/diagnostics.py` | Grafik diagnostik (FCM, GMM, DBSCAN k-dist, Elbow K-Means, Silhouette) |

### Data, Halaman UI, dan Pengujian

| Folder / File | Isi / Fungsi Utama |
| :--- | :--- |
| `src/data/` | `loader.py` (validasi CSV), `samples.py` (dataset contoh), `profiling.py` (ringkasan & rekomendasi tugas) |
| `src/views/` | Halaman `home.py`, `upload.py` (+ `upload_preview.py`), `supervised.py` (+ `_params`, `_results`), `unsupervised.py` (+ `_params`, `_results`), `results.py`, `options.py` |
| `src/ui/` | `theme.py` (palet & tema Plotly), `css_base.py`, `css_widgets.py`, `components.py` |
| `tests/test_ml_pipeline.py` | Pengujian otomatis seluruh algoritma, imputasi/Box-Cox, ekspor model, dan manifest `index.html` |
