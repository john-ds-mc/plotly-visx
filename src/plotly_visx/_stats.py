"""Statistical calculations for box and violin plots."""

from typing import Any, Optional

import numpy as np
import pandas as pd


def compute_box_stats(
    data: pd.DataFrame,
    x: Optional[str],
    y: str,
    color: Optional[str] = None,
    color_sequence: list[str] = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Compute box plot statistics.

    Args:
        data: Input DataFrame
        x: Categorical column for grouping (optional)
        y: Numeric column for values
        color: Additional grouping column
        color_sequence: Color palette

    Returns:
        Tuple of (data records, trace specs with stats)
    """
    if color_sequence is None:
        from ._defaults import DEFAULT_COLOR_SEQUENCE

        color_sequence = DEFAULT_COLOR_SEQUENCE

    traces = []
    all_data = []

    if x is not None and x in data.columns:
        categories = data[x].unique()
    else:
        categories = [""]
        x = None

    if color is not None and color in data.columns:
        # Group by both x and color
        for i, color_val in enumerate(data[color].unique()):
            color_data = data[data[color] == color_val]
            stats_list = []

            for cat in categories:
                if x is not None:
                    group_data = color_data[color_data[x] == cat][y].dropna()
                else:
                    group_data = color_data[y].dropna()

                if len(group_data) > 0:
                    stats = compute_quartiles(group_data)
                    stats["category"] = str(cat) if cat else str(color_val)
                    stats_list.append(stats)

            traces.append(
                {
                    "name": str(color_val),
                    "x": x or "category",
                    "y": y,
                    "staticColor": color_sequence[i % len(color_sequence)],
                    "dataIndices": [],
                    "stats": stats_list,
                }
            )
    else:
        # Group by x only
        stats_list = []
        for cat in categories:
            if x is not None:
                group_data = data[data[x] == cat][y].dropna()
            else:
                group_data = data[y].dropna()

            if len(group_data) > 0:
                stats = compute_quartiles(group_data)
                stats["category"] = str(cat) if cat else y
                stats_list.append(stats)

        traces.append(
            {
                "name": "",
                "x": x or "category",
                "y": y,
                "staticColor": color_sequence[0],
                "dataIndices": [],
                "stats": stats_list,
            }
        )

    return all_data, traces


def compute_quartiles(values: pd.Series) -> dict[str, Any]:
    """Compute quartiles and outliers for a series of values."""
    q1 = float(np.percentile(values, 25))
    q3 = float(np.percentile(values, 75))
    median = float(np.percentile(values, 50))
    iqr = q3 - q1

    # Whiskers extend to min/max within 1.5 * IQR
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    # Values within fences
    within_fences = values[(values >= lower_fence) & (values <= upper_fence)]
    whisker_min = float(within_fences.min()) if len(within_fences) > 0 else q1
    whisker_max = float(within_fences.max()) if len(within_fences) > 0 else q3

    # Outliers
    outliers = values[(values < lower_fence) | (values > upper_fence)].tolist()

    return {
        "min": whisker_min,
        "q1": q1,
        "median": median,
        "q3": q3,
        "max": whisker_max,
        "mean": float(values.mean()),
        "outliers": [float(o) for o in outliers],
    }


def compute_violin_stats(
    data: pd.DataFrame,
    x: Optional[str],
    y: str,
    color: Optional[str] = None,
    color_sequence: list[str] = None,
    points: int = 100,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Compute violin plot statistics including density.

    Uses Gaussian kernel density estimation.
    """
    if color_sequence is None:
        from ._defaults import DEFAULT_COLOR_SEQUENCE

        color_sequence = DEFAULT_COLOR_SEQUENCE

    traces = []
    all_data = []

    if x is not None and x in data.columns:
        categories = data[x].unique()
    else:
        categories = [""]
        x = None

    if color is not None and color in data.columns:
        for i, color_val in enumerate(data[color].unique()):
            color_data = data[data[color] == color_val]
            stats_list = []

            for cat in categories:
                if x is not None:
                    group_data = color_data[color_data[x] == cat][y].dropna()
                else:
                    group_data = color_data[y].dropna()

                if len(group_data) > 0:
                    stats = compute_quartiles(group_data)
                    stats["category"] = str(cat) if cat else str(color_val)
                    stats["density"] = compute_density(group_data, points)
                    stats_list.append(stats)

            traces.append(
                {
                    "name": str(color_val),
                    "x": x or "category",
                    "y": y,
                    "staticColor": color_sequence[i % len(color_sequence)],
                    "dataIndices": [],
                    "stats": stats_list,
                }
            )
    else:
        stats_list = []
        for cat in categories:
            if x is not None:
                group_data = data[data[x] == cat][y].dropna()
            else:
                group_data = data[y].dropna()

            if len(group_data) > 0:
                stats = compute_quartiles(group_data)
                stats["category"] = str(cat) if cat else y
                stats["density"] = compute_density(group_data, points)
                stats_list.append(stats)

        traces.append(
            {
                "name": "",
                "x": x or "category",
                "y": y,
                "staticColor": color_sequence[0],
                "dataIndices": [],
                "stats": stats_list,
            }
        )

    return all_data, traces


def compute_density(values: pd.Series, points: int = 100) -> list[dict[str, float]]:
    """
    Compute kernel density estimation.

    Uses Gaussian kernel with Scott's rule for bandwidth.
    """
    values = values.values
    n = len(values)

    if n < 2:
        return []

    # Scott's rule for bandwidth
    std = np.std(values, ddof=1)
    if std == 0:
        std = 1
    bandwidth = 1.06 * std * n ** (-1 / 5)

    # Generate evaluation points
    padding = 3 * bandwidth
    x_min = values.min() - padding
    x_max = values.max() + padding
    x_eval = np.linspace(x_min, x_max, points)

    # Compute density using Gaussian kernel
    density = np.zeros(points)
    for v in values:
        density += np.exp(-0.5 * ((x_eval - v) / bandwidth) ** 2)
    density /= n * bandwidth * np.sqrt(2 * np.pi)

    return [{"value": float(x), "density": float(d)} for x, d in zip(x_eval, density)]
