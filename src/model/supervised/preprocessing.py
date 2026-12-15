"""Data cleaning, target validation, train/test split, and preprocessing pipeline."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, PolynomialFeatures, SplineTransformer, StandardScaler

from src.model.supervised.algorithms import NONLINEAR_REGRESSION
from src.model.transforms import (
    build_numeric_imputer,
    build_numeric_transformer,
    validate_numeric_transform,
)


def clean_rows(
    df: pd.DataFrame,
    target_col: str,
    feature_cols: list[str],
    impute_strategy: str,
) -> tuple[pd.DataFrame, int, int]:
    """Drop rows with missing target (and missing features when requested)."""
    if not feature_cols:
        raise ValueError("Pilih minimal satu variabel fitur sebelum menjalankan model.")
    if target_col in feature_cols:
        raise ValueError("Variabel target tidak boleh ikut dipilih sebagai variabel fitur.")

    work_df = df[feature_cols + [target_col]].copy()
    initial_rows = len(work_df)
    work_df = work_df.dropna(subset=[target_col])
    dropped_target_na = initial_rows - len(work_df)

    dropped_feature_na = 0
    if impute_strategy == "hapus_baris":
        before_drop = len(work_df)
        work_df = work_df.dropna()
        dropped_feature_na = before_drop - len(work_df)

    if len(work_df) < 10:
        raise ValueError(
            f"Observasi valid terlalu sedikit ({len(work_df)} baris). "
            "Minimal diperlukan 10 baris valid."
        )
    return work_df, dropped_target_na, dropped_feature_na


def prepare_target(
    y: pd.Series,
    target_col: str,
    task: str,
    test_size: float,
) -> tuple[pd.Series, pd.Series | None, str]:
    """Validate and convert target; return (y, stratify_arg, split_note)."""
    if task != "Klasifikasi":
        y_num = pd.to_numeric(y, errors="coerce")
        if y_num.isna().any():
            raise ValueError(
                f"Variabel target '{target_col}' mengandung nilai non-numerik sehingga "
                "tidak dapat dijalankan sebagai Regresi."
            )
        return y_num.astype(float), None, "Pembagian acak data latih dan data uji."

    if pd.api.types.is_float_dtype(y) and y.nunique() > 20:
        raise ValueError(
            f"Variabel '{target_col}' bertipe numerik kontinu dengan {y.nunique()} nilai unik. "
            "Pilih tugas Regresi atau pilih kolom kategori sebagai target."
        )
    y = y.astype(str)
    n_classes = int(y.nunique())
    if n_classes < 2:
        raise ValueError("Klasifikasi membutuhkan minimal 2 kelas target yang berbeda.")

    n_test_est = max(1, int(round(len(y) * test_size)))
    can_stratify = bool(y.value_counts().min() >= 2 and n_test_est >= n_classes)
    if can_stratify:
        return y, y, "Stratified split aktif untuk menjaga proporsi kelas."
    return y, None, "Stratified split dilewati karena ada kelas dengan jumlah sampel sangat kecil."


def split_data(X: pd.DataFrame, y: pd.Series, stratify: Any, test_size: float, random_state: int):
    """Thin wrapper around train_test_split returning X_train, X_test, y_train, y_test."""
    return train_test_split(
        X,
        y,
        test_size=float(test_size),
        random_state=int(random_state),
        stratify=stratify,
    )


def balanced_test_split(
    X: pd.DataFrame,
    y: pd.Series,
    test_size: float,
    random_state: int,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, str]:
    """Sample an equal number of real observations per class for the test set."""
    counts = y.value_counts()
    if int(counts.min()) < 2:
        X_tr, X_te, y_tr, y_te = split_data(X, y, None, test_size, random_state)
        return (
            X_tr,
            X_te,
            y_tr,
            y_te,
            "Data uji seimbang dilewati karena ada kelas dengan hanya 1 observasi; pembagian acak digunakan.",
        )

    n_classes = len(counts)
    desired_per_class = max(1, int(round((len(y) * float(test_size)) / n_classes)))
    n_per_class = min(desired_per_class, max(1, int(counts.min()) // 2))

    rng = np.random.default_rng(int(random_state))
    y_arr = y.to_numpy()
    test_indices: list[int] = []
    for cls in counts.index:
        cls_pos = np.flatnonzero(y_arr == cls)
        chosen = rng.choice(cls_pos, size=n_per_class, replace=False)
        test_indices.extend(chosen.tolist())

    test_mask = np.zeros(len(y), dtype=bool)
    test_mask[test_indices] = True
    train_pos = np.flatnonzero(~test_mask)
    test_pos = np.flatnonzero(test_mask)
    rng.shuffle(train_pos)
    rng.shuffle(test_pos)

    note = f"Data uji seimbang aktif: {n_per_class} observasi asli per kelas di data uji."
    return X.iloc[train_pos], X.iloc[test_pos], y.iloc[train_pos], y.iloc[test_pos], note


def build_preprocessor(
    X_train: pd.DataFrame,
    feature_cols: list[str],
    impute_strategy: str,
    scale_numeric: bool,
    transform_method: str = "none",
) -> ColumnTransformer:
    """Impute, optionally transform (Box-Cox/Yeo-Johnson/log1p), scale, and encode features."""
    num_cols = X_train.select_dtypes(include=["number"]).columns.tolist()
    cat_cols = [c for c in feature_cols if c not in num_cols]

    transformers: list[tuple[str, Any, list[str]]] = []
    if num_cols:
        imputer = build_numeric_imputer(impute_strategy)
        if transform_method != "none":
            X_imputed = imputer.fit_transform(X_train[num_cols].to_numpy(dtype=float))
            validate_numeric_transform(X_imputed, transform_method)

        num_steps: list[tuple[str, Any]] = [("imputer", imputer)]
        num_tx = build_numeric_transformer(transform_method)
        if num_tx is not None:
            num_steps.append(("transformer", num_tx))
        if scale_numeric:
            num_steps.append(("scaler", StandardScaler()))
        transformers.append(("num", Pipeline(num_steps), num_cols))

    if cat_cols:
        cat_pipe = Pipeline(
            [
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
            ]
        )
        transformers.append(("cat", cat_pipe, cat_cols))

    return ColumnTransformer(transformers=transformers, verbose_feature_names_out=False)


def nonlinear_basis_step(task: str, algo_name: str, params: dict[str, Any]) -> tuple[str, Any] | None:
    """Return polynomial/B-spline basis step for nonlinear regression, else None."""
    if task != "Regresi" or algo_name != NONLINEAR_REGRESSION:
        return None
    degree = int(params.get("degree", 2))
    if params.get("basis", "Polinomial") == "B-Spline":
        n_knots = int(params.get("n_knots", 5))
        return ("nonlinear_basis", SplineTransformer(n_knots=n_knots, degree=degree))
    return ("nonlinear_basis", PolynomialFeatures(degree=degree, include_bias=False))
