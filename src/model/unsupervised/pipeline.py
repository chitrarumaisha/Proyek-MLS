"""End-to-end clustering analysis: prepare features, fit, evaluate, project, profile."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA

from src.model.transforms import (
    build_numeric_imputer,
    build_numeric_transformer,
    validate_numeric_transform,
)
from src.model.unsupervised.metrics import compute_internal_metrics, scale_matrix
from src.model.unsupervised.models import fit_clustering


def cluster_name(label: int) -> str:
    return "Noise (-1)" if int(label) == -1 else f"Cluster {int(label)}"


def _prepare_features(df: pd.DataFrame, feature_cols: list[str], impute_strategy: str):
    """Validate numeric features and impute or drop missing rows."""
    if not feature_cols:
        raise ValueError("Pilih minimal satu fitur numerik untuk analisis clustering.")
    non_numeric = [c for c in feature_cols if not pd.api.types.is_numeric_dtype(df[c])]
    if non_numeric:
        raise ValueError(
            "Algoritma clustering membutuhkan fitur numerik. "
            f"Kolom non-numerik terdeteksi: {', '.join(non_numeric)}."
        )

    work_df = df.copy()
    feat_df = work_df[feature_cols]
    if impute_strategy == "hapus_baris":
        valid_mask = feat_df.notna().all(axis=1)
        work_df = work_df.loc[valid_mask].reset_index(drop=True)
        return work_df, work_df[feature_cols].to_numpy(dtype=float), int((~valid_mask).sum())

    X_raw = build_numeric_imputer(impute_strategy).fit_transform(feat_df.to_numpy(dtype=float))
    return work_df, X_raw, 0


def _project_2d(X_scaled, centers, feature_cols, random_state):
    """Return (coords_2d, centers_2d, axis_labels) for visualization."""
    n_samples, n_features = X_scaled.shape
    if n_features == 1:
        rng = np.random.default_rng(int(random_state))
        coords = np.column_stack([X_scaled[:, 0], rng.normal(0.0, 0.08, size=n_samples)])
        c2d = None if centers is None else np.column_stack([centers[:, 0], np.zeros(len(centers))])
        return coords, c2d, (f"{feature_cols[0]} (Terskala)", "Jitter Visual")
    if n_features == 2:
        c2d = None if centers is None else centers.copy()
        return X_scaled.copy(), c2d, (feature_cols[0], feature_cols[1])

    pca = PCA(n_components=2, random_state=int(random_state))
    coords = pca.fit_transform(X_scaled)
    var = pca.explained_variance_ratio_ * 100.0
    labels = (f"PC1 ({var[0]:.1f}% variansi)", f"PC2 ({var[1]:.1f}% variansi)")
    c2d = None if centers is None else pca.transform(centers)
    return coords, c2d, labels


def _build_profile(work_df: pd.DataFrame, feature_cols: list[str], cluster_col: pd.Series) -> pd.DataFrame:
    """Per-cluster means on the original feature scale, with counts and proportions."""
    src = work_df[feature_cols].copy()
    src["Cluster"] = cluster_col
    counts = src["Cluster"].value_counts()
    profile_df = src.groupby("Cluster")[feature_cols].mean().round(4).reset_index()
    profile_df.insert(1, "Jumlah", profile_df["Cluster"].map(counts))
    profile_df.insert(2, "Proporsi (%)", (profile_df["Jumlah"] / len(src) * 100.0).round(2))
    return profile_df


def run_unsupervised_analysis(
    df: pd.DataFrame,
    feature_cols: list[str],
    algo_name: str,
    params: dict[str, Any],
    impute_strategy: str = "median",
    scaling_method: str = "StandardScaler",
    random_state: int = 42,
    transform_method: str = "none",
) -> dict[str, Any]:
    """Run clustering pipeline, internal evaluation, 2D projection, and profile tables."""
    work_df, X_raw, dropped_na = _prepare_features(df, feature_cols, impute_strategy)
    n_samples = X_raw.shape[0]
    if n_samples < 6:
        raise ValueError(
            f"Observasi valid terlalu sedikit ({n_samples} baris). "
            "Minimal diperlukan 6 baris untuk clustering."
        )

    tx = build_numeric_transformer(transform_method)
    if tx is not None:
        validate_numeric_transform(X_raw, transform_method)
        X_proc = tx.fit_transform(X_raw)
    else:
        X_proc = X_raw

    X_scaled = scale_matrix(X_proc, scaling_method)
    fit = fit_clustering(algo_name, X_scaled, params, random_state)
    labels = fit.labels

    sil, dbi, chi, sil_samples, metric_note = compute_internal_metrics(X_scaled, labels)
    diagnostic = fit.diagnostic
    if not diagnostic and sil_samples is not None:
        diagnostic = {
            "type": "silhouette",
            "sil_samples": sil_samples,
            "labels": labels[labels != -1],
            "sil_avg": sil,
        }

    coords_2d, centers_2d, axis_labels = _project_2d(X_scaled, fit.centers, feature_cols, random_state)

    result_df = work_df.copy()
    result_df["Cluster"] = [cluster_name(lbl) for lbl in labels]
    for cname, col_vals in fit.extra_cols.items():
        result_df[cname] = col_vals

    n_valid = int(len([c for c in np.unique(labels) if c != -1]))
    return {
        "algorithm": algo_name,
        "feature_cols": list(feature_cols),
        "params": dict(params),
        "impute_strategy": impute_strategy,
        "transform_method": transform_method,
        "scaling_method": scaling_method,
        "n_samples": int(n_samples),
        "dropped_na": int(dropped_na),
        "n_clusters_found": n_valid,
        "metrics": {
            "Jumlah Cluster": n_valid,
            "Silhouette Score": sil,
            "Davies-Bouldin Index": dbi,
            "Calinski-Harabasz Index": chi,
        },
        "algo_metrics": fit.algo_metrics,
        "metric_note": metric_note,
        "labels": labels,
        "coords_2d": coords_2d,
        "centers_2d": centers_2d,
        "axis_labels": axis_labels,
        "profile_df": _build_profile(work_df, feature_cols, result_df["Cluster"]),
        "result_df": result_df,
        "diagnostic_data": diagnostic,
        "model_bundle": {
            "algorithm": algo_name,
            "feature_cols": list(feature_cols),
            "scaling_method": scaling_method,
            "model": fit.model,
        },
    }
