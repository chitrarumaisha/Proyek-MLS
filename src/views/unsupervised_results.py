"""Result rendering for Unsupervised Learning evaluation."""

from __future__ import annotations

from typing import Any

import streamlit as st

from src.model import model_filename
from src.ui.components import (
    fmt_metric,
    model_download_button,
    nav_button,
    render_metric_strip,
    render_section_header,
    show_chart,
    show_table,
)
from src.model.unsupervised import (
    plot_algorithm_diagnostic,
    plot_cluster_profile_heatmap,
    plot_cluster_scatter_2d,
    plot_cluster_sizes,
)
from src.views.options import PAGE_RESULTS


def render_unsupervised_results(res: dict[str, Any]) -> None:
    """Render clustering metrics, 2D projection, profile heatmap, and membership table."""
    render_section_header(f"Hasil Clustering: {res['algorithm']}")
    st.caption(
        f"Observasi dianalisis: {res['n_samples']:,} | Scaling: {res['scaling_method']} | "
        f"{res['metric_note']}"
    )

    m = res["metrics"]
    render_metric_strip(
        [
            ("Jumlah Cluster", fmt_metric(m["Jumlah Cluster"]), "Cluster valid terbentuk"),
            ("Silhouette Score", fmt_metric(m["Silhouette Score"]), "Rentang -1 hingga 1 (lebih tinggi lebih baik)"),
            ("Davies-Bouldin Index", fmt_metric(m["Davies-Bouldin Index"]), "Lebih rendah lebih terpisah"),
            ("Calinski-Harabasz", fmt_metric(m["Calinski-Harabasz Index"]), "Lebih tinggi lebih padat"),
        ]
    )

    if res["algo_metrics"]:
        extra_items = [
            (k, fmt_metric(v), "Metrik spesifik algoritma")
            for k, v in res["algo_metrics"].items()
        ]
        render_metric_strip(extra_items)

    c1, c2 = st.columns([1.3, 1.0], gap="large")
    with c1:
        show_chart(plot_cluster_scatter_2d(res["coords_2d"], res["labels"], res["axis_labels"], res["centers_2d"]))
    with c2:
        show_chart(plot_cluster_sizes(res["labels"]))

    c3, c4 = st.columns([1.15, 1.0], gap="large")
    with c3:
        show_chart(plot_cluster_profile_heatmap(res["profile_df"], res["feature_cols"]))
    with c4:
        show_chart(plot_algorithm_diagnostic(res["diagnostic_data"]))

    st.markdown("##### Profil Rata-Rata Fitur per Cluster")
    show_table(res["profile_df"])

    st.markdown("##### Pratinjau Keanggotaan Cluster per Observasi")
    show_table(res["result_df"].head(30))

    c_act1, c_act2 = st.columns(2)
    with c_act1:
        nav_button("Buka Modul Hasil untuk Unduh CSV", key="uns_go_results", target_page=PAGE_RESULTS, stretch=True)
    with c_act2:
        if res.get("model_bundle") is not None:
            model_download_button(
                label="Unduh Model Clustering (.pkl)",
                model_obj=res["model_bundle"],
                filename=model_filename("model_clustering", res["algorithm"]),
                key="uns_download_model",
            )
