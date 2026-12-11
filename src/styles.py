"""Editorial-academic styling, layout helpers, and Plotly theme for StatML Studio."""

from __future__ import annotations

import html
import inspect
from typing import Any, Callable, Iterable

import plotly.graph_objects as go
import streamlit as st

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


def inject_styles() -> None:
    """Inject Google Fonts and responsive editorial-academic CSS via st.html."""
    st.html(
        """
        <style>
        @import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600;6..72,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap");

        :root {
            --bg-paper: #F7F5F0;
            --surface: #FFFFFF;
            --sidebar-bg: #EFECE4;
            --border-subtle: #C9CFD8;
            --border-strong: #64707D;
            --ink-primary: #1A1D21;
            --ink-secondary: #4A515B;
            --primary: #124559;
            --primary-soft: #E6F0F4;
            --accent: #B54708;
            --accent-hover: #9A3412;
        }

        html, body, .stApp {
            background-color: var(--bg-paper);
            color: var(--ink-primary);
            font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            overflow-x: hidden;
        }

        [data-testid="stAppViewContainer"] {
            background-color: var(--bg-paper);
            overflow-x: hidden;
        }

        .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
            padding-left: 2rem;
            padding-right: 2rem;
        }

        [data-testid="stSidebar"] {
            background-color: var(--sidebar-bg);
            border-right: 1px solid var(--border-subtle);
        }

        [data-testid="stSidebar"] .block-container {
            padding-top: 1.5rem;
            padding-left: 1.1rem;
            padding-right: 1.1rem;
        }

        h1, h2, .editorial-h1, .editorial-h2 {
            font-family: "Newsreader", Georgia, serif;
            color: var(--ink-primary);
            letter-spacing: -0.015em;
        }

        h3, h4, p, li, label, span, div {
            font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        code, pre, .mono-val {
            font-family: "IBM Plex Mono", Consolas, monospace;
            font-variant-numeric: tabular-nums;
        }

        .page-header {
            border-top: 2px solid var(--primary);
            padding-top: 1rem;
            margin-bottom: 1.5rem;
        }

        .page-index {
            font-family: "IBM Plex Mono", Consolas, monospace;
            font-size: 0.82rem;
            font-weight: 600;
            color: var(--primary);
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }

        .page-title {
            font-family: "Newsreader", Georgia, serif;
            font-size: clamp(1.65rem, 2.6vw, 2.35rem);
            font-weight: 600;
            line-height: 1.18;
            color: var(--ink-primary);
            margin: 0 0 0.45rem 0;
        }

        .page-subtitle {
            font-size: 1rem;
            line-height: 1.55;
            color: var(--ink-secondary);
            max-width: 72ch;
            margin: 0;
        }

        .section-rule {
            border-top: 2px solid var(--primary);
            padding-top: 0.75rem;
            margin-top: 1.5rem;
            margin-bottom: 0.9rem;
        }

        .section-title {
            font-family: "Newsreader", Georgia, serif;
            font-size: clamp(1.2rem, 1.8vw, 1.5rem);
            font-weight: 600;
            color: var(--ink-primary);
            margin: 0;
        }

        .paper-card {
            background-color: var(--surface);
            border: 1px solid var(--border-subtle);
            border-radius: 6px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 1rem;
        }

        .paper-card h4 {
            font-size: 1rem;
            font-weight: 700;
            color: var(--ink-primary);
            margin: 0 0 0.4rem 0;
        }

        .paper-card p {
            font-size: 0.93rem;
            line-height: 1.55;
            color: var(--ink-secondary);
            margin: 0;
        }

        .metric-strip {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
            gap: 0.85rem;
            margin-bottom: 1.25rem;
        }

        .metric-box {
            background-color: var(--surface);
            border: 1px solid var(--border-subtle);
            border-top: 2px solid var(--primary);
            border-radius: 6px;
            padding: 0.85rem 1rem;
        }

        .metric-label {
            font-size: 0.78rem;
            font-weight: 600;
            color: var(--ink-secondary);
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 0.3rem;
        }

        .metric-value {
            font-family: "IBM Plex Mono", Consolas, monospace;
            font-variant-numeric: tabular-nums;
            font-size: 1.38rem;
            font-weight: 600;
            color: var(--ink-primary);
            line-height: 1.2;
        }

        .metric-note {
            font-size: 0.8rem;
            color: var(--ink-secondary);
            margin-top: 0.25rem;
        }

        .empty-state-box {
            background-color: var(--surface);
            border: 1px solid var(--border-strong);
            border-left: 4px solid var(--accent);
            border-radius: 6px;
            padding: 1.25rem 1.35rem;
            margin: 1rem 0 1.25rem 0;
        }

        .empty-state-title {
            font-family: "Newsreader", Georgia, serif;
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--ink-primary);
            margin: 0 0 0.35rem 0;
        }

        .empty-state-body {
            font-size: 0.95rem;
            color: var(--ink-secondary);
            line-height: 1.55;
            margin: 0;
        }

        .sidebar-brand {
            border-bottom: 2px solid var(--primary);
            padding-bottom: 0.75rem;
            margin-bottom: 1rem;
        }

        .sidebar-brand-title {
            font-family: "Newsreader", Georgia, serif;
            font-size: 1.4rem;
            font-weight: 700;
            color: var(--ink-primary);
            margin: 0;
            line-height: 1.15;
        }

        .sidebar-brand-meta {
            font-size: 0.82rem;
            color: var(--ink-secondary);
            margin-top: 0.2rem;
        }

        .sidebar-status {
            background-color: var(--surface);
            border: 1px solid var(--border-subtle);
            border-radius: 6px;
            padding: 0.75rem 0.85rem;
            margin-top: 1rem;
            font-size: 0.84rem;
            line-height: 1.45;
            color: var(--ink-primary);
        }

        .sidebar-status-title {
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--primary);
            margin-bottom: 0.4rem;
        }

        /* Sidebar radio navigation styled as clean active state markers */
        [data-testid="stSidebar"] div[role="radiogroup"] > label {
            background-color: transparent;
            border: 1px solid transparent;
            border-radius: 6px;
            padding: 0.55rem 0.75rem;
            margin-bottom: 0.25rem;
            min-height: 44px;
            display: flex;
            align-items: center;
            cursor: pointer;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background-color: rgba(18, 69, 89, 0.08);
            border-color: var(--border-subtle);
        }

        [data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
            background-color: var(--primary-soft);
            border-color: var(--primary);
            border-left: 4px solid var(--primary);
            font-weight: 600;
        }

        /* Buttons: accessible touch targets, cursor, and high-contrast Burnt Ochre primary CTA */
        .stButton > button,
        .stDownloadButton > button {
            min-height: 44px !important;
            border-radius: 6px !important;
            font-weight: 600 !important;
            cursor: pointer !important;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }

        .stButton > button[kind="primary"] {
            background-color: var(--accent) !important;
            border: 1px solid var(--accent) !important;
            color: #FFFFFF !important;
        }

        .stButton > button[kind="primary"]:hover {
            background-color: var(--accent-hover) !important;
            border-color: var(--accent-hover) !important;
        }

        .stButton > button[kind="secondary"],
        .stDownloadButton > button {
            background-color: var(--surface) !important;
            border: 1px solid var(--primary) !important;
            color: var(--primary) !important;
        }

        .stButton > button[kind="secondary"]:hover,
        .stDownloadButton > button:hover {
            background-color: var(--primary-soft) !important;
        }

        .stButton > button:disabled,
        .stDownloadButton > button:disabled {
            cursor: not-allowed !important;
            opacity: 0.55 !important;
        }

        a[href], summary, select, input[type="checkbox"], input[type="radio"] {
            cursor: pointer;
        }

        *:focus-visible {
            outline: 2px solid var(--accent) !important;
            outline-offset: 2px !important;
        }

        /* Form input borders >= 3:1 against white/paper background */
        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        [data-testid="stFileUploaderDropzone"] {
            border-color: var(--border-strong) !important;
            border-radius: 6px !important;
        }

        /* Clean HTML tables inside editorial sections */
        .editorial-table {
            width: 100%;
            border-collapse: collapse;
            background-color: var(--surface);
            border: 1px solid var(--border-subtle);
            font-size: 0.92rem;
            margin-bottom: 1rem;
        }

        .editorial-table th {
            background-color: var(--primary-soft);
            color: var(--ink-primary);
            font-weight: 700;
            text-align: left;
            padding: 0.65rem 0.85rem;
            border-bottom: 2px solid var(--primary);
        }

        .editorial-table td {
            padding: 0.6rem 0.85rem;
            border-bottom: 1px solid var(--border-subtle);
            color: var(--ink-primary);
            vertical-align: top;
        }

        .table-scroll-wrap {
            width: 100%;
            overflow-x: auto;
        }

        @media (max-width: 960px) {
            .block-container {
                padding-left: 1.25rem;
                padding-right: 1.25rem;
                padding-top: 1.35rem;
            }
            .metric-strip {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }

        @media (max-width: 640px) {
            .block-container {
                padding-left: 0.9rem;
                padding-right: 0.9rem;
                padding-top: 1rem;
            }
            .metric-strip {
                grid-template-columns: 1fr;
            }
            .paper-card {
                padding: 0.95rem 1rem;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                transition: none !important;
                animation: none !important;
            }
        }

        [data-testid="stSidebar"] div[role="radiogroup"] label p {
            color: #1A1D21 !important;
            font-weight: 500 !important;
        }

        [data-testid="stSidebar"] p, 
        [data-testid="stSidebar"] span, 
        [data-testid="stSidebar"] label {
            color: #1A1D21 !important;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] [data-checked="true"] p {
            color: #124559 !important; /* Menggunakan warna primary */
            font-weight: 700 !important;
        }
        </style>
        """
    )


