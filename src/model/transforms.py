"""Shared numeric imputation and distribution transformation utilities."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.impute import KNNImputer, SimpleImputer
from sklearn.preprocessing import FunctionTransformer, PowerTransformer


def build_numeric_imputer(impute_strategy: str) -> Any:
    """Create a scikit-learn imputer matching the chosen strategy."""
    if impute_strategy == "knn":
        return KNNImputer(n_neighbors=5)
    if impute_strategy in ("median", "mean", "most_frequent"):
        return SimpleImputer(strategy=impute_strategy)
    return SimpleImputer(strategy="median")


def validate_numeric_transform(X_num: np.ndarray, transform_method: str) -> None:
    """Validate domain constraints for Box-Cox (> 0) and log1p (>= 0)."""
    if transform_method == "box-cox" and np.any(X_num <= 0):
        raise ValueError(
            "Transformasi Box-Cox memerlukan seluruh nilai fitur numerik > 0. "
            "Pilih Yeo-Johnson untuk data yang mengandung nilai 0 atau negatif."
        )
    if transform_method == "log1p" and np.any(X_num < 0):
        raise ValueError(
            "Transformasi Log (log1p) memerlukan seluruh nilai fitur numerik >= 0. "
            "Pilih Yeo-Johnson untuk data bernilai negatif."
        )


def build_numeric_transformer(transform_method: str) -> Any | None:
    """Create Box-Cox, Yeo-Johnson, or log1p transformer, or None."""
    if transform_method == "box-cox":
        return PowerTransformer(method="box-cox", standardize=False)
    if transform_method == "yeo-johnson":
        return PowerTransformer(method="yeo-johnson", standardize=False)
    if transform_method == "log1p":
        return FunctionTransformer(np.log1p, validate=False, feature_names_out="one-to-one")
    return None
