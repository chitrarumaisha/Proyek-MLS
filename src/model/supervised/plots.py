"""Plotly charts for supervised model evaluation."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.ui.theme import CHART_COLORS, PALETTE, apply_chart_theme


def plot_confusion_matrix(cm: np.ndarray, labels: list[str]) -> go.Figure:
    """Create annotated confusion matrix heatmap."""
    fig = px.imshow(
        cm,
        x=labels,
        y=labels,
        text_auto=True,
        color_continuous_scale=[[0.0, "#F7F5F0"], [0.5, "#6096BA"], [1.0, "#124559"]],
        aspect="auto",
    )
    fig.update_traces(textfont=dict(size=14, family="IBM Plex Mono, monospace"))
    fig.update_coloraxes(showscale=False)
    return apply_chart_theme(
        fig,
        title="Confusion Matrix pada Data Uji",
        x_title="Kelas Prediksi",
        y_title="Kelas Aktual",
        height=400,
    )


def plot_roc_curve(roc_data: dict[str, Any]) -> go.Figure:
    """Create binary ROC curve figure."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=roc_data["fpr"],
            y=roc_data["tpr"],
            mode="lines",
            name=f"ROC (AUC = {roc_data['auc']:.3f})",
            line=dict(color=PALETTE["primary"], width=3),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[0, 1],
            y=[0, 1],
            mode="lines",
            name="Acuan Acak (0,50)",
            line=dict(color=PALETTE["ink_secondary"], width=1.5, dash="dash"),
        )
    )
    return apply_chart_theme(
        fig,
        title=f"Kurva ROC (Kelas Positif: {roc_data['pos_label']})",
        x_title="False Positive Rate (1 - Spesifisitas)",
        y_title="True Positive Rate (Sensitivitas)",
        height=400,
    )


def plot_actual_vs_predicted(y_true: np.ndarray, y_pred: np.ndarray) -> go.Figure:
    """Create scatter plot of actual vs predicted continuous target values."""
    min_val = float(min(np.min(y_true), np.min(y_pred)))
    max_val = float(max(np.max(y_true), np.max(y_pred)))

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=y_true,
            y=y_pred,
            mode="markers",
            name="Observasi Uji",
            marker=dict(color=PALETTE["primary"], size=8, opacity=0.78),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[min_val, max_val],
            y=[min_val, max_val],
            mode="lines",
            name="Garis Ideal (y = y_hat)",
            line=dict(color=PALETTE["accent"], width=2, dash="dash"),
        )
    )
    return apply_chart_theme(
        fig,
        title="Nilai Aktual vs Prediksi pada Data Uji",
        x_title="Nilai Aktual",
        y_title="Nilai Prediksi",
        height=410,
    )


def plot_residuals(y_pred: np.ndarray, residuals: np.ndarray) -> go.Figure:
    """Create residual vs predicted plot with zero reference line."""
    fig = go.Figure(
        go.Scatter(
            x=y_pred,
            y=residuals,
            mode="markers",
            name="Residual",
            marker=dict(color=CHART_COLORS[2], size=8, opacity=0.78),
        )
    )
    fig.add_hline(y=0.0, line_dash="dash", line_color=PALETTE["accent"], line_width=2)
    return apply_chart_theme(
        fig,
        title="Sebaran Residual terhadap Nilai Prediksi",
        x_title="Nilai Prediksi",
        y_title="Residual (Aktual - Prediksi)",
        height=410,
    )


def plot_feature_importance(fi_df: pd.DataFrame) -> go.Figure:
    """Create horizontal bar chart of top feature importances."""
    ordered = fi_df.sort_values("Kepentingan", ascending=True)
    fig = go.Figure(
        go.Bar(
            x=ordered["Kepentingan"],
            y=ordered["Fitur"],
            orientation="h",
            marker_color=PALETTE["primary"],
        )
    )
    return apply_chart_theme(
        fig,
        title="Peringkat Kontribusi Fitur Model (Maks. 15 Fitur)",
        x_title="Skor Kepentingan / Magnitudo Koefisien",
        y_title="Fitur",
        height=max(340, min(520, 28 * len(ordered) + 120)),
    )
