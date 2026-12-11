"""Automated tests for the DataCraft profiling engine."""

import json

import numpy as np
import pandas as pd
import pytest

from datacraft import profile_csv, profile_dataframe


@pytest.fixture
def sample_data():
    """Provide a small, reproducible synthetic dataset."""
    return pd.DataFrame({
        "age": [21, 23, None, 21, 25],
        "score": [85, 92, 78, 85, None],
        "category": ["A", "B", "A", "A", "B"],
    })


def test_dataset_dimensions(sample_data):
    report = profile_dataframe(sample_data)

    assert report["overview"] == {
        "rows": 5,
        "columns": 3,
        "total_cells": 15,
    }


def test_missing_values(sample_data):
    report = profile_dataframe(sample_data)

    assert report["data_quality"]["missing_cells"] == 2
    assert report["data_quality"]["missing_percentage"] == 13.33
    assert report["columns"][0]["missing_count"] == 1
    assert report["columns"][0]["missing_percentage"] == 20.0


def test_duplicate_detection(sample_data):
    quality = profile_dataframe(sample_data)["data_quality"]

    assert quality["duplicate_rows"] == 1
    assert quality["duplicate_percentage"] == 20.0


def test_numerical_statistics(sample_data):
    stats = profile_dataframe(sample_data)["columns"][0]["statistics"]

    assert stats["valid_count"] == 4
    assert stats["mean"] == pytest.approx(22.5)
    assert stats["median"] == pytest.approx(22.0)
    assert stats["std"] == pytest.approx(1.9148542155)
    assert stats["min"] == 21.0
    assert stats["max"] == 25.0


def test_categorical_statistics(sample_data):
    categories = profile_dataframe(sample_data)["columns"][2]["categories"]

    assert categories["unique_count"] == 2
    assert categories["top_values"] == [
        {"value": "A", "count": 3},
        {"value": "B", "count": 2},
    ]


def test_empty_dataset():
    report = profile_dataframe(pd.DataFrame())

    assert report["overview"]["rows"] == 0
    assert report["overview"]["columns"] == 0
    assert report["data_quality"]["missing_percentage"] == 0.0
    assert report["data_quality"]["duplicate_percentage"] == 0.0
    assert report["columns"] == []


def test_all_missing_values():
    data = pd.DataFrame({"value": [np.nan, np.nan]})
    report = profile_dataframe(data)
    stats = report["columns"][0]["statistics"]

    assert report["data_quality"]["missing_percentage"] == 100.0
    assert stats["valid_count"] == 0
    assert stats["mean"] is None
    assert stats["median"] is None
    assert stats["std"] is None
    assert stats["min"] is None
    assert stats["max"] is None


def test_infinite_values():
    data = pd.DataFrame({
        "value": [1.0, np.inf, -np.inf, np.nan, 3.0]
    })

    stats = profile_dataframe(data)["columns"][0]["statistics"]

    assert stats["valid_count"] == 2
    assert stats["non_finite_count"] == 2
    assert stats["mean"] == pytest.approx(2.0)


def test_input_preservation(sample_data):
    original = sample_data.copy(deep=True)

    profile_dataframe(sample_data)

    pd.testing.assert_frame_equal(sample_data, original)


def test_json_compatibility(sample_data):
    report = profile_dataframe(sample_data)
    encoded = json.dumps(report, allow_nan=False)

    assert json.loads(encoded) == report


def test_invalid_input():
    with pytest.raises(TypeError, match="pandas DataFrame"):
        profile_dataframe([1, 2, 3])


def test_duplicate_column_names():
    data = pd.DataFrame(
        [[1, 2]],
        columns=["value", "value"],
    )

    with pytest.raises(ValueError, match="unique"):
        profile_dataframe(data)


def test_csv_profiling(tmp_path):
    source = tmp_path / "sample.csv"

    source.write_text(
        "value,category\n10,A\n20,B\n",
        encoding="utf-8",
    )

    report = profile_csv(source)

    assert report["overview"]["rows"] == 2
    assert report["overview"]["columns"] == 2
    assert report["columns"][0]["statistics"]["mean"] == 15.0


def test_missing_csv_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        profile_csv(tmp_path / "missing.csv")


def test_boolean_column():
    data = pd.DataFrame({"active": [True, False, True]})
    column = profile_dataframe(data)["columns"][0]

    assert "statistics" not in column
    assert column["categories"]["unique_count"] == 2


def test_single_numerical_observation():
    data = pd.DataFrame({"value": [10.0]})
    stats = profile_dataframe(data)["columns"][0]["statistics"]

    assert stats["valid_count"] == 1
    assert stats["mean"] == 10.0
    assert stats["std"] is None
