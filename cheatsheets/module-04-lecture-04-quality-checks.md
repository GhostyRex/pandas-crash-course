# Module 04, Lecture 04: Reusable data-quality checks

*Pandas in 10 Days · Day 4 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

A fixed list of checks, each a mask whose sum is a count, run on every export.

## Key ideas

- `duplicated(key, keep=False)` counts every row in a repeated key.
- `between(1, 100)` includes both limits.
- A guest's missing customer ID is not an orphan: add `notna()`.
- Return plain ints in a fixed order; let the caller decide what to print.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.any()` | True if any value is true; axis=1 checks each row. | `df.isna().any(axis=1)` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |

## Examples from the lecture

**Each check is a mask, each count its sum** (`example_m04_l04_01.py`)

```python
import pandas as pd
DATA = "data/generated/"
ids = {"order_id": "str", "customer_id": "str",
       "qty": "str"}
orders = pd.read_csv(DATA + "orders.csv",
                     dtype=ids)
products = pd.read_csv(DATA + "products.csv")
customers = pd.read_csv(DATA + "customers.csv",
                        dtype="str")
key = ["order_id", "sku"]
repeats = orders.duplicated(key, keep=False)
print("duplicate_keys", repeats.sum())
qty = pd.to_numeric(orders["qty"],
                    errors="coerce")
print("bad_qty", (~qty.between(1, 100)).sum())
allowed = ["completed", "cancelled"]
ok = orders["status"].isin(allowed)
print("bad_status", (~ok).sum())
known = orders["sku"].isin(products["sku"])
print("unknown_skus", (~known).sum())
cid = orders["customer_id"]
real = cid.isin(customers["customer_id"])
orphan = cid.notna() & ~real
print("orphan_customers", orphan.sum())
```

Output:

```text
duplicate_keys 24
bad_qty 5
bad_status 3
unknown_skus 2
orphan_customers 0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Duplicated counts the extra copies unless keep=False | `print(lines.duplicated(key).sum())` | `print(lines.duplicated(key, keep=False).sum())` |
| A guest's missing ID is not an orphan | `print((~lines.isin(known)).sum())` | `print((lines.notna() & ~lines.isin(known)).sum())` |

## What you write in this lecture

- `practice_m04_l04.py`: six checks and an all-clear (`validate_orders`, `all_clear`)
- `test_m04_l04.py`: one error at a time (`clean`, `test_clean_frame_is_all_clear`, `test_one_error_at_a_time`)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
