# Module 07, Lecture 01: A time index and resample

*Pandas in 10 Days · Day 7 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`resample` groups by calendar period and keeps quiet days.

## Key ideas

- It needs a time index, or `on="order_ts"`.
- `resample("D")`, `"W"`, `"ME"` for day, week (ending Sunday) and month end.
- Grouping by `dt.date` skips days with no sales.
- `df.loc["2025-03"]` selects a whole month on a time index.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.resample()` | Group by calendar period on a time index or column. | `df.resample("D", on="order_ts")["revenue"].sum()` |
| ★ `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` |
| ★ `.idxmax()` | The label of the largest value. | `s.idxmax()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.size()` | Rows per group. | `df.groupby("status").size()` |
| `.head()` | The first rows. | `df.head(3)` |
| `.dt.date` | The date without the time. | `s.dt.date` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |

## Examples from the lecture

**Resample by day; quiet days included** (`example_m07_l01_01.py`)

```python
import pandas as pd
times = ["2025-03-01 09:00", "2025-03-01 15:00",
         "2025-03-03 11:00"]
sales = pd.DataFrame({
    "ts": pd.to_datetime(times),
    "amount": [12.5, 18.0, 9.5],
})
# resample("D") groups a time index by calendar day.
amounts = sales.set_index("ts")["amount"]
daily = amounts.resample("D").sum()
print(daily)
# A time index can be selected by a date written as text.
print(daily.loc["2025-03-02"])
```

Output:

```text
ts
2025-03-01    30.5
2025-03-02     0.0
2025-03-03     9.5
Freq: D, Name: amount, dtype: float64
0.0
```

**Resample by month; select months by text** (`example_m07_l01_02.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path,
                     parse_dates=["order_ts"])
lines = orders.set_index("order_ts")
# "ME" means month end: one group per calendar month.
monthly = lines.resample("ME").size()
print(monthly.head(3))
# Text selects a whole month, or a range of months.
march = lines.loc["2025-03"]
q1 = lines.loc["2025-01":"2025-03"]
print(len(march), len(q1))
```

Output:

```text
order_ts
2025-01-31    39
2025-02-28    26
2025-03-31    32
Freq: ME, dtype: int64
32 97
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Resample needs a time index, or on= | `daily = sales.resample("D").sum()` | `daily = sales.resample("D", on="ts").sum()` |
| Grouping by date skips days with no sales | `amounts = sales.groupby(day)["amount"]` | `amounts = sales.resample("D", on="ts")["amount"]` |

## What you write in this lecture

- `practice_m07_l01.py`: daily totals; the busiest day (`daily_totals`, `busiest_day`)
- `test_m07_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
