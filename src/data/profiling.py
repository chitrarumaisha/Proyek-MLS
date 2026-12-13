"""Dataset profiling: variable summaries and task recommendation."""

from __future__ import annotations

import pandas as pd


def build_column_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Create variable summary table including dtype, missing counts, and cardinality."""
    rows = []
    n_rows = len(df)
    for col in df.columns:
        ser = df[col]
        missing = int(ser.isna().sum())
        rows.append(
            {
                "Variabel": col,
                "Kategori": "Numerik" if pd.api.types.is_numeric_dtype(ser) else "Kategorik",
                "Tipe Data": str(ser.dtype),
                "Terisi": n_rows - missing,
                "Missing Value": missing,
                "Missing (%)": round((missing / n_rows) * 100.0, 2) if n_rows else 0.0,
                "Nilai Unik": int(ser.nunique(dropna=True)),
                "Contoh Nilai": ", ".join(str(v) for v in ser.dropna().head(3).tolist()),
            }
        )
    return pd.DataFrame(rows)


def build_categorical_summary(df: pd.DataFrame, cat_cols: list[str]) -> pd.DataFrame:
    """Summarize categorical variables: unique count, mode, and mode frequency."""
    rows = []
    for c in cat_cols:
        top_val = df[c].mode(dropna=True)
        rows.append(
            {
                "Variabel": c,
                "Kategori Unik": int(df[c].nunique(dropna=True)),
                "Modus": str(top_val.iloc[0]) if not top_val.empty else "-",
                "Frekuensi Modus": int((df[c] == top_val.iloc[0]).sum()) if not top_val.empty else 0,
            }
        )
    return pd.DataFrame(rows)


def infer_supervised_task(series: pd.Series) -> tuple[str, str]:
    """Recommend Classification or Regression from target column characteristics."""
    clean = series.dropna()
    if clean.empty:
        return "Klasifikasi", "Variabel target kosong setelah menghapus missing value."

    n_unique = int(clean.nunique())
    if not pd.api.types.is_numeric_dtype(clean):
        return "Klasifikasi", f"Target bertipe kategorik/teks dengan {n_unique} kelas unik."

    is_integer_like = bool((clean % 1 == 0).all())
    if is_integer_like and n_unique <= 15:
        return (
            "Klasifikasi",
            f"Target bernilai diskret dengan {n_unique} nilai unik, sesuai untuk klasifikasi.",
        )
    return (
        "Regresi",
        f"Target bertipe numerik kontinu dengan {n_unique} nilai unik, sesuai untuk regresi.",
    )
