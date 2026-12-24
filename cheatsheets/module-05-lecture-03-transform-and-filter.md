# Module 05, Lecture 03: Transform and filter

*Pandas in 10 Days · Day 5 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`transform` puts a group's answer on every row; `filter` keeps or drops whole groups.

## Key ideas

- `df.groupby("sku")["revenue"].transform("sum")` lines up with the original rows.
- A reduction like `.sum()` has group labels and can't be assigned to a column.
- Shares: divide by the transformed total.
- `filter(lambda g: g["order_id"].nunique() >= 2)` keeps repeat customers.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.transform()` | A group's answer on every row. | `df.groupby("sku")["revenue"].transform("sum")` |
| ★ `.filter()` | Keep whole groups that pass a test. | `g.filter(lambda d: d["order_id"].nunique() >= 2)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.nunique()` | How many distinct values. | `df["order_id"].nunique()` |
| `.unique()` | The distinct values. | `s.unique()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.index` | The row labels. | `s.index` |
| `.equals()` | True if two objects hold exactly the same values and labels. | `a.equals(b)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |

## Examples from the lecture

**Transform keeps one value per row** (`example_m05_l03_01.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2", "O3", "O4"],
    "customer_id": ["C1", "C1", "C2", None, "C1"],
    "sku": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [25.0, 18.0, 12.5, 9.5, 37.5],
})
# transform(f) gives every row its group's answer.
by_sku = lines.groupby("sku")["revenue"]
sku_total = by_sku.transform("sum")
print(sku_total.tolist())
share = lines["revenue"] / sku_total
print(share.round(2).tolist())
```

Output:

```text
[75.0, 27.5, 75.0, 27.5, 75.0]
[0.33, 0.65, 0.17, 0.35, 0.5]
```

**Filter keeps whole groups** (`example_m05_l03_02.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2", "O3", "O4"],
    "customer_id": ["C1", "C1", "C2", None, "C1"],
    "sku": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [25.0, 18.0, 12.5, 9.5, 37.5],
})
def two_orders(g):
    """Return True for two or more orders."""
    return g["order_id"].nunique() >= 2
# filter(f) keeps the groups where f(group) is True.
groups = lines.groupby("customer_id")
repeat = groups.filter(two_orders)
print(repeat["customer_id"].unique().tolist())
```

Output:

```text
['C1']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A reduction has group labels, not row labels | `sales["sku_total"] = by_sku.sum()` | `sales["sku_total"] = by_sku.transform("sum")` |
| Len counts lines, not orders | `return len(g) >= 2` | `return g["order_id"].nunique() >= 2` |

## What you write in this lecture

- `practice_m05_l03.py`: shares; repeat customers (`add_sku_share`, `repeat_customers`)
- `test_m05_l03.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
