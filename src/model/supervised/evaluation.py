"""Evaluation metrics and feature importance for fitted supervised pipelines."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.pipeline import Pipeline


def extract_feature_importance(pipeline: Pipeline) -> pd.DataFrame | None:
    """Extract feature importance or absolute coefficients from fitted pipeline."""
    model = pipeline.named_steps["model"]
    try:
        feature_names = list(pipeline.named_steps["preprocessor"].get_feature_names_out())
    except Exception:
        return None

    if "nonlinear_basis" in pipeline.named_steps:
        try:
            basis = pipeline.named_steps["nonlinear_basis"]
            feature_names = list(basis.get_feature_names_out(feature_names))
        except Exception:
            pass

    importances: np.ndarray | None = None
    if hasattr(model, "feature_importances_"):
        importances = np.asarray(model.feature_importances_, dtype=float)
    elif hasattr(model, "coef_"):
        coef = np.asarray(model.coef_, dtype=float)
        importances = np.mean(np.abs(coef), axis=0) if coef.ndim > 1 else np.abs(coef)

    if importances is None or len(importances) != len(feature_names):
        return None

    fi_df = pd.DataFrame({"Fitur": feature_names, "Kepentingan": importances})
    return fi_df.sort_values("Kepentingan", ascending=False).head(15).reset_index(drop=True)


def _roc_from_proba(y_test: pd.Series, proba: np.ndarray, classes: list[str]):
    """Return (roc_auc, roc_data) for binary or multiclass probabilities."""
    if len(classes) == 2 and y_test.nunique() == 2:
        pos_label = classes[1]
        y_bin = (y_test.values == pos_label).astype(int)
        auc = float(roc_auc_score(y_bin, proba[:, 1]))
        fpr, tpr, _ = roc_curve(y_bin, proba[:, 1])
        return auc, {"fpr": fpr, "tpr": tpr, "auc": auc, "pos_label": pos_label}
    if len(classes) > 2 and y_test.nunique() == len(classes):
        try:
            return float(roc_auc_score(y_test, proba, multi_class="ovr", labels=classes)), None
        except Exception:
            return None, None
    return None, None


def evaluate_classification(pipeline, X_test, y_test, y_pred, labels, target_col) -> dict[str, Any]:
    """Compute classification metrics, report, confusion matrix, ROC, and predictions."""
    report_dict = classification_report(y_test, y_pred, labels=labels, output_dict=True, zero_division=0)
    report_df = pd.DataFrame(report_dict).T.reset_index().rename(columns={"index": "Kelas / Ringkasan"})

    pred_df = X_test.copy()
    pred_df[f"Aktual ({target_col})"] = y_test.values
    pred_df[f"Prediksi ({target_col})"] = y_pred
    pred_df["Status_Prediksi"] = np.where(y_test.values == y_pred, "Benar", "Salah")

    roc_auc_val, roc_data = None, None
    if hasattr(pipeline, "predict_proba"):
        proba = pipeline.predict_proba(X_test)
        model_classes = [str(c) for c in pipeline.classes_]
        for idx, cls_name in enumerate(model_classes):
            pred_df[f"Prob_{cls_name}"] = np.round(proba[:, idx], 4)
        roc_auc_val, roc_data = _roc_from_proba(y_test, proba, model_classes)

    def weighted(fn) -> float:
        return float(fn(y_test, y_pred, average="weighted", zero_division=0))

    return {
        "metrics": {
            "Accuracy": float(accuracy_score(y_test, y_pred)),
            "Precision (Weighted)": weighted(precision_score),
            "Recall (Weighted)": weighted(recall_score),
            "F1-Score (Weighted)": weighted(f1_score),
            "F1-Score (Macro)": float(f1_score(y_test, y_pred, average="macro", zero_division=0)),
            "ROC-AUC": roc_auc_val,
        },
        "labels": labels,
        "confusion_matrix": confusion_matrix(y_test, y_pred, labels=labels),
        "classification_report": report_df,
        "roc_data": roc_data,
        "predictions_df": pred_df.reset_index(drop=True),
    }


def evaluate_regression(X_test, y_test, y_pred, n_features: int, target_col: str) -> dict[str, Any]:
    """Compute regression metrics (R2, adjusted R2, RMSE, MAE, MAPE) and predictions."""
    y_true = np.asarray(y_test, dtype=float)
    y_hat = np.asarray(y_pred, dtype=float)
    residuals = y_true - y_hat

    r2 = float(r2_score(y_true, y_hat))
    n_test = len(y_true)
    adj_r2 = None
    if n_test - n_features - 1 > 0:
        adj_r2 = float(1.0 - (1.0 - r2) * (n_test - 1) / (n_test - n_features - 1))

    nonzero = np.abs(y_true) > 1e-9
    mape = None
    if np.any(nonzero):
        mape = float(np.mean(np.abs((y_true[nonzero] - y_hat[nonzero]) / y_true[nonzero])) * 100.0)

    pred_df = X_test.copy()
    pred_df[f"Aktual ({target_col})"] = y_true
    pred_df[f"Prediksi ({target_col})"] = np.round(y_hat, 4)
    pred_df["Residual"] = np.round(residuals, 4)
    pred_df["Abs_Error"] = np.round(np.abs(residuals), 4)

    return {
        "metrics": {
            "R2": r2,
            "Adjusted R2": adj_r2,
            "RMSE": float(np.sqrt(mean_squared_error(y_true, y_hat))),
            "MAE": float(mean_absolute_error(y_true, y_hat)),
            "MAPE (%)": mape,
        },
        "y_test": y_true,
        "y_pred": y_hat,
        "residuals": residuals,
        "predictions_df": pred_df.reset_index(drop=True),
    }
