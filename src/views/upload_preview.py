"""Active dataset overview: metric strip, preview, variable summary, and statistics."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.data import build_categorical_summary, build_column_summary
from src.ui.components import render_metric_strip, render_section_header, show_chart, show_notice, show_table
from src.ui.theme import PALETTE, apply_chart_theme


def _render_metrics(df: pd.DataFrame, meta: dict) -> None:
    n_num = len(meta.get("numeric_cols", []))
    n_cat = len(meta.get("categorical_cols", []))
    render_metric_strip(
        [
            ("Jumlah Observasi", f"{meta.get('rows', len(df)):,}", "Maks. 5.000 baris"),
            ("Jumlah Variabel", f"{meta.get('cols', df.shape[1])}", "Maks. 30 variabel"),
            (
                "Total Missing Values",
                f"{meta.get('missing_total', 0):,}",
                f"{meta.get('missing_pct', 0.0):.2f}% dari seluruh sel",
            ),
            (
                "Komposisi Variabel",
                f"{n_num} Num / {n_cat} Kat",
                f"Delimiter: '{meta.get('delimiter', ',')}'",
            ),
        ]
    )


def _plot_missing(missing_df: pd.DataFrame) -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=missing_df["Variabel"],
            y=missing_df["Missing Value"],
            marker_color=PALETTE["accent"],
            text=missing_df["Missing Value"],
            textposition="outside",
        )
    )
    return apply_chart_theme(
        fig,
        title="Distribusi Missing Values per Variabel",
        x_title="Variabel",
        y_title="Jumlah Missing Value",
        height=340,
    )


def _render_variables_tab(df: pd.DataFrame) -> None:
    summary_df = build_column_summary(df)
    show_table(summary_df)
    missing_df = summary_df[summary_df["Missing Value"] > 0]
    if missing_df.empty:
        show_notice("info", "Tidak ditemukan missing value pada dataset ini.")
    else:
        show_chart(_plot_missing(missing_df))


def _render_stats_tab(df: pd.DataFrame, meta: dict) -> None:
    num_cols = meta.get("numeric_cols", [])
    cat_cols = meta.get("categorical_cols", [])
    if num_cols:
        st.markdown("##### Statistik Deskriptif Variabel Numerik")
        show_table(df[num_cols].describe().T.round(4), hide_index=False)
    if cat_cols:
        st.markdown("##### Ringkasan Variabel Kategorik")
        show_table(build_categorical_summary(df, cat_cols))


def render_dataset_overview(df: pd.DataFrame, meta: dict) -> None:
    """Render summary metrics and the preview / variables / statistics tabs."""
    render_section_header(f"Ringkasan Dataset Aktif: {meta.get('filename', 'Dataset')}")
    _render_metrics(df, meta)

    tab_preview, tab_vars, tab_stats = st.tabs(
        ["Pratinjau Dataset", "Ringkasan Variabel dan Missing Values", "Statistik Deskriptif"]
    )
    with tab_preview:
        n_preview = st.slider(
            "Jumlah baris ditampilkan",
            min_value=5,
            max_value=min(100, len(df)),
            value=min(20, len(df)),
            key="preview_rows_slider",
        )
        show_table(df.head(n_preview), hide_index=False)
    with tab_vars:
        _render_variables_tab(df)
    with tab_stats:
        _render_stats_tab(df, meta)
