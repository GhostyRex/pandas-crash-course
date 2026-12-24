# Module 01, Lecture 01: Series: the labelled column

*Pandas in 10 Days · Day 1 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

A Series is values plus labels plus a name.

## Key ideas

- `s["label"]` looks up a label; `s.iloc[0]` looks up a position.
- On a text index, `s[0]` raises `KeyError`: use `iloc` for positions.
- Arithmetic between two Series lines up their labels, not their positions.
- `s.idxmax()` gives the label of the largest value.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.index` | The row labels. | `s.index` |
| ★ `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| ★ `.dtype` | The type of one Series. | `s.dtype` |
| ★ `.name` | A Series' name. | `s.name` |
| ★ `.idxmin()` | The label of the smallest value. | `s.idxmin()` |
| ★ `.any()` | True if any value is true; axis=1 checks each row. | `df.isna().any(axis=1)` |
| ★ `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| ★ `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.tolist()` | A plain list. | `s.tolist()` |

## Examples from the lecture

**A Series: values, labels and a name** (`example_m01_l01_01.py`)

```python
import pandas as pd
skus = ["SKU-001", "SKU-002"]
# index= gives each value a label; name= names the column.
prices = pd.Series([12.5, 18.0], index=skus,
                   name="price")
print(prices)
# Square brackets on a Series look a value up by label.
print("House Blend:", prices["SKU-001"])
```

Output:

```text
SKU-001    12.5
SKU-002    18.0
Name: price, dtype: float64
House Blend: 12.5
```

**A number in brackets is a label, not a position** (`example_m01_l01_02.py`)

```python
import pandas as pd
skus = ["SKU-001", "SKU-002"]
prices = pd.Series([12.5, 18.0], index=skus)
# .iloc[n] asks for position n, counting from 0.
print(prices.iloc[0])
print("First price:", prices[0])
```

Output (the last line of the error):

```text
KeyError: 0
```

**Arithmetic lines up labels** (`example_m01_l01_03.py`)

```python
import pandas as pd
stock = pd.Series([10, 20],
                  index=["SKU-001", "SKU-002"])
sold = pd.Series([3, 5],
                 index=["SKU-002", "SKU-001"])
# Arithmetic lines values up by label, not by position.
print(stock - sold)
```

Output:

```text
SKU-001     5
SKU-002    17
dtype: int64
```

**The parts of a Series** (`example_m01_l01_04.py`)

```python
import pandas as pd
skus = ["SKU-001", "SKU-002"]
prices = pd.Series([12.5, 18.0], index=skus,
                   name="price")
# .index holds the labels.
print(prices.index.tolist())
# to_numpy() gives the values as a NumPy array.
print(prices.to_numpy())
print(prices.dtype, prices.name)
```

Output:

```text
['SKU-001', 'SKU-002']
[12.5 18. ]
float64 price
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Brackets look up a label, and 0 is not a label | `print(prices[0])` | `print(prices.iloc[0])` |
| A Series without an index gets 0, 1, 2 as labels | `prices = pd.Series([12.5, 18.0])` | `prices = pd.Series([12.5, 18.0], index=skus)` |

## What you write in this lecture

- `practice_m01_l01.py`: build a price Series and look up one price (`make_price_series`, `price_of`)
- `test_m01_l01.py`: tests for the practice file (3 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
