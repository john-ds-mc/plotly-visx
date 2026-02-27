"""VisxFigure widget class using anywidget."""

import pathlib
from typing import Any, Optional

import anywidget
import traitlets


class VisxFigure(anywidget.AnyWidget):
    """
    Jupyter widget that renders visx charts.

    Uses anywidget for Python <-> JavaScript communication.
    The figure_spec traitlet syncs the chart specification to the frontend.
    """

    # Path to bundled JavaScript (built by Vite)
    _esm = pathlib.Path(__file__).parent / "static" / "index.js"

    # CSS to ensure proper display
    _css = """
    .plotly-visx-widget {
        display: block;
        width: 100%;
        min-height: 450px;
    }
    """

    # Synced state: the figure specification
    figure_spec = traitlets.Dict({}).tag(sync=True)

    def __init__(self, figure_spec: Optional[dict[str, Any]] = None, **kwargs):
        """
        Initialize the VisxFigure widget.

        Args:
            figure_spec: The chart specification dict containing:
                - chartType: Type of chart ('scatter', 'line', 'bar', etc.)
                - data: List of data records
                - traces: List of trace specifications
                - layout: Layout configuration
        """
        super().__init__(**kwargs)
        if figure_spec:
            self.figure_spec = figure_spec

    def update_layout(self, **kwargs) -> "VisxFigure":
        """
        Update layout properties.

        Args:
            **kwargs: Layout properties to update (title, width, height, etc.)

        Returns:
            self for chaining
        """
        new_spec = dict(self.figure_spec)
        new_spec["layout"] = {**new_spec.get("layout", {}), **kwargs}
        self.figure_spec = new_spec
        return self

    def update_traces(self, **kwargs) -> "VisxFigure":
        """
        Update properties on all traces.

        Args:
            **kwargs: Trace properties to update

        Returns:
            self for chaining
        """
        new_spec = dict(self.figure_spec)
        new_traces = []
        for trace in new_spec.get("traces", []):
            new_traces.append({**trace, **kwargs})
        new_spec["traces"] = new_traces
        self.figure_spec = new_spec
        return self

    def show(self) -> "VisxFigure":
        """
        Display the widget in Jupyter.

        Returns:
            self for chaining
        """
        from IPython.display import display

        display(self)
        return self

    def to_dict(self) -> dict[str, Any]:
        """
        Return the figure specification as a dict.

        Returns:
            The figure_spec dictionary
        """
        return dict(self.figure_spec)

    @property
    def data(self):
        """Access the data records."""
        return self.figure_spec.get("data", [])

    @property
    def layout(self):
        """Access the layout configuration."""
        return self.figure_spec.get("layout", {})
