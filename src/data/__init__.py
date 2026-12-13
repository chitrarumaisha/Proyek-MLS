"""CSV loading, sample datasets, and dataset profiling."""

from src.data.loader import MAX_COLS, MAX_FILE_BYTES, MAX_ROWS, detect_delimiter, load_csv_bytes
from src.data.profiling import build_categorical_summary, build_column_summary, infer_supervised_task
from src.data.samples import SAMPLE_DATASETS, load_sample_dataset

__all__ = [
    "MAX_COLS",
    "MAX_FILE_BYTES",
    "MAX_ROWS",
    "SAMPLE_DATASETS",
    "build_categorical_summary",
    "build_column_summary",
    "detect_delimiter",
    "infer_supervised_task",
    "load_csv_bytes",
    "load_sample_dataset",
]
