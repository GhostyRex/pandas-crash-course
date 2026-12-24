# Module 10, Lecture 02: Capstone stage 7: trends and charts

*Pandas in 10 Days · Day 10 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 7: the daily trend for the whole year and the two-panel report figure.

## Key ideas

- The trend covers every day; the seven-day average waits for a full week.
- Bar labels must be text: `monthly.index.astype(str)`.
- `report_figure` returns the figure; the caller saves it.
- Test charts by counting bars (`patches`) and `lines`.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `matplotlib.use` | Choose how matplotlib draws; "Agg" draws into files. | `matplotlib.use("Agg")` |
| `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.resample()` | Group by calendar period on a time index or column. | `df.resample("D", on="order_ts")["revenue"].sum()` |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |
| `.mean()` | The average. | `s.mean()` |
| `.rolling()` | A moving window, for a rolling mean. | `s.rolling(7, min_periods=7).mean()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `plt.subplots` | A figure and one or more axes to draw on. | `fig, ax = plt.subplots(figsize=(8, 3))` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.index` | The row labels. | `s.index` |
| `.bar()` | Draw bars on an axes. | `ax.bar(labels, values)` |
| `.set()` | Set a chart's title and axis labels at once. | `ax.set(title="Daily revenue", ylabel="EUR")` |
| `.plot()` | Draw a line chart with matplotlib. | `s.plot(ax=ax)` |
| `.legend()` | Show the labels of the lines. | `ax.legend()` |
| `.tight_layout()` | Space the panels so titles don't overlap. | `fig.tight_layout()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.shape` | Rows and columns, as a tuple. | `df.shape` |
| `.idxmax()` | The label of the largest value. | `s.idxmax()` |
| `.max()` | The largest value. | `s.max()` |
| `.savefig()` | Save a figure to an image file. | `fig.savefig(path)` |
| `.patches` | The bars drawn on a matplotlib axes. | `len(ax.patches)` |
| `.lines` | The lines drawn on a matplotlib axes. | `len(ax.lines)` |
| `pd.period_range` | Every period, such as every month, between two points. | `pd.period_range("2025-01", "2025-12", freq="M")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `plt.close` | Free a figure's memory when you're done with it. | `plt.close(fig)` |

## Examples from the lecture

**The trend and the report figure** (`example_m10_l02_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from intake import load_all
from clean_orders import clean_orders
from clean_customers import clean_customers
from enrich import build_order_lines
from analysis import net_revenue
from charts import daily_trend, report_figure
from pathlib import Path
raw = load_all()
products = raw["products"]
orders = clean_orders(raw["orders"], products)
customers = clean_customers(raw["customers"])
lines = build_order_lines(orders["clean"],
                          customers["clean"],
                          products,
                          customers["merged_ids"])
trend = daily_trend(lines)
gaps = int(trend["avg_7d"].isna().sum())
print(trend.shape, gaps)
best = trend["avg_7d"].idxmax().date()
print(best, round(trend["avg_7d"].max(), 2))
monthly = net_revenue(lines, raw["refunds"])
fig = report_figure(monthly, trend)
here = Path(__file__).parent
fig.savefig(here / "cobalt_report.png")
top, bottom = fig.axes
print(len(top.patches), len(bottom.lines))
```

Output:

```text
(365, 2) 6
2025-07-25 117.93
12 2
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Matplotlib bars need text or numbers, not periods | `labels = monthly.index` | `labels = monthly.index.astype(str)` |

## What you write in this lecture

- `capstone/charts.py`: capstone stage 7: trends and charts (`daily_trend`, `report_figure`)
- `capstone/test_charts.py`: tests for stage 7 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
