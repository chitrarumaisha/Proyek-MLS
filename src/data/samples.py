"""Bundled sample datasets stored in the top-level data/ folder."""

from __future__ import annotations

import os
from typing import Any

import pandas as pd

from src.data.loader import load_csv_bytes

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

SAMPLE_DATASETS: dict[str, dict[str, str]] = {
    "Iris - 150 baris x 5 kolom, Klasifikasi & Clustering": {
        "path": os.path.join(DATA_DIR, "iris_klasifikasi_clustering.csv"),
        "filename": "iris_klasifikasi_clustering.csv",
        "description": (
            "Dataset morfologi bunga Iris untuk 3 spesies: setosa, versicolor, dan virginica."
        ),
        "recommended": "Klasifikasi dengan target Species atau Clustering 4 fitur numerik.",
    },
    "Kelulusan Mahasiswa - 200 baris x 5 kolom, Klasifikasi Biner": {
        "path": os.path.join(DATA_DIR, "kelulusan_mahasiswa_klasifikasi.csv"),
        "filename": "kelulusan_mahasiswa_klasifikasi.csv",
        "description": (
            "Data jam belajar, kehadiran, nilai tugas, jam tidur, dan status kelulusan mahasiswa."
        ),
        "recommended": "Klasifikasi Biner dengan target lulus.",
    },
    "Diabetes Benchmark - 442 baris x 11 kolom, Regresi & Clustering": {
        "path": os.path.join(DATA_DIR, "diabetes_regresi.csv"),
        "filename": "diabetes_regresi.csv",
        "description": (
            "Dataset Efron et al. (2004) berisi 10 prediktor klinis terstandar dan ukuran "
            "progresi penyakit."
        ),
        "recommended": "Regresi dengan target progression atau Clustering fitur klinis.",
    },
    "Deteksi Fraud - 250 baris x 6 kolom, Imbalanced & Missing Value": {
        "path": os.path.join(DATA_DIR, "deteksi_fraud_imbalanced_missing.csv"),
        "filename": "deteksi_fraud_imbalanced_missing.csv",
        "description": (
            "Data transaksi tidak seimbang sekitar 90% normal vs 10% fraud, fitur kategorik kanal, "
            "dan sekitar 5% missing value."
        ),
        "recommended": "Klasifikasi Imbalanced dengan SMOTE, Oversampling, atau Class Weight serta Imputasi KNN.",
    },
    "Harga Rumah - 220 baris x 6 kolom, Regresi Skewed & Missing": {
        "path": os.path.join(DATA_DIR, "harga_rumah_regresi_skewed.csv"),
        "filename": "harga_rumah_regresi_skewed.csv",
        "description": (
            "Data luas tanah, bangunan, jarak, umur bangunan bernilai positif dan skewed ke kanan, "
            "kategori zona, serta sekitar 5% missing value."
        ),
        "recommended": "Regresi atau Regresi Nonlinear dengan transformasi Box-Cox atau Log1p.",
    },
    "Segmentasi Pelanggan - 240 baris x 4 kolom, Outlier & Missing": {
        "path": os.path.join(DATA_DIR, "pelanggan_clustering_outlier.csv"),
        "filename": "pelanggan_clustering_outlier.csv",
        "description": (
            "Data numerik 3 segmen pelanggan dengan 12 titik outlier dan beberapa missing value."
        ),
        "recommended": "Clustering DBSCAN, FCM, GMM, Louvain, atau Mean-Shift.",
    },
}


def load_sample_dataset(sample_key: str) -> tuple[pd.DataFrame | None, str | None, dict[str, Any]]:
    """Load one of the bundled sample CSV files using the same validation path."""
    info = SAMPLE_DATASETS.get(sample_key)
    if not info:
        return None, "Dataset contoh tidak ditemukan.", {}
    path = info["path"]
    if not os.path.exists(path):
        return None, f"Berkas dataset contoh tidak ditemukan di {path}.", {}
    with open(path, "rb") as f:
        raw_bytes = f.read()
    return load_csv_bytes(raw_bytes, info["filename"], delimiter_choice="Otomatis")
