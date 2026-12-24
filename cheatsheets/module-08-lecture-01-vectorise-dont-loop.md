# Module 08, Lecture 01: Vectorise, don't loop

*Pandas in 10 Days · Day 8 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Column operations beat Python loops; `np.where` and `np.select` are the column way to write if-else.

## Key ideas

- Time with `perf_counter`, but assert only that the answers match.
- A row from `iterrows` is a copy: writing to it changes nothing.
- `np.select([strictest, ...], [labels], default=...)`: the first match wins.
- Choices and default must share a type.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.itertuples()` | Rows as named tuples, for a loop (slow). | `for row in df.itertuples(): ...` |
| ★ `np.where` | Choose between two values for a whole column at once. | `np.where(qty > 10, "bulk", "single")` |
| ★ `np.select` | Several conditions in order, each with a label, and a default. | `np.select([qty >= 25, qty >= 10], ["wholesale", "bulk"], default="single")` |
| ★ `.iterrows()` | Rows as Series copies, for a loop (slow). | `for i, row in df.iterrows(): ...` |
| `np.random.default_rng` | A seeded random generator: the same seed gives the same data. | `rng = np.random.default_rng(2025)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |

## Examples from the lecture

**Time a loop against a column operation** (`example_m08_l01_01.py`)

```python
# perf_counter() reads a clock, in seconds.
from time import perf_counter
import numpy as np
import pandas as pd
rng = np.random.default_rng(8)
# 100_000 is 100000; the underscore only helps reading.
n = 100_000
# rng.integers(low, high, n) gives n whole numbers.
qty = rng.integers(1, 5, n)
price = rng.choice([9.5, 12.5, 18.0], n)
lines = pd.DataFrame({"qty": qty, "price": price})
# itertuples() gives each row as a tuple with names.
start = perf_counter()
rows = lines.itertuples()
looped = [r.qty * r.price for r in rows]
loop_s = perf_counter() - start
start = perf_counter()
vectorised = lines["qty"] * lines["price"]
vec_s = perf_counter() - start
print(vectorised.tolist() == looped)
print(vec_s < loop_s)
```

Output:

```text
True
True
```

**Np.where and np.select** (`example_m08_l01_02.py`)

```python
import numpy as np
import pandas as pd
qty = pd.Series([1, 4, 12, 30])
# np.where(cond, a, b) gives a where cond is True, else b.
sizes = np.where(qty > 10, "bulk", "single")
print(sizes.tolist())
# np.select(conds, choices, default): the first match wins.
bands = np.select([qty >= 25, qty >= 10],
                  ["wholesale", "bulk"],
                  default="single")
print(bands.tolist())
```

Output:

```text
['single', 'single', 'bulk', 'bulk']
['single', 'single', 'bulk', 'wholesale']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A row from iterrows is a copy | `row["total"] = total` | `sales.loc[i, "total"] = total` |
| Choices and default must share a type | `bands = np.select([qty >= 10], ["bulk"], 0)` | `bands = np.select([qty >= 10], ["bulk"], "single")` |

## What you write in this lecture

- `practice_m08_l01.py`: line totals and size bands, no loops (`line_totals`, `size_band`)
- `test_m08_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
