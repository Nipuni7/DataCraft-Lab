"""Dataset profiling and descriptive data quality analysis."""

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


def _percentage(count: int, total: int) -> float:
    """Calculate a percentage safely, including empty datasets."""
    return round(count / total * 100, 2) if total else 0.0


def _safe_number(value: Any) -> float | None:
    """Convert a numerical statistic into a JSON-safe value."""
    if pd.isna(value) or not np.isfinite(value):
        return None

    return float(value)


def _profile_numeric(series: pd.Series) -> dict[str, Any]:
    """Calculate descriptive statistics for a numerical column."""
    clean = series.replace([np.inf, -np.inf], np.nan).dropna()

    return {
        "valid_count": int(clean.size),
        "non_finite_count": int(series.notna().sum() - clean.size),
        "mean": _safe_number(clean.mean()),
        "median": _safe_number(clean.median()),
        "std": _safe_number(clean.std()),
        "min": _safe_number(clean.min()),
        "max": _safe_number(clean.max()),
    }


def _profile_categorical(series: pd.Series) -> dict[str, Any]:
    """Summarise categorical values and their frequencies."""
    frequencies = series.dropna().value_counts().head(5)

    return {
        "unique_count": int(series.nunique(dropna=True)),
        "top_values": [
            {
                "value": str(value),
                "count": int(count),
            }
            for value, count in frequencies.items()
        ],
    }


def profile_dataframe(data: pd.DataFrame) -> dict[str, Any]:
    """Generate a structured profile without modifying the dataset.

    The report includes dataset dimensions, missing values,
    duplicate records, column types and descriptive statistics.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not data.columns.is_unique:
        raise ValueError("Column names must be unique.")

    rows, columns = data.shape
    total_cells = rows * columns

    missing_cells = int(data.isna().sum().sum())
    duplicate_rows = int(data.duplicated().sum()) if columns else 0

    column_profiles = []

    for column in data.columns:
        series = data[column]
        missing_count = int(series.isna().sum())

        profile = {
            "name": str(column),
            "dtype": str(series.dtype),
            "missing_count": missing_count,
            "missing_percentage": _percentage(missing_count, rows),
            "unique_count": int(series.nunique(dropna=True)),
        }

        if (
            pd.api.types.is_numeric_dtype(series)
            and not pd.api.types.is_bool_dtype(series)
            and not pd.api.types.is_complex_dtype(series)
        ):
            profile["statistics"] = _profile_numeric(series)
        else:
            profile["categories"] = _profile_categorical(series)

        column_profiles.append(profile)

    return {
        "overview": {
            "rows": int(rows),
            "columns": int(columns),
            "total_cells": int(total_cells),
        },
        "data_quality": {
            "missing_cells": missing_cells,
            "missing_percentage": _percentage(
                missing_cells, total_cells
            ),
            "duplicate_rows": duplicate_rows,
            "duplicate_percentage": _percentage(
                duplicate_rows, rows
            ),
        },
        "columns": column_profiles,
    }


def profile_csv(
    path: str | Path,
    **read_csv_options: Any,
) -> dict[str, Any]:
    """Load a CSV file and generate its dataset profile."""
    source = Path(path)

    if not source.is_file():
        raise FileNotFoundError(f"CSV file not found: {source}")

    data = pd.read_csv(source, **read_csv_options)

    return profile_dataframe(data)
