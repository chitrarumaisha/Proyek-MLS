"""Machine learning model pipelines (supervised and unsupervised)."""

from __future__ import annotations

import pickle
import re
from typing import Any


def serialize_model(model_obj: Any) -> bytes:
    """Serialize a fitted model or model bundle into pickle bytes."""
    return pickle.dumps(model_obj)


def model_filename(prefix: str, algo_name: str) -> str:
    """Build a safe .pkl filename from a prefix and algorithm display name."""
    slug = re.sub(r"[^a-z0-9]+", "_", algo_name.lower()).strip("_")
    return f"{prefix}_{slug}.pkl"
