"""Unsupervised Learning page for StatML Studio."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.ui.components import (
    add_history,
    render_empty_state,
    render_page_header,
    render_section_header,
    show_notice,
)
from src.model.unsupervised import (
    CLUSTERING_ALGORITHMS,
    get_clustering_notes,
    run_unsupervised_analysis,
    suggest_dbscan_eps,
)
from src.model.unsupervised.algorithms import DBSCAN_NAME
from src.views.options import IMPUTE_OPTIONS, PAGE_UPLOAD, SCALING_OPTIONS, TRANSFORM_OPTIONS
from src.views.unsupervised_params import preview_scaled_matrix, render_clustering_params
from src.views.unsupervised_results import render_unsupervised_results


def render_unsupervised_page() -> None:
    """Render Unsupervised Learning configuration, execution, and cluster visualizations."""
    render_page_header(
        index_label="Pembelajaran Tak Terawasi",
        title="Unsupervised Learning: Baseline dan Advanced Clustering",
        subtitle=(
            "Pilih fitur numerik, tentukan algoritma clustering dari metode baseline hingga "
            "advanced seperti Fuzzy C-Means, GMM, DBSCAN, Graph-Based Louvain, dan Mean-Shift, "
            "lalu evaluasi struktur cluster."
        ),
    )

    df: pd.DataFrame | None = st.session_state.get("df")
    if df is None:
        render_empty_state(
            title="Dataset belum tersedia",
            body=(
                "Unggah file CSV atau muat dataset contoh pada modul Unggah Data terlebih dahulu "
                "sebelum menjalankan analisis clustering."
            ),
            cta_label="Buka Modul Unggah Data",
            target_page=PAGE_UPLOAD,
            key="uns_empty_upload_btn",
        )
        return

    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    if not numeric_cols:
        show_notice(
            "error",
            "Dataset aktif tidak memiliki variabel numerik. Algoritma clustering memerlukan "
            "minimal satu kolom numerik.",
        )
        return

    render_section_header("Konfigurasi Clustering")
    with st.container(border=True):
        feature_cols = st.multiselect(
            "Pilih Fitur Numerik untuk Clustering",
            options=numeric_cols,
            default=numeric_cols,
            key="uns_features",
        )

        algo_name = st.selectbox(
            "Pilih Algoritma Clustering",
            options=CLUSTERING_ALGORITHMS,
            index=2,  # Default to Fuzzy C-Means / FCM (Advanced)
            key="uns_algo_select",
        )
        st.caption(get_clustering_notes(algo_name))

    with st.expander("Pengaturan Parameter Algoritma dan Preprocessing", expanded=True):
        c_prep1, c_prep2, c_prep3, c_prep4 = st.columns(4)
        with c_prep1:
            scaling_label = st.selectbox(
                "Metode Scaling Fitur",
                options=list(SCALING_OPTIONS.keys()),
                index=0,
                key="uns_scaling",
            )
        with c_prep2:
            impute_label = st.selectbox(
                "Penanganan Missing Value",
                options=list(IMPUTE_OPTIONS.keys()),
                index=0,
                key="uns_impute",
            )
        with c_prep3:
            transform_label = st.selectbox(
                "Transformasi Fitur Numerik",
                options=list(TRANSFORM_OPTIONS.keys()),
                index=0,
                key="uns_transform",
            )
        with c_prep4:
            random_state = st.number_input("Random Seed", 0, 9999, 42, 1, key="uns_seed")

        suggested_eps = 0.5
        if algo_name == DBSCAN_NAME and feature_cols:
            X_preview = preview_scaled_matrix(df, feature_cols, SCALING_OPTIONS[scaling_label])
            if X_preview is not None:
                suggested_eps = suggest_dbscan_eps(X_preview, k=5)

        params = render_clustering_params(algo_name, len(df), suggested_eps)

    if st.button("Jalankan Analisis Clustering", key="uns_run_btn", type="primary"):
        with st.spinner("Menjalankan algoritma clustering dan menghitung metrik validasi..."):
            try:
                res = run_unsupervised_analysis(
                    df=df,
                    feature_cols=feature_cols,
                    algo_name=algo_name,
                    params=params,
                    impute_strategy=IMPUTE_OPTIONS[impute_label],
                    scaling_method=SCALING_OPTIONS[scaling_label],
                    random_state=int(random_state),
                    transform_method=TRANSFORM_OPTIONS[transform_label],
                )
                st.session_state["unsupervised_result"] = res

                sil_val = res["metrics"]["Silhouette Score"]
                sil_txt = f"{sil_val:.4f}" if sil_val is not None else "N/A"
                add_history(
                    {
                        "Tipe": "Unsupervised (Clustering)",
                        "Algoritma": algo_name,
                        "Target / Fitur": f"{len(feature_cols)} fitur numerik",
                        "Ukuran Sampel": f"{res['n_samples']} observasi",
                        "Ringkasan Metrik": f"Cluster={res['n_clusters_found']}, Silhouette={sil_txt}",
                    }
                )
                show_notice("success", f"Analisis {algo_name} selesai dijalankan.")
            except Exception as exc:
                show_notice("error", f"Gagal menjalankan clustering: {exc}")

    res = st.session_state.get("unsupervised_result")
    if not res:
        show_notice(
            "info",
            "Pilih fitur numerik dan algoritma clustering di atas, lalu tekan "
            "'Jalankan Analisis Clustering' untuk melihat keanggotaan cluster dan metrik evaluasi.",
        )
        return

    render_unsupervised_results(res)