def render_page_header(index_label: str, title: str, subtitle: str) -> None:
    """Render editorial top-ruled page header."""
    st.html(
        f"""
        <div class="page-header">
            <div class="page-index">{html.escape(index_label)}</div>
            <h1 class="page-title">{html.escape(title)}</h1>
            <p class="page-subtitle">{html.escape(subtitle)}</p>
        </div>
        """
    )


def render_section_header(title: str) -> None:
    """Render top-ruled section title."""
    st.html(
        f"""
        <div class="section-rule">
            <h2 class="section-title">{html.escape(title)}</h2>
        </div>
        """
    )


def render_metric_strip(items: Iterable[tuple[str, str, str]]) -> None:
    """Render responsive metric strip using real computed figures."""
    cards = []
    for label, value, note in items:
        cards.append(
            f'<div class="metric-box">'
            f'<div class="metric-label">{html.escape(label)}</div>'
            f'<div class="metric-value">{html.escape(value)}</div>'
            f'<div class="metric-note">{html.escape(note)}</div>'
            f"</div>"
        )
    st.html(f'<div class="metric-strip">{"".join(cards)}</div>')


def navigate_to(page_name: str) -> None:
    """Schedule navigation safely before sidebar radio re-instantiation."""
    st.session_state["pending_page"] = page_name


