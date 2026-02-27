"""Tests for histogram binning."""

from __future__ import annotations

import numpy as np
import pandas as pd

from plotly_visx._binning import compute_histogram_bins, normalize_counts


class TestComputeHistogramBins:
    def test_basic(self) -> None:
        df = pd.DataFrame({"x": np.random.randn(100)})
        data, traces = compute_histogram_bins(df, x="x")
        assert len(data) > 0
        assert len(traces) == 1
        assert traces[0]["x"] == "bin_center"
        assert traces[0]["y"] == "count"

    def test_nbins(self) -> None:
        df = pd.DataFrame({"x": range(100)})
        data, traces = compute_histogram_bins(df, x="x", nbins=5)
        assert len(data) == 5

    def test_color_grouping(self) -> None:
        df = pd.DataFrame({"x": range(20), "c": ["A"] * 10 + ["B"] * 10})
        data, traces = compute_histogram_bins(df, x="x", color="c", nbins=5)
        assert len(traces) == 2
        assert traces[0]["name"] == "A"
        assert traces[1]["name"] == "B"

    def test_bin_records_structure(self) -> None:
        df = pd.DataFrame({"x": [1.0, 2.0, 3.0, 4.0, 5.0]})
        data, _ = compute_histogram_bins(df, x="x", nbins=3)
        record = data[0]
        assert "bin_center" in record
        assert "bin_start" in record
        assert "bin_end" in record
        assert "count" in record

    def test_default_color_sequence(self) -> None:
        df = pd.DataFrame({"x": [1, 2, 3]})
        _, traces = compute_histogram_bins(df, x="x")
        assert traces[0]["staticColor"]  # should have a color


class TestNormalizeCounts:
    def test_none_returns_raw(self) -> None:
        counts = np.array([10.0, 20.0, 30.0])
        result = normalize_counts(counts, None, 1.0, 60)
        np.testing.assert_array_equal(result, counts)

    def test_percent(self) -> None:
        counts = np.array([10.0, 20.0, 30.0])
        result = normalize_counts(counts, "percent", 1.0, 60)
        np.testing.assert_allclose(result.sum(), 100.0)

    def test_probability(self) -> None:
        counts = np.array([10.0, 20.0, 30.0])
        result = normalize_counts(counts, "probability", 1.0, 60)
        np.testing.assert_allclose(result.sum(), 1.0)

    def test_density(self) -> None:
        counts = np.array([10.0, 20.0])
        result = normalize_counts(counts, "density", 2.0, 30)
        expected = counts / (30 * 2.0)
        np.testing.assert_allclose(result, expected)
