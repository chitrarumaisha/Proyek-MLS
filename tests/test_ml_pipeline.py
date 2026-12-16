"""Automated unit and integration tests for StatML Studio data and ML pipelines."""

from __future__ import annotations

import os
import pickle
import re
import sys
import unittest

import numpy as np
import pandas as pd
import plotly.graph_objects as go

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.data import (
    MAX_FILE_BYTES,
    SAMPLE_DATASETS,
    build_column_summary,
    infer_supervised_task,
    load_csv_bytes,
    load_sample_dataset,
)
from src.model import model_filename, serialize_model
from src.model.supervised import (
    CLASSIFICATION_ALGORITHMS,
    REGRESSION_ALGORITHMS,
    plot_actual_vs_predicted,
    plot_confusion_matrix,
    plot_feature_importance,
    plot_residuals,
    plot_roc_curve,
    run_supervised_analysis,
)
from src.model.unsupervised import (
    CLUSTERING_ALGORITHMS,
    plot_algorithm_diagnostic,
    plot_cluster_profile_heatmap,
    plot_cluster_scatter_2d,
    plot_cluster_sizes,
    run_unsupervised_analysis,
)


class TestDataUtils(unittest.TestCase):
    def test_sample_datasets_load(self) -> None:
        for key in SAMPLE_DATASETS:
            df, err, meta = load_sample_dataset(key)
            self.assertIsNone(err, f"Error loading {key}: {err}")
            self.assertIsNotNone(df)
            self.assertGreater(meta["rows"], 0)
            self.assertGreaterEqual(meta["cols"], 2)
            summary = build_column_summary(df)
            self.assertEqual(len(summary), df.shape[1])

    def test_semicolon_delimiter_autodetect(self) -> None:
        raw = b"a;b;target\n1.0;2.0;0\n2.0;3.0;1\n3.0;4.0;0\n"
        df, err, meta = load_csv_bytes(raw, "semi.csv", "Otomatis")
        self.assertIsNone(err)
        self.assertEqual(df.shape, (3, 3))
        self.assertEqual(meta["delimiter"], ";")

    def test_constraints_rejected(self) -> None:
        oversize = b"a,b\n" + b"1,2\n" * (MAX_FILE_BYTES // 4 + 100)
        df, err, _ = load_csv_bytes(oversize, "big.csv")
        self.assertIsNone(df)
        self.assertIn("5,00 MB", err)

        too_many_rows = ("a,b\n" + "1,2\n" * 5001).encode("utf-8")
        df2, err2, _ = load_csv_bytes(too_many_rows, "rows.csv")
        self.assertIsNone(df2)
        self.assertIn("5,000", err2)

        cols_header = ",".join(f"c{i}" for i in range(31))
        cols_row = ",".join("1" for _ in range(31))
        too_many_cols = f"{cols_header}\n{cols_row}\n".encode("utf-8")
        df3, err3, _ = load_csv_bytes(too_many_cols, "cols.csv")
        self.assertIsNone(df3)
        self.assertIn("30", err3)


class TestSupervisedPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.iris_df, _, _ = load_sample_dataset(list(SAMPLE_DATASETS.keys())[0])
        cls.bin_df, _, _ = load_sample_dataset(list(SAMPLE_DATASETS.keys())[1])
        cls.diab_df, _, _ = load_sample_dataset(list(SAMPLE_DATASETS.keys())[2])

    def test_all_classification_algorithms_multiclass_and_missing(self) -> None:
        df_na = self.iris_df.copy()
        df_na.loc[0, "Sepal.Length"] = np.nan
        df_na.loc[5, "Petal.Width"] = np.nan
        features = ["Sepal.Length", "Sepal.Width", "Petal.Length", "Petal.Width"]

        task, _ = infer_supervised_task(df_na["Species"])
        self.assertEqual(task, "Klasifikasi")

        for algo in CLASSIFICATION_ALGORITHMS:
            res = run_supervised_analysis(
                df=df_na,
                target_col="Species",
                feature_cols=features,
                task="Klasifikasi",
                algo_name=algo,
                params={},
                test_size=0.2,
                random_state=42,
                impute_strategy="median",
                scale_numeric=True,
            )
            self.assertGreaterEqual(res["metrics"]["Accuracy"], 0.5, f"{algo} accuracy unexpectedly low")
            fig_cm = plot_confusion_matrix(res["confusion_matrix"], res["labels"])
            self.assertIsInstance(fig_cm, go.Figure)
            self.assertGreater(len(res["predictions_df"].to_csv(index=False)), 20)

    def test_binary_roc_curve(self) -> None:
        features = ["jam_belajar", "kehadiran", "nilai_tugas", "jam_tidur"]
        res = run_supervised_analysis(
            df=self.bin_df,
            target_col="lulus",
            feature_cols=features,
            task="Klasifikasi",
            algo_name="Random Forest Classifier",
            params={"n_estimators": 30},
            test_size=0.25,
            random_state=42,
        )
        self.assertIsNotNone(res["roc_data"])
        fig_roc = plot_roc_curve(res["roc_data"])
        self.assertIsInstance(fig_roc, go.Figure)
        if res["feature_importance"] is not None:
            self.assertIsInstance(plot_feature_importance(res["feature_importance"]), go.Figure)

        raw_model = serialize_model(res["model"])
        loaded_model = pickle.loads(raw_model)
        preds = loaded_model.predict(self.bin_df[features].head(5))
        self.assertEqual(len(preds), 5)
        self.assertEqual(model_filename("model_klasifikasi", "Random Forest Classifier"), "model_klasifikasi_random_forest_classifier.pkl")

    def test_knn_imputation_and_boxcox_yeojohnson(self) -> None:
        df_na = self.iris_df.copy()
        df_na.loc[0, "Sepal.Length"] = np.nan
        df_na.loc[3, "Petal.Length"] = np.nan
        features = ["Sepal.Length", "Sepal.Width", "Petal.Length", "Petal.Width"]

        res_sup = run_supervised_analysis(
            df=df_na,
            target_col="Species",
            feature_cols=features,
            task="Klasifikasi",
            algo_name="Logistic Regression",
            params={},
            impute_strategy="knn",
            transform_method="box-cox",
        )
        self.assertGreaterEqual(res_sup["metrics"]["Accuracy"], 0.8)

        res_uns = run_unsupervised_analysis(
            df=df_na,
            feature_cols=features,
            algo_name="K-Means (Baseline)",
            params={"n_clusters": 3},
            impute_strategy="knn",
            transform_method="yeo-johnson",
        )
        self.assertEqual(res_uns["n_samples"], 150)

        with self.assertRaises(ValueError):
            run_supervised_analysis(
                df=self.diab_df,
                target_col="progression",
                feature_cols=[c for c in self.diab_df.columns if c != "progression"],
                task="Regresi",
                algo_name="Random Forest Regressor",
                params={},
                transform_method="box-cox",
            )

    def test_imbalanced_classification_warnings(self) -> None:
        df_imb = self.iris_df.copy()
        df_imb["Species"] = "A"
        df_imb.loc[0, "Species"] = "B"
        features = ["Sepal.Length", "Sepal.Width", "Petal.Length", "Petal.Width"]

        res = run_supervised_analysis(
            df=df_imb,
            target_col="Species",
            feature_cols=features,
            task="Klasifikasi",
            algo_name="Logistic Regression",
            params={},
            test_size=0.2,
            random_state=42,
        )
        self.assertGreaterEqual(len(res["warnings"]), 2)
        joined = " ".join(res["warnings"])
        self.assertIn("tidak seimbang", joined)
        self.assertIn("tidak muncul", joined)
        dist = res["class_distribution"]
        b_row = dist[dist["Kelas"] == "B"].iloc[0]
        self.assertEqual(b_row["Keterangan"], "Tidak ada di data uji")

    def test_imbalanced_handling_strategies(self) -> None:
        df_imb = self.iris_df.copy()
        df_imb["Species"] = np.where(df_imb["Species"] == "setosa", "Minority", "Majority")
        # Keep only 10 minority rows vs 100 majority rows
        df_imb = pd.concat(
            [df_imb[df_imb["Species"] == "Majority"], df_imb[df_imb["Species"] == "Minority"].head(10)],
            ignore_index=True,
        )
        features = ["Sepal.Length", "Sepal.Width", "Petal.Length", "Petal.Width"]

        for strat in ("class_weight", "oversample", "undersample", "smote"):
            res = run_supervised_analysis(
                df=df_imb,
                target_col="Species",
                feature_cols=features,
                task="Klasifikasi",
                algo_name="Random Forest Classifier",
                params={"n_estimators": 20},
                imbalance_strategy=strat,
                random_state=42,
            )
            self.assertEqual(res["imbalance_strategy"], strat)
            self.assertTrue(res["imbalance_note"])
            dist = res["class_distribution"]
            if strat in ("oversample", "smote"):
                self.assertEqual(dist["Latih Akhir"].nunique(), 1)
            preds = pickle.loads(serialize_model(res["model"])).predict(df_imb[features].head(5))
            self.assertEqual(len(preds), 5)

        # Extreme 1-sample minority fallback with SMOTE
        df_one = self.iris_df.copy()
        df_one["Species"] = "A"
        df_one.loc[0, "Species"] = "B"
        res_one = run_supervised_analysis(
            df=df_one,
            target_col="Species",
            feature_cols=features,
            task="Klasifikasi",
            algo_name="Logistic Regression",
            params={},
            imbalance_strategy="smote",
            random_state=42,
        )
        self.assertIn("SMOTE", res_one["imbalance_note"])

    def test_balanced_test_split_imbalanced_dataset(self) -> None:
        fraud_key = [k for k in SAMPLE_DATASETS if "Fraud" in k][0]
        fraud_df, err, _ = load_sample_dataset(fraud_key)
        self.assertIsNone(err)
        features = [c for c in fraud_df.columns if c != "fraud"]

        res = run_supervised_analysis(
            df=fraud_df,
            target_col="fraud",
            feature_cols=features,
            task="Klasifikasi",
            algo_name="Random Forest Classifier",
            params={"n_estimators": 30},
            test_size=0.2,
            imbalance_strategy="smote",
            split_strategy="balanced_test",
            random_state=42,
        )
        dist = res["class_distribution"]
        self.assertEqual(dist["Uji"].nunique(), 1)
        self.assertGreaterEqual(int(dist["Uji"].iloc[0]), 10)
        self.assertEqual(res["n_train"] + res["n_test"], res["n_total_used"])
        self.assertIn("seimbang", res["split_note"])

    def test_all_regression_algorithms_with_missing(self) -> None:
        df_na = self.diab_df.copy()
        df_na.loc[0, "bmi"] = np.nan
        df_na.loc[10, "bp"] = np.nan
        features = [c for c in df_na.columns if c != "progression"]

        task, _ = infer_supervised_task(df_na["progression"])
        self.assertEqual(task, "Regresi")

        for algo in REGRESSION_ALGORITHMS:
            params = {"basis": "B-Spline", "degree": 2, "n_knots": 4} if "Nonlinear" in algo else {}
            res = run_supervised_analysis(
                df=df_na,
                target_col="progression",
                feature_cols=features,
                task="Regresi",
                algo_name=algo,
                params=params,
                test_size=0.2,
                random_state=42,
                impute_strategy="median",
                scale_numeric=True,
            )
            self.assertIn("RMSE", res["metrics"])
            self.assertGreater(res["metrics"]["RMSE"], 0.0)
            self.assertIsInstance(plot_actual_vs_predicted(res["y_test"], res["y_pred"]), go.Figure)
            self.assertIsInstance(plot_residuals(res["y_pred"], res["residuals"]), go.Figure)


class TestUnsupervisedPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.iris_df, _, _ = load_sample_dataset(list(SAMPLE_DATASETS.keys())[0])

    def test_all_clustering_algorithms(self) -> None:
        df_na = self.iris_df.copy()
        df_na.loc[1, "Sepal.Width"] = np.nan
        features = ["Sepal.Length", "Sepal.Width", "Petal.Length", "Petal.Width"]

        for algo in CLUSTERING_ALGORITHMS:
            params = {"n_clusters": 3}
            if "DBSCAN" in algo:
                params = {"eps": 0.75, "min_samples": 5}
            elif "Louvain" in algo:
                params = {"n_neighbors": 10, "resolution": 1.0, "weight_mode": "RBF"}
            elif "Mean-Shift" in algo:
                params = {"auto_bandwidth": True, "quantile": 0.25}

            res = run_unsupervised_analysis(
                df=df_na,
                feature_cols=features,
                algo_name=algo,
                params=params,
                impute_strategy="median",
                scaling_method="StandardScaler",
                random_state=42,
            )
            self.assertEqual(res["n_samples"], 150)
            self.assertGreaterEqual(res["n_clusters_found"], 1)
            self.assertIn("Cluster", res["result_df"].columns)
            if "FCM" in algo:
                self.assertIn("Partition Coefficient (PC)", res["algo_metrics"])
                self.assertIn("Derajat_Cluster_0", res["result_df"].columns)
            if "Louvain" in algo:
                self.assertIn("Modularity (Q)", res["algo_metrics"])

            self.assertIsInstance(
                plot_cluster_scatter_2d(
                    res["coords_2d"], res["labels"], res["axis_labels"], res["centers_2d"]
                ),
                go.Figure,
            )
            self.assertIsInstance(plot_cluster_sizes(res["labels"]), go.Figure)
            self.assertIsInstance(
                plot_cluster_profile_heatmap(res["profile_df"], features), go.Figure
            )
            diag_fig = plot_algorithm_diagnostic(res["diagnostic_data"])
            if diag_fig is not None:
                self.assertIsInstance(diag_fig, go.Figure)
            self.assertGreater(len(res["result_df"].to_csv(index=False)), 50)
            raw_bundle = serialize_model(res["model_bundle"])
            loaded_bundle = pickle.loads(raw_bundle)
            self.assertEqual(loaded_bundle["algorithm"], algo)


class TestProjectStructure(unittest.TestCase):
    def test_index_html_matches_src_files(self) -> None:
        index_path = os.path.join(PROJECT_ROOT, "index.html")
        with open(index_path, "r", encoding="utf-8") as f:
            content = f.read()

        urls = re.findall(r'url:\s*"\./([^"]+)"', content)
        for rel in urls:
            full = os.path.join(PROJECT_ROOT, rel)
            self.assertTrue(os.path.exists(full), f"File in index.html missing on disk: {rel}")

        src_root = os.path.join(PROJECT_ROOT, "src")
        for root, dirs, files in os.walk(src_root):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for fname in files:
                if fname.endswith(".py"):
                    rel = os.path.relpath(os.path.join(root, fname), PROJECT_ROOT).replace("\\", "/")
                    self.assertIn(rel, urls, f"Python file missing from index.html: {rel}")


if __name__ == "__main__":
    unittest.main()
