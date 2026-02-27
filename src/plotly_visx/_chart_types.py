"""Chart type functions mirroring plotly.express API."""

from typing import Any, Optional, Union

import pandas as pd

from ._core import make_figure
from ._figure import VisxFigure


def scatter(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    symbol: Optional[str] = None,
    size: Optional[Union[str, int, float]] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    custom_data: Optional[list[str]] = None,
    text: Optional[str] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    opacity: Optional[float] = None,
    size_max: Optional[int] = None,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
) -> VisxFigure:
    """
    Create a scatter plot.

    Each row of `data_frame` is represented by a point in 2D space.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for x-axis values
        y: Column name for y-axis values
        color: Column name for color encoding (creates multiple traces)
        symbol: Column name for symbol/marker shape encoding
        size: Column name or numeric value for point size
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors for discrete color encoding
        opacity: Point opacity (0-1)
        size_max: Maximum point size when using size encoding
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="scatter")


def line(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    line_dash: Optional[str] = None,
    line_group: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    custom_data: Optional[list[str]] = None,
    text: Optional[str] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
    markers: bool = False,
) -> VisxFigure:
    """
    Create a line chart.

    Each row of `data_frame` is represented as a point connected by lines.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for x-axis values
        y: Column name for y-axis values
        color: Column name for color encoding (creates multiple lines)
        line_dash: Column name for line dash style encoding
        line_group: Column name to group lines
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        markers: Show markers on data points
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="line")


def bar(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    custom_data: Optional[list[str]] = None,
    text: Optional[str] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    barmode: str = "relative",
    orientation: Optional[str] = None,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
    text_auto: bool = False,
) -> VisxFigure:
    """
    Create a bar chart.

    Each row of `data_frame` is represented as a rectangular bar.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for x-axis values (categorical)
        y: Column name for y-axis values (numeric)
        color: Column name for color encoding (stacked/grouped bars)
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        barmode: 'relative' (stacked), 'group', or 'overlay'
        orientation: 'v' (vertical) or 'h' (horizontal)
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels
        text_auto: Automatically display values on bars

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="bar")


def histogram(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    nbins: Optional[int] = None,
    histnorm: Optional[str] = None,
    barmode: str = "relative",
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
) -> VisxFigure:
    """
    Create a histogram.

    The input values are binned and the count (or other aggregation) is displayed.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for values to bin
        y: Column name for aggregation (optional)
        color: Column name for stacked/grouped histograms
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        nbins: Number of bins
        histnorm: Normalization ('percent', 'probability', 'density', 'probability density')
        barmode: 'relative' (stacked), 'group', or 'overlay'
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="histogram")


def area(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    line_group: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    custom_data: Optional[list[str]] = None,
    text: Optional[str] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
) -> VisxFigure:
    """
    Create an area chart.

    Like a line chart but with filled area between the line and the baseline.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for x-axis values
        y: Column name for y-axis values
        color: Column name for color encoding (stacked areas)
        line_group: Column name to group areas
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="area")


def box(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    points: Optional[str] = None,
    notched: bool = False,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
) -> VisxFigure:
    """
    Create a box plot.

    Displays distribution through quartiles (box) and outliers.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for categorical grouping
        y: Column name for numeric values
        color: Column name for additional grouping
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        points: Show individual points ('all', 'outliers', 'suspectedoutliers', False)
        notched: Show confidence interval notches
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="box")


def violin(
    data_frame: Optional[pd.DataFrame] = None,
    x: Optional[str] = None,
    y: Optional[str] = None,
    color: Optional[str] = None,
    hover_name: Optional[str] = None,
    hover_data: Optional[Union[list[str], dict[str, Any]]] = None,
    title: Optional[str] = None,
    labels: Optional[dict[str, str]] = None,
    category_orders: Optional[dict[str, list[Any]]] = None,
    color_discrete_sequence: Optional[list[str]] = None,
    color_discrete_map: Optional[dict[str, str]] = None,
    box: bool = False,
    points: Optional[str] = None,
    log_x: bool = False,
    log_y: bool = False,
    range_x: Optional[list[float]] = None,
    range_y: Optional[list[float]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    template: Optional[str] = None,
) -> VisxFigure:
    """
    Create a violin plot.

    Displays distribution as a rotated kernel density estimate.

    Args:
        data_frame: DataFrame with data to plot
        x: Column name for categorical grouping
        y: Column name for numeric values
        color: Column name for additional grouping
        hover_name: Column name for hover title
        hover_data: Additional columns to show in tooltip
        title: Chart title
        labels: Dict mapping column names to display labels
        color_discrete_sequence: List of colors
        box: Show box plot inside violin
        points: Show individual points ('all', 'outliers', 'suspectedoutliers', False)
        log_x: Use log scale for x-axis
        log_y: Use log scale for y-axis
        range_x: [min, max] for x-axis
        range_y: [min, max] for y-axis
        width: Chart width in pixels
        height: Chart height in pixels

    Returns:
        VisxFigure widget
    """
    return make_figure(args=locals(), chart_type="violin")
