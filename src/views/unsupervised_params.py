"""Parameter controls and scaled matrix preview for Unsupervised Learning."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.impute import SimpleImputer

from src.model.unsupervised import scale_matrix
from src.model.unsupervised.algorithms import (
    AGGLOMERATIVE,
    DBSCAN_NAME,
    FCM,
    GMM,
    KMEANS,
    LOUVAIN,
    MEAN_SHIFT,
)


def preview_scaled_matrix(
    df: pd.DataFrame,
    feature_cols: list[str],
    scaling_method: str,
) -> np.ndarray | None:
    """Build quick scaled matrix for DBSCAN eps suggestion."""
    if not feature_cols:
        return None
    X = SimpleImputer(strategy="median").fit_transform(df[feature_cols].to_numpy(dtype=float))
    return scale_matrix(X, scaling_method)


def render_clustering_params(
    algo_name: str,
    n_rows: int,
    suggested_eps: float,
) -> dict[str, Any]:
    """Render basic parameter controls matching the selected clustering algorithm."""
    params: dict[str, Any] = {}
    max_k = max(2, min(12, n_rows - 1))
    default_k = min(3, max_k)
    p1, p2, p3 = st.columns(3)

    if algo_name == KMEANS:
        with p1:
            params["n_clusters"] = st.slider("Jumlah cluster (k)", 2, max_k, default_k, 1, key="uns_km_k")
        with p2:
            params["init"] = st.selectbox("Inisialisasi centroid", ["k-means++", "random"], key="uns_km_init")
        with p3:
            params["max_iter"] = st.slider("Iterasi maksimal", 50, 500, 300, 50, key="uns_km_iter")

    elif algo_name == AGGLOMERATIVE:
        with p1:
            params["n_clusters"] = st.slider("Jumlah cluster", 2, max_k, default_k, 1, key="uns_agg_k")
        with p2:
            params["linkage"] = st.selectbox("Metode linkage", ["ward", "complete", "average", "single"], key="uns_agg_link")

    elif algo_name == FCM:
        with p1:
            params["n_clusters"] = st.slider("Jumlah cluster (c)", 2, max_k, default_k, 1, key="uns_fcm_k")
        with p2:
            params["m"] = st.slider("Derajat fuzziness (m)", 1.2, 3.5, 2.0, 0.1, key="uns_fcm_m")
        with p3:
            params["max_iter"] = st.slider("Iterasi maksimal", 50, 300, 150, 25, key="uns_fcm_iter")

    elif algo_name == GMM:
        with p1:
            params["n_clusters"] = st.slider("Jumlah komponen Gaussian", 2, max_k, default_k, 1, key="uns_gmm_k")
        with p2:
            params["covariance_type"] = st.selectbox(
                "Tipe kovarians", ["full", "tied", "diag", "spherical"], key="uns_gmm_cov"
            )
        with p3:
            params["max_iter"] = st.slider("Iterasi EM maksimal", 50, 400, 200, 25, key="uns_gmm_iter")

    elif algo_name == DBSCAN_NAME:
        with p1:
            params["eps"] = st.number_input(
                "Radius ketetanggaan (eps)",
                min_value=0.01,
                max_value=50.0,
                value=float(suggested_eps),
                step=0.05,
                key=f"uns_db_eps_{suggested_eps}",
                help="Nilai awal diestimasi dari persentil ke-80 jarak k-NN.",
            )
        with p2:
            params["min_samples"] = st.slider("Minimal sampel inti (minPts)", 2, min(25, n_rows), 5, 1, key="uns_db_min")
        with p3:
            params["metric"] = st.selectbox("Metrik jarak", ["euclidean", "manhattan"], key="uns_db_met")

    elif algo_name == LOUVAIN:
        with p1:
            params["n_neighbors"] = st.slider(
                "Jumlah tetangga k-NN", 3, min(30, max(3, n_rows - 1)), min(10, max(3, n_rows - 1)), 1, key="uns_lv_knn"
            )
        with p2:
            params["resolution"] = st.slider("Resolusi komunitas", 0.3, 2.5, 1.0, 0.1, key="uns_lv_res")
        with p3:
            params["weight_mode"] = st.selectbox("Bobot edge graf", ["RBF", "Inverse Distance"], key="uns_lv_w")

    elif algo_name == MEAN_SHIFT:
        with p1:
            params["auto_bandwidth"] = st.checkbox("Estimasi bandwidth otomatis", value=True, key="uns_ms_auto")
        with p2:
            if params["auto_bandwidth"]:
                params["quantile"] = st.slider("Quantile estimasi bandwidth", 0.05, 0.6, 0.25, 0.05, key="uns_ms_q")
            else:
                params["bandwidth"] = st.number_input("Bandwidth manual", 0.1, 20.0, 1.5, 0.1, key="uns_ms_bw")
        with p3:
            params["bin_seeding"] = st.checkbox("Aktifkan bin seeding", value=False, key="uns_ms_bin")

    return params
