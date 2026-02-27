"""Core figure building logic."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ._data import dataframe_to_records, group_by_color, process_dataframe
from ._defaults import DEFAULT_HEIGHT, DEFAULT_WIDTH, defaults
from ._figure import VisxFigure
from ._validation import validate_column_args, validate_data_frame, validate_numeric_args

if TYPE_CHECKING:
    import pandas as pd


def make_figure(
    args: dict[str, Any],
    chart_type: str,
) -> VisxFigure:
    """
    Core function to build figure spec and return widget.

    This mirrors plotly.express._core.make_figure but outputs visx-compatible spec.

    Args:
        args: Arguments passed to the chart function (locals())
        chart_type: Type of chart ('scatter', 'line', 'bar', etc.)

    Returns:
        VisxFigure widget
    """
    # Apply global defaults
    args = apply_defaults(args)

    # Validate inputs
    data_frame = args.get("data_frame")
    validate_data_frame(data_frame, chart_type=chart_type)
    validate_column_args(data_frame, args, chart_type)
    validate_numeric_args(args, chart_type)

    # Process DataFrame
    df, column_types = process_dataframe(data_frame, args)

    # Get color sequence
    color_sequence = args.get("color_discrete_sequence") or defaults.color_discrete_sequence

    # Handle special chart types
    if chart_type == "histogram":
        return make_histogram_figure(df, args, color_sequence)
    elif chart_type == "box":
        return make_box_figure(df, args, color_sequence)
    elif chart_type == "violin":
        return make_violin_figure(df, args, color_sequence)

    # Standard chart types (scatter, line, bar, area)
    # Convert to records
    data = dataframe_to_records(df)

    # Build traces based on color grouping
    color_column = args.get("color")
    x_col = args.get("x")
    y_col = args.get("y")

    if color_column and color_column in df.columns:
        trace_groups = group_by_color(df, color_column, color_sequence)
        traces = []
        for group in trace_groups:
            trace = {
                "name": group.get("name", ""),
                "x": x_col,
                "y": y_col,
                "staticColor": group.get("staticColor", color_sequence[0]),
                "dataIndices": group.get("dataIndices", []),
                "opacity": args.get("opacity"),
            }

            # Add chart-specific options
            if chart_type == "scatter":
                size = args.get("size")
                if isinstance(size, (int, float)):
                    trace["size"] = size
                trace["symbol"] = args.get("symbol")
            elif chart_type == "line":
                trace["showMarkers"] = args.get("markers", False)
            elif chart_type == "area":
                trace["fillOpacity"] = args.get("opacity", 0.4)

            traces.append(trace)
    else:
        # Single trace
        trace = {
            "name": "",
            "x": x_col,
            "y": y_col,
            "staticColor": color_sequence[0],
            "dataIndices": list(range(len(data))),
            "opacity": args.get("opacity"),
        }

        if chart_type == "scatter":
            size = args.get("size")
            if isinstance(size, (int, float)):
                trace["size"] = size
        elif chart_type == "line":
            trace["showMarkers"] = args.get("markers", False)
        elif chart_type == "area":
            trace["fillOpacity"] = args.get("opacity", 0.4)

        traces = [trace]

    # Build layout
    layout = build_layout(args, column_types)

    # Create figure spec
    figure_spec = {
        "chartType": chart_type,
        "data": data,
        "traces": traces,
        "layout": layout,
    }

    return VisxFigure(figure_spec=figure_spec)


def make_histogram_figure(
    df: pd.DataFrame,
    args: dict[str, Any],
    color_sequence: list[str],
) -> VisxFigure:
    """Build histogram figure with binned data."""
    from ._binning import compute_histogram_bins

    x_col = args.get("x")
    y_col = args.get("y")

    binned_data, traces = compute_histogram_bins(
        df,
        x=x_col,
        y=y_col,
        nbins=args.get("nbins"),
        histnorm=args.get("histnorm"),
        color=args.get("color"),
        color_sequence=color_sequence,
    )

    layout = build_layout(args, {})
    # Override x-axis title for histogram
    if layout.get("xaxis") and not layout["xaxis"].get("title"):
        layout["xaxis"]["title"] = x_col
    if layout.get("yaxis") and not layout["yaxis"].get("title"):
        layout["yaxis"]["title"] = "count"

    figure_spec = {
        "chartType": "histogram",
        "data": binned_data,
        "traces": traces,
        "layout": layout,
    }

    return VisxFigure(figure_spec=figure_spec)


def make_box_figure(
    df: pd.DataFrame,
    args: dict[str, Any],
    color_sequence: list[str],
) -> VisxFigure:
    """Build box plot figure with computed statistics."""
    from ._stats import compute_box_stats

    data, traces = compute_box_stats(
        df,
        x=args.get("x"),
        y=args.get("y"),
        color=args.get("color"),
        color_sequence=color_sequence,
    )

    layout = build_layout(args, {})

    figure_spec = {
        "chartType": "box",
        "data": data,
        "traces": traces,
        "layout": layout,
    }

    return VisxFigure(figure_spec=figure_spec)


def make_violin_figure(
    df: pd.DataFrame,
    args: dict[str, Any],
    color_sequence: list[str],
) -> VisxFigure:
    """Build violin plot figure with computed statistics and density."""
    from ._stats import compute_violin_stats

    data, traces = compute_violin_stats(
        df,
        x=args.get("x"),
        y=args.get("y"),
        color=args.get("color"),
        color_sequence=color_sequence,
    )

    layout = build_layout(args, {})

    figure_spec = {
        "chartType": "violin",
        "data": data,
        "traces": traces,
        "layout": layout,
    }

    return VisxFigure(figure_spec=figure_spec)


def apply_defaults(args: dict[str, Any]) -> dict[str, Any]:
    """Apply global defaults to arguments."""
    args = dict(args)

    # Apply dimension defaults
    if args.get("width") is None and defaults.width is not None:
        args["width"] = defaults.width
    if args.get("height") is None and defaults.height is not None:
        args["height"] = defaults.height

    # Apply color sequence default
    if args.get("color_discrete_sequence") is None:
        args["color_discrete_sequence"] = defaults.color_discrete_sequence

    # Apply label defaults
    labels = dict(defaults.labels)
    if args.get("labels"):
        labels.update(args["labels"])
    args["labels"] = labels

    return args


def build_layout(args: dict[str, Any], column_types: dict[str, str]) -> dict[str, Any]:
    """Build layout specification from arguments."""
    labels = args.get("labels", {})

    layout: dict[str, Any] = {
        "width": args.get("width") or DEFAULT_WIDTH,
        "height": args.get("height") or DEFAULT_HEIGHT,
        "showGrid": True,
        "showTooltip": True,
    }

    # Title
    if args.get("title"):
        layout["title"] = args["title"]

    # X-axis
    x_col = args.get("x")
    xaxis: dict[str, Any] = {}
    if x_col:
        xaxis["title"] = labels.get(x_col, x_col)
    if args.get("log_x"):
        xaxis["type"] = "log"
    if args.get("range_x"):
        xaxis["range"] = args["range_x"]
    if xaxis:
        layout["xaxis"] = xaxis

    # Y-axis
    y_col = args.get("y")
    yaxis: dict[str, Any] = {}
    if y_col:
        yaxis["title"] = labels.get(y_col, y_col)
    if args.get("log_y"):
        yaxis["type"] = "log"
    if args.get("range_y"):
        yaxis["range"] = args["range_y"]
    if yaxis:
        layout["yaxis"] = yaxis

    # Hover data
    hover_data = args.get("hover_data")
    if hover_data:
        if isinstance(hover_data, list):
            layout["hoverData"] = hover_data
        elif isinstance(hover_data, dict):
            layout["hoverData"] = list(hover_data.keys())

    # Theme
    template = args.get("template") or defaults.template
    if template == "plotly_dark":
        layout["theme"] = "dark"

    return layout
