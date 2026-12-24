# Module 05, Lecture 02: Several statistics at once

*Pandas in 10 Days · Day 5 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Named aggregation gives one row per group and one named column per question.

## Key ideas

- `agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))`.
- `nunique` counts distinct orders; `size` counts lines.
- `first` means the first row; `min` means the earliest.
- Never average averages: aggregate the underlying rows.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.agg()` | Several statistics at once, each with a name. | `g.agg(revenue=("revenue", "sum"))` |
| ★ `.min()` | The smallest value. | `s.min()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.mean()` | The average. | `s.mean()` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |

## Examples from the lecture

**Named aggregation** (`example_m05_l02_01.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2", "O3", "O4"],
    "customer_id": ["C1", "C1", "C2", None, "C1"],
    "sku": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [25.0, 18.0, 12.5, 9.5, 37.5],
})
# agg(name=(column, function)) makes one named column each.
summary = lines.groupby("sku").agg(
    lines_count=("order_id", "size"),
    orders=("order_id", "nunique"),
    revenue=("revenue", "sum"),
    avg_line=("revenue", "mean"),
)
print(summary)
```

Output:

```text
lines_count  orders  revenue  avg_line
sku                                        
S1             3       3     75.0     25.00
S2             2       2     27.5     13.75
```

**First versus min; average of averages** (`example_m05_l02_02.py`)

```python
import pandas as pd
days = pd.to_datetime(["2025-05-01",
                       "2025-02-01"])
visits = pd.DataFrame({"customer_id": ["C1"] * 2,
                       "ts": days})
# "first" is the first row; "min" is the earliest value.
by_customer = visits.groupby("customer_id")["ts"]
print(by_customer.agg(["first", "min"]))
sales = pd.DataFrame({
    "store": ["A", "A", "A", "B"],
    "amount": [10.0, 10.0, 10.0, 30.0],
})
means = sales.groupby("store")["amount"].mean()
print(means.mean(), sales["amount"].mean())
```

Output:

```text
first        min
customer_id                      
C1          2025-05-01 2025-02-01
20.0 15.0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| An average of group averages weights every group equally | `avg = stores["amount"].mean().mean()` | `avg = sales["amount"].mean()` |
| First means first row, not earliest | `first = ts.first()` | `first = ts.min()` |

## What you write in this lecture

- `practice_m05_l02.py`: one summary row per SKU (`sku_summary`)
- `test_m05_l02.py`: tests for the practice file (1 test)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
