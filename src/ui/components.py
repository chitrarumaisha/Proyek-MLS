"""Reusable Streamlit layout components and small display helpers."""

from __future__ import annotations

import base64
import html
import inspect
import os
from typing import Any, Callable, Iterable

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.ui.css_base import BASE_CSS
from src.ui.css_widgets import WIDGET_CSS


_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_PAGE_ICONS = {
    "Beranda": "bi-house-door",
    "Unggah Data": "bi-cloud-upload",
    "Supervised Learning": "bi-cpu",
    "Unsupervised Learning": "bi-diagram-3",
    "Hasil dan Unduh": "bi-file-earmark-arrow-down",
}


def load_uny_logo_data_uri() -> str:
    """Return base64 data URI for assets/Logo_UNY.png, or empty string if missing."""
    logo_path = os.path.join(_PROJECT_ROOT, "assets", "Logo_UNY.png")
    if not os.path.exists(logo_path):
        return ""
    with open(logo_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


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


_NOTICE_ICONS = {
    "success": "bi-check-circle-fill",
    "info": "bi-info-circle-fill",
    "warning": "bi-exclamation-triangle-fill",
    "error": "bi-x-circle-fill",
}


def show_notice(kind: str, message: str) -> None:
    """Render a crisp Bento status banner with a Bootstrap Icon."""
    icon = _NOTICE_ICONS.get(kind, "bi-info-circle-fill")
    st.html(
        f'<div class="status-banner status-{html.escape(kind)}">'
        f'<i class="bi {icon} status-icon"></i>'
        f"<span>{html.escape(message)}</span>"
        f"</div>"
    )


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


def render_topbar(active_page: str) -> None:
    """Render top Bento bar with Bootstrap Icon context indicator and Tim E UNY badge."""
    icon = _PAGE_ICONS.get(active_page, "bi-grid")
    st.html(
        f"""
        <div class="topbar-bento">
            <div class="topbar-search"><i class="bi {icon} icon-lead"></i>StatML Studio / {html.escape(active_page)}</div>
            <div class="topbar-profile">
                <span class="topbar-avatar">TE</span>
                <span>Tim E UNY</span>
            </div>
        </div>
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


def render_section_header(title: str, icon: str | None = None) -> None:
    """Render section title with an optional leading Bootstrap Icon."""
    icon_html = f'<i class="bi {icon} icon-lead"></i>' if icon else ""
    st.html(
        f"""
        <div class="section-rule">
            <h2 class="section-title">{icon_html}{html.escape(title)}</h2>
        </div>
        """
    )


def render_metric_strip(items: Iterable[tuple[str, ...]]) -> None:
    """Render responsive Bento KPI strip (3-tuples or 4-tuples with Bootstrap icon)."""
    cards = []
    for item in items:
        label, value, note = item[0], item[1], item[2]
        icon = item[3] if len(item) > 3 else None
        if icon:
            head_html = (
                f'<div class="metric-head">'
                f'<div class="metric-label" style="margin-bottom:0">{html.escape(label)}</div>'
                f'<span class="metric-icon"><i class="bi {icon}"></i></span>'
                f"</div>"
            )
        else:
            head_html = f'<div class="metric-label">{html.escape(label)}</div>'
        cards.append(
            f'<div class="metric-box">'
            f"{head_html}"
            f'<div class="metric-value">{html.escape(value)}</div>'
            f'<div class="metric-note">{html.escape(note)}</div>'
            f"</div>"
        )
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
            <div class="empty-state-title"><i class="bi bi-info-circle icon-lead"></i>{html.escape(title)}</div>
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
