# Module 06, Lecture 03: Stacking and aligning tables

*Pandas in 10 Days · Day 6 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`concat` stacks rows or puts columns side by side, aligned by label.

## Key ideas

- `pd.concat([jan, feb], ignore_index=True)` gives fresh row labels.
- `keys=[...]` remembers where each row came from.
- Columns must have exactly the same names: tidy headers first.
- `axis=1` lines Series up by label; missing labels become `NaN`.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.is_unique` | True if every label or value appears once. | `df.index.is_unique` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `.index` | The row labels. | `s.index` |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |

## Examples from the lecture

**Concat rows; ignore_index and keys** (`example_m06_l03_01.py`)

```python
import pandas as pd
jan = pd.DataFrame({"sku": ["S1", "S2"],
                    "qty": [2, 1]})
feb = pd.DataFrame({"sku": ["S1"], "qty": [5]})
# ignore_index=True numbers the rows again from 0.
both = pd.concat([jan, feb], ignore_index=True)
print(both)
# keys= tags each table's rows; names= names the levels.
tagged = pd.concat([jan, feb],
                   keys=["jan", "feb"],
                   names=["month", "row"])
# reset_index(level) turns that level into a column.
tagged = tagged.reset_index("month")
print(tagged["month"].tolist())
```

Output:

```text
sku  qty
0  S1    2
1  S2    1
2  S1    5
['jan', 'jan', 'feb']
```

**Concat columns, aligned by label** (`example_m06_l03_02.py`)

```python
import pandas as pd
revenue = pd.Series([100.0, 80.0, 120.0],
                    index=["Jan", "Feb", "Mar"],
                    name="revenue")
refunds = pd.Series([5.0], index=["Feb"],
                    name="refunds")
# concat(..., axis=1) puts them side by side, by label.
table = pd.concat([revenue, refunds], axis=1)
print(table)
# fillna({col: value}) fills only that column.
filled = table.fillna({"refunds": 0.0})
print(filled["refunds"].tolist())
```

Output:

```text
revenue  refunds
Jan    100.0      NaN
Feb     80.0      5.0
Mar    120.0      NaN
[0.0, 5.0, 0.0]
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Concat keeps the old labels unless ignore_index | `both = pd.concat([jan, feb])` | `both = pd.concat([jan, feb], ignore_index=True)` |
| Concat matches columns by exact name |  | `feb = feb.rename(columns=str.lower)` |

## What you write in this lecture

- `practice_m06_l03.py`: stack exports; remember the source (`tidy_name`, `stack_exports`, `tag_sources`)
- `test_m06_l03.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
