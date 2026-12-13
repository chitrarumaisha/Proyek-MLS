"""Supervised algorithm catalogue and short methodological notes."""

from __future__ import annotations

NONLINEAR_REGRESSION = "Regresi Nonlinear (Polinomial / Spline)"

CLASSIFICATION_ALGORITHMS: list[str] = [
    "Random Forest Classifier",
    "Decision Tree Classifier",
    "Support Vector Machine (SVC)",
    "AdaBoost Classifier",
    "Bagging Classifier",
    "Gradient Boosting Classifier",
    "Logistic Regression",
]

REGRESSION_ALGORITHMS: list[str] = [
    "Random Forest Regressor",
    "Decision Tree Regressor",
    "Support Vector Regression (SVR)",
    NONLINEAR_REGRESSION,
    "AdaBoost Regressor",
    "Bagging Regressor",
    "Gradient Boosting Regressor",
]

# Algorithms whose numeric features are standardized by default in the UI
SCALE_BY_DEFAULT: set[str] = {
    "Support Vector Machine (SVC)",
    "Support Vector Regression (SVR)",
    "Logistic Regression",
    NONLINEAR_REGRESSION,
}

ALGORITHM_NOTES: dict[str, str] = {
    "Random Forest Classifier": (
        "Ensemble berbasis banyak pohon keputusan dengan bootstrap aggregating dan pemilihan "
        "fitur acak untuk menekan variansi serta risiko overfitting."
    ),
    "Decision Tree Classifier": (
        "Model pohon keputusan tunggal yang mempartisi ruang fitur secara hierarkis berdasarkan "
        "kriteria Gini atau Entropy sehingga aturan prediksinya mudah diinterpretasikan."
    ),
    "Support Vector Machine (SVC)": (
        "Mencari hyperplane pemisah dengan margin maksimal di ruang fitur asli maupun "
        "berdimensi lebih tinggi melalui fungsi kernel."
    ),
    "AdaBoost Classifier": (
        "Metode boosting sekuensial yang menaikkan bobot observasi salah klasifikasi pada "
        "iterasi berikutnya agar pohon lemah saling melengkapi."
    ),
    "Bagging Classifier": (
        "Melatih beberapa pohon keputusan pada sampel bootstrap yang berbeda lalu "
        "menggabungkan suara mayoritas untuk menstabilkan prediksi."
    ),
    "Gradient Boosting Classifier": (
        "Membangun pohon secara bertahap untuk meminimalkan fungsi rugi gradien sehingga "
        "mampu menangkap pola nonlinear yang kompleks."
    ),
    "Logistic Regression": (
        "Model probabilistik linear yang memetakan kombinasi linear fitur ke peluang kelas "
        "menggunakan fungsi logit atau softmax."
    ),
    "Random Forest Regressor": (
        "Rata-rata prediksi dari banyak pohon regresi teracak untuk menghasilkan estimasi "
        "numerik yang stabil terhadap outlier fitur."
    ),
    "Decision Tree Regressor": (
        "Mempartisi data menjadi wilayah homogen dan memprediksi rata-rata nilai target pada "
        "setiap daun pohon."
    ),
    "Support Vector Regression (SVR)": (
        "Memasang fungsi regresi di dalam pita toleransi epsilon dengan penalti untuk deviasi "
        "di luar margin serta dukungan kernel nonlinear."
    ),
    NONLINEAR_REGRESSION: (
        "Mengubah fitur numerik menjadi basis polinomial atau B-spline lalu mengestimasi "
        "hubungan lengkung menggunakan regresi teratur Ridge."
    ),
    "AdaBoost Regressor": (
        "Menggabungkan beberapa pohon regresi secara adaptif dengan memberi bobot lebih besar "
        "pada observasi bererror tinggi."
    ),
    "Bagging Regressor": (
        "Merata-ratakan keluaran dari banyak estimator regresi berbasis sampel bootstrap guna "
        "mengurangi variansi prediksi."
    ),
    "Gradient Boosting Regressor": (
        "Memasang pohon regresi secara bertahap terhadap residual negatif model sebelumnya "
        "untuk meningkatkan akurasi numerik."
    ),
}


def get_algorithm_notes(algo_name: str) -> str:
    """Return concise Indonesian methodological note for a supervised algorithm."""
    return ALGORITHM_NOTES.get(algo_name, "Algoritma pembelajaran terawasi berbasis CPU.")
