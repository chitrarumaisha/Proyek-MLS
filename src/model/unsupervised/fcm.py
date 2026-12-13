"""Fuzzy C-Means (Bezdek, 1981) implementation with fuzzy validity indices."""

from __future__ import annotations

import numpy as np


class FuzzyCMeans:
    """Vectorized Fuzzy C-Means clustering on CPU."""

    def __init__(
        self,
        n_clusters: int = 3,
        m: float = 2.0,
        max_iter: int = 150,
        error: float = 1e-5,
        random_state: int = 42,
    ) -> None:
        if n_clusters < 2:
            raise ValueError("Jumlah cluster FCM minimal 2.")
        if m <= 1.0:
            raise ValueError("Parameter fuzziness (m) harus lebih besar dari 1.0.")
        self.n_clusters = int(n_clusters)
        self.m = float(m)
        self.max_iter = int(max_iter)
        self.error = float(error)
        self.random_state = int(random_state)

        self.centers_: np.ndarray | None = None
        self.u_: np.ndarray | None = None
        self.labels_: np.ndarray | None = None
        self.n_iter_: int = 0
        self.objective_history_: list[float] = []
        self.partition_coefficient_: float = float("nan")
        self.partition_entropy_: float = float("nan")
        self.xie_beni_: float = float("nan")

    def fit(self, X: np.ndarray) -> "FuzzyCMeans":
        X_arr = np.asarray(X, dtype=np.float64)
        n_samples, _ = X_arr.shape
        if n_samples < self.n_clusters:
            raise ValueError("Jumlah observasi harus lebih besar atau sama dengan jumlah cluster.")

        rng = np.random.default_rng(self.random_state)
        u = rng.dirichlet(np.ones(self.n_clusters), size=n_samples)

        exponent = 2.0 / (self.m - 1.0)
        history: list[float] = []

        centers = np.zeros((self.n_clusters, X_arr.shape[1]), dtype=np.float64)
        n_iter = 0

        for iteration in range(1, self.max_iter + 1):
            n_iter = iteration
            um = u ** self.m
            denom = np.sum(um, axis=0)[:, None]
            denom = np.where(denom == 0.0, 1e-12, denom)
            centers = (um.T @ X_arr) / denom

            # Pairwise Euclidean distances (n_samples, n_clusters)
            diff = X_arr[:, None, :] - centers[None, :, :]
            dist = np.linalg.norm(diff, axis=2)

            obj = float(np.sum(um * (dist ** 2)))
            history.append(obj)

            # Handle exact matches to cluster centers without divide-by-zero
            zero_mask = dist <= 1e-12
            has_zero = np.any(zero_mask, axis=1)

            u_new = np.zeros_like(u)
            if np.any(has_zero):
                zero_rows = zero_mask[has_zero].astype(np.float64)
                u_new[has_zero] = zero_rows / np.sum(zero_rows, axis=1, keepdims=True)

            if np.any(~has_zero):
                d_nz = dist[~has_zero]
                # u_ij = 1 / sum_k (d_ij / d_ik)^(2/(m-1))
                inv_d = d_nz ** (-exponent)
                u_new[~has_zero] = inv_d / np.sum(inv_d, axis=1, keepdims=True)

            max_diff = float(np.max(np.abs(u_new - u)))
            u = u_new
            if max_diff < self.error:
                break

        self.centers_ = centers
        self.u_ = u
        self.labels_ = np.argmax(u, axis=1)
        self.n_iter_ = n_iter
        self.objective_history_ = history

        # Fuzzy validity indices
        self.partition_coefficient_ = float(np.mean(np.sum(u ** 2, axis=1)))
        u_clipped = np.clip(u, 1e-12, 1.0)
        self.partition_entropy_ = float(-np.mean(np.sum(u * np.log(u_clipped), axis=1)))

        # Xie-Beni index: compactness / minimum inter-center squared distance
        center_diff = centers[:, None, :] - centers[None, :, :]
        center_dist_sq = np.sum(center_diff ** 2, axis=2)
        np.fill_diagonal(center_dist_sq, np.inf)
        min_center_sq = float(np.min(center_dist_sq))
        final_jm = history[-1] if history else 0.0
        if min_center_sq > 1e-12:
            self.xie_beni_ = float(final_jm / (n_samples * min_center_sq))
        else:
            self.xie_beni_ = float("inf")

        return self
