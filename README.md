# plotly-visx

A fast, lightweight [visx](https://airbnb.io/visx/)-powered drop-in replacement for `plotly.express`.

Renders interactive charts inside Jupyter notebooks using [anywidget](https://anywidget.dev/) and React — no Plotly.js bundle required.

## Features

- **Plotly Express-compatible API** — switch from `import plotly.express as px` to `import plotly_visx as px`
- **7 chart types** — scatter, line, bar, histogram, area, box, violin
- **Lightweight** — visx + React bundle instead of the full Plotly.js runtime
- **Interactive** — tooltips, hover effects, and theme support out of the box
- **Customizable** — color palettes, dark mode, axis configuration, and global defaults

## Installation

```bash
pip install plotly-visx
```

### From source (development)

```bash
git clone https://github.com/johnmcnally/plotly-visx.git
cd plotly-visx
make dev        # installs JS deps, builds widget, pip installs in editable mode
```

## Quick start

```python
import plotly_visx as px
import pandas as pd

df = pd.DataFrame({
    "x": [1, 2, 3, 4, 5],
    "y": [2, 4, 1, 3, 5],
    "group": ["A", "B", "A", "B", "A"],
})

fig = px.scatter(df, x="x", y="y", color="group", title="My Chart")
fig.show()
```

## Chart types

| Function | Description |
|---|---|
| `px.scatter()` | Scatter plots with optional size/color encoding |
| `px.line()` | Line charts with optional markers |
| `px.bar()` | Grouped or stacked bar charts |
| `px.histogram()` | Binned histograms with normalization options |
| `px.area()` | Filled area charts |
| `px.box()` | Box plots with quartiles and outliers |
| `px.violin()` | Violin plots with kernel density estimation |

## Color palettes

```python
# Built-in palettes
fig = px.scatter(df, x="x", y="y", color="group",
                 color_discrete_sequence=px.colors.OCEAN)

# Available palettes: PRISM (default), OCEAN, SUNSET
# Sequential palettes: px.colors.sequential(n=5, palette="blue")
```

## Global defaults

```python
px.defaults.width = 900
px.defaults.height = 500
px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = px.colors.SUNSET
```

## Development

```bash
make help       # show all available commands
make dev        # full setup (JS + Python)
make test       # run test suite
make lint       # run linter
make js-dev     # watch-mode JS build
```

## License

MIT
