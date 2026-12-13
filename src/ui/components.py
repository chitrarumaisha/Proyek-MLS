"""Reusable Streamlit layout components and small display helpers."""

from __future__ import annotations

import html
import inspect
from typing import Any, Callable, Iterable

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.ui.css_base import BASE_CSS
from src.ui.css_widgets import WIDGET_CSS


def inject_styles() -> None:
    """Inject Google Fonts and the editorial-academic CSS."""
    st.html(f"<style>{BASE_CSS}{WIDGET_CSS}</style>")


def stretch_kwargs(widget_fn: Callable[..., Any]) -> dict[str, Any]:
    """Return width='stretch' on Streamlit >= 1.48 or use_container_width=True on older builds."""
    params = inspect.signature(widget_fn).parameters
    if "width" in params:
        return {"width": "stretch"}
    if "use_container_width" in params:
        return {"use_container_width": True}
    return {}


def show_chart(fig: go.Figure | None) -> None:
    """Render a Plotly figure at full container width (skips None)."""
    if fig is not None:
        st.plotly_chart(fig, theme=None, **stretch_kwargs(st.plotly_chart))


def show_table(df: pd.DataFrame, hide_index: bool = True) -> None:
    """Render a DataFrame at full container width."""
    st.dataframe(df, hide_index=hide_index, **stretch_kwargs(st.dataframe))


def fmt_metric(val: Any, decimals: int = 4) -> str:
    """Format metric values: None -> N/A, int with separators, float rounded."""
    if val is None:
        return "N/A"
    if isinstance(val, int):
        return f"{val:,}"
    if isinstance(val, float):
        return f"{val:.{decimals}f}"
    return str(val)


def navigate_to(page_name: str) -> None:
    """Schedule navigation safely before sidebar radio re-instantiation."""
    st.session_state["pending_page"] = page_name


def nav_button(
    label: str,
    key: str,
    target_page: str,
    primary: bool = False,
    stretch: bool = False,
) -> None:
    """Button that navigates to another page when clicked."""
    extra = stretch_kwargs(st.button) if stretch else {}
    st.button(
        label,
        key=key,
        type="primary" if primary else "secondary",
        on_click=navigate_to,
        args=(target_page,),
        **extra,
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
    cards = [
        f'<div class="metric-box">'
        f'<div class="metric-label">{html.escape(label)}</div>'
        f'<div class="metric-value">{html.escape(value)}</div>'
        f'<div class="metric-note">{html.escape(note)}</div>'
        f"</div>"
        for label, value, note in items
    ]
    st.html(f'<div class="metric-strip">{"".join(cards)}</div>')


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
    nav_button(cta_label, key=key, target_page=target_page, primary=True)


def add_history(entry: dict[str, str]) -> None:
    """Append one experiment summary row to the session history."""
    history = st.session_state.get("experiment_history", [])
    history.append(entry)
    st.session_state["experiment_history"] = history


def model_download_button(label: str, model_obj: Any, filename: str, key: str) -> None:
    """Render a download button for a serialized pickle model."""
    from src.model import serialize_model

    st.download_button(
        label=label,
        data=serialize_model(model_obj),
        file_name=filename,
        mime="application/octet-stream",
        key=key,
        **stretch_kwargs(st.download_button),
    )
