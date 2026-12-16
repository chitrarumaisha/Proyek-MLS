"""Fit each clustering algorithm and collect algorithm-specific outputs."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

import numpy as np
from sklearn.cluster import DBSCAN, AgglomerativeClustering, KMeans, MeanShift, estimate_bandwidth
from sklearn.mixture import GaussianMixture

from src.model.unsupervised.algorithms import (
    AGGLOMERATIVE,
    DBSCAN_NAME,
    FCM,
    GMM,
    KMEANS,
    LOUVAIN,
    MEAN_SHIFT,
)
from src.model.unsupervised.fcm import FuzzyCMeans
from src.model.unsupervised.graph import fit_louvain
from src.model.unsupervised.metrics import kth_neighbor_distances, suggest_dbscan_eps


@dataclass
class ClusterFit:
    labels: np.ndarray
    centers: np.ndarray | None = None
    algo_metrics: dict[str, Any] = field(default_factory=dict)
    extra_cols: dict[str, np.ndarray] = field(default_factory=dict)
    diagnostic: dict[str, Any] = field(default_factory=dict)
    model: Any = None


def _k(params: dict[str, Any], n: int) -> int:
    return min(int(params.get("n_clusters", 3)), n - 1)


def _fit_kmeans(X, p, rs) -> ClusterFit:
    n = len(X)
    k = _k(p, n)
    km = KMeans(
        n_clusters=k,
        init=p.get("init", "k-means++"),
        max_iter=int(p.get("max_iter", 300)),
        n_init="auto",
        random_state=rs,
    )
    fit = ClusterFit(
        km.fit_predict(X),
        km.cluster_centers_,
        {"WCSS (Inertia)": float(km.inertia_)},
        model=km,
    )

    # Elbow curve for k = 2..min(8, n-1)
    max_k = min(8, n - 1)
    if max_k >= 2:
        ks = list(range(2, max_k + 1))
        inertias = [float(KMeans(n_clusters=ki, n_init="auto", random_state=rs).fit(X).inertia_) for ki in ks]
        fit.diagnostic = {"type": "elbow", "ks": ks, "inertias": inertias, "chosen_k": k}
    return fit


def _fit_agglomerative(X, p, rs) -> ClusterFit:
    linkage = p.get("linkage", "ward")
    agg = AgglomerativeClustering(n_clusters=_k(p, len(X)), linkage=linkage)
    return ClusterFit(agg.fit_predict(X), algo_metrics={"Linkage": linkage}, model=agg)


def _fit_fcm(X, p, rs) -> ClusterFit:
    k = _k(p, len(X))
    fcm = FuzzyCMeans(
        n_clusters=k,
        m=float(p.get("m", 2.0)),
        max_iter=int(p.get("max_iter", 150)),
        error=1e-5,
        random_state=rs,
    ).fit(X)
    u = fcm.u_
    assert u is not None
    extra = {f"Derajat_Cluster_{cid}": np.round(u[:, cid], 4) for cid in range(k)}
    extra["Keanggotaan_Maks"] = np.round(np.max(u, axis=1), 4)
    metrics = {
        "Partition Coefficient (PC)": fcm.partition_coefficient_,
        "Partition Entropy (PE)": fcm.partition_entropy_,
        "Xie-Beni Index (XB)": fcm.xie_beni_,
        "Iterasi Konvergensi": fcm.n_iter_,
    }
    diag = {"type": "fcm", "max_membership": np.max(u, axis=1), "objective_history": fcm.objective_history_}
    return ClusterFit(fcm.labels_, fcm.centers_, metrics, extra, diag, model=fcm)


def _fit_gmm(X, p, rs) -> ClusterFit:
    k = _k(p, len(X))
    gmm = GaussianMixture(
        n_components=k,
        covariance_type=p.get("covariance_type", "full"),
        max_iter=int(p.get("max_iter", 200)),
        random_state=rs,
    )
    labels = gmm.fit_predict(X)
    probs = gmm.predict_proba(X)
    metrics = {
        "AIC": float(gmm.aic(X)),
        "BIC": float(gmm.bic(X)),
        "Lower Bound (Log-Lik)": float(gmm.lower_bound_),
    }
    extra = {f"Prob_Cluster_{cid}": np.round(probs[:, cid], 4) for cid in range(k)}
    extra["Prob_Maks"] = np.round(np.max(probs, axis=1), 4)
    diag = {"type": "gmm", "max_prob": np.max(probs, axis=1)}
    return ClusterFit(labels, gmm.means_, metrics, extra, diag, model=gmm)


def _fit_dbscan(X, p, rs) -> ClusterFit:
    n = len(X)
    eps = float(p.get("eps", suggest_dbscan_eps(X)))
    min_samples = min(int(p.get("min_samples", 5)), n)
    metric = p.get("metric", "euclidean")
    db = DBSCAN(eps=eps, min_samples=min_samples, metric=metric)
    labels = db.fit_predict(X)

    n_noise = int(np.sum(labels == -1))
    metrics = {
        "Observasi Noise (-1)": n_noise,
        "Persentase Noise (%)": round((n_noise / n) * 100.0, 2),
    }
    k_eff = min(max(2, min_samples), n - 1)
    k_dist = np.sort(kth_neighbor_distances(X, k_eff, metric=metric))
    diag = {"type": "dbscan", "k_dist": k_dist, "eps": eps, "k_eff": k_eff}
    return ClusterFit(labels, algo_metrics=metrics, diagnostic=diag, model=db)


def _fit_louvain(X, p, rs) -> ClusterFit:
    labels, metrics, graph = fit_louvain(X, p, rs)
    return ClusterFit(labels, algo_metrics=metrics, model={"graph": graph, "labels": labels})


def _fit_mean_shift(X, p, rs) -> ClusterFit:
    if p.get("auto_bandwidth", True):
        quantile = float(p.get("quantile", 0.25))
        bw = float(estimate_bandwidth(X, quantile=quantile, n_samples=min(len(X), 500), random_state=rs))
        if bw <= 1e-6:
            bw = 1.0
    else:
        bw = float(p.get("bandwidth", 1.0))
    ms = MeanShift(bandwidth=bw, bin_seeding=bool(p.get("bin_seeding", False)))
    return ClusterFit(
        ms.fit_predict(X),
        ms.cluster_centers_,
        {"Bandwidth Digunakan": round(bw, 4)},
        model=ms,
    )


FITTERS: dict[str, Callable[[np.ndarray, dict[str, Any], int], ClusterFit]] = {
    KMEANS: _fit_kmeans,
    AGGLOMERATIVE: _fit_agglomerative,
    FCM: _fit_fcm,
    GMM: _fit_gmm,
    DBSCAN_NAME: _fit_dbscan,
    LOUVAIN: _fit_louvain,
    MEAN_SHIFT: _fit_mean_shift,
}


def fit_clustering(algo_name: str, X: np.ndarray, params: dict[str, Any], random_state: int) -> ClusterFit:
    """Dispatch to the fitter registered for algo_name."""
    fitter = FITTERS.get(algo_name)
    if fitter is None:
        raise ValueError(f"Algoritma clustering '{algo_name}' tidak dikenali.")
    return fitter(X, params, int(random_state))
