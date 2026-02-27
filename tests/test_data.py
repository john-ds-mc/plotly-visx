"""Tests for DataFrame processing utilities."""

from __future__ import annotations

import numpy as np
import pandas as pd

from plotly_visx._data import (
    build_dataframe_from_args,
    dataframe_to_records,
    extract_needed_columns,
    group_by_color,
    infer_column_type,
    process_dataframe,
)


class TestProcessDataframe:
    def test_filters_to_needed_columns(self, sample_df: pd.DataFrame) -> None:
        df, ctypes = process_dataframe(sample_df, {"x": "x", "y": "y"})
        assert set(df.columns) == {"x", "y"}

    def test_returns_column_types(self, sample_df: pd.DataFrame) -> None:
        df, ctypes = process_dataframe(sample_df, {"x": "x", "y": "y", "color": "category"})
        assert ctypes["x"] == "numeric"
        assert ctypes["category"] == "categorical"

    def test_none_dataframe_builds_from_args(self) -> None:
        df, ctypes = process_dataframe(None, {"x": [1, 2, 3], "y": [4, 5, 6]})
        assert len(df) == 3
        assert list(df.columns) == ["x", "y"]


class TestBuildDataframeFromArgs:
    def test_arrays(self) -> None:
        df = build_dataframe_from_args({"x": [1, 2], "y": [3, 4]})
        assert len(df) == 2

    def test_skips_string_args(self) -> None:
        df = build_dataframe_from_args({"x": "col_name", "y": [1, 2]})
        assert "x" not in df.columns
        assert "y" in df.columns


class TestExtractNeededColumns:
    def test_extracts_xy(self) -> None:
        cols = extract_needed_columns({"x": "a", "y": "b"})
        assert "a" in cols
        assert "b" in cols

    def test_extracts_hover_data_list(self) -> None:
        cols = extract_needed_columns({"x": "a", "hover_data": ["c", "d"]})
        assert "c" in cols
        assert "d" in cols

    def test_extracts_hover_data_dict(self) -> None:
        cols = extract_needed_columns({"x": "a", "hover_data": {"c": True}})
        assert "c" in cols


class TestInferColumnType:
    def test_numeric(self) -> None:
        assert infer_column_type(pd.Series([1, 2, 3])) == "numeric"

    def test_datetime(self) -> None:
        s = pd.Series(pd.date_range("2024-01-01", periods=3))
        assert infer_column_type(s) == "datetime"

    def test_categorical(self) -> None:
        assert infer_column_type(pd.Series(["a", "b", "c"])) == "categorical"


class TestDataframeToRecords:
    def test_handles_numpy_types(self) -> None:
        df = pd.DataFrame({"x": np.array([1, 2], dtype=np.int64)})
        records = dataframe_to_records(df)
        assert isinstance(records[0]["x"], int)

    def test_handles_nan(self) -> None:
        df = pd.DataFrame({"x": [1.0, float("nan")]})
        records = dataframe_to_records(df)
        assert records[1]["x"] is None

    def test_handles_timestamp(self) -> None:
        df = pd.DataFrame({"d": pd.to_datetime(["2024-01-01"])})
        records = dataframe_to_records(df)
        assert isinstance(records[0]["d"], str)
        assert "2024" in records[0]["d"]


class TestGroupByColor:
    def test_no_color(self, sample_df: pd.DataFrame) -> None:
        groups = group_by_color(sample_df, None, ["red"])
        assert len(groups) == 1
        assert groups[0]["dataIndices"] == list(range(len(sample_df)))

    def test_with_color(self, sample_df: pd.DataFrame) -> None:
        colors = ["#aaa", "#bbb"]
        groups = group_by_color(sample_df, "category", colors)
        assert len(groups) == 2
        names = {g["name"] for g in groups}
        assert names == {"A", "B"}

    def test_color_wraps_palette(self) -> None:
        df = pd.DataFrame({"c": ["a", "b", "c", "d"], "v": [1, 2, 3, 4]})
        groups = group_by_color(df, "c", ["#111", "#222"])
        # 4 groups but only 2 colors → wraps
        assert len(groups) == 4
        assert groups[2]["staticColor"] == "#111"
