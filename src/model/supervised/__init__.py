"""Supervised learning: algorithm catalogue, pipeline, evaluation, and charts."""

from src.model.supervised.algorithms import (
    CLASSIFICATION_ALGORITHMS,
    NONLINEAR_REGRESSION,
    REGRESSION_ALGORITHMS,
    SCALE_BY_DEFAULT,
    get_algorithm_notes,
)
from src.model.supervised.pipeline import run_supervised_analysis
from src.model.supervised.plots import (
    plot_actual_vs_predicted,
    plot_confusion_matrix,
    plot_feature_importance,
    plot_residuals,
    plot_roc_curve,
)

__all__ = [
    "CLASSIFICATION_ALGORITHMS",
    "NONLINEAR_REGRESSION",
    "REGRESSION_ALGORITHMS",
    "SCALE_BY_DEFAULT",
    "get_algorithm_notes",
    "plot_actual_vs_predicted",
    "plot_confusion_matrix",
    "plot_feature_importance",
    "plot_residuals",
    "plot_roc_curve",
    "run_supervised_analysis",
]
