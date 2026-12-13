"""CSV parsing with size, row, and column validation."""

from __future__ import annotations

import csv
import io
from typing import Any

import pandas as pd

MAX_FILE_BYTES = 5 * 1024 * 1024
MAX_ROWS = 5000
MAX_COLS = 30

DELIMITER_OPTIONS = {
    "Koma (,)": ",",
    "Titik Koma (;)": ";",
    "Tab (\\t)": "\t",
}


def detect_delimiter(sample_bytes: bytes) -> str:
    """Detect common CSV delimiter from the first few lines."""
    text = sample_bytes[:8192].decode("utf-8-sig", errors="replace")
    lines = [line for line in text.splitlines()[:8] if line.strip()]
    sample = "\n".join(lines)
    if not sample:
        return ","
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error:
        counts = {sep: sum(line.count(sep) for line in lines) for sep in [",", ";", "\t", "|"]}
        best_sep = max(counts, key=counts.get)
        return best_sep if counts[best_sep] > 0 else ","


def _read_with_fallback_encoding(raw_bytes: bytes, sep: str) -> tuple[pd.DataFrame | None, str | None]:
    last_error: str | None = None
    for encoding in ("utf-8-sig", "latin-1"):
        try:
            return pd.read_csv(io.StringIO(raw_bytes.decode(encoding)), sep=sep), None
        except Exception as exc:
            last_error = str(exc)
    return None, last_error


def _retry_other_separators(raw_bytes: bytes, df: pd.DataFrame, sep: str) -> tuple[pd.DataFrame, str]:
    """Retry parsing when the header appears unsplit (single column)."""
    for alt_sep in (";", "\t", "|"):
        if alt_sep == sep:
            continue
        try:
            alt_df = pd.read_csv(io.BytesIO(raw_bytes), sep=alt_sep)
            if 1 < alt_df.shape[1] <= MAX_COLS:
                return alt_df, alt_sep
        except Exception:
            continue
    return df, sep


def _clean_column_names(columns: pd.Index) -> list[str]:
    """Strip names, fill blanks, and make duplicates unique."""
    cleaned: list[str] = []
    seen: dict[str, int] = {}
    for idx, col in enumerate(columns):
        base = str(col).strip() or f"Variabel_{idx + 1}"
        if base in seen:
            seen[base] += 1
            cleaned.append(f"{base}_{seen[base]}")
        else:
            seen[base] = 0
            cleaned.append(base)
    return cleaned


def _build_metadata(df: pd.DataFrame, filename: str, n_bytes: int, sep: str) -> dict[str, Any]:
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    missing_total = int(df.isna().sum().sum())
    total_cells = int(df.shape[0] * df.shape[1])
    return {
        "filename": filename,
        "size_kb": round(n_bytes / 1024.0, 2),
        "delimiter": sep,
        "rows": int(df.shape[0]),
        "cols": int(df.shape[1]),
        "missing_total": missing_total,
        "missing_pct": round((missing_total / total_cells) * 100.0, 2) if total_cells else 0.0,
        "numeric_cols": numeric_cols,
        "categorical_cols": [c for c in df.columns if c not in numeric_cols],
    }


def load_csv_bytes(
    raw_bytes: bytes,
    filename: str,
    delimiter_choice: str = "Otomatis",
) -> tuple[pd.DataFrame | None, str | None, dict[str, Any]]:
    """Validate CSV size, row/column bounds, and parse into a clean DataFrame."""
    if not raw_bytes:
        return None, "File yang diunggah kosong (0 byte). Pilih file CSV yang berisi data.", {}

    if len(raw_bytes) > MAX_FILE_BYTES:
        size_mb = len(raw_bytes) / (1024 * 1024)
        msg = f"Ukuran file {size_mb:.2f} MB melebihi batas maksimal 5,00 MB untuk layanan hosting gratis."
        return None, msg, {}

    sep = DELIMITER_OPTIONS.get(delimiter_choice) or detect_delimiter(raw_bytes)

    df, read_error = _read_with_fallback_encoding(raw_bytes, sep)
    if df is None:
        return None, f"Gagal membaca format CSV: {read_error}", {}
    if df.empty or df.shape[0] == 0:
        return None, "Dataset tidak memiliki baris observasi.", {}
    if df.shape[0] > MAX_ROWS:
        msg = f"Jumlah observasi ({df.shape[0]:,} baris) melebihi batas maksimal {MAX_ROWS:,} baris."
        return None, msg, {}
    if df.shape[1] > MAX_COLS:
        msg = f"Jumlah variabel ({df.shape[1]} kolom) melebihi batas maksimal {MAX_COLS} variabel."
        return None, msg, {}

    if df.shape[1] == 1 and delimiter_choice == "Otomatis":
        df, sep = _retry_other_separators(raw_bytes, df, sep)

    if df.shape[1] < 2:
        msg = (
            "Dataset hanya memiliki 1 kolom. Periksa pemisah kolom (koma atau titik koma) "
            "pada file CSV Anda."
        )
        return None, msg, {}

    df.columns = _clean_column_names(df.columns)
    return df, None, _build_metadata(df, filename, len(raw_bytes), sep)
