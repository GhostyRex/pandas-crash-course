# Module 02, Lecture 01: Columns, rows and the index

*Pandas in 10 Days · Day 2 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`loc` selects by label, `iloc` by position, and the index can be moved in and out of the columns.

## Key ideas

- `df.loc[2:4]` includes 4; `df.iloc[2:4]` leaves position 4 out.
- `set_index("col")` makes a column the labels; `reset_index()` turns them back.
- `reset_index(drop=True)` throws the old labels away.
- `reindex` puts rows on a list of labels and can create missing rows.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |
| ★ `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| ★ `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `.index` | The row labels. | `s.index` |

## Examples from the lecture

**Loc by label, iloc by position** (`example_m02_l01_01.py`)

```python
import pandas as pd
ids = ["ORD-1", "ORD-2", "ORD-3"]
orders = pd.DataFrame({
    "order_id": ids,
    "sku": ["SKU-2", "SKU-1", "SKU-3"],
    "qty": [2, 1, 3],
    "unit_price": [4.5, 8.0, 3.0],
})
# set_index(col) makes that column the row labels.
orders = orders.set_index("order_id")
# df.loc[row, col] picks by row label and column name.
print(orders.loc["ORD-2", "sku"])
# loc slices include the stop label; iloc slices don't.
by_label = orders.loc["ORD-1":"ORD-2"]
by_position = orders.iloc[0:2]
print(len(by_label), len(by_position))
```

Output:

```text
SKU-1
2 2
```

**Arithmetic, reset_index and reindex** (`example_m02_l01_02.py`)

```python
import pandas as pd
ids = ["ORD-1", "ORD-2"]
orders = pd.DataFrame({"order_id": ids,
                       "qty": [2, 1],
                       "unit_price": [4.5, 8.0]})
orders = orders.set_index("order_id")
# Column times column multiplies row by row, by label.
totals = orders["qty"] * orders["unit_price"]
print(totals.tolist())
# reset_index() turns the row labels back into a column.
print(orders.reset_index().columns.tolist())
# reindex(labels) picks rows by label; unknown ones are empty.
print(orders.reindex(["ORD-2", "ORD-9"]))
```

Output:

```text
[9.0, 8.0]
['order_id', 'qty', 'unit_price']
          qty  unit_price
order_id                 
ORD-2     1.0         8.0
ORD-9     NaN         NaN
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Loc includes its stop label | `print(len(queue.loc[0:2]))` | `print(len(queue.iloc[0:2]))` |
| Reset_index keeps the old labels as a column | `big = big.reset_index()` | `big = big.reset_index(drop=True)` |

## What you write in this lecture

- `practice_m02_l01.py`: one customer's lines; one row as a dictionary (`orders_for_customer`, `line_as_dict`)
- `test_m02_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
