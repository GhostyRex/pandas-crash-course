# Module 08, Lecture 03: Memory and dtypes

*Pandas in 10 Days · Day 8 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Measure memory, use categories for repeated labels, and read big files in parts.

## Key ideas

- `df.memory_usage(deep=True).sum()` counts text too.
- A `category` column only accepts labels it knows: `cat.add_categories` first.
- `usecols=[...]` reads only the columns you need.
- With `chunksize`, add each chunk to a running total.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.memory_usage()` | Bytes used by each column; deep=True counts text. | `df.memory_usage(deep=True).sum()` |
| ★ `.categories` | The labels a category column allows. | `s.cat.categories` |
| ★ `.cat` | Category tools. | `s.cat.categories` |
| ★ `.add_categories()` | Allow new labels in a category. | `s.cat.add_categories(["refunded"])` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.nunique()` | How many distinct values. | `df["order_id"].nunique()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.clip()` | Limit values to a range. | `s.clip(lower=0)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.index` | The row labels. | `s.index` |
| `.select_dtypes()` | Keep columns of some types. | `df.select_dtypes(include=["object", "string"])` |
| `.dtype` | The type of one Series. | `s.dtype` |

## Examples from the lecture

**Category saves memory on repeated labels** (`example_m08_l03_01.py`)

```python
import pandas as pd
orders = pd.read_csv("data/generated/orders.csv")
# memory_usage(deep=True) counts bytes, text included.
before = orders.memory_usage(deep=True).sum()
cats = {"sku": "category", "status": "category",
        "discount_code": "category"}
small = orders.astype(cats)
after = small.memory_usage(deep=True).sum()
print(round(before / 1024), round(after / 1024))
print(orders["sku"].nunique())
# .cat.categories lists the labels a category knows.
print(small["sku"].cat.categories.tolist()[:2])
```

Output:

```text
120 60
9
['SKU-001', 'SKU-002']
```

**Usecols and chunksize** (`example_m08_l03_02.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
text = {"order_id": "str", "qty": "str"}
# usecols= reads only the columns named.
cols = ["order_id", "qty"]
slim = pd.read_csv(path, usecols=cols, dtype=text)
print(slim.columns.tolist())
total = 0
# chunksize=n reads the file n rows at a time:
for chunk in pd.read_csv(path, chunksize=100):
    qty = pd.to_numeric(chunk["qty"],
                        errors="coerce")
    # total += x adds x to the running total.
    total += qty.clip(lower=0).sum()
print(int(total))
```

Output:

```text
['order_id', 'qty']
1173
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A category only accepts labels it knows |  | `status = status.cat.add_categories(["refunded"])` |
| Add each chunk to the total; don't replace it | `total = part.sum()` | `total += part.sum()` |

## What you write in this lecture

- `practice_m08_l03.py`: shrink a table; measure it (`shrink`, `memory_kb`)
- `test_m08_l03.py`: tests for the practice file (1 test)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
