# Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex

*Pandas in 10 Days · Day 5 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Pivot tables put one key down and one across; crosstab counts pairs.

## Key ideas

- `pivot_table` averages unless you say `aggfunc="sum"`.
- `fill_value=0` decides what an empty cell means.
- `pd.crosstab(a, b)` counts how often each pair occurs.
- Two group keys give a MultiIndex: `loc[(a, b)]`, `unstack()`, `reset_index()`.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.pivot_table()` | One key down, one across, aggregated values. | `df.pivot_table(index="month", columns="sku", values="revenue", aggfunc="sum", fill_value=0)` |
| ★ `pd.crosstab` | Count how often each pair of values occurs. | `pd.crosstab(day, status)` |
| ★ `.unstack()` | Move an index level into the columns. | `both.unstack(fill_value=0)` |
| ★ `.set_axis()` | Replace all labels of an axis. | `df.set_axis(["a", "b"], axis=1)` |
| ★ `pd.MultiIndex.from_tuples` | A two-level index from tuples. | `pd.MultiIndex.from_tuples([("revenue", "S1")])` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |

## Examples from the lecture

**Pivot_table and crosstab** (`example_m05_l04_01.py`)

```python
import pandas as pd
jan, feb = "2025-01", "2025-02"
lines = pd.DataFrame({
    "month": [jan, jan, feb, feb],
    "sku": ["S1", "S2", "S1", "S1"],
    "revenue": [10.0, 5.0, 20.0, 2.5],
})
# pivot_table(index, columns, values, aggfunc) builds a grid.
table = lines.pivot_table(
    index="month", columns="sku",
    values="revenue", aggfunc="sum",
    # fill_value=0 puts 0 where a pair has no rows.
    fill_value=0,
)
print(table)
# pd.crosstab(a, b) counts how often each pair occurs.
print(pd.crosstab(lines["month"], lines["sku"]))
```

Output:

```text
sku        S1   S2
month             
2025-01  10.0  5.0
2025-02  22.5  0.0
sku      S1  S2
month          
2025-01   1   1
2025-02   2   0
```

**A MultiIndex, unstack and reset_index** (`example_m05_l04_02.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "month": ["2025-01", "2025-01", "2025-02"],
    "sku": ["S1", "S2", "S1"],
    "revenue": [10.0, 5.0, 20.0],
})
# Grouping by two keys gives a MultiIndex: two-part labels.
groups = lines.groupby(["month", "sku"])
both = groups["revenue"].sum()
# loc takes a tuple for one cell of a MultiIndex.
print(both.loc[("2025-01", "S2")])
# unstack() moves the last key into the columns.
wide = both.unstack(fill_value=0)
print(wide)
print(both.reset_index().columns.tolist())
```

Output:

```text
5.0
sku        S1   S2
month             
2025-01  10.0  5.0
2025-02  20.0  0.0
['month', 'sku', 'revenue']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Pivot_table averages unless you say sum | `values="revenue")` | `values="revenue", aggfunc="sum")` |
| A missing combination is NaN unless fill_value | `aggfunc="sum")` | `aggfunc="sum", fill_value=0)` |

## What you write in this lecture

- `practice_m05_l04.py`: a monthly pivot; flat column names (`monthly_pivot`, `flatten_columns`)
- `test_m05_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
