# Module 05, Lecture 01: Split, apply, combine

*Pandas in 10 Days · Day 5 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`groupby` splits rows into groups, a reduction combines each, and the groups become the labels.

## Key ideas

- `df.groupby("sku")["revenue"].sum()`.
- `size()` counts rows; `count()` counts values that aren't missing.
- Missing keys are dropped unless `dropna=False`.
- `s.dt.to_period("M")` groups by calendar month.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| ★ `.size()` | Rows per group. | `df.groupby("status").size()` |
| ★ `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.head()` | The first rows. | `df.head(3)` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.index` | The row labels. | `s.index` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |

## Examples from the lecture

**Groupby, then sum** (`example_m05_l01_01.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2", "O3", "O4"],
    "customer_id": ["C1", "C1", "C2", None, "C1"],
    "sku": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [25.0, 18.0, 12.5, 9.5, 37.5],
})
# df.groupby(col)[other].sum() totals other for each col.
print(lines.groupby("sku")["revenue"].sum())
```

Output:

```text
sku
S1    75.0
S2    27.5
Name: revenue, dtype: float64
```

**Size, and dropna=False to keep the guests** (`example_m05_l01_02.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2", "O3", "O4"],
    "customer_id": ["C1", "C1", "C2", None, "C1"],
    "sku": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [25.0, 18.0, 12.5, 9.5, 37.5],
})
key = "customer_id"
# size() counts the rows in each group.
print(lines.groupby(key).size().to_dict())
# dropna=False keeps the rows whose key is missing.
groups = lines.groupby(key, dropna=False)
print(groups.size().to_dict())
```

Output:

```text
{'C1': 3, 'C2': 1}
{'C1': 3, 'C2': 1, nan: 1}
```

**Grouping by calendar month** (`example_m05_l01_03.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path,
                     parse_dates=["order_ts"])
# .dt.to_period("M") turns a timestamp into its month.
months = orders["order_ts"].dt.to_period("M")
print(orders.groupby(months).size().head(3))
```

Output:

```text
order_ts
2025-01    39
2025-02    26
2025-03    32
Freq: M, dtype: int64
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Groupby drops missing keys unless dropna=False | `groups = sales.groupby(key)` | `groups = sales.groupby(key, dropna=False)` |
| Count skips missing values; size counts rows | `print(prices.count()["S1"])` | `print(prices.size()["S1"])` |

## What you write in this lecture

- `practice_m05_l01.py`: revenue by SKU and month; lines per customer (`revenue_by_sku`, `revenue_by_month`, `lines_per_customer`)
- `test_m05_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
