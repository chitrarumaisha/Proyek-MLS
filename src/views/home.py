"""Home page (Beranda)."""

from __future__ import annotations

import streamlit as st

from src.ui.components import nav_button, render_metric_strip, render_page_header, render_section_header
from src.views.options import PAGE_RESULTS, PAGE_SUPERVISED, PAGE_UNSUPERVISED, PAGE_UPLOAD

TEAM_MEMBERS = [
    (
        "24031030001",
        "Muhammad Dahron Mustofa Maksum",
        "Arsitektur Aplikasi, Modul Fuzzy C-Means, Pipeline Unsupervised, dan Integrasi Deployment",
    ),
    (
        "24031030002",
        "Chitra Rumaisha Ulfa",
        "Modul Graph-Based Louvain Clustering, Validasi Dataset, dan Dokumentasi Pengguna",
    ),
    (
        "24031030009",
        "Muhammad Ridlolloh",
        "Modul Supervised Learning Klasifikasi dan Pipeline Preprocessing Data",
    ),
    (
        "24031030028",
        "Jesica Meilia Mutiara Anjani",
        "Modul Gaussian Mixture Model (GMM - EM) dan Visualisasi Evaluasi Model",
    ),
    (
        "24031030029",
        "Sakti Mahamboro",
        "Modul Supervised Learning Regresi, Ekspor Hasil CSV, dan Pengujian Dataset",
    ),
]

SYSTEM_SPECS = [
    ("Format Input", "CSV koma atau titik koma"),
    ("Ukuran File Maksimal", "5 MB"),
    ("Observasi Maksimal", "5.000 baris"),
    ("Variabel Maksimal", "30 kolom"),
    ("Komputasi", "CPU-only, Streamlit"),
]

WORKFLOW_TEXT = (
    "Unggah dataset CSV Anda atau muat salah satu dataset contoh yang tersedia, periksa "
    "ringkasan variabel dan missing value, lalu pilih metode Supervised Learning atau "
    "Unsupervised Learning beserta parameternya. Seluruh hasil evaluasi, grafik, dan tabel "
    "prediksi maupun keanggotaan cluster dapat diunduh kembali dalam format CSV pada modul Hasil."
)

METHOD_CARDS = [
    (
        "Supervised: Klasifikasi",
        "Random Forest, Decision Tree, Support Vector Machine (SVC), AdaBoost, Bagging, "
        "Gradient Boosting, dan Logistic Regression lengkap dengan Confusion Matrix serta Kurva ROC.",
    ),
    (
        "Supervised: Regresi",
        "Random Forest, Decision Tree, Support Vector Regression (SVR), Regresi Nonlinear "
        "(Polinomial / B-Spline), AdaBoost, Bagging, dan Gradient Boosting dengan evaluasi "
        "R2, RMSE, MAE, dan MAPE.",
    ),
    (
        "Unsupervised Clustering",
        "K-Means dan Agglomerative sebagai baseline, serta metode Advanced Clustering: "
        "Fuzzy C-Means (FCM), GMM (EM), DBSCAN, Graph-Based Louvain, dan Mean-Shift.",
    ),
]


def _html_table(headers: list[str], rows_html: str) -> None:
    head = "".join(f"<th>{h}</th>" for h in headers)
    st.html(
        '<div class="table-scroll-wrap"><table class="editorial-table">'
        f"<thead><tr>{head}</tr></thead><tbody>{rows_html}</tbody></table></div>"
    )


def _paper_card(title: str, body: str) -> None:
    st.html(f'<div class="paper-card"><h4>{title}</h4><p>{body}</p></div>')


def _render_quick_nav() -> None:
    st.markdown("#### Akses Cepat Modul")
    st.html(
        '<div class="card-grid-2">'
        '<div class="bento-subcard">'
        '<h4><i class="bi bi-sliders icon-lead"></i>Supervised Learning</h4>'
        "<p>Bangun model klasifikasi atau regresi dengan data berlabel serta validasi train/test.</p>"
        "</div>"
        '<div class="bento-subcard">'
        '<h4><i class="bi bi-diagram-3 icon-lead"></i>Unsupervised Learning</h4>'
        "<p>Temukan pola tersembunyi melalui clustering baseline maupun advanced clustering.</p>"
        "</div>"
        "</div>"
    )
    nav_c1, nav_c2 = st.columns(2, gap="medium")
    with nav_c1:
        nav_button("Unggah Dataset CSV", "home_go_upload", PAGE_UPLOAD, primary=True, stretch=True)
        nav_button("Supervised Learning", "home_go_sup", PAGE_SUPERVISED, stretch=True)
    with nav_c2:
        nav_button("Unsupervised Learning", "home_go_unsup", PAGE_UNSUPERVISED, stretch=True)
        nav_button("Hasil dan Unduh", "home_go_res", PAGE_RESULTS, stretch=True)


def render_home_page() -> None:
    """Render application overview, Bento KPI strip, quick navigation, and Tim E roster."""
    render_page_header(
        index_label="Pembelajaran Mesin Statistika UNY",
        title="Selamat Datang di StatML Studio",
        subtitle=(
            "Aplikasi web interaktif untuk menjalankan analisis Supervised Learning, meliputi "
            "Klasifikasi dan Regresi, serta Unsupervised Learning, mencakup Baseline dan "
            "Advanced Clustering, berbasis CPU tanpa perlu menulis kode program secara langsung."
        ),
    )

    render_metric_strip(
        [
            ("Dataset Contoh", "6", "Bersih, Imbalanced, Skewed, Outlier", "bi-database"),
            ("Model Supervised", "14", "7 Klasifikasi & 7 Regresi", "bi-cpu"),
            ("Metode Clustering", "7", "Baseline & Advanced", "bi-diagram-3"),
            ("Batas Data", "5 MB", "Maks. 5.000 baris / 30 kolom", "bi-hdd"),
        ]
    )

    col_main, col_specs = st.columns([1.3, 1.0], gap="large")
    with col_main:
        _paper_card("Alur Kerja Analisis", WORKFLOW_TEXT)
        _render_quick_nav()
    with col_specs:
        rows = "".join(f"<tr><td>{k}</td><td class='mono-val'>{v}</td></tr>" for k, v in SYSTEM_SPECS)
        _html_table(["Ketentuan Sistem", "Spesifikasi"], rows)

    render_section_header("Cakupan Metode Analisis", icon="bi-grid")
    cards_html = "".join(
        f'<div class="paper-card"><h4>{title}</h4><p>{body}</p></div>'
        for title, body in METHOD_CARDS
    )
    st.html(f'<div class="card-grid-3">{cards_html}</div>')

    render_section_header("Anggota Kelompok Tim E - Program Sarjana Statistika UNY", icon="bi-people")
    rows = "".join(
        f"<tr><td class='mono-val'>{nim}</td><td>{nama}</td><td>{tugas}</td></tr>"
        for nim, nama, tugas in TEAM_MEMBERS
    )
    _html_table(["NIM", "Nama Anggota", "Pembagian Tugas"], rows)
