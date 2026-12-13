"""Upload Data page (02 Unggah Data): CSV upload and sample dataset loader."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data import SAMPLE_DATASETS, load_csv_bytes, load_sample_dataset
from src.ui.components import nav_button, render_empty_state, render_page_header, render_section_header, stretch_kwargs
from src.views.options import PAGE_HOME, PAGE_SUPERVISED, PAGE_UNSUPERVISED
from src.views.upload_preview import render_dataset_overview

DELIMITER_CHOICES = ["Otomatis", "Koma (,)", "Titik Koma (;)", "Tab (\\t)"]


def _set_active_dataset(df: pd.DataFrame, meta: dict) -> None:
    """Store validated dataset and clear stale model results."""
    st.session_state["df"] = df
    st.session_state["data_meta"] = meta
    st.session_state["supervised_result"] = None
    st.session_state["unsupervised_result"] = None


def _loaded_message(prefix: str, meta: dict) -> str:
    return (
        f"{prefix} '{meta['filename']}' berhasil dimuat "
        f"({meta['rows']:,} baris x {meta['cols']} variabel)."
    )


def _render_upload_panel() -> None:
    st.markdown("#### Unggah dataset ")
    delimiter_choice = st.selectbox(
        "Pemisah kolom (delimiter)",
        options=DELIMITER_CHOICES,
        index=0,
        key="upload_delimiter_choice",
    )
    uploaded = st.file_uploader(
        "Pilih file dataset (.csv)",
        type=["csv"],
        key="csv_file_uploader",
        help="Mendukung format CSV standar dengan batas ukuran 5 MB, 5.000 baris, dan 30 kolom.",
    )
    if uploaded is None:
        return

    sig = (uploaded.name, uploaded.size, delimiter_choice)
    if st.session_state.get("last_upload_sig") == sig:
        return
    with st.spinner("Membaca dan memvalidasi berkas CSV..."):
        df_new, err, meta = load_csv_bytes(uploaded.getvalue(), uploaded.name, delimiter_choice)
    if err:
        st.error(f"Validasi gagal: {err}")
    elif df_new is not None:
        st.session_state["last_upload_sig"] = sig
        _set_active_dataset(df_new, meta)
        st.success(_loaded_message("Dataset", meta))


def _render_sample_panel() -> None:
    st.markdown("#### Atau pilih contoh dataset")
    sample_key = st.selectbox(
        "Pilih contoh dataset untuk analisis",
        options=list(SAMPLE_DATASETS.keys()),
        key="sample_dataset_select",
    )
    info = SAMPLE_DATASETS[sample_key]
    st.caption(f"{info['description']} Rekomendasi: {info['recommended']}")
    if not st.button("Muat Dataset Contoh", key="load_sample_btn", type="secondary", **stretch_kwargs(st.button)):
        return

    with st.spinner("Memuat contoh dataset..."):
        df_sample, err, meta = load_sample_dataset(sample_key)
    if err:
        st.error(err)
    elif df_sample is not None:
        st.session_state["last_upload_sig"] = None
        _set_active_dataset(df_sample, meta)
        st.success(_loaded_message("Dataset contoh", meta))


def render_upload_page() -> None:
    """Render CSV upload, sample dataset loader, preview, and variable diagnostics."""
    render_page_header(
        index_label="Modul 02 / Input & Eksplorasi Awal",
        title="Unggah Dataset",
        subtitle=(
            "Unggah dataset dalam format CSV dengan ketentuan: maksimal 5 MB, 5.000 baris, dan 30 variabel, "
            "atau muat contoh dataset untuk analisis berbasis Supervised dan Unsupervised Learning."
        ),
    )

    col_up, col_sample = st.columns([1.25, 1.0], gap="large")
    with col_up:
        _render_upload_panel()
    with col_sample:
        _render_sample_panel()

    df: pd.DataFrame | None = st.session_state.get("df")
    if df is None:
        render_empty_state(
            title="Belum ada dataset yang dimuat",
            body=(
                "Unggah dataset pada panel sebelah kiri atau pilih salah satu contoh dataset "
                "di sebelah kanan untuk melihat pratinjau data, ringkasan variabel, dan statistik deskriptif."
            ),
            cta_label="Kembali ke Beranda",
            target_page=PAGE_HOME,
            key="upload_empty_back_btn",
        )
        return

    render_dataset_overview(df, st.session_state.get("data_meta") or {})

    render_section_header("Langkah Berikutnya")
    act1, act2 = st.columns(2)
    with act1:
        nav_button("Lanjut ke Supervised Learning", "upload_go_sup", PAGE_SUPERVISED, primary=True, stretch=True)
    with act2:
        nav_button("Lanjut ke Unsupervised Learning", "upload_go_unsup", PAGE_UNSUPERVISED, stretch=True)
