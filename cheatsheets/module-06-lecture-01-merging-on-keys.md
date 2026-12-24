# Module 06, Lecture 01: Merging on keys

*Pandas in 10 Days · Day 6 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`merge` looks rows up by key; `how="left"` keeps every row, and `validate` stops bad joins.

## Key ideas

- `merge` is inner by default: unmatched rows vanish.
- `indicator=True` adds `_merge`: both, left_only or right_only.
- `validate="m:1"` raises `MergeError` if the lookup table repeats a key.
- A repeated lookup key multiplies rows.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` |
| ★ `pd.errors.MergeError` | The error a merge raises when validate fails. | `pytest.raises(pd.errors.MergeError)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.unique()` | The distinct values. | `s.unique()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |

## Examples from the lecture

**Merge with how='left'** (`example_m06_l01_01.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2"],
    "sku": ["S1", "S2", "S9"],
    "qty": [2, 1, 1],
})
names = ["Decaf", "Espresso"]
products = pd.DataFrame({"sku": ["S1", "S2"],
                         "name": names})
# merge(right, on=key, how="left") looks key up; keeps all.
merged = lines.merge(products, on="sku",
                     how="left")
print(merged)
# how="inner" keeps only the rows that found a match.
inner = lines.merge(products, on="sku",
                    how="inner")
print(len(inner))
```

Output:

```text
order_id sku  qty      name
0       O1  S1    2     Decaf
1       O1  S2    1  Espresso
2       O2  S9    1       NaN
2
```

**Indicator=True and validate='m:1'** (`example_m06_l01_02.py`)

```python
import pandas as pd
lines = pd.DataFrame({
    "order_id": ["O1", "O1", "O2"],
    "sku": ["S1", "S2", "S9"],
    "qty": [2, 1, 1],
})
names = ["Decaf", "Espresso"]
products = pd.DataFrame({"sku": ["S1", "S2"],
                         "name": names})
# indicator=True adds _merge: where each row was found.
merged = lines.merge(products, on="sku",
                     how="left", indicator=True)
print(merged["_merge"].value_counts().to_dict())
twice = pd.concat([products, products])
# validate="m:1" stops if the right side repeats a key:
try:
    lines.merge(twice, on="sku", how="left",
                validate="m:1")
except pd.errors.MergeError as error:
    print(type(error).__name__)
```

Output:

```text
{'both': 2, 'left_only': 1, 'right_only': 0}
MergeError
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Merge is inner by default | `kept = lines.merge(products, on="sku")` | `kept = lines.merge(products, on="sku", how="left")` |
| A repeated key on the lookup side multiplies rows |  | `products = products.drop_duplicates("sku")` |

## What you write in this lecture

- `practice_m06_l01.py`: a safe lookup; report what didn't match (`attach_products`, `unmatched_keys`)
- `test_m06_l01.py`: tests for the practice file (3 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
