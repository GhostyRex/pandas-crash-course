# Module 06, Lecture 02: Joining the Cobalt tables

*Pandas in 10 Days · Day 6 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Join the real exports with left, validated merges and check the row count.

## Key ideas

- Both keys must have the same type: read IDs as `str` on both sides.
- The number of order lines must be the same before and after a merge.
- Guest lines have no customer and stay `left_only`.
- `suffixes=("", "_promo")` names clashing columns.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.size()` | Rows per group. | `df.groupby("status").size()` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| `pd.errors.MergeError` | The error a merge raises when validate fails. | `pytest.raises(pd.errors.MergeError)` |

## Examples from the lecture

**The order lines meet the catalogue** (`example_m06_l02_01.py`)

```python
import pandas as pd
DATA = "data/generated/"
ids = {"order_id": "str", "customer_id": "str",
       "qty": "str"}
orders = pd.read_csv(DATA + "orders.csv",
                     dtype=ids)
products = pd.read_csv(DATA + "products.csv")
lines = orders.merge(products, on="sku",
                     how="left", validate="m:1",
                     indicator=True)
print(len(orders), len(lines))
print(lines["_merge"].value_counts().to_dict())
```

Output:

```text
419 419
{'both': 417, 'left_only': 2, 'right_only': 0}
```

**The order lines meet the customers** (`example_m06_l02_02.py`)

```python
import pandas as pd
DATA = "data/generated/"
ids = {"order_id": "str", "customer_id": "str",
       "qty": "str"}
orders = pd.read_csv(DATA + "orders.csv",
                     dtype=ids)
customers = pd.read_csv(DATA + "customers.csv",
                        dtype="str")
lines = orders.merge(customers, on="customer_id",
                     how="left", validate="m:1",
                     indicator=True)
print(lines["_merge"].value_counts().to_dict())
alone = lines["_merge"].eq("left_only")
guests = lines.loc[alone, "customer_id"]
print(guests.isna().all())
```

Output:

```text
{'both': 399, 'left_only': 20, 'right_only': 0}
True
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Both keys must have the same type | `customers = pd.read_csv(path)` | `customers = pd.read_csv(path, dtype="str")` |
| Clashing columns get _x and _y unless you name them | `promo, on="sku")` | `promo, on="sku", suffixes=("", "_promo"))` |

## What you write in this lecture

- `practice_m06_l02.py`: join three tables, with a guard (`join_tables`)
- `test_m06_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
