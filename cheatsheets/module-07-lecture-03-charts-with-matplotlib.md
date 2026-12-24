# Module 07, Lecture 03: Charts with matplotlib

*Pandas in 10 Days · Day 7 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Draw with matplotlib into files, label the chart, save it and close it.

## Key ideas

- `matplotlib.use("Agg")` before importing pyplot draws into files.
- `fig, ax = plt.subplots()`; `ax.set(title=..., ylabel=...)`.
- `fig.savefig(path)` then `plt.close(fig)`.
- `set_title` is a method: call it, don't assign to it.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `matplotlib.use` | Choose how matplotlib draws; "Agg" draws into files. | `matplotlib.use("Agg")` |
| ★ `plt.subplots` | A figure and one or more axes to draw on. | `fig, ax = plt.subplots(figsize=(8, 3))` |
| ★ `.plot()` | Draw a line chart with matplotlib. | `s.plot(ax=ax)` |
| ★ `.set()` | Set a chart's title and axis labels at once. | `ax.set(title="Daily revenue", ylabel="EUR")` |
| ★ `.savefig()` | Save a figure to an image file. | `fig.savefig(path)` |
| ★ `plt.close` | Free a figure's memory when you're done with it. | `plt.close(fig)` |
| ★ `.lines` | The lines drawn on a matplotlib axes. | `len(ax.lines)` |
| ★ `.plot.bar()` | Draw a bar chart. | `s.plot.bar(ax=ax, title="Monthly revenue")` |
| ★ `.patches` | The bars drawn on a matplotlib axes. | `len(ax.patches)` |
| ★ `.legend()` | Show the labels of the lines. | `ax.legend()` |
| `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.index` | The row labels. | `s.index` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| `.name` | A Series' name. | `s.name` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |

## Examples from the lecture

**A line chart saved to a file** (`example_m07_l03_01.py`)

```python
# matplotlib.use("Agg") draws into files, not windows.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
days = pd.date_range("2025-03-01", periods=5)
daily = pd.Series([30.5, 0.0, 9.5, 22.0, 41.0],
                  index=days)
# plt.subplots() gives a figure, and an axes to draw on.
fig, ax = plt.subplots(figsize=(6, 3))
# ax.plot(x, y) draws a line through the points.
ax.plot(daily.index, daily.to_numpy(), marker="o")
# ax.set(...) sets the title and the axis labels.
ax.set(title="Daily revenue", ylabel="EUR")
out = Path(__file__).parent / "daily_revenue.png"
# fig.savefig(path) writes the picture to a file.
fig.savefig(out)
# plt.close(fig) frees the figure's memory.
plt.close(fig)
# stat().st_size is the size of the file in bytes.
print(out.name, out.stat().st_size > 0)
print(len(ax.lines), ax.get_title())
```

Output:

```text
daily_revenue.png True
1 Daily revenue
```

**A bar chart drawn by pandas** (`example_m07_l03_02.py`)

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
monthly = pd.Series([1187.0, 1357.3, 1010.0],
                    index=["Jan", "Feb", "Mar"])
fig, ax = plt.subplots(figsize=(5, 3))
# s.plot.bar(ax=ax) has pandas draw bars on that axes.
monthly.plot.bar(ax=ax, title="Monthly revenue",
                 ylabel="EUR")
here = Path(__file__).parent
out = here / "monthly_revenue.png"
# bbox_inches="tight" trims the empty border.
fig.savefig(out, bbox_inches="tight")
plt.close(fig)
# ax.patches holds the bars.
print(len(ax.patches))
```

Output:

```text
3
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| You can't plot text | `ax = prices.plot()` | `ax = pd.to_numeric(prices).plot()` |
| Set_title is a method: call it | `ax.set_title = "Daily revenue"` | `ax.set_title("Daily revenue")` |

## What you write in this lecture

- `practice_m07_l03.py`: a trend figure (`trend_figure`)
- `test_m07_l03.py`: tests for the practice file (1 test)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
