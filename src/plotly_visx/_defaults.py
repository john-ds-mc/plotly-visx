"""
plotly-visx Design System Defaults

A sophisticated, accessible design system for data visualization.
Inspired by modern UI/UX best practices and optimized for clarity.
"""

from typing import Any, Optional

# =============================================================================
# COLOR PALETTES
# =============================================================================

# Primary palette: "Prism"
# A carefully curated palette with excellent contrast and visual harmony.
# Each color is optimized for data visualization and accessibility.
PRISM_COLORS = [
    "#6366F1",  # Indigo - primary, trustworthy
    "#F59E0B",  # Amber - warm accent
    "#10B981",  # Emerald - positive/growth
    "#EC4899",  # Pink - attention
    "#8B5CF6",  # Violet - secondary
    "#06B6D4",  # Cyan - cool accent
    "#F97316",  # Orange - energy
    "#84CC16",  # Lime - fresh
    "#EF4444",  # Red - alert/negative
    "#14B8A6",  # Teal - calm
]

# Alternative palette: "Ocean"
# A cooler, more subdued palette for professional/corporate contexts.
OCEAN_COLORS = [
    "#3B82F6",  # Blue
    "#1D4ED8",  # Dark Blue
    "#06B6D4",  # Cyan
    "#0891B2",  # Dark Cyan
    "#6366F1",  # Indigo
    "#4F46E5",  # Dark Indigo
    "#8B5CF6",  # Violet
    "#7C3AED",  # Dark Violet
    "#14B8A6",  # Teal
    "#0D9488",  # Dark Teal
]

# Alternative palette: "Sunset"
# Warm, vibrant palette for presentations and marketing.
SUNSET_COLORS = [
    "#F97316",  # Orange
    "#EF4444",  # Red
    "#EC4899",  # Pink
    "#F59E0B",  # Amber
    "#FB923C",  # Light Orange
    "#F472B6",  # Light Pink
    "#FBBF24",  # Yellow
    "#F87171",  # Light Red
    "#E879F9",  # Fuchsia
    "#A855F7",  # Purple
]

# Default color sequence (Prism)
DEFAULT_COLOR_SEQUENCE = PRISM_COLORS


# =============================================================================
# LAYOUT DEFAULTS
# =============================================================================

# Chart dimensions - optimized for notebooks and presentations
DEFAULT_WIDTH = 720
DEFAULT_HEIGHT = 420

# Margins - balanced for labels and visual breathing room
DEFAULT_MARGIN = {"top": 32, "right": 24, "bottom": 48, "left": 56}


# =============================================================================
# GLOBAL DEFAULTS CLASS
# =============================================================================


class PxDefaults:
    """
    Global defaults for plotly-visx, similar to plotly.express.defaults.

    Customize the default appearance of all charts:

    Example:
        import plotly_visx as px

        # Change default dimensions
        px.defaults.width = 800
        px.defaults.height = 500

        # Use Ocean color palette
        px.defaults.color_discrete_sequence = px.colors.OCEAN

        # Enable dark theme by default
        px.defaults.template = 'plotly_dark'
    """

    def __init__(self):
        self._width: Optional[int] = None
        self._height: Optional[int] = None
        self._color_discrete_sequence: Optional[list[str]] = None
        self._template: Optional[str] = None
        self._labels: dict[str, str] = {}
        self._category_orders: dict[str, list[Any]] = {}

    @property
    def width(self) -> Optional[int]:
        """Default chart width in pixels."""
        return self._width

    @width.setter
    def width(self, value: Optional[int]):
        self._width = value

    @property
    def height(self) -> Optional[int]:
        """Default chart height in pixels."""
        return self._height

    @height.setter
    def height(self, value: Optional[int]):
        self._height = value

    @property
    def color_discrete_sequence(self) -> list[str]:
        """Default color sequence for discrete/categorical data."""
        return self._color_discrete_sequence or DEFAULT_COLOR_SEQUENCE

    @color_discrete_sequence.setter
    def color_discrete_sequence(self, value: Optional[list[str]]):
        self._color_discrete_sequence = value

    @property
    def template(self) -> Optional[str]:
        """Default template/theme ('plotly' for light, 'plotly_dark' for dark)."""
        return self._template

    @template.setter
    def template(self, value: Optional[str]):
        self._template = value

    @property
    def labels(self) -> dict[str, str]:
        """Default label mappings for columns."""
        return self._labels

    @labels.setter
    def labels(self, value: dict[str, str]):
        self._labels = value or {}

    @property
    def category_orders(self) -> dict[str, list[Any]]:
        """Default category orderings."""
        return self._category_orders

    @category_orders.setter
    def category_orders(self, value: dict[str, list[Any]]):
        self._category_orders = value or {}


# =============================================================================
# COLOR PALETTES MODULE (for px.colors access)
# =============================================================================


class ColorPalettes:
    """
    Pre-defined color palettes for data visualization.

    Usage:
        import plotly_visx as px

        # Use in a chart
        px.scatter(df, x='x', y='y', color='category',
                   color_discrete_sequence=px.colors.OCEAN)

        # Set as default
        px.defaults.color_discrete_sequence = px.colors.SUNSET
    """

    # Primary palettes
    PRISM = PRISM_COLORS
    OCEAN = OCEAN_COLORS
    SUNSET = SUNSET_COLORS

    # Semantic colors
    POSITIVE = "#10B981"  # Emerald
    NEGATIVE = "#EF4444"  # Red
    NEUTRAL = "#64748B"  # Slate
    PRIMARY = "#6366F1"  # Indigo
    SECONDARY = "#8B5CF6"  # Violet

    @classmethod
    def sequential(cls, n: int = 5, palette: str = "blue") -> list[str]:
        """
        Generate a sequential color palette.

        Args:
            n: Number of colors
            palette: Base color ('blue', 'green', 'purple', 'orange', 'gray')
        """
        palettes = {
            "blue": ["#DBEAFE", "#93C5FD", "#3B82F6", "#1D4ED8", "#1E3A8A"],
            "green": ["#D1FAE5", "#6EE7B7", "#10B981", "#059669", "#064E3B"],
            "purple": ["#EDE9FE", "#A78BFA", "#8B5CF6", "#6D28D9", "#4C1D95"],
            "orange": ["#FFEDD5", "#FDBA74", "#F97316", "#EA580C", "#9A3412"],
            "gray": ["#F1F5F9", "#94A3B8", "#64748B", "#475569", "#1E293B"],
        }
        colors = palettes.get(palette, palettes["blue"])

        if n <= len(colors):
            step = len(colors) // n
            return [colors[i * step] for i in range(n)]
        return colors


# =============================================================================
# EXPORTS
# =============================================================================

# Global defaults instance
defaults = PxDefaults()

# Color palettes
colors = ColorPalettes()
