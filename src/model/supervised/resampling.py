"""Leak-free training-set imbalanced class handling (class weight, resampling, SMOTE)."""

from __future__ import annotations

import numpy as np
from sklearn.neighbors import NearestNeighbors
from sklearn.utils.class_weight import compute_sample_weight


def _shuffle(X: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    order = rng.permutation(len(y))
    return X[order], y[order]


def _smote_class(
    X_cls: np.ndarray,
    n_needed: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Synthesize n_needed minority points using k-NN interpolation (duplicates if n == 1)."""
    if len(X_cls) < 2:
        idx = rng.integers(0, len(X_cls), size=n_needed)
        return X_cls[idx]

    k = min(6, len(X_cls))
    nn = NearestNeighbors(n_neighbors=k).fit(X_cls)
    neighbors = nn.kneighbors(X_cls, return_distance=False)[:, 1:]

    base_idx = rng.integers(0, len(X_cls), size=n_needed)
    nn_col = rng.integers(0, neighbors.shape[1], size=n_needed)
    partner_idx = neighbors[base_idx, nn_col]
    alpha = rng.random((n_needed, 1))
    return X_cls[base_idx] + alpha * (X_cls[partner_idx] - X_cls[base_idx])


def resample_training_data(
    X: np.ndarray,
    y: np.ndarray,
    method: str,
    random_state: int = 42,
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, str]:
    """Apply imbalanced handling to training data only; return (X, y, sample_weight, note)."""
    if method == "none":
        return X, y, None, ""

    if method == "class_weight":
        sw = compute_sample_weight("balanced", y)
        return X, y, sw, "Class Weight Balanced aktif pada data latih."

    rng = np.random.default_rng(int(random_state))
    classes, counts = np.unique(y, return_counts=True)
    if len(classes) < 2 or np.all(counts == counts[0]):
        return X, y, None, ""

    max_count = int(counts.max())
    min_count = int(counts.min())
    parts_X: list[np.ndarray] = []
    parts_y: list[np.ndarray] = []

    if method == "oversample":
        for cls, cnt in zip(classes, counts):
            mask = y == cls
            X_c, y_c = X[mask], y[mask]
            parts_X.append(X_c)
            parts_y.append(y_c)
            if cnt < max_count:
                extra = rng.integers(0, cnt, size=max_count - int(cnt))
                parts_X.append(X_c[extra])
                parts_y.append(y_c[extra])
        X_res, y_res = _shuffle(np.vstack(parts_X), np.concatenate(parts_y), rng)
        return X_res, y_res, None, f"Random Oversampling pada data latih ({len(y)} -> {len(y_res)} baris)."

    if method == "undersample":
        for cls, cnt in zip(classes, counts):
            mask = y == cls
            X_c, y_c = X[mask], y[mask]
            if cnt > min_count:
                keep = rng.choice(int(cnt), size=min_count, replace=False)
                X_c, y_c = X_c[keep], y_c[keep]
            parts_X.append(X_c)
            parts_y.append(y_c)
        X_res, y_res = _shuffle(np.vstack(parts_X), np.concatenate(parts_y), rng)
        return X_res, y_res, None, f"Random Undersampling pada data latih ({len(y)} -> {len(y_res)} baris)."

    if method == "smote":
        for cls, cnt in zip(classes, counts):
            mask = y == cls
            X_c, y_c = X[mask], y[mask]
            parts_X.append(X_c)
            parts_y.append(y_c)
            if cnt < max_count:
                n_need = max_count - int(cnt)
                parts_X.append(_smote_class(X_c, n_need, rng))
                parts_y.append(np.full(n_need, cls, dtype=y.dtype))
        X_res, y_res = _shuffle(np.vstack(parts_X), np.concatenate(parts_y), rng)
        return X_res, y_res, None, f"SMOTE pada data latih ({len(y)} -> {len(y_res)} baris)."

    raise ValueError(f"Metode penanganan imbalanced '{method}' tidak dikenali.")
