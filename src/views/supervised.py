"""Supervised Learning page for StatML Studio."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data import infer_supervised_task
from src.model.supervised import (
    CLASSIFICATION_ALGORITHMS,
    REGRESSION_ALGORITHMS,
    SCALE_BY_DEFAULT,
    get_algorithm_notes,
    run_supervised_analysis,
)
from src.ui.components import (
    add_history,
    render_empty_state,
    render_page_header,
    render_section_header,
    show_notice,
)
from src.views.options import (
    IMBALANCE_OPTIONS,
    IMPUTE_OPTIONS,
    PAGE_UPLOAD,
    SPLIT_OPTIONS,
    TRANSFORM_OPTIONS,
)
from src.views.supervised_params import render_supervised_params
from src.views.supervised_results import render_supervised_results


def render_supervised_page() -> None:
    """Render Supervised Learning configuration, execution, and interactive evaluation."""
    render_page_header(
        index_label="Pembelajaran Terawasi",
        title="Supervised Learning: Klasifikasi dan Regresi",
        subtitle=(
            "Pilih variabel target dan fitur, tentukan jenis tugas serta algoritma, "
            "atur proporsi data latih dan uji, lalu jalankan evaluasi model."
        ),
    )

    df: pd.DataFrame | None = st.session_state.get("df")
    if df is None:
        render_empty_state(
            title="Dataset belum tersedia",
            body=(
                "Unggah file CSV atau muat dataset contoh pada modul Unggah Data terlebih dahulu "
                "sebelum menjalankan pemodelan Supervised Learning."
            ),
            cta_label="Buka Modul Unggah Data",
            target_page=PAGE_UPLOAD,
            key="sup_empty_upload_btn",
        )
        return

    render_section_header("Konfigurasi Pemodelan")
    all_cols = df.columns.tolist()

    with st.container(border=True):
        c_var1, c_var2 = st.columns([1.0, 1.4], gap="large")
        with c_var1:
            target_col = st.selectbox(
                "Variabel Target",
                options=all_cols,
                index=len(all_cols) - 1,
                key="sup_target_col",
            )
            rec_task, rec_reason = infer_supervised_task(df[target_col])
            task_index = 0 if rec_task == "Klasifikasi" else 1
            task = st.radio(
                "Jenis Tugas Supervised",
                options=["Klasifikasi", "Regresi"],
                index=task_index,
                horizontal=True,
                key=f"sup_task_{target_col}",
                help=rec_reason,
            )
            st.caption(f"Rekomendasi otomatis: {rec_task}. {rec_reason}")

        with c_var2:
            available_features = [c for c in all_cols if c != target_col]
            feature_cols = st.multiselect(
                "Variabel Fitur / Prediktor",
                options=available_features,
                default=available_features,
                key=f"sup_features_{target_col}",
            )

        algo_options = CLASSIFICATION_ALGORITHMS if task == "Klasifikasi" else REGRESSION_ALGORITHMS
        algo_name = st.selectbox(
            f"Pilih Algoritma {task}",
            options=algo_options,
            index=0,
            key=f"sup_algo_{task}",
        )
        st.caption(get_algorithm_notes(algo_name))

    with st.expander("Pengaturan Parameter Algoritma dan Pembagian Data", expanded=True):
        params = render_supervised_params(task, algo_name)

        s1, s2, s3 = st.columns(3)
        with s1:
            train_pct = st.slider("Proporsi Data Training, %", 60, 90, 80, 5, key="sup_train_pct")
        with s2:
            impute_label = st.selectbox(
                "Penanganan Missing Value",
                options=list(IMPUTE_OPTIONS.keys()),
                index=0,
                key="sup_impute",
            )
        with s3:
            transform_label = st.selectbox(
                "Transformasi Fitur Numerik",
                options=list(TRANSFORM_OPTIONS.keys()),
                index=0,
                key="sup_transform",
            )

        if task == "Klasifikasi":
            s4, s5, s6, s7 = st.columns(4)
            with s4:
                split_label = st.selectbox(
                    "Metode Pembagian Data",
                    options=list(SPLIT_OPTIONS.keys()),
                    index=0,
                    key="sup_split_strategy",
                )
            with s5:
                imbalance_label = st.selectbox(
                    "Penanganan Data Imbalanced",
                    options=list(IMBALANCE_OPTIONS.keys()),
                    index=0,
                    key="sup_imbalance",
                )
            with s6:
                scale_numeric = st.checkbox(
                    "Standardisasi Fitur Numerik",
                    value=algo_name in SCALE_BY_DEFAULT,
                    key=f"sup_scale_{algo_name}",
                )
            with s7:
                random_state = st.number_input("Random Seed", 0, 9999, 42, 1, key="sup_seed")
            imbalance_strategy = IMBALANCE_OPTIONS[imbalance_label]
            split_strategy = SPLIT_OPTIONS[split_label]
        else:
            s4, s5 = st.columns(2)
            with s4:
                scale_numeric = st.checkbox(
                    "Standardisasi Fitur Numerik",
                    value=algo_name in SCALE_BY_DEFAULT,
                    key=f"sup_scale_{algo_name}",
                )
            with s5:
                random_state = st.number_input("Random Seed", 0, 9999, 42, 1, key="sup_seed")
            imbalance_strategy = "none"
            split_strategy = "stratified"

    if st.button("Jalankan Analisis Supervised", key="sup_run_btn", type="primary"):
        with st.spinner("Melatih model dan menghitung metrik evaluasi..."):
            try:
                res = run_supervised_analysis(
                    df=df,
                    target_col=target_col,
                    feature_cols=feature_cols,
                    task=task,
                    algo_name=algo_name,
                    params=params,
                    test_size=(100 - train_pct) / 100.0,
                    random_state=int(random_state),
                    impute_strategy=IMPUTE_OPTIONS[impute_label],
                    scale_numeric=scale_numeric,
                    transform_method=TRANSFORM_OPTIONS[transform_label],
                    imbalance_strategy=imbalance_strategy,
                    split_strategy=split_strategy,
                )
                st.session_state["supervised_result"] = res

                metrics = res["metrics"]
                primary_metric = (
                    f"Accuracy={metrics['Accuracy']:.4f}, F1={metrics['F1-Score (Weighted)']:.4f}"
                    if task == "Klasifikasi"
                    else f"R2={metrics['R2']:.4f}, RMSE={metrics['RMSE']:.4f}"
                )
                add_history(
                    {
                        "Tipe": f"Supervised ({task})",
                        "Algoritma": algo_name,
                        "Target / Fitur": f"Y: {target_col} ({len(feature_cols)} fitur)",
                        "Ukuran Sampel": f"Train {res['n_train']} / Test {res['n_test']}",
                        "Ringkasan Metrik": primary_metric,
                    }
                )
                show_notice("success", f"Analisis {algo_name} selesai dijalankan.")
            except Exception as exc:
                show_notice("error", f"Gagal menjalankan pemodelan: {exc}")

    res = st.session_state.get("supervised_result")
    if not res:
        show_notice(
            "info",
            "Atur variabel target, fitur, algoritma, dan proporsi data di atas, lalu tekan "
            "'Jalankan Analisis Supervised' untuk melihat hasil evaluasi.",
        )
        return

    render_supervised_results(res)
