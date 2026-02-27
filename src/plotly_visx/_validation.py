"""Input validation for chart functions."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import pandas as pd

if TYPE_CHECKING:
    from collections.abc import Sequence


class PlotlyVisxError(Exception):
    """Base exception for plotly-visx."""


class InvalidColumnError(PlotlyVisxError):
    """Raised when a referenced column does not exist in the DataFrame."""


class InvalidArgumentError(PlotlyVisxError):
    """Raised when an argument has an invalid value."""


def validate_data_frame(
    data_frame: Any,
    *,
    required_columns: Sequence[str] = (),
    chart_type: str = "chart",
) -> pd.DataFrame:
    """Validate and coerce *data_frame* into a usable ``DataFrame``.

    Raises
    ------
    InvalidArgumentError
        If *data_frame* is not a ``DataFrame`` or is empty.
    InvalidColumnError
        If any *required_columns* are missing from the frame.
    """
    if data_frame is None:
        return data_frame  # type: ignore[return-value]  — handled downstream

    if not isinstance(data_frame, pd.DataFrame):
        raise InvalidArgumentError(
            f"{chart_type}() expected a pandas DataFrame for 'data_frame', "
            f"got {type(data_frame).__name__}"
        )

    if data_frame.empty:
        raise InvalidArgumentError(f"{chart_type}() received an empty DataFrame — nothing to plot")

    missing = [c for c in required_columns if c not in data_frame.columns]
    if missing:
        available = ", ".join(repr(c) for c in data_frame.columns)
        raise InvalidColumnError(
            f"{chart_type}() — column(s) {missing} not found in DataFrame. "
            f"Available columns: [{available}]"
        )

    return data_frame


def validate_column_args(
    data_frame: pd.DataFrame | None,
    args: dict[str, Any],
    chart_type: str,
) -> None:
    """Check that string column references actually exist in *data_frame*."""
    if data_frame is None:
        return

    column_params = ("x", "y", "color", "size", "symbol", "hover_name", "text", "line_dash")
    for param in column_params:
        value = args.get(param)
        if isinstance(value, str) and value not in data_frame.columns:
            available = ", ".join(repr(c) for c in data_frame.columns)
            raise InvalidColumnError(
                f"{chart_type}() — '{param}={value}' does not match any column. "
                f"Available columns: [{available}]"
            )

    # hover_data list entries
    hover_data = args.get("hover_data")
    if isinstance(hover_data, list):
        for col in hover_data:
            if isinstance(col, str) and col not in data_frame.columns:
                available = ", ".join(repr(c) for c in data_frame.columns)
                raise InvalidColumnError(
                    f"{chart_type}() — hover_data column '{col}' not found. "
                    f"Available columns: [{available}]"
                )


def validate_numeric_args(args: dict[str, Any], chart_type: str) -> None:
    """Validate that numeric parameters are in range."""
    opacity = args.get("opacity")
    if opacity is not None and (not isinstance(opacity, (int, float)) or not 0 <= opacity <= 1):
        raise InvalidArgumentError(
            f"{chart_type}() — 'opacity' must be a number between 0 and 1, got {opacity!r}"
        )

    for dim in ("width", "height"):
        val = args.get(dim)
        if val is not None and (not isinstance(val, (int, float)) or val <= 0):
            raise InvalidArgumentError(
                f"{chart_type}() — '{dim}' must be a positive number, got {val!r}"
            )

    nbins = args.get("nbins")
    if nbins is not None and (not isinstance(nbins, int) or nbins < 1):
        raise InvalidArgumentError(
            f"{chart_type}() — 'nbins' must be a positive integer, got {nbins!r}"
        )

    histnorm = args.get("histnorm")
    valid_histnorms = (None, "percent", "probability", "density", "probability density")
    if histnorm not in valid_histnorms:
        raise InvalidArgumentError(
            f"{chart_type}() — 'histnorm' must be one of {valid_histnorms}, got {histnorm!r}"
        )

    barmode = args.get("barmode")
    if barmode is not None:
        valid_barmodes = ("relative", "group", "overlay")
        if barmode not in valid_barmodes:
            raise InvalidArgumentError(
                f"{chart_type}() — 'barmode' must be one of {valid_barmodes}, got {barmode!r}"
            )

    orientation = args.get("orientation")
    if orientation is not None and orientation not in ("v", "h"):
        raise InvalidArgumentError(
            f"{chart_type}() — 'orientation' must be 'v' or 'h', got {orientation!r}"
        )
