"""Graph-based Louvain community detection on a k-NN similarity graph."""

from __future__ import annotations

from typing import Any

import networkx as nx
import numpy as np
from sklearn.neighbors import NearestNeighbors


def _edge_weight(d: float, sigma: float, weight_mode: str) -> float:
    if weight_mode == "RBF":
        return float(np.exp(-(d ** 2) / (2.0 * (sigma ** 2))))
    return float(1.0 / (1.0 + d))


def build_knn_graph(X: np.ndarray, k_knn: int, weight_mode: str) -> nx.Graph:
    """Build an undirected weighted k-NN graph (max weight kept for mutual edges)."""
    n_samples = len(X)
    nn = NearestNeighbors(n_neighbors=k_knn + 1, metric="euclidean")
    nn.fit(X)
    dists, indices = nn.kneighbors(X)

    nonzero_dists = dists[:, 1:].ravel()
    sigma = float(np.median(nonzero_dists)) if len(nonzero_dists) else 1.0
    sigma = max(sigma, 1e-6)

    G = nx.Graph()
    G.add_nodes_from(range(n_samples))
    for i in range(n_samples):
        for j_pos in range(1, k_knn + 1):
            j = int(indices[i, j_pos])
            w = _edge_weight(float(dists[i, j_pos]), sigma, weight_mode)
            if G.has_edge(i, j):
                G[i][j]["weight"] = max(G[i][j]["weight"], w)
            else:
                G.add_edge(i, j, weight=w)
    return G


def fit_louvain(X: np.ndarray, params: dict[str, Any], random_state: int):
    """Return (labels, algo_metrics, graph) from Louvain modularity maximization."""
    n_samples = len(X)
    k_knn = min(int(params.get("n_neighbors", 10)), n_samples - 1)
    resolution = float(params.get("resolution", 1.0))
    G = build_knn_graph(X, k_knn, params.get("weight_mode", "RBF"))

    communities = nx.community.louvain_communities(
        G, weight="weight", resolution=resolution, seed=int(random_state)
    )
    labels = np.zeros(n_samples, dtype=int)
    for cid, comm in enumerate(communities):
        for node in comm:
            labels[node] = cid

    metrics = {
        "Modularity (Q)": float(nx.community.modularity(G, communities, weight="weight")),
        "Jumlah Edge Graf": int(G.number_of_edges()),
        "Kepadatan Graf": float(nx.density(G)),
    }
    return labels, metrics, G
