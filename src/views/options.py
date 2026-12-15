"""Page names and shared selectbox option mappings."""

PAGE_HOME = "Beranda"
PAGE_UPLOAD = "Unggah Data"
PAGE_SUPERVISED = "Supervised Learning"
PAGE_UNSUPERVISED = "Unsupervised Learning"
PAGE_RESULTS = "Hasil dan Unduh"

PAGES = [PAGE_HOME, PAGE_UPLOAD, PAGE_SUPERVISED, PAGE_UNSUPERVISED, PAGE_RESULTS]

IMPUTE_OPTIONS = {
    "Imputasi Median": "median",
    "Imputasi Mean": "mean",
    "Imputasi Modus": "most_frequent",
    "Imputasi KNN": "knn",
    "Hapus Baris": "hapus_baris",
}

TRANSFORM_OPTIONS = {
    "Tanpa Transformasi": "none",
    "Box-Cox, nilai > 0": "box-cox",
    "Yeo-Johnson": "yeo-johnson",
    "Log1p, nilai >= 0": "log1p",
}

SCALING_OPTIONS = {
    "StandardScaler": "StandardScaler",
    "MinMaxScaler": "MinMaxScaler",
    "Tanpa Scaling": "None",
}

IMBALANCE_OPTIONS = {
    "Tidak Ada": "none",
    "Class Weight Balanced": "class_weight",
    "Random Oversampling": "oversample",
    "Random Undersampling": "undersample",
    "SMOTE": "smote",
}

SPLIT_OPTIONS = {
    "Proporsional / Stratified": "stratified",
    "Data Uji Seimbang": "balanced_test",
}
