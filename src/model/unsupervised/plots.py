"""Plotly charts for cluster membership, sizes, and profiles."""

from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.ui.theme import CHART_COLORS, NOISE_COLOR, PALETTE, apply_chart_theme
from src.model.unsupervised.pipeline import cluster_name


def plot_cluster_scatter_2d(
    coords_2d: np.ndarray,
    labels: np.ndarray,
    axis_labels: tuple[str, str],
    centers_2d: np.ndarray | None = None,
) -> go.Figure:
    """Create 2D cluster scatter plot with optional centroids and noise styling."""
    fig = go.Figure()
    color_idx = 0
    for lbl in sorted(np.unique(labels).tolist()):
        mask = labels == lbl
        if int(lbl) == -1:
            color, symbol = NOISE_COLOR, "x"
        else:
            color, symbol = CHART_COLORS[color_idx % len(CHART_COLORS)], "circle"
            color_idx += 1
        fig.add_trace(
            go.Scatter(
                x=coords_2d[mask, 0],
                y=coords_2d[mask, 1],
                mode="markers",
                name=f"{cluster_name(lbl)} (n={int(np.sum(mask))})",
                marker=dict(color=color, size=8, opacity=0.82, symbol=symbol),
            )
        )

    if centers_2d is not None and len(centers_2d) > 0:
        fig.add_trace(
            go.Scatter(
                x=centers_2d[:, 0],
                y=centers_2d[:, 1],
                mode="markers",
                name="Pusat Cluster",
                marker=dict(
                    color="#FFFFFF",
                    size=13,
                    symbol="diamond",
                    line=dict(color=PALETTE["ink"], width=2),
                ),
            )
        )

    return apply_chart_theme(
        fig,
        title="Visualisasi Keanggotaan Cluster (Proyeksi 2D)",
        x_title=axis_labels[0],
        y_title=axis_labels[1],
        height=440,
    )


def plot_cluster_sizes(labels: np.ndarray) -> go.Figure:
    """Create bar chart showing observation counts per cluster."""
    counts = pd.Series([cluster_name(lbl) for lbl in labels]).value_counts().sort_index()
    colors = [
        NOISE_COLOR if name == "Noise (-1)" else CHART_COLORS[i % len(CHART_COLORS)]
        for i, name in enumerate(counts.index)
    ]
    fig = go.Figure(
        go.Bar(
            x=counts.index.tolist(),
            y=counts.values.tolist(),
            marker_color=colors,
            text=counts.values.tolist(),
            textposition="outside",
        )
    )
    return apply_chart_theme(
        fig,
        title="Distribusi Jumlah Observasi Tiap Cluster",
        x_title="Cluster",
        y_title="Jumlah Observasi",
        height=390,
    )


def plot_cluster_profile_heatmap(profile_df: pd.DataFrame, feature_cols: list[str]) -> go.Figure:
    """Plot standardized (z-score) cluster centroid profile heatmap for interpretation."""
    mat = profile_df[feature_cols].to_numpy(dtype=float)
    if len(mat) > 1:
        col_std = np.std(mat, axis=0)
        col_std = np.where(col_std < 1e-9, 1.0, col_std)
        z_mat = np.round((mat - np.mean(mat, axis=0)) / col_std, 2)
    else:
        z_mat = np.zeros_like(mat)

    fig = px.imshow(
        z_mat,
        x=feature_cols,
        y=profile_df["Cluster"].tolist(),
        text_auto=True,
        color_continuous_scale=[[0.0, "#B54708"], [0.5, "#F7F5F0"], [1.0, "#124559"]],
        zmin=-2.0,
        zmax=2.0,
        aspect="auto",
    )
    return apply_chart_theme(
        fig,
        title="Profil Rata-Rata Fitur Tiap Cluster (Skor Relatif Z-Score)",
        x_title="Variabel Fitur",
        y_title="Cluster",
        height=380,
    )
