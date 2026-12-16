"""Result rendering for Supervised Learning evaluation."""

from __future__ import annotations

from typing import Any

import streamlit as st

from src.model import model_filename
from src.model.supervised import (
    plot_actual_vs_predicted,
    plot_confusion_matrix,
    plot_feature_importance,
    plot_residuals,
    plot_roc_curve,
)
from src.ui.components import (
    fmt_metric,
    model_download_button,
    nav_button,
    render_metric_strip,
    render_section_header,
    show_chart,
    show_notice,
    show_table,
)
from src.views.options import PAGE_RESULTS


def _render_classification_results(res: dict[str, Any]) -> None:
    metrics = res["metrics"]
    render_metric_strip(
        [
            ("Accuracy", fmt_metric(metrics["Accuracy"]), "Proporsi prediksi benar"),
            ("Precision", fmt_metric(metrics["Precision (Weighted)"]), "Rata-rata terbobot"),
            ("Recall", fmt_metric(metrics["Recall (Weighted)"]), "Rata-rata terbobot"),
            ("F1-Score", fmt_metric(metrics["F1-Score (Weighted)"]), "Harmonik P dan R"),
            ("ROC-AUC", fmt_metric(metrics["ROC-AUC"]), "Area di bawah kurva ROC"),
        ]
    )

    col_v1, col_v2 = st.columns(2, gap="large")
    with col_v1:
        show_chart(plot_confusion_matrix(res["confusion_matrix"], res["labels"]))
    with col_v2:
        if res["roc_data"] is not None:
            show_chart(plot_roc_curve(res["roc_data"]))
        elif res["feature_importance"] is not None:
            show_chart(plot_feature_importance(res["feature_importance"]))
        else:
            st.markdown("##### Laporan Klasifikasi per Kelas")
            show_table(res["classification_report"].round(4))

    if res["roc_data"] is not None and res["feature_importance"] is not None:
        show_chart(plot_feature_importance(res["feature_importance"]))

    if res.get("class_distribution") is not None:
        expanded_dist = bool(res.get("warnings") or res.get("imbalance_strategy", "none") != "none")
        with st.expander("Ringkasan Distribusi Kelas", expanded=expanded_dist):
            show_table(res["class_distribution"])

    if res.get("class_distribution") is not None:
        expanded_dist = bool(res.get("warnings") or res.get("imbalance_strategy", "none") != "none")
        with st.expander("Ringkasan Distribusi Kelas (Deteksi & Penanganan Imbalanced)", expanded=expanded_dist):
            show_table(res["class_distribution"])

    with st.expander("Laporan Klasifikasi Detail per Kelas", expanded=False):
        show_table(res["classification_report"].round(4))


def _render_regression_results(res: dict[str, Any]) -> None:
    metrics = res["metrics"]
    render_metric_strip(
        [
            ("R-Squared", fmt_metric(metrics["R2"]), "Variansi target dijelaskan"),
            ("Adjusted R2", fmt_metric(metrics["Adjusted R2"]), "Terkoreksi jumlah fitur"),
            ("RMSE", fmt_metric(metrics["RMSE"]), "Akar rata-rata kuadrat galat"),
            ("MAE", fmt_metric(metrics["MAE"]), "Rata-rata galat absolut"),
            ("MAPE, %", fmt_metric(metrics["MAPE (%)"], decimals=2), "Galat persentase absolut"),
        ]
    )

    col_r1, col_r2 = st.columns(2, gap="large")
    with col_r1:
        show_chart(plot_actual_vs_predicted(res["y_test"], res["y_pred"]))
    with col_r2:
        show_chart(plot_residuals(res["y_pred"], res["residuals"]))

    if res["feature_importance"] is not None:
        show_chart(plot_feature_importance(res["feature_importance"]))


def render_supervised_results(res: dict[str, Any]) -> None:
    """Render evaluation metrics, plots, and prediction preview for supervised results."""
    render_section_header(f"Hasil Evaluasi: {res['algorithm']}")
    imb_note = f" | {res['imbalance_note']}" if res.get("imbalance_note") else ""
    st.caption(
        f"Data latih: {res['n_train']:,} observasi | Data uji: {res['n_test']:,} observasi | "
        f"{res['split_note']}{imb_note}"
    )
    for msg in res.get("warnings", []):
        show_notice("warning", msg)

    if res["task"] == "Klasifikasi":
        _render_classification_results(res)
    else:
        _render_regression_results(res)

    st.markdown("##### Pratinjau Hasil Prediksi pada Data Uji")
    show_table(res["predictions_df"].head(30))

    c_act1, c_act2 = st.columns(2)
    with c_act1:
        nav_button("Buka Modul Hasil untuk Unduh CSV", key="sup_go_results", target_page=PAGE_RESULTS, stretch=True)
    with c_act2:
        if res.get("model") is not None:
            model_download_button(
                label="Unduh Model Terlatih .pkl",
                model_obj=res["model"],
                filename=model_filename(f"model_{res['task'].lower()}", res["algorithm"]),
                key="sup_download_model",
            )
