# Module 02, Lecture 02: Boolean masks and query

*Pandas in 10 Days · Day 2 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

A comparison makes a True/False mask; a mask in brackets keeps the True rows.

## Key ideas

- Combine masks with `&`, `|` and `~`, never `and`, `or` and `not`.
- Every comparison needs its own brackets: `(df.qty > 2) & (df.price < 10)`.
- A missing value fails every comparison.
- `df.query("status == 'completed'")` writes the filter as text.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.query()` | Keep rows matching a condition written as text. | `df.query("status == 'completed'")` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.index` | The row labels. | `s.index` |

## Examples from the lecture

**A mask from comparisons, combined with &** (`example_m02_l02_01.py`)

```python
import pandas as pd
orders = pd.DataFrame({
    "sku": ["SKU-1", "SKU-2", "SKU-1", "SKU-3"],
    "qty": [2, 1, 4, 1],
    "unit_price": [12.5, 25.0, 8.0, None],
})
# A comparison on a column gives a mask: True or False.
total = orders["qty"] * orders["unit_price"]
big_total = total >= 25
# a & b is True where both are; bracket each comparison.
big = big_total & (orders["qty"] < 4)
print(big.tolist())
# df[mask] keeps the rows where the mask is True.
print(orders[big])
# sum() of a mask counts the Trues.
print(big.sum())
```

Output:

```text
[True, True, False, False]
     sku  qty  unit_price
0  SKU-1    2        12.5
1  SKU-2    1        25.0
2
```

**Between, isin, isna, ~ and query** (`example_m02_l02_02.py`)

```python
import pandas as pd
orders = pd.DataFrame({
    "sku": ["SKU-1", "SKU-2", "SKU-3"],
    "qty": [1, 3, 5],
    "unit_price": [9.5, None, 12.0],
})
# between(a, b) is True from a to b, both ends included.
print(orders["qty"].between(1, 3).tolist())
wanted = orders["sku"].isin(["SKU-1", "SKU-3"])
print(wanted.tolist())
# ~mask flips every True to False and back.
has_price = ~orders["unit_price"].isna()
print(has_price.tolist())
# query(text) writes the same filter as text.
rule = "qty >= 3 and unit_price > 10"
print(orders.query(rule))
```

Output:

```text
[True, True, False]
[True, False, True]
[True, False, True]
     sku  qty  unit_price
2  SKU-3    5        12.0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| And needs one True or False; a column has many | `print((several and cheap).sum())` | `print((several & cheap).sum())` |
| & binds before >=, so each comparison needs brackets | `print((qty >= 2 & price < 10).sum())` | `print(((qty >= 2) & (price < 10)).sum())` |

## What you write in this lecture

- `practice_m02_l02.py`: three filters (`big_orders`, `orders_in_range`, `orders_for_skus`)
- `test_m02_l02.py`: tests for the practice file (3 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
