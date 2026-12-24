# Module 07, Lecture 02: Rolling windows and changes

*Pandas in 10 Days · Day 7 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Rolling windows smooth; `shift`, `diff` and `pct_change` compare periods.

## Key ideas

- `rolling(7).mean()` waits for seven values; `min_periods` starts earlier.
- `shift(1)` looks back; `shift(-1)` looks ahead.
- `diff()` is the change; `pct_change()` is the change as a share.
- `cumsum()` is a running total.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.rolling()` | A moving window, for a rolling mean. | `s.rolling(7, min_periods=7).mean()` |
| ★ `.shift()` | Move values down (1) or up (-1) by rows. | `s.shift(1)` |
| ★ `.diff()` | The change from the previous row. | `s.diff()` |
| ★ `.pct_change()` | The change from the previous row, as a share. | `s.pct_change()` |
| ★ `.cumsum()` | A running total. | `s.cumsum()` |
| `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.mean()` | The average. | `s.mean()` |
| `.head()` | The first rows. | `df.head(3)` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.max()` | The largest value. | `s.max()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.columns` | The column names. | `df.columns.tolist()` |

## Examples from the lecture

**Rolling means and min_periods** (`example_m07_l02_01.py`)

```python
import pandas as pd
values = [10.0, 20, 30, 40, 50,
          60, 70, 80, 90, 100]
days = pd.date_range("2025-03-01", periods=10)
daily = pd.Series(values, index=days)
# rolling(n).mean() averages each value with n-1 before it.
print(daily.rolling(7).mean().tolist())
# min_periods=1 starts the window with fewer values.
early = daily.rolling(7, min_periods=1).mean()
print(early.head(3).tolist())
```

Output:

```text
[nan, nan, nan, nan, nan, nan, 40.0, 50.0, 60.0, 70.0]
[10.0, 15.0, 20.0]
```

**Shift, diff, pct_change and cumsum** (`example_m07_l02_02.py`)

```python
import pandas as pd
monthly = pd.Series([100.0, 120.0, 90.0],
                    index=["Jan", "Feb", "Mar"])
# shift(1) moves every value down one row.
print(monthly.shift(1).tolist())
# diff() is the change; pct_change() is it as a share.
print(monthly.diff().tolist())
print(monthly.pct_change().round(2).tolist())
# cumsum() is a running total.
print(monthly.cumsum().tolist())
```

Output:

```text
[nan, 100.0, 120.0]
[nan, 20.0, -30.0]
[nan, 0.2, -0.25]
[100.0, 220.0, 310.0]
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Shift(1) looks back; shift(-1) looks ahead | `growth = monthly / monthly.shift(-1) - 1` | `growth = monthly / monthly.shift(1) - 1` |
| A rolling window needs min_periods to start early | `avg = daily.rolling(3).mean()` | `avg = daily.rolling(3, min_periods=1).mean()` |

## What you write in this lecture

- `practice_m07_l02.py`: a trend column; month-over-month change (`add_trend`, `month_over_month`)
- `test_m07_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
