"""Feature scaling, internal validity metrics, and DBSCAN eps heuristic."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import (
    calinski_harabasz_score,
    davies_bouldin_score,
    silhouette_samples,
    silhouette_score,
)
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MinMaxScaler, StandardScaler


def scale_matrix(X: np.ndarray, scaling_method: str) -> np.ndarray:
    """Apply StandardScaler, MinMaxScaler, or no scaling."""
    if scaling_method == "StandardScaler":
        return StandardScaler().fit_transform(X)
    if scaling_method == "MinMaxScaler":
        return MinMaxScaler().fit_transform(X)
    return X.copy()


def kth_neighbor_distances(X: np.ndarray, k: int, metric: str = "euclidean") -> np.ndarray:
    """Distance from each point to its k-th nearest neighbor (excluding itself)."""
    nn = NearestNeighbors(n_neighbors=k + 1, metric=metric)
    nn.fit(X)
    distances, _ = nn.kneighbors(X)
    return distances[:, -1]


def suggest_dbscan_eps(X_scaled: np.ndarray, k: int = 5) -> float:
    """Suggest a sensible DBSCAN eps from the 80th percentile of k-NN distances."""
    n = len(X_scaled)
    if n < 3:
        return 0.5
    k_eff = min(max(2, int(k)), n - 1)
    eps = float(np.percentile(kth_neighbor_distances(X_scaled, k_eff), 80))
    return round(max(eps, 0.05), 3)


def compute_internal_metrics(
    X_scaled: np.ndarray,
    labels: np.ndarray,
) -> tuple[float | None, float | None, float | None, np.ndarray | None, str]:
    """Compute Silhouette, Davies-Bouldin, and Calinski-Harabasz safely (noise excluded)."""
    non_noise = labels != -1
    X_eval = X_scaled[non_noise]
    labels_eval = labels[non_noise]
    n_unique = len(np.unique(labels_eval))

    if n_unique < 2:
        note = "Metrik validasi internal tidak dihitung karena jumlah cluster valid kurang dari 2."
        return None, None, None, None, note
    if n_unique >= len(X_eval):
        note = "Metrik validasi internal tidak dihitung karena setiap observasi membentuk cluster sendiri."
        return None, None, None, None, note

    sil = float(silhouette_score(X_eval, labels_eval))
    dbi = float(davies_bouldin_score(X_eval, labels_eval))
    chi = float(calinski_harabasz_score(X_eval, labels_eval))
    sil_samples = silhouette_samples(X_eval, labels_eval)

    note = (
        "Metrik dievaluasi pada observasi non-noise."
        if np.any(~non_noise)
        else "Metrik dievaluasi pada seluruh observasi."
    )
    return sil, dbi, chi, sil_samples, note
