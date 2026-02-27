"""Shared test fixtures for plotly-visx."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest


@pytest.fixture()
def sample_df() -> pd.DataFrame:
    """A small, deterministic DataFrame for general chart tests."""
    np.random.seed(42)
    return pd.DataFrame(
        {
            "x": [1.0, 2.0, 3.0, 4.0, 5.0],
            "y": [2.0, 4.0, 1.0, 3.0, 5.0],
            "category": ["A", "B", "A", "B", "A"],
            "value": [10.0, 20.0, 30.0, 40.0, 50.0],
        }
    )


@pytest.fixture()
def large_df() -> pd.DataFrame:
    """Larger DataFrame for histogram / stats tests."""
    np.random.seed(0)
    n = 200
    return pd.DataFrame(
        {
            "x": np.random.randn(n),
            "y": np.random.randn(n) * 2 + 5,
            "group": np.random.choice(["Alpha", "Beta", "Gamma"], n),
        }
    )


@pytest.fixture()
def time_df() -> pd.DataFrame:
    """DataFrame with datetime index."""
    dates = pd.date_range("2024-01-01", periods=10, freq="D")
    return pd.DataFrame(
        {
            "date": dates,
            "value": range(10),
            "series": ["A"] * 5 + ["B"] * 5,
        }
    )
