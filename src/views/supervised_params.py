"""Parameter controls for Supervised Learning algorithms."""

from __future__ import annotations

from typing import Any

import streamlit as st

from src.model.supervised import NONLINEAR_REGRESSION


def render_supervised_params(task: str, algo_name: str) -> dict[str, Any]:
    """Render basic parameter controls matching the selected supervised algorithm."""
    params: dict[str, Any] = {}
    p1, p2, p3 = st.columns(3)

    if algo_name in ("Random Forest Classifier", "Random Forest Regressor"):
        with p1:
            params["n_estimators"] = st.slider("Jumlah pohon (n_estimators)", 20, 300, 100, 10, key="sup_rf_n")
        with p2:
            depth_val = st.slider("Kedalaman maks. (0 = tanpa batas)", 0, 25, 0, 1, key="sup_rf_depth")
            params["max_depth"] = None if depth_val == 0 else depth_val
        if task == "Klasifikasi":
            with p3:
                params["criterion"] = st.selectbox("Kriteria pemecahan", ["gini", "entropy"], key="sup_rf_crit")

    elif algo_name in ("Decision Tree Classifier", "Decision Tree Regressor"):
        with p1:
            depth_val = st.slider("Kedalaman maks. (0 = tanpa batas)", 0, 25, 5, 1, key="sup_dt_depth")
            params["max_depth"] = None if depth_val == 0 else depth_val
        with p2:
            params["min_samples_split"] = st.slider("Min. sampel split", 2, 20, 2, 1, key="sup_dt_split")
        if task == "Klasifikasi":
            with p3:
                params["criterion"] = st.selectbox("Kriteria pemecahan", ["gini", "entropy"], key="sup_dt_crit")

    elif algo_name == "Support Vector Machine (SVC)":
        with p1:
            params["kernel"] = st.selectbox("Kernel", ["rbf", "linear", "poly"], key="sup_svc_kernel")
        with p2:
            params["C"] = st.number_input("Parameter regularisasi (C)", 0.05, 50.0, 1.0, 0.25, key="sup_svc_c")
        with p3:
            params["gamma"] = st.selectbox("Gamma", ["scale", "auto"], key="sup_svc_gamma")

    elif algo_name == "Support Vector Regression (SVR)":
        with p1:
            params["kernel"] = st.selectbox("Kernel", ["rbf", "linear", "poly"], key="sup_svr_kernel")
        with p2:
            params["C"] = st.number_input("Parameter regularisasi (C)", 0.05, 50.0, 1.0, 0.25, key="sup_svr_c")
        with p3:
            params["epsilon"] = st.number_input("Margin toleransi (epsilon)", 0.01, 5.0, 0.1, 0.05, key="sup_svr_eps")

    elif algo_name == NONLINEAR_REGRESSION:
        with p1:
            params["basis"] = st.selectbox("Fungsi basis", ["Polinomial", "B-Spline"], key="sup_nl_basis")
        with p2:
            params["degree"] = st.slider("Derajat (degree)", 2, 5, 2, 1, key="sup_nl_deg")
        with p3:
            if params["basis"] == "B-Spline":
                params["n_knots"] = st.slider("Jumlah knots", 3, 10, 5, 1, key="sup_nl_knots")
            else:
                params["alpha"] = st.number_input("Regularisasi Ridge (alpha)", 0.01, 50.0, 1.0, 0.25, key="sup_nl_alpha")

    elif algo_name in ("AdaBoost Classifier", "AdaBoost Regressor"):
        with p1:
            params["n_estimators"] = st.slider("Jumlah estimator", 10, 200, 50, 10, key="sup_ada_n")
        with p2:
            params["learning_rate"] = st.slider("Learning rate", 0.05, 2.0, 1.0, 0.05, key="sup_ada_lr")

    elif algo_name in ("Bagging Classifier", "Bagging Regressor"):
        with p1:
            params["n_estimators"] = st.slider("Jumlah estimator", 10, 150, 30, 5, key="sup_bag_n")
        with p2:
            params["max_samples"] = st.slider("Proporsi sampel bootstrap", 0.3, 1.0, 0.8, 0.05, key="sup_bag_ms")

    elif algo_name in ("Gradient Boosting Classifier", "Gradient Boosting Regressor"):
        with p1:
            params["n_estimators"] = st.slider("Jumlah pohon", 20, 250, 100, 10, key="sup_gb_n")
        with p2:
            params["learning_rate"] = st.slider("Learning rate", 0.01, 0.5, 0.1, 0.01, key="sup_gb_lr")
        with p3:
            params["max_depth"] = st.slider("Kedalaman pohon", 1, 8, 3, 1, key="sup_gb_depth")

    elif algo_name == "Logistic Regression":
        with p1:
            params["C"] = st.number_input("Inverse regularization (C)", 0.05, 50.0, 1.0, 0.25, key="sup_lr_c")
        with p2:
            params["max_iter"] = st.slider("Iterasi maksimal", 100, 2000, 500, 100, key="sup_lr_iter")

    return params
