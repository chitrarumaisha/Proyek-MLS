"""Build scikit-learn estimators from UI parameter dictionaries."""

from __future__ import annotations

from typing import Any, Callable

from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import (
    AdaBoostClassifier,
    AdaBoostRegressor,
    BaggingClassifier,
    BaggingRegressor,
    GradientBoostingClassifier,
    GradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.svm import SVC, SVR
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from src.model.supervised.algorithms import NONLINEAR_REGRESSION

Params = dict[str, Any]
Factory = Callable[[Params, int], Any]


def _depth(params: Params) -> int | None:
    """Convert UI max_depth (None or 0 = unlimited) to a sklearn value."""
    max_depth = params.get("max_depth")
    return None if max_depth in (None, 0) else int(max_depth)


def _boost_kwargs(p: Params, default_n: int, default_lr: float) -> dict[str, Any]:
    return {
        "n_estimators": int(p.get("n_estimators", default_n)),
        "learning_rate": float(p.get("learning_rate", default_lr)),
    }


def _bagging_kwargs(p: Params) -> dict[str, Any]:
    return {
        "n_estimators": int(p.get("n_estimators", 30)),
        "max_samples": float(p.get("max_samples", 0.8)),
    }


def _gb_kwargs(p: Params) -> dict[str, Any]:
    return {**_boost_kwargs(p, 100, 0.1), "max_depth": int(p.get("max_depth", 3))}


CLASSIFIER_FACTORIES: dict[str, Factory] = {
    "Random Forest Classifier": lambda p, rs: RandomForestClassifier(
        n_estimators=int(p.get("n_estimators", 100)),
        max_depth=_depth(p),
        criterion=p.get("criterion", "gini"),
        random_state=rs,
    ),
    "Decision Tree Classifier": lambda p, rs: DecisionTreeClassifier(
        max_depth=_depth(p),
        min_samples_split=int(p.get("min_samples_split", 2)),
        criterion=p.get("criterion", "gini"),
        random_state=rs,
    ),
    "Support Vector Machine (SVC)": lambda p, rs: CalibratedClassifierCV(
        SVC(
            C=float(p.get("C", 1.0)),
            kernel=p.get("kernel", "rbf"),
            gamma=p.get("gamma", "scale"),
            random_state=rs,
        ),
        cv=3,
        ensemble=False,
    ),
    "AdaBoost Classifier": lambda p, rs: AdaBoostClassifier(**_boost_kwargs(p, 50, 1.0), random_state=rs),
    "Bagging Classifier": lambda p, rs: BaggingClassifier(**_bagging_kwargs(p), random_state=rs),
    "Gradient Boosting Classifier": lambda p, rs: GradientBoostingClassifier(**_gb_kwargs(p), random_state=rs),
    "Logistic Regression": lambda p, rs: LogisticRegression(
        C=float(p.get("C", 1.0)),
        max_iter=int(p.get("max_iter", 500)),
        random_state=rs,
    ),
}

REGRESSOR_FACTORIES: dict[str, Factory] = {
    "Random Forest Regressor": lambda p, rs: RandomForestRegressor(
        n_estimators=int(p.get("n_estimators", 100)),
        max_depth=_depth(p),
        random_state=rs,
    ),
    "Decision Tree Regressor": lambda p, rs: DecisionTreeRegressor(
        max_depth=_depth(p),
        min_samples_split=int(p.get("min_samples_split", 2)),
        random_state=rs,
    ),
    "Support Vector Regression (SVR)": lambda p, rs: SVR(
        C=float(p.get("C", 1.0)),
        kernel=p.get("kernel", "rbf"),
        epsilon=float(p.get("epsilon", 0.1)),
    ),
    NONLINEAR_REGRESSION: lambda p, rs: Ridge(alpha=float(p.get("alpha", 1.0))),
    "AdaBoost Regressor": lambda p, rs: AdaBoostRegressor(**_boost_kwargs(p, 50, 1.0), random_state=rs),
    "Bagging Regressor": lambda p, rs: BaggingRegressor(**_bagging_kwargs(p), random_state=rs),
    "Gradient Boosting Regressor": lambda p, rs: GradientBoostingRegressor(**_gb_kwargs(p), random_state=rs),
}


def build_estimator(task: str, algo_name: str, params: Params, random_state: int) -> Any:
    """Instantiate scikit-learn estimator for the chosen task and algorithm."""
    factories = CLASSIFIER_FACTORIES if task == "Klasifikasi" else REGRESSOR_FACTORIES
    factory = factories.get(algo_name)
    if factory is None:
        raise ValueError(f"Algoritma '{algo_name}' tidak dikenali untuk tugas '{task}'.")
    return factory(params, random_state)
