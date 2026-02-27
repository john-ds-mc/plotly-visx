"""Tests for input validation and error handling."""

from __future__ import annotations

import pandas as pd
import pytest

import plotly_visx as px
from plotly_visx._validation import (
    InvalidArgumentError,
    InvalidColumnError,
    validate_column_args,
    validate_data_frame,
    validate_numeric_args,
)


class TestValidateDataFrame:
    def test_none_passes(self) -> None:
        # None is valid — downstream code builds from arrays
        result = validate_data_frame(None, chart_type="scatter")
        assert result is None

    def test_non_dataframe_raises(self) -> None:
        with pytest.raises(InvalidArgumentError, match="expected a pandas DataFrame"):
            validate_data_frame({"x": [1, 2]}, chart_type="scatter")

    def test_empty_dataframe_raises(self) -> None:
        with pytest.raises(InvalidArgumentError, match="empty DataFrame"):
            validate_data_frame(pd.DataFrame(), chart_type="bar")

    def test_missing_required_columns(self) -> None:
        df = pd.DataFrame({"a": [1]})
        with pytest.raises(InvalidColumnError, match="not found"):
            validate_data_frame(df, required_columns=["b"], chart_type="scatter")

    def test_valid_dataframe_passes(self, sample_df: pd.DataFrame) -> None:
        result = validate_data_frame(sample_df, chart_type="scatter")
        assert result is sample_df


class TestValidateColumnArgs:
    def test_bad_x_column(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidColumnError, match="x=nonexistent"):
            validate_column_args(sample_df, {"x": "nonexistent"}, "scatter")

    def test_bad_color_column(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidColumnError, match="color=oops"):
            validate_column_args(sample_df, {"color": "oops"}, "scatter")

    def test_bad_hover_data_entry(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidColumnError, match="hover_data column"):
            validate_column_args(sample_df, {"hover_data": ["missing"]}, "scatter")

    def test_valid_columns_pass(self, sample_df: pd.DataFrame) -> None:
        validate_column_args(sample_df, {"x": "x", "y": "y", "color": "category"}, "scatter")

    def test_none_df_skips(self) -> None:
        # Should not raise
        validate_column_args(None, {"x": "anything"}, "scatter")


class TestValidateNumericArgs:
    def test_opacity_out_of_range(self) -> None:
        with pytest.raises(InvalidArgumentError, match="opacity"):
            validate_numeric_args({"opacity": 1.5}, "scatter")

    def test_opacity_negative(self) -> None:
        with pytest.raises(InvalidArgumentError, match="opacity"):
            validate_numeric_args({"opacity": -0.1}, "scatter")

    def test_opacity_valid(self) -> None:
        validate_numeric_args({"opacity": 0.5}, "scatter")

    def test_negative_width(self) -> None:
        with pytest.raises(InvalidArgumentError, match="width"):
            validate_numeric_args({"width": -100}, "scatter")

    def test_nbins_zero(self) -> None:
        with pytest.raises(InvalidArgumentError, match="nbins"):
            validate_numeric_args({"nbins": 0}, "histogram")

    def test_invalid_histnorm(self) -> None:
        with pytest.raises(InvalidArgumentError, match="histnorm"):
            validate_numeric_args({"histnorm": "bogus"}, "histogram")

    def test_invalid_barmode(self) -> None:
        with pytest.raises(InvalidArgumentError, match="barmode"):
            validate_numeric_args({"barmode": "stacked"}, "bar")

    def test_invalid_orientation(self) -> None:
        with pytest.raises(InvalidArgumentError, match="orientation"):
            validate_numeric_args({"orientation": "z"}, "bar")


class TestEndToEndValidation:
    """Ensure that invalid inputs to the public API raise clear errors."""

    def test_scatter_bad_column(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidColumnError):
            px.scatter(sample_df, x="nonexistent", y="y")

    def test_scatter_not_a_dataframe(self) -> None:
        with pytest.raises(InvalidArgumentError):
            px.scatter(data_frame=[1, 2, 3], x="x", y="y")

    def test_histogram_bad_histnorm(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidArgumentError):
            px.histogram(sample_df, x="x", histnorm="bogus")

    def test_bar_bad_barmode(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidArgumentError):
            px.bar(sample_df, x="x", y="y", barmode="stacked")

    def test_opacity_out_of_range(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(InvalidArgumentError):
            px.scatter(sample_df, x="x", y="y", opacity=2.0)
