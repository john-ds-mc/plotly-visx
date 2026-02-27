"""Histogram binning utilities."""

from typing import Any, Optional

import numpy as np
import pandas as pd


def compute_histogram_bins(
    data: pd.DataFrame,
    x: str,
    y: Optional[str] = None,
    nbins: Optional[int] = None,
    histnorm: Optional[str] = None,
    color: Optional[str] = None,
    color_sequence: list[str] = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Compute histogram bins from data.

    Args:
        data: Input DataFrame
        x: Column name for values to bin
        y: Column name for aggregation (optional)
        nbins: Number of bins
        histnorm: Normalization mode ('percent', 'probability', 'density', 'probability density')
        color: Column to group by for stacked/grouped histograms
        color_sequence: Color palette

    Returns:
        Tuple of (binned data records, trace specs)
    """
    if color_sequence is None:
        from ._defaults import DEFAULT_COLOR_SEQUENCE

        color_sequence = DEFAULT_COLOR_SEQUENCE

    values = data[x].dropna()

    # Determine number of bins
    if nbins is None:
        # Use Sturges' rule as default
        nbins = int(np.ceil(np.log2(len(values)) + 1))
        nbins = max(nbins, 5)  # Minimum 5 bins
        nbins = min(nbins, 50)  # Maximum 50 bins

    # Compute bin edges
    bin_edges = np.linspace(values.min(), values.max(), nbins + 1)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    bin_width = bin_edges[1] - bin_edges[0]

    if color is not None and color in data.columns:
        # Group by color
        groups = data.groupby(color)
        binned_data = []
        traces = []

        for i, (group_name, group_data) in enumerate(groups):
            group_values = group_data[x].dropna()
            counts, _ = np.histogram(group_values, bins=bin_edges)

            # Apply normalization
            counts = normalize_counts(counts, histnorm, bin_width, len(group_values))

            # Create bin records for this group
            start_idx = len(binned_data)
            for j, (center, count) in enumerate(zip(bin_centers, counts)):
                binned_data.append(
                    {
                        "bin_center": float(center),
                        "bin_start": float(bin_edges[j]),
                        "bin_end": float(bin_edges[j + 1]),
                        "count": float(count),
                        color: group_name,
                    }
                )
            end_idx = len(binned_data)

            traces.append(
                {
                    "name": str(group_name),
                    "x": "bin_center",
                    "y": "count",
                    "staticColor": color_sequence[i % len(color_sequence)],
                    "dataIndices": list(range(start_idx, end_idx)),
                }
            )
    else:
        # Single histogram
        counts, _ = np.histogram(values, bins=bin_edges)
        counts = normalize_counts(counts, histnorm, bin_width, len(values))

        binned_data = []
        for j, (center, count) in enumerate(zip(bin_centers, counts)):
            binned_data.append(
                {
                    "bin_center": float(center),
                    "bin_start": float(bin_edges[j]),
                    "bin_end": float(bin_edges[j + 1]),
                    "count": float(count),
                }
            )

        traces = [
            {
                "name": "",
                "x": "bin_center",
                "y": "count",
                "staticColor": color_sequence[0],
                "dataIndices": list(range(len(binned_data))),
            }
        ]

    return binned_data, traces


def normalize_counts(
    counts: np.ndarray, histnorm: Optional[str], bin_width: float, n_samples: int
) -> np.ndarray:
    """Apply normalization to histogram counts."""
    counts = counts.astype(float)

    if histnorm is None:
        return counts

    if histnorm == "percent":
        return counts / n_samples * 100
    elif histnorm == "probability":
        return counts / n_samples
    elif histnorm == "density":
        return counts / (n_samples * bin_width)
    elif histnorm == "probability density":
        return counts / (counts.sum() * bin_width)
    else:
        return counts
