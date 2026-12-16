"""Results and CSV Export page (Hasil dan Unduh) for StatML Studio."""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from src.model import model_filename
from src.model.supervised import plot_actual_vs_predicted, plot_confusion_matrix
from src.ui.components import (
    fmt_metric,
    model_download_button,
    nav_button,
    render_empty_state,
    render_metric_strip,
    render_page_header,
    render_section_header,
    show_chart,
    show_notice,
    show_table,
    stretch_kwargs,
)
from src.model.unsupervised import plot_cluster_scatter_2d
from src.views.options import PAGE_SUPERVISED, PAGE_UNSUPERVISED


def _render_supervised_tab(sup_res: dict[str, Any] | None) -> None:
    if sup_res is None:
        show_notice("info", "Belum ada hasil Supervised Learning pada sesi ini.")
        nav_button("Jalankan Supervised Learning", key="res_tab_go_sup", target_page=PAGE_SUPERVISED)
        return

    render_section_header(f"Model Terakhir: {sup_res['algorithm']} - {sup_res['task']}")
    st.caption(
        f"Target: {sup_res['target_col']} | Fitur: {', '.join(sup_res['feature_cols'])} | "
        f"Train {sup_res['n_train']} / Test {sup_res['n_test']}"
    )
    for msg in sup_res.get("warnings", []):
        show_notice("warning", msg)
    m = sup_res["metrics"]
    if sup_res["task"] == "Klasifikasi":
        render_metric_strip(
            [
                ("Accuracy", fmt_metric(m["Accuracy"]), "Proporsi benar"),
                ("Precision", fmt_metric(m["Precision (Weighted)"]), "Weighted average"),
                ("Recall", fmt_metric(m["Recall (Weighted)"]), "Weighted average"),
                ("F1-Score", fmt_metric(m["F1-Score (Weighted)"]), "Weighted average"),
                ("ROC-AUC", fmt_metric(m["ROC-AUC"]), "Area kurva ROC"),
            ]
        )
        fig_main = plot_confusion_matrix(sup_res["confusion_matrix"], sup_res["labels"])
    else:
        render_metric_strip(
            [
                ("R2", fmt_metric(m["R2"]), "Koefisien determinasi"),
                ("Adjusted R2", fmt_metric(m["Adjusted R2"]), "Terkoreksi jumlah fitur"),
                ("RMSE", fmt_metric(m["RMSE"]), "Root Mean Squared Error"),
                ("MAE", fmt_metric(m["MAE"]), "Mean Absolute Error"),
                ("MAPE, %", fmt_metric(m["MAPE (%)"], 2), "Mean Absolute Percentage Error"),
            ]
        )
        fig_main = plot_actual_vs_predicted(sup_res["y_test"], sup_res["y_pred"])

    show_chart(fig_main)

    pred_df: pd.DataFrame = sup_res["predictions_df"]
    st.markdown("##### Tabel Hasil Prediksi Data Uji")
    show_table(pred_df.head(50))

    c_dl1, c_dl2 = st.columns(2)
    with c_dl1:
        st.download_button(
            label="Unduh Hasil Prediksi CSV",
            data=pred_df.to_csv(index=False).encode("utf-8"),
            file_name=f"hasil_supervised_{sup_res['task'].lower()}.csv",
            mime="text/csv",
            key="download_sup_csv",
            **stretch_kwargs(st.download_button),
        )
    with c_dl2:
        if sup_res.get("model") is not None:
            model_download_button(
                label="Unduh Model Terlatih .pkl",
                model_obj=sup_res["model"],
                filename=model_filename(f"model_{sup_res['task'].lower()}", sup_res["algorithm"]),
                key="download_sup_model_res",
            )


