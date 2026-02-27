"""Tests for the VisxFigure widget class."""

from __future__ import annotations

from plotly_visx._figure import VisxFigure


def _make_spec(**overrides) -> dict:
    base = {
        "chartType": "scatter",
        "data": [{"x": 1, "y": 2}],
        "traces": [{"name": "t1", "x": "x", "y": "y", "dataIndices": [0]}],
        "layout": {"width": 720, "height": 420},
    }
    base.update(overrides)
    return base


class TestVisxFigure:
    def test_init_empty(self) -> None:
        fig = VisxFigure()
        assert fig.figure_spec == {}

    def test_init_with_spec(self) -> None:
        spec = _make_spec()
        fig = VisxFigure(figure_spec=spec)
        assert fig.figure_spec["chartType"] == "scatter"

    def test_to_dict(self) -> None:
        spec = _make_spec()
        fig = VisxFigure(figure_spec=spec)
        d = fig.to_dict()
        assert d == spec
        # Should be a copy
        assert d is not fig.figure_spec

    def test_data_property(self) -> None:
        spec = _make_spec()
        fig = VisxFigure(figure_spec=spec)
        assert fig.data == spec["data"]

    def test_layout_property(self) -> None:
        spec = _make_spec()
        fig = VisxFigure(figure_spec=spec)
        assert fig.layout == spec["layout"]

    def test_update_layout(self) -> None:
        fig = VisxFigure(figure_spec=_make_spec())
        result = fig.update_layout(title="Hello", width=900)
        assert result is fig  # chaining
        assert fig.layout["title"] == "Hello"
        assert fig.layout["width"] == 900

    def test_update_traces(self) -> None:
        fig = VisxFigure(figure_spec=_make_spec())
        result = fig.update_traces(opacity=0.5)
        assert result is fig
        assert fig.to_dict()["traces"][0]["opacity"] == 0.5

    def test_data_property_empty(self) -> None:
        fig = VisxFigure()
        assert fig.data == []

    def test_layout_property_empty(self) -> None:
        fig = VisxFigure()
        assert fig.layout == {}
