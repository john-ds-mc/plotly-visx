"""Tests for the defaults and color palette system."""

from __future__ import annotations

import plotly_visx as px
from plotly_visx._defaults import (
    DEFAULT_COLOR_SEQUENCE,
    DEFAULT_HEIGHT,
    DEFAULT_WIDTH,
    ColorPalettes,
    PxDefaults,
)


class TestPxDefaults:
    def test_initial_state(self) -> None:
        d = PxDefaults()
        assert d.width is None
        assert d.height is None
        assert d.template is None
        assert d.labels == {}
        assert d.category_orders == {}
        assert d.color_discrete_sequence == DEFAULT_COLOR_SEQUENCE

    def test_setters(self) -> None:
        d = PxDefaults()
        d.width = 800
        d.height = 500
        d.template = "plotly_dark"
        d.labels = {"x": "Foo"}
        d.category_orders = {"c": ["a", "b"]}
        d.color_discrete_sequence = ["#aaa"]

        assert d.width == 800
        assert d.height == 500
        assert d.template == "plotly_dark"
        assert d.labels == {"x": "Foo"}
        assert d.category_orders == {"c": ["a", "b"]}
        assert d.color_discrete_sequence == ["#aaa"]

    def test_reset_to_none(self) -> None:
        d = PxDefaults()
        d.width = 100
        d.width = None
        assert d.width is None

    def test_labels_setter_none(self) -> None:
        d = PxDefaults()
        d.labels = None  # type: ignore[assignment]
        assert d.labels == {}


class TestColorPalettes:
    def test_palette_attributes(self) -> None:
        assert len(ColorPalettes.PRISM) == 10
        assert len(ColorPalettes.OCEAN) == 10
        assert len(ColorPalettes.SUNSET) == 10

    def test_semantic_colors(self) -> None:
        assert ColorPalettes.POSITIVE.startswith("#")
        assert ColorPalettes.NEGATIVE.startswith("#")

    def test_sequential_default(self) -> None:
        seq = ColorPalettes.sequential(n=3)
        assert len(seq) == 3

    def test_sequential_named(self) -> None:
        for palette in ("blue", "green", "purple", "orange", "gray"):
            seq = ColorPalettes.sequential(n=3, palette=palette)
            assert len(seq) == 3

    def test_sequential_overflow(self) -> None:
        seq = ColorPalettes.sequential(n=100, palette="blue")
        assert len(seq) == 5  # returns full palette when n > available


class TestDefaultConstants:
    def test_dimensions(self) -> None:
        assert DEFAULT_WIDTH == 720
        assert DEFAULT_HEIGHT == 420

    def test_module_level_singletons(self) -> None:
        assert isinstance(px.defaults, PxDefaults)
        assert isinstance(px.colors, ColorPalettes)
