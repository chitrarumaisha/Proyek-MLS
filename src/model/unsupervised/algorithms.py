"""Clustering algorithm catalogue and short methodological notes."""

from __future__ import annotations

KMEANS = "K-Means (Baseline)"
AGGLOMERATIVE = "Agglomerative Clustering (Hierarchical)"
FCM = "Fuzzy C-Means / FCM (Advanced)"
GMM = "Gaussian Mixture Model / GMM - EM (Advanced)"
DBSCAN_NAME = "DBSCAN (Advanced)"
LOUVAIN = "Graph-Based Louvain Clustering (Advanced)"
MEAN_SHIFT = "Mean-Shift / Seeking Clustering (Advanced)"

CLUSTERING_ALGORITHMS: list[str] = [
    KMEANS,
    AGGLOMERATIVE,
    FCM,
    GMM,
    DBSCAN_NAME,
    LOUVAIN,
    MEAN_SHIFT,
]

CLUSTERING_NOTES: dict[str, str] = {
    KMEANS: (
        "Algoritma partisi berbasis centroid yang meminimalkan jumlah kuadrat jarak dalam cluster "
        "(WCSS) secara iteratif."
    ),
    AGGLOMERATIVE: (
        "Pengelompokan hierarkis bottom-up yang menggabungkan pasangan cluster terdekat "
        "berdasarkan metode linkage tertentu."
    ),
    FCM: (
        "Soft clustering (Bezdek, 1981) di mana setiap observasi memiliki derajat keanggotaan "
        "kontinu terhadap seluruh cluster dengan bobot fuzziness m."
    ),
    GMM: (
        "Model probabilistik berbasis campuran distribusi Gaussian yang diestimasi dengan "
        "algoritma Expectation-Maximization (EM)."
    ),
    DBSCAN_NAME: (
        "Density-based clustering yang menemukan cluster berbentuk bebas sekaligus menandai "
        "titik pencilan sebagai noise (-1) tanpa menentukan jumlah cluster di awal."
    ),
    LOUVAIN: (
        "Membangun graf kemiripan k-NN antar observasi lalu memaksimalkan modularitas jaringan "
        "untuk mendeteksi komunitas secara otomatis."
    ),
    MEAN_SHIFT: (
        "Mode-seeking clustering non-parametrik yang menggeser setiap titik menuju puncak "
        "kepadatan fungsi kernel sesuai parameter bandwidth."
    ),
}


def get_clustering_notes(algo_name: str) -> str:
    """Return concise Indonesian methodological note for a clustering algorithm."""
    return CLUSTERING_NOTES.get(algo_name, "Algoritma unsupervised learning berbasis CPU.")
