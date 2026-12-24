# Module 02, Lecture 03: Sorting, ranking and top-N

*Pandas in 10 Days · Day 2 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Sort by several keys, each with its own direction, and keep the result.

## Key ideas

- `sort_values(["a", "b"], ascending=[False, True])`.
- Sorting returns a new table: assign it or nothing changes.
- `nlargest(n, "col")` gives the top rows; `rank()` numbers them.
- Ties need a rule, such as a second sort key.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.nlargest()` | The n largest values. | `totals.nlargest(5)` |
| ★ `.rank()` | The rank of each value. | `s.rank(ascending=False, method="min")` |
| ★ `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| ★ `.rename_axis()` | Name the index or columns axis. | `table.rename_axis("month")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.index` | The row labels. | `s.index` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.head()` | The first rows. | `df.head(3)` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |

## Examples from the lecture

**Several sort keys and directions** (`example_m02_l03_01.py`)

```python
import pandas as pd
ids = ["ORD-B", "ORD-A", "ORD-C", "ORD-D"]
lines = pd.DataFrame({"order_id": ids,
                      "day": [3, 1, 1, 2],
                      "total": [10.0, 10.0,
                                10.0, 2.0]})
# sort_values(keys, ascending=flags): one flag per key.
keys = ["total", "day", "order_id"]
up = [False, True, True]
ranked = lines.sort_values(keys, ascending=up)
print(ranked["order_id"].tolist())
```

Output:

```text
['ORD-A', 'ORD-C', 'ORD-B', 'ORD-D']
```

**Nlargest, rank and sort_index** (`example_m02_l03_02.py`)

```python
import pandas as pd
names = ["Blend", "Sampler", "Cold Brew",
         "Ethiopia"]
prices = pd.Series([12.5, 35.0, 9.5, 18.0],
                   index=names)
# nlargest(n) gives the n biggest values, biggest first.
print(prices.nlargest(2).index.tolist())
print(len(prices.nlargest(10)))
scores = pd.Series([10, 10, 2])
# rank(method="dense") numbers values; ties share a rank.
ranks = scores.rank(method="dense",
                    ascending=False)
print(ranks.tolist())
# sort_index() sorts by the labels.
print(prices.sort_index().index[0])
```

Output:

```text
['Sampler', 'Ethiopia']
4
[1.0, 1.0, 2.0]
Blend
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Sort_values returns a new table | `bags.sort_values("qty")` | `bags = bags.sort_values("qty")` |
| Sorting goes up by default | `ranked = prices.sort_values()` | `ranked = prices.sort_values(ascending=False)` |

## What you write in this lecture

- `practice_m02_l03.py`: the top lines; SKUs by line count (`top_orders`, `rank_skus_by_lines`)
- `test_m02_l03.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
