"""Unsupervised learning: clustering algorithms, pipeline, evaluation, and charts."""

from src.model.unsupervised.algorithms import CLUSTERING_ALGORITHMS, get_clustering_notes
from src.model.unsupervised.diagnostics import plot_algorithm_diagnostic
from src.model.unsupervised.fcm import FuzzyCMeans
from src.model.unsupervised.metrics import scale_matrix, suggest_dbscan_eps
from src.model.unsupervised.pipeline import run_unsupervised_analysis
from src.model.unsupervised.plots import (
    plot_cluster_profile_heatmap,
    plot_cluster_scatter_2d,
    plot_cluster_sizes,
)

__all__ = [
    "CLUSTERING_ALGORITHMS",
    "FuzzyCMeans",
    "get_clustering_notes",
    "plot_algorithm_diagnostic",
    "plot_cluster_profile_heatmap",
    "plot_cluster_scatter_2d",
    "plot_cluster_sizes",
    "run_unsupervised_analysis",
    "scale_matrix",
    "suggest_dbscan_eps",
]
