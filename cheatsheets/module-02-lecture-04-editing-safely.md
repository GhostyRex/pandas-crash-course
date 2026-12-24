# Module 02, Lecture 04: Editing safely

*Pandas in 10 Days · Day 2 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Edit with one `loc` holding the mask and the column; methods like `assign`, `drop` and `rename` return new tables.

## Key ideas

- `df.loc[mask, "col"] = value` edits the real table.
- `df[mask]["col"] = value` edits a temporary copy and changes nothing (copy-on-write).
- `assign`, `drop` and `rename` return new tables: keep the result.
- `clip` changes values; `where` and a flag column mark them without hiding the evidence.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| ★ `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| ★ `.drop()` | Remove rows or columns. | `df.drop(columns=["discount_code"])` |
| ★ `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| ★ `.where()` | Keep values where a condition is true; others become missing. | `s.where(s.str.contains("@", na=False))` |
| ★ `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.shape` | Rows and columns, as a tuple. | `df.shape` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.clip()` | Limit values to a range. | `s.clip(lower=0)` |
| `.copy()` | An independent copy. | `df.copy()` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |

## Examples from the lecture

**Assign, and editing with one .loc** (`example_m02_l04_01.py`)

```python
import pandas as pd
codes = ["WELCOME10", "SPRING", "WELCOME10"]
orders = pd.DataFrame({"code": codes,
                       "qty": [2, 1, 3],
                       "unit_price": [10.0, 8.0,
                                      None]})
# assign(name=values) returns a new table with that column.
total = orders["qty"] * orders["unit_price"]
with_total = orders.assign(total=total)
print(with_total.columns.tolist())
print(orders.shape[1])
# s.eq(value) is the same as s == value.
mask = orders["code"].eq("WELCOME10")
old = orders.loc[mask, "unit_price"]
# df.loc[mask, col] = values changes those cells in df.
orders.loc[mask, "unit_price"] = old * 0.9
print(orders["unit_price"].tolist())
```

Output:

```text
['code', 'qty', 'unit_price', 'total']
3
[9.0, 8.0, nan]
```

**Drop, rename, clip and where** (`example_m02_l04_02.py`)

```python
import pandas as pd
orders = pd.DataFrame({"qty": [2, 150, 3],
                       "note": ["a", "b", "c"]})
# drop(columns=c) removes c; rename(columns={old: new}).
slim = orders.drop(columns="note")
slim = slim.rename(columns={"qty": "quantity"})
print(slim.columns.tolist())
print(orders["qty"].clip(upper=100).tolist())
# where(mask) keeps the True values; the rest go missing.
ok = orders["qty"] <= 100
print(orders["qty"].where(ok).tolist())
```

Output:

```text
['quantity']
[2, 100, 3]
[2.0, nan, 3.0]
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Two pairs of brackets edit a temporary copy | `orders[mask]["unit_price"] = 0.0` | `orders.loc[mask, "unit_price"] = 0.0` |
| Rename returns a new table | `orders.rename(columns=new)` | `orders = orders.rename(columns=new)` |

## What you write in this lecture

- `practice_m02_l04.py`: a discount and a total, without touching the input (`apply_discount`, `add_total`)
- `test_m02_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
