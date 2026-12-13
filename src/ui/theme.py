"""Color palette and shared Plotly chart theme."""

from __future__ import annotations

import plotly.graph_objects as go

PALETTE = {
    "bg": "#F7F5F0",
    "surface": "#FFFFFF",
    "sidebar": "#EFECE4",
    "border": "#C9CFD8",
    "border_strong": "#64707D",
    "ink": "#1A1D21",
    "ink_secondary": "#4A515B",
    "primary": "#124559",
    "primary_soft": "#E6F0F4",
    "accent": "#B54708",
    "accent_hover": "#9A3412",
    "accent_active": "#7C2D12",
}

CHART_COLORS = [
    "#124559",
    "#B54708",
    "#2E7D6B",
    "#6D28D9",
    "#B45309",
    "#1D4ED8",
    "#0F766E",
    "#9F1239",
]

NOISE_COLOR = "#7A8490"


def _axis_style(title: str) -> dict:
    return dict(
        title_text=title,
        automargin=True,
        showgrid=True,
        gridcolor="#E5E7EB",
        linecolor=PALETTE["border_strong"],
        tickfont=dict(color=PALETTE["ink_secondary"]),
        title_font=dict(color=PALETTE["ink"]),
    )


def apply_chart_theme(
    fig: go.Figure,
    title: str,
    x_title: str = "",
    y_title: str = "",
    height: int = 430,
) -> go.Figure:
    """Apply consistent paper-and-ink Plotly styling with accessible contrast."""
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(family="Newsreader, Georgia, serif", size=18, color=PALETTE["ink"]),
            x=0.02,
            xanchor="left",
        ),
        paper_bgcolor=PALETTE["surface"],
        plot_bgcolor=PALETTE["surface"],
        font=dict(family="Plus Jakarta Sans, sans-serif", size=12, color=PALETTE["ink"]),
        colorway=CHART_COLORS,
        height=height,
        margin=dict(l=56, r=28, t=58, b=52),
        legend=dict(
            bgcolor="rgba(255,255,255,0.9)",
            bordercolor=PALETTE["border"],
            borderwidth=1,
            font=dict(size=11, color=PALETTE["ink"]),
        ),
    )
    fig.update_xaxes(**_axis_style(x_title))
    fig.update_yaxes(**_axis_style(y_title))
    return fig
