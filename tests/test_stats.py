"""Tests for box and violin statistics."""

from __future__ import annotations

import numpy as np
import pandas as pd

from plotly_visx._stats import (
    compute_box_stats,
    compute_density,
    compute_quartiles,
    compute_violin_stats,
)


class TestComputeQuartiles:
    def test_simple(self) -> None:
        values = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        stats = compute_quartiles(values)
        assert stats["median"] == 5.5
        assert stats["q1"] == 3.25
        assert stats["q3"] == 7.75
        assert stats["mean"] == 5.5

    def test_outlier_detection(self) -> None:
        values = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is an outlier
        stats = compute_quartiles(values)
        assert 100 in stats["outliers"]

    def test_no_outliers(self) -> None:
        values = pd.Series([1, 2, 3, 4, 5])
        stats = compute_quartiles(values)
        assert stats["outliers"] == []

    def test_all_keys_present(self) -> None:
        stats = compute_quartiles(pd.Series(range(20)))
        for key in ("min", "q1", "median", "q3", "max", "mean", "outliers"):
            assert key in stats


class TestComputeBoxStats:
    def test_single_group(self) -> None:
        df = pd.DataFrame({"y": range(50)})
        data, traces = compute_box_stats(df, x=None, y="y")
        assert len(traces) == 1
        assert len(traces[0]["stats"]) >= 1

    def test_categorical_grouping(self) -> None:
        df = pd.DataFrame({"cat": ["A"] * 30 + ["B"] * 30, "val": list(range(60))})
        data, traces = compute_box_stats(df, x="cat", y="val")
        assert len(traces[0]["stats"]) == 2

    def test_color_grouping(self) -> None:
        df = pd.DataFrame(
            {
                "cat": ["X"] * 40 + ["Y"] * 40,
                "grp": (["G1"] * 20 + ["G2"] * 20) * 2,
                "val": list(range(80)),
            }
        )
        data, traces = compute_box_stats(df, x="cat", y="val", color="grp")
        assert len(traces) == 2  # G1, G2


class TestComputeViolinStats:
    def test_produces_density(self) -> None:
        df = pd.DataFrame({"y": np.random.randn(100)})
        data, traces = compute_violin_stats(df, x=None, y="y")
        assert len(traces) == 1
        density = traces[0]["stats"][0]["density"]
        assert len(density) > 0
        assert "value" in density[0]
        assert "density" in density[0]

    def test_grouped(self) -> None:
        df = pd.DataFrame({"cat": ["A"] * 50 + ["B"] * 50, "val": np.random.randn(100)})
        data, traces = compute_violin_stats(df, x="cat", y="val")
        assert len(traces[0]["stats"]) == 2


class TestComputeDensity:
    def test_returns_list_of_dicts(self) -> None:
        result = compute_density(pd.Series(np.random.randn(50)), points=50)
        assert len(result) == 50
        assert "value" in result[0]
        assert "density" in result[0]

    def test_short_series(self) -> None:
        # Fewer than 2 values → empty
        result = compute_density(pd.Series([1.0]), points=10)
        assert result == []

    def test_constant_values(self) -> None:
        result = compute_density(pd.Series([5.0] * 20), points=10)
        assert len(result) == 10
