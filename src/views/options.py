"""Page names and shared selectbox option mappings."""

PAGE_HOME = "01 Beranda"
PAGE_UPLOAD = "02 Unggah Data"
PAGE_SUPERVISED = "03 Supervised Learning"
PAGE_UNSUPERVISED = "04 Unsupervised Learning"
PAGE_RESULTS = "05 Hasil dan Unduh"

PAGES = [PAGE_HOME, PAGE_UPLOAD, PAGE_SUPERVISED, PAGE_UNSUPERVISED, PAGE_RESULTS]

IMPUTE_OPTIONS = {
    "Imputasi Median": "median",
    "Imputasi Mean": "mean",
    "Imputasi Modus (Most Frequent)": "most_frequent",
    "Imputasi KNN (k=5)": "knn",
    "Hapus Baris": "hapus_baris",
}

TRANSFORM_OPTIONS = {
    "Tanpa Transformasi": "none",
    "Box-Cox (nilai > 0)": "box-cox",
    "Yeo-Johnson": "yeo-johnson",
    "Log (log1p, nilai >= 0)": "log1p",
}

SCALING_OPTIONS = {
    "StandardScaler (Z-Score)": "StandardScaler",
    "MinMaxScaler (0-1)": "MinMaxScaler",
    "Tanpa Scaling": "None",
}