def render_empty_state(
    title: str,
    body: str,
    cta_label: str,
    target_page: str,
    key: str,
) -> None:
    """Render informative empty state with actionable navigation."""
    st.html(
        f"""
        <div class="empty-state-box">
            <div class="empty-state-title">{html.escape(title)}</div>
            <p class="empty-state-body">{html.escape(body)}</p>
        </div>
        """
    )
    st.button(
        cta_label,
        key=key,
        type="primary",
        on_click=navigate_to,
        args=(target_page,),
    )


def stretch_kwargs(widget_fn: Callable[..., Any]) -> dict[str, Any]:
    """Return width='stretch' on Streamlit >= 1.48 or use_container_width=True on older builds."""
    params = inspect.signature(widget_fn).parameters
    if "width" in params:
        return {"width": "stretch"}
    if "use_container_width" in params:
        return {"use_container_width": True}
    return {}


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
    fig.update_xaxes(
        title_text=x_title,
        automargin=True,
        showgrid=True,
        gridcolor="#E5E7EB",
        linecolor=PALETTE["border_strong"],
        tickfont=dict(color=PALETTE["ink_secondary"]),
        title_font=dict(color=PALETTE["ink"]),
    )
    fig.update_yaxes(
        title_text=y_title,
        automargin=True,
        showgrid=True,
        gridcolor="#E5E7EB",
        linecolor=PALETTE["border_strong"],
        tickfont=dict(color=PALETTE["ink_secondary"]),
        title_font=dict(color=PALETTE["ink"]),
    )
    return fig
