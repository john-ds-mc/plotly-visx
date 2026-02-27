"""DataFrame processing utilities."""

from typing import Any, Optional

import numpy as np
import pandas as pd


def process_dataframe(
    data_frame: Optional[pd.DataFrame], args: dict[str, Any]
) -> tuple[pd.DataFrame, dict[str, str]]:
    """
    Process input DataFrame and extract relevant columns.

    Returns:
        Tuple of (processed DataFrame, column type mapping)
    """
    if data_frame is None:
        # Build DataFrame from array arguments
        data_frame = build_dataframe_from_args(args)

    # Make a copy to avoid modifying the original
    df = data_frame.copy()

    # Extract relevant columns
    columns_needed = extract_needed_columns(args)
    columns_to_keep = [c for c in columns_needed if c in df.columns]

    if columns_to_keep:
        df = df[columns_to_keep]

    # Build column type mapping for scale inference
    column_types = {}
    for col in df.columns:
        column_types[col] = infer_column_type(df[col])

    return df, column_types


def build_dataframe_from_args(args: dict[str, Any]) -> pd.DataFrame:
    """Build a DataFrame from x, y array arguments."""
    data = {}

    x = args.get("x")
    y = args.get("y")

    if x is not None and not isinstance(x, str):
        data["x"] = x
    if y is not None and not isinstance(y, str):
        data["y"] = y

    # Handle other array arguments
    for key in ["color", "size", "symbol", "hover_name"]:
        val = args.get(key)
        if val is not None and not isinstance(val, str):
            data[key] = val

    return pd.DataFrame(data)


def extract_needed_columns(args: dict[str, Any]) -> list[str]:
    """Extract column names that need to be included in the data."""
    columns = []

    # Main data columns
    for key in ["x", "y", "color", "size", "symbol", "hover_name", "text"]:
        val = args.get(key)
        if isinstance(val, str):
            columns.append(val)

    # Hover data columns
    hover_data = args.get("hover_data")
    if hover_data and (isinstance(hover_data, (list, dict))):
        columns.extend([c for c in hover_data if isinstance(c, str)])

    return list(set(columns))


def infer_column_type(series: pd.Series) -> str:
    """Infer the type of a column for scale selection."""
    if pd.api.types.is_numeric_dtype(series):
        return "numeric"
    elif pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"
    else:
        return "categorical"


def dataframe_to_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Convert DataFrame to list of dicts, handling special types."""
    records = df.to_dict(orient="records")

    # Convert any numpy types to Python types for JSON serialization
    cleaned_records = []
    for record in records:
        cleaned = {}
        for key, value in record.items():
            if isinstance(value, (np.integer, np.floating)):
                cleaned[key] = value.item()
            elif isinstance(value, np.ndarray):
                cleaned[key] = value.tolist()
            elif pd.isna(value):
                cleaned[key] = None
            elif isinstance(value, pd.Timestamp):
                cleaned[key] = value.isoformat()
            else:
                cleaned[key] = value
        cleaned_records.append(cleaned)

    return cleaned_records


def group_by_color(
    df: pd.DataFrame, color_column: Optional[str], color_sequence: list[str]
) -> list[dict[str, Any]]:
    """
    Group data by color column and create trace specs.

    Returns list of trace-like dicts with dataIndices.
    """
    if color_column is None or color_column not in df.columns:
        # Single group with all data
        return [{"dataIndices": list(range(len(df)))}]

    traces = []
    unique_values = df[color_column].unique()

    for i, val in enumerate(unique_values):
        mask = df[color_column] == val
        indices = df.index[mask].tolist()

        traces.append(
            {
                "name": str(val),
                "staticColor": color_sequence[i % len(color_sequence)],
                "dataIndices": [
                    df.index.get_loc(idx) if hasattr(df.index, "get_loc") else idx
                    for idx in indices
                ],
            }
        )

    return traces
