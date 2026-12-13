"""Bundled sample datasets stored in the top-level data/ folder."""

from __future__ import annotations

import os
from typing import Any

import pandas as pd

from src.data.loader import load_csv_bytes

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

SAMPLE_DATASETS: dict[str, dict[str, str]] = {
    "Iris (150 baris x 5 kolom - Klasifikasi Multikelas & Clustering)": {
        "path": os.path.join(DATA_DIR, "iris_klasifikasi_clustering.csv"),
        "filename": "iris_klasifikasi_clustering.csv",
        "description": (
            "Dataset morfologi bunga Iris (Sepal dan Petal) dengan 3 spesies: "
            "setosa, versicolor, virginica."
        ),
        "recommended": "Klasifikasi (target: Species) atau Clustering (4 fitur numerik).",
    },
    "Kelulusan Mahasiswa (200 baris x 5 kolom - Klasifikasi Biner)": {
        "path": os.path.join(DATA_DIR, "kelulusan_mahasiswa_klasifikasi.csv"),
        "filename": "kelulusan_mahasiswa_klasifikasi.csv",
        "description": (
            "Data jam belajar, kehadiran, nilai tugas, jam tidur, dan status kelulusan "
            "mahasiswa (0/1)."
        ),
        "recommended": "Klasifikasi Biner (target: lulus).",
    },
    "Diabetes Benchmark (442 baris x 11 kolom - Regresi & Clustering)": {
        "path": os.path.join(DATA_DIR, "diabetes_regresi.csv"),
        "filename": "diabetes_regresi.csv",
        "description": (
            "Dataset Efron et al. (2004) berisi 10 prediktor klinis terstandar dan ukuran "
            "progresi penyakit."
        ),
        "recommended": "Regresi (target: progression) atau Clustering fitur klinis.",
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
