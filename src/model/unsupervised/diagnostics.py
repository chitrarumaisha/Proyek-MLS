"""Algorithm-specific diagnostic charts (FCM, GMM, DBSCAN, Elbow, Silhouette)."""

from __future__ import annotations

from typing import Any, Callable

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from src.ui.theme import PALETTE, apply_chart_theme

_HEIGHT = 370


def _histogram(values, name: str, title: str, x_title: str) -> go.Figure:
    fig = go.Figure(go.Histogram(x=values, nbinsx=20, marker_color=PALETTE["primary"], name=name))
    return apply_chart_theme(fig, title=title, x_title=x_title, y_title="Frekuensi Observasi", height=_HEIGHT)


def _plot_fcm(diag: dict[str, Any]) -> go.Figure:
    return _histogram(
        diag["max_membership"],
        name="Derajat Keanggotaan Maksimum",
        title="Distribusi Derajat Keanggotaan Maksimum (FCM)",
        x_title="Nilai Keanggotaan Maksimum (u_max)",
    )


def _plot_gmm(diag: dict[str, Any]) -> go.Figure:
    return _histogram(
        diag["max_prob"],
        name="Probabilitas Posterior Maksimum",
        title="Distribusi Probabilitas Posterior Maksimum (GMM - EM)",
        x_title="Probabilitas Maksimum",
    )


def _plot_dbscan(diag: dict[str, Any]) -> go.Figure:
    k_dist = diag["k_dist"]
    fig = go.Figure(
        go.Scatter(
            x=list(range(len(k_dist))),
            y=k_dist,
            mode="lines",
            name=f"Jarak {diag['k_eff']}-NN Terurut",
            line=dict(color=PALETTE["primary"], width=2.5),
        )
    )
    fig.add_hline(
        y=diag["eps"],
        line_dash="dash",
        line_color=PALETTE["accent"],
        line_width=2,
        annotation_text=f"eps = {diag['eps']}",
    )
    return apply_chart_theme(
        fig,
        title=f"Kurva Jarak {diag['k_eff']}-Nearest Neighbor untuk Evaluasi eps",
        x_title="Indeks Observasi Terurut",
        y_title="Jarak k-NN",
        height=_HEIGHT,
    )


def _plot_elbow(diag: dict[str, Any]) -> go.Figure:
    fig = go.Figure(
        go.Scatter(
            x=diag["ks"],
            y=diag["inertias"],
            mode="lines+markers",
            name="WCSS (Inertia)",
            line=dict(color=PALETTE["primary"], width=2.5),
            marker=dict(size=8),
        )
    )
    fig.add_vline(x=diag["chosen_k"], line_dash="dash", line_color=PALETTE["accent"], line_width=2)
    return apply_chart_theme(
        fig,
        title="Referensi Kurva Elbow K-Means (k = 2 hingga 8)",
        x_title="Jumlah Cluster (k)",
        y_title="WCSS (Inertia)",
        height=_HEIGHT,
    )


def _plot_silhouette(diag: dict[str, Any]) -> go.Figure:
    df_sil = pd.DataFrame(
        {"Cluster": [f"Cluster {int(l)}" for l in diag["labels"]], "Silhouette": diag["sil_samples"]}
    )
    mean_sil = df_sil.groupby("Cluster")["Silhouette"].mean().reset_index()
    fig = go.Figure(
        go.Bar(
            x=mean_sil["Cluster"],
            y=mean_sil["Silhouette"],
            marker_color=PALETTE["primary"],
            text=np.round(mean_sil["Silhouette"], 3),
            textposition="outside",
        )
    )
    fig.add_hline(y=diag["sil_avg"], line_dash="dash", line_color=PALETTE["accent"], line_width=2)
    return apply_chart_theme(
        fig,
        title="Rata-Rata Silhouette Score per Cluster",
        x_title="Cluster",
        y_title="Silhouette Score",
        height=_HEIGHT,
    )


_DIAGNOSTIC_PLOTTERS: dict[str, Callable[[dict[str, Any]], go.Figure]] = {
    "fcm": _plot_fcm,
    "gmm": _plot_gmm,
    "dbscan": _plot_dbscan,
    "elbow": _plot_elbow,
    "silhouette": _plot_silhouette,
}


def plot_algorithm_diagnostic(diag: dict[str, Any]) -> go.Figure | None:
    """Create the diagnostic chart matching diag['type'], or None if unavailable."""
    if not diag:
        return None
    plotter = _DIAGNOSTIC_PLOTTERS.get(diag.get("type"))
    return plotter(diag) if plotter else None
