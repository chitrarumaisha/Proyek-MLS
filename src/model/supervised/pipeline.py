"""End-to-end supervised analysis: clean, split, fit, and evaluate."""

from __future__ import annotations

from typing import Any

import pandas as pd
from sklearn.pipeline import Pipeline

from src.model.supervised.estimators import build_estimator
from src.model.supervised.evaluation import (
    evaluate_classification,
    evaluate_regression,
    extract_feature_importance,
)
from src.model.supervised.preprocessing import (
    build_preprocessor,
    clean_rows,
    nonlinear_basis_step,
    prepare_target,
    split_data,
)


def run_supervised_analysis(
    df: pd.DataFrame,
    target_col: str,
    feature_cols: list[str],
    task: str,
    algo_name: str,
    params: dict[str, Any],
    test_size: float = 0.2,
    random_state: int = 42,
    impute_strategy: str = "median",
    scale_numeric: bool = True,
    transform_method: str = "none",
) -> dict[str, Any]:
    """Run leak-free supervised preprocessing, train/test split, fitting, and evaluation."""
    work_df, dropped_target_na, dropped_feature_na = clean_rows(
        df, target_col, feature_cols, impute_strategy
    )
    X = work_df[feature_cols]
    y, stratify, split_note = prepare_target(work_df[target_col], target_col, task, test_size)
    X_train, X_test, y_train, y_test = split_data(X, y, stratify, test_size, random_state)

    steps: list[tuple[str, Any]] = [
        (
            "preprocessor",
            build_preprocessor(
                X_train,
                feature_cols,
                impute_strategy,
                scale_numeric,
                transform_method=transform_method,
            ),
        )
    ]
    basis = nonlinear_basis_step(task, algo_name, params)
    if basis is not None:
        steps.append(basis)
    steps.append(("model", build_estimator(task, algo_name, params, random_state=int(random_state))))

    pipeline = Pipeline(steps)
    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)
    fi_df = extract_feature_importance(pipeline)

    result: dict[str, Any] = {
        "task": task,
        "algorithm": algo_name,
        "target_col": target_col,
        "feature_cols": list(feature_cols),
        "params": dict(params),
        "test_size": float(test_size),
        "n_total_used": int(len(work_df)),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "dropped_target_na": int(dropped_target_na),
        "dropped_feature_na": int(dropped_feature_na),
        "split_note": split_note,
        "scale_numeric": bool(scale_numeric),
        "impute_strategy": impute_strategy,
        "transform_method": transform_method,
        "feature_importance": fi_df,
        "model": pipeline,
    }

    if task == "Klasifikasi":
        labels = sorted(y.unique().tolist())
        result.update(evaluate_classification(pipeline, X_test, y_test, y_pred, labels, target_col))
    else:
        n_features = len(fi_df) if fi_df is not None else len(feature_cols)
        result.update(evaluate_regression(X_test, y_test, y_pred, n_features, target_col))
    return result
