#!/usr/bin/env python3
"""
Test script to verify plotly-visx installation.
Run with: python test_widget.py
"""

import plotly_visx as px
import pandas as pd
import numpy as np

print("Testing plotly-visx installation...")
print(f"Version: {px.__version__}")

# Create test data
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(50),
    'y': np.random.randn(50),
    'category': np.random.choice(['Group A', 'Group B', 'Group C'], 50)
})

# Test scatter
fig = px.scatter(df, x='x', y='y', color='category', title='Test Scatter Plot')
print(f"\n✓ Scatter plot created with {len(fig.figure_spec['traces'])} traces")

# Test line
fig2 = px.line(df.head(20), x='x', y='y', title='Test Line Chart')
print(f"✓ Line chart created")

# Test bar
df_bar = df.groupby('category').size().reset_index(name='count')
fig3 = px.bar(df_bar, x='category', y='count', title='Test Bar Chart')
print(f"✓ Bar chart created")

# Test histogram
fig4 = px.histogram(df, x='x', nbins=15, title='Test Histogram')
print(f"✓ Histogram created with {len(fig4.figure_spec['data'])} bins")

print("\n=== All chart types working! ===")
print("\nTo view in Jupyter, run:")
print("  jupyter lab examples/demo.ipynb")
print("\nOr in Python:")
print("  fig.show()  # Displays widget in Jupyter")