def _render_unsupervised_tab(uns_res: dict[str, Any] | None) -> None:
    if uns_res is None:
        show_notice("info", "Belum ada hasil Unsupervised Learning pada sesi ini.")
        nav_button("Jalankan Unsupervised Learning", key="res_tab_go_uns", target_page=PAGE_UNSUPERVISED)
        return

    render_section_header(f"Clustering Terakhir: {uns_res['algorithm']}")
    st.caption(
        f"Fitur berjumlah {len(uns_res['feature_cols'])}: {', '.join(uns_res['feature_cols'])} | "
        f"Observasi: {uns_res['n_samples']:,} | Scaling: {uns_res['scaling_method']}"
    )
    m = uns_res["metrics"]
    render_metric_strip(
        [
            ("Jumlah Cluster", fmt_metric(m["Jumlah Cluster"], 0), "Cluster valid"),
            ("Silhouette Score", fmt_metric(m["Silhouette Score"]), "Kualitas separasi cluster"),
            ("Davies-Bouldin Index", fmt_metric(m["Davies-Bouldin Index"]), "Lebih rendah lebih baik"),
            ("Calinski-Harabasz", fmt_metric(m["Calinski-Harabasz Index"]), "Lebih tinggi lebih baik"),
        ]
    )

    show_chart(
        plot_cluster_scatter_2d(
            uns_res["coords_2d"],
            uns_res["labels"],
            uns_res["axis_labels"],
            uns_res["centers_2d"],
        )
    )

    st.markdown("##### Ringkasan Profil Tiap Cluster")
    show_table(uns_res["profile_df"])

    res_df: pd.DataFrame = uns_res["result_df"]
    st.markdown("##### Tabel Keanggotaan Cluster")
    show_table(res_df.head(50))

    c_dl1, c_dl2 = st.columns(2)
    with c_dl1:
        st.download_button(
            label="Unduh Hasil Clustering CSV",
            data=res_df.to_csv(index=False).encode("utf-8"),
            file_name="hasil_clustering_unsupervised.csv",
            mime="text/csv",
            key="download_uns_csv",
            **stretch_kwargs(st.download_button),
        )
    with c_dl2:
        if uns_res.get("model_bundle") is not None:
            model_download_button(
                label="Unduh Model Clustering .pkl",
                model_obj=uns_res["model_bundle"],
                filename=model_filename("model_clustering", uns_res["algorithm"]),
                key="download_uns_model_res",
            )


def _render_history_tab(history: list[dict[str, Any]]) -> None:
    render_section_header("Riwayat Eksperimen Sesi Ini")
    if not history:
        show_notice("info", "Belum ada riwayat eksperimen yang tercatat.")
        return

    hist_df = pd.DataFrame(history)
    show_table(hist_df)
    c_h1, c_h2 = st.columns([1.0, 1.0])
    with c_h1:
        st.download_button(
            label="Unduh Ringkasan Evaluasi CSV",
            data=hist_df.to_csv(index=False).encode("utf-8"),
            file_name="riwayat_perbandingan_model.csv",
            mime="text/csv",
            key="download_history_csv",
            **stretch_kwargs(st.download_button),
        )
    with c_h2:
        if st.button(
            "Bersihkan Riwayat Eksperimen",
            key="clear_history_btn",
            type="secondary",
            **stretch_kwargs(st.button),
        ):
            st.session_state["experiment_history"] = []
            st.rerun()


def render_results_page() -> None:
    """Render consolidated analysis results, model comparison history, and CSV downloads."""
    render_page_header(
        index_label="Evaluasi & Ekspor",
        title="Hasil Analisis dan Unduh Laporan CSV",
        subtitle=(
            "Tinjau ringkasan evaluasi model Supervised dan Unsupervised Learning, "
            "bandingkan riwayat eksperimen, dan unduh hasil prediksi maupun keanggotaan cluster dalam format CSV."
        ),
    )

    sup_res = st.session_state.get("supervised_result")
    uns_res = st.session_state.get("unsupervised_result")
    history = st.session_state.get("experiment_history", [])

    if sup_res is None and uns_res is None and not history:
        render_empty_state(
            title="Belum ada hasil analisis yang tersedia",
            body=(
                "Jalankan minimal satu analisis pada modul Supervised Learning atau Unsupervised Learning "
                "untuk menampilkan tabel evaluasi dan mengaktifkan tombol unduh CSV."
            ),
            cta_label="Buka Supervised Learning",
            target_page=PAGE_SUPERVISED,
            key="res_empty_sup_btn",
        )
        nav_button("Atau Buka Unsupervised Learning", key="res_empty_uns_btn", target_page=PAGE_UNSUPERVISED)
        return

    tab_sup, tab_uns, tab_hist = st.tabs(
        [
            "Ringkasan Supervised Learning",
            "Ringkasan Unsupervised Learning",
            "Riwayat Perbandingan Model",
        ]
    )
    with tab_sup:
        _render_supervised_tab(sup_res)
    with tab_uns:
        _render_unsupervised_tab(uns_res)
    with tab_hist:
        _render_history_tab(history)
