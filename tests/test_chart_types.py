"""Tests for the public chart-function API (px.scatter, px.line, etc.)."""

from __future__ import annotations

from typing import TYPE_CHECKING

import plotly_visx as px
from plotly_visx._figure import VisxFigure

if TYPE_CHECKING:
    import pandas as pd

# ---------------------------------------------------------------------------
# Scatter
# ---------------------------------------------------------------------------


class TestScatter:
    def test_basic(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y")
        assert isinstance(fig, VisxFigure)
        spec = fig.to_dict()
        assert spec["chartType"] == "scatter"
        assert len(spec["data"]) == len(sample_df)
        assert len(spec["traces"]) == 1

    def test_color_grouping(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", color="category")
        spec = fig.to_dict()
        assert len(spec["traces"]) == 2  # A and B

    def test_title_and_labels(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(
            sample_df,
            x="x",
            y="y",
            title="My Title",
            labels={"x": "X-Axis", "y": "Y-Axis"},
        )
        layout = fig.layout
        assert layout["title"] == "My Title"
        assert layout["xaxis"]["title"] == "X-Axis"

    def test_size_literal(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", size=10)
        trace = fig.to_dict()["traces"][0]
        assert trace["size"] == 10

    def test_log_axes(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", log_x=True, log_y=True)
        layout = fig.layout
        assert layout["xaxis"]["type"] == "log"
        assert layout["yaxis"]["type"] == "log"


# ---------------------------------------------------------------------------
# Line
# ---------------------------------------------------------------------------


class TestLine:
    def test_basic(self, sample_df: pd.DataFrame) -> None:
        fig = px.line(sample_df, x="x", y="y")
        assert fig.to_dict()["chartType"] == "line"

    def test_markers(self, sample_df: pd.DataFrame) -> None:
        fig = px.line(sample_df, x="x", y="y", markers=True)
        assert fig.to_dict()["traces"][0]["showMarkers"] is True

    def test_color(self, sample_df: pd.DataFrame) -> None:
        fig = px.line(sample_df, x="x", y="y", color="category")
        assert len(fig.to_dict()["traces"]) == 2


# ---------------------------------------------------------------------------
# Bar
# ---------------------------------------------------------------------------


class TestBar:
    def test_basic(self, sample_df: pd.DataFrame) -> None:
        fig = px.bar(sample_df, x="category", y="value")
        assert fig.to_dict()["chartType"] == "bar"
        assert len(fig.to_dict()["traces"]) == 1

    def test_color_stacked(self, sample_df: pd.DataFrame) -> None:
        fig = px.bar(sample_df, x="category", y="value", color="category")
        assert len(fig.to_dict()["traces"]) == 2


# ---------------------------------------------------------------------------
# Histogram
# ---------------------------------------------------------------------------


class TestHistogram:
    def test_basic(self, large_df: pd.DataFrame) -> None:
        fig = px.histogram(large_df, x="x")
        spec = fig.to_dict()
        assert spec["chartType"] == "histogram"
        assert len(spec["data"]) > 0
        assert len(spec["traces"]) == 1

    def test_nbins(self, large_df: pd.DataFrame) -> None:
        fig = px.histogram(large_df, x="x", nbins=10)
        assert len(fig.to_dict()["data"]) == 10

    def test_color_grouped(self, large_df: pd.DataFrame) -> None:
        fig = px.histogram(large_df, x="x", color="group")
        assert len(fig.to_dict()["traces"]) == 3

    def test_histnorm(self, large_df: pd.DataFrame) -> None:
        fig = px.histogram(large_df, x="x", histnorm="percent")
        total = sum(d["count"] for d in fig.to_dict()["data"])
        assert 99.0 < total < 101.0  # should sum to ~100%


# ---------------------------------------------------------------------------
# Area
# ---------------------------------------------------------------------------


class TestArea:
    def test_basic(self, sample_df: pd.DataFrame) -> None:
        fig = px.area(sample_df, x="x", y="y")
        spec = fig.to_dict()
        assert spec["chartType"] == "area"
        assert spec["traces"][0].get("fillOpacity") == 0.4

    def test_color(self, sample_df: pd.DataFrame) -> None:
        fig = px.area(sample_df, x="x", y="y", color="category")
        assert len(fig.to_dict()["traces"]) == 2


# ---------------------------------------------------------------------------
# Box
# ---------------------------------------------------------------------------


class TestBox:
    def test_basic(self, large_df: pd.DataFrame) -> None:
        fig = px.box(large_df, y="x")
        spec = fig.to_dict()
        assert spec["chartType"] == "box"
        assert len(spec["traces"]) >= 1
        stats = spec["traces"][0]["stats"]
        assert len(stats) >= 1
        assert "median" in stats[0]
        assert "q1" in stats[0]
        assert "q3" in stats[0]

    def test_grouped(self, large_df: pd.DataFrame) -> None:
        fig = px.box(large_df, x="group", y="x")
        stats = fig.to_dict()["traces"][0]["stats"]
        assert len(stats) == 3  # Alpha, Beta, Gamma


# ---------------------------------------------------------------------------
# Violin
# ---------------------------------------------------------------------------


class TestViolin:
    def test_basic(self, large_df: pd.DataFrame) -> None:
        fig = px.violin(large_df, y="x")
        spec = fig.to_dict()
        assert spec["chartType"] == "violin"
        stats = spec["traces"][0]["stats"]
        assert len(stats) >= 1
        assert "density" in stats[0]
        assert len(stats[0]["density"]) > 0

    def test_grouped(self, large_df: pd.DataFrame) -> None:
        fig = px.violin(large_df, x="group", y="x")
        stats = fig.to_dict()["traces"][0]["stats"]
        assert len(stats) == 3


# ---------------------------------------------------------------------------
# Cross-cutting
# ---------------------------------------------------------------------------


class TestCrossCutting:
    def test_dark_template(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", template="plotly_dark")
        assert fig.layout.get("theme") == "dark"

    def test_custom_dimensions(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", width=1000, height=600)
        assert fig.layout["width"] == 1000
        assert fig.layout["height"] == 600

    def test_hover_data_list(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", hover_data=["value"])
        assert fig.layout.get("hoverData") == ["value"]

    def test_hover_data_dict(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", hover_data={"value": True})
        assert fig.layout.get("hoverData") == ["value"]

    def test_range_axes(self, sample_df: pd.DataFrame) -> None:
        fig = px.scatter(sample_df, x="x", y="y", range_x=[0, 10], range_y=[-5, 5])
        assert fig.layout["xaxis"]["range"] == [0, 10]
        assert fig.layout["yaxis"]["range"] == [-5, 5]
