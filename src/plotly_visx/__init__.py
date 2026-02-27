"""
plotly-visx: A visx-powered drop-in replacement for plotly.express.

Usage:
    import plotly_visx as px

    df = pd.DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})
    fig = px.scatter(df, x='x', y='y')
    fig.show()
"""

from __future__ import annotations

import contextlib
from importlib.metadata import PackageNotFoundError, version

with contextlib.suppress(ImportError):
    import ipywidgets  # noqa: F401 — ensure widget infra is importable

from ._chart_types import area, bar, box, histogram, line, scatter, violin
from ._defaults import colors, defaults
from ._figure import VisxFigure
from ._validation import InvalidArgumentError, InvalidColumnError, PlotlyVisxError

try:
    __version__ = version("plotly-visx")
except PackageNotFoundError:
    __version__ = "0.1.0"  # fallback for editable / uninstalled use

__all__ = [
    # Chart functions
    "scatter",
    "line",
    "bar",
    "histogram",
    "area",
    "box",
    "violin",
    # Classes and utilities
    "defaults",
    "colors",
    "VisxFigure",
    # Exceptions
    "PlotlyVisxError",
    "InvalidColumnError",
    "InvalidArgumentError",
    # Version
    "__version__",
]
