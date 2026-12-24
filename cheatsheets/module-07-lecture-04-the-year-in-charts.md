# Module 07, Lecture 04: The Cobalt year in charts

*Pandas in 10 Days · Day 7 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Tell the year in one picture: monthly bars on top, the daily trend below.

## Key ideas

- Reindex daily totals onto every day of the year before a rolling mean.
- `plt.subplots(2, 1)` returns an array of axes: pick one.
- `fig.tight_layout()` stops titles overlapping.
- A function that builds a figure should return it, not save it.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.bar()` | Draw bars on an axes. | `ax.bar(labels, values)` |
| ★ `.tight_layout()` | Space the panels so titles don't overlap. | `fig.tight_layout()` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` |
| `.resample()` | Group by calendar period on a time index or column. | `df.resample("D", on="order_ts")["revenue"].sum()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |
| `.mean()` | The average. | `s.mean()` |
| `.rolling()` | A moving window, for a rolling mean. | `s.rolling(7, min_periods=7).mean()` |
| `.idxmax()` | The label of the largest value. | `s.idxmax()` |
| `.max()` | The largest value. | `s.max()` |
| `matplotlib.use` | Choose how matplotlib draws; "Agg" draws into files. | `matplotlib.use("Agg")` |
| `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `plt.subplots` | A figure and one or more axes to draw on. | `fig, ax = plt.subplots(figsize=(8, 3))` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.index` | The row labels. | `s.index` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| `.set()` | Set a chart's title and axis labels at once. | `ax.set(title="Daily revenue", ylabel="EUR")` |
| `.plot()` | Draw a line chart with matplotlib. | `s.plot(ax=ax)` |
| `.legend()` | Show the labels of the lines. | `ax.legend()` |
| `.savefig()` | Save a figure to an image file. | `fig.savefig(path)` |
| `plt.close` | Free a figure's memory when you're done with it. | `plt.close(fig)` |
| `.patches` | The bars drawn on a matplotlib axes. | `len(ax.patches)` |
| `.lines` | The lines drawn on a matplotlib axes. | `len(ax.lines)` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.size()` | Rows per group. | `df.groupby("status").size()` |
| `pd.period_range` | Every period, such as every month, between two points. | `pd.period_range("2025-01", "2025-12", freq="M")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |

## Examples from the lecture

**A full-year daily series and its trend** (`example_m07_l04_01.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path,
                     parse_dates=["order_ts"])
qty = pd.to_numeric(orders["qty"],
                    errors="coerce")
price = pd.to_numeric(orders["unit_price"],
                      errors="coerce")
done = orders["status"].eq("completed")
ok = done & qty.between(1, 100) & price.notna()
revenue = qty[ok] * price[ok]
sales = orders[ok].assign(revenue=revenue)
days = pd.date_range("2025-01-01", "2025-12-31",
                     freq="D")
by_day = sales.resample("D", on="order_ts")
daily = by_day["revenue"].sum()
daily = daily.reindex(days, fill_value=0.0)
trend = daily.rolling(7).mean()
print(len(daily), int((daily == 0).sum()))
best = trend.idxmax().date()
print(best, round(trend.max(), 2))
```

Output:

```text
365 205
2025-07-23 119.5
```

**Two panels: monthly bars and the daily trend** (`example_m07_l04_02.py`)

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path,
                     parse_dates=["order_ts"])
qty = pd.to_numeric(orders["qty"],
                    errors="coerce")
price = pd.to_numeric(orders["unit_price"],
                      errors="coerce")
done = orders["status"].eq("completed")
ok = done & qty.between(1, 100) & price.notna()
revenue = qty[ok] * price[ok]
sales = orders[ok].assign(revenue=revenue)
days = pd.date_range("2025-01-01", "2025-12-31",
                     freq="D")
by_day = sales.resample("D", on="order_ts")
daily = by_day["revenue"].sum()
daily = daily.reindex(days, fill_value=0.0)
month = sales["order_ts"].dt.to_period("M")
monthly = sales.groupby(month)["revenue"].sum()
# plt.subplots(2, 1) gives two axes, one above the other.
fig, (top, bottom) = plt.subplots(
    2, 1, figsize=(10, 7))
# ax.bar(labels, heights) draws one bar per label.
labels = monthly.index.astype(str)
top.bar(labels, monthly.to_numpy())
top.set(title="Monthly revenue", ylabel="EUR")
bottom.plot(daily.index, daily.to_numpy(),
            alpha=0.4, label="daily")
week = daily.rolling(7).mean().to_numpy()
bottom.plot(daily.index, week,
            label="7-day average")
bottom.set(title="Daily revenue", ylabel="EUR")
bottom.legend()
# tight_layout() spaces the panels so nothing overlaps.
fig.tight_layout()
here = Path(__file__).parent
fig.savefig(here / "cobalt_year.png")
plt.close(fig)
print(len(top.patches), len(bottom.lines))
```

Output:

```text
12 2
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| With several panels, axes is an array: pick one | `axes.plot([1, 2, 3])` | `axes[1].plot([1, 2, 3])` |
| Resample only covers first to last sale | `daily = by_day.sum()` | `daily = by_day.sum().reindex(year, fill_value=0.0)` |

## What you write in this lecture

- `practice_m07_l04.py`: the two-panel year figure (`year_figure`)
- `test_m07_l04.py`: tests for the practice file (1 test)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
