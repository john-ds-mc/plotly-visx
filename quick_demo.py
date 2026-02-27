"""
Quick Demo: Beautiful plotly-visx Charts
Run this in Jupyter to see the refined design system!
"""

import plotly_visx as px
import pandas as pd
import numpy as np

# Set seed for consistent results
np.random.seed(42)

# ============================================================================
# 1. ELEGANT SCATTER PLOT
# ============================================================================
print("📊 Creating beautiful scatter plot...")

df_scatter = pd.DataFrame({
    'Revenue': np.random.normal(100, 30, 100),
    'Profit_Margin': np.random.normal(20, 8, 100),
    'Company_Size': np.random.choice(['Startup', 'Mid-Market', 'Enterprise'], 100)
})

fig1 = px.scatter(
    df_scatter, 
    x='Revenue', 
    y='Profit_Margin', 
    color='Company_Size',
    title='💼 Revenue vs Profit Margin by Company Size'
)
fig1.show()

# ============================================================================
# 2. SMOOTH LINE CHART
# ============================================================================
print("\n📈 Creating smooth time series...")

dates = pd.date_range('2024-01-01', periods=90, freq='D')
df_line = pd.DataFrame({
    'Date': list(dates) * 2,
    'Sales': np.concatenate([
        100 + np.cumsum(np.random.randn(90) * 3 + 0.5),  # Growing trend
        80 + np.cumsum(np.random.randn(90) * 2),          # Stable trend
    ]),
    'Channel': ['Online'] * 90 + ['Retail'] * 90
})

fig2 = px.line(
    df_line, 
    x='Date', 
    y='Sales', 
    color='Channel',
    title='🛍️ Sales Performance: Online vs Retail (90 Days)'
)
fig2.show()

# ============================================================================
# 3. ELEGANT BAR CHART WITH OCEAN PALETTE
# ============================================================================
print("\n📊 Creating bar chart with Ocean palette...")

df_bar = pd.DataFrame({
    'Product': ['Alpha', 'Beta', 'Gamma', 'Delta', 'Epsilon', 'Zeta'],
    'Units_Sold': [3400, 2800, 4100, 1900, 3700, 2200]
})

fig3 = px.bar(
    df_bar, 
    x='Product', 
    y='Units_Sold',
    title='📦 Product Sales (Q4 2024)',
    color_discrete_sequence=px.colors.OCEAN  # Cool blue palette
)
fig3.show()

# ============================================================================
# 4. BEAUTIFUL AREA CHART
# ============================================================================
print("\n📉 Creating gradient area chart...")

df_area = pd.DataFrame({
    'Week': range(1, 53),
    'Active_Users': 5000 + np.cumsum(np.random.randn(52) * 100 + 50)
})

fig4 = px.area(
    df_area, 
    x='Week', 
    y='Active_Users',
    title='👥 Weekly Active Users Growth (1 Year)'
)
fig4.show()

# ============================================================================
# 5. DARK MODE - SUNSET PALETTE
# ============================================================================
print("\n🌙 Creating dark mode visualization...")

df_dark = pd.DataFrame({
    'Category': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'] * 2,
    'Value': [45, 52, 48, 61, 58, 67, 32, 38, 35, 42, 41, 48],
    'Type': ['Revenue'] * 6 + ['Costs'] * 6
})

fig5 = px.line(
    df_dark, 
    x='Category', 
    y='Value', 
    color='Type',
    title='💰 Financial Overview (H1 2024)',
    template='plotly_dark',
    color_discrete_sequence=px.colors.SUNSET  # Warm colors
)
fig5.show()

print("\n✨ All charts rendered! Check out the refined design system.")
print("🎨 Available palettes: px.colors.PRISM | px.colors.OCEAN | px.colors.SUNSET")

