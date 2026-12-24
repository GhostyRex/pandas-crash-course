# Module 02, Lecture 05: map and apply, and when not to

*Pandas in 10 Days · Day 2 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`map` looks each value up; `apply` runs a function, and column operations beat both when they exist.

## Key ideas

- `s.map(mapping)` turns unknown values into `NaN`, so you can find them.
- `df.apply(f, axis=1)` passes each row; without `axis=1` it passes each column.
- Prefer a column expression such as `df.qty * df.price` over `apply`.
- Check `isna()` after a `map` to catch unmapped values.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` |
| ★ `.apply()` | Run a function on each value, row or column (slow on rows). | `df.apply(f, axis=1)` |
| ★ `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.testing.assert_series_equal` | A test check that two Series match, with a clear failure message. | `pd.testing.assert_series_equal(result, expected)` |

## Examples from the lecture

**Map with a dictionary and with a function** (`example_m02_l05_01.py`)

```python
import pandas as pd
skus = pd.Series(["SKU-001", "SKU-006",
                  "SKU-099"])
names = {"SKU-001": "House Blend",
         "SKU-006": "Espresso"}
# map(dict) looks each value up; unknown ones go missing.
print(skus.map(names).tolist())
# lambda x: expr is a one-line function with no name.
short = skus.map(lambda s: s.replace("SKU-", ""))
print(short.tolist())
```

Output:

```text
['House Blend', 'Espresso', nan]
['001', '006', '099']
```

**Apply over rows versus a vectorised column operation** (`example_m02_l05_02.py`)

```python
import pandas as pd
prices = [12.5, 18.0, 9.5]
lines = pd.DataFrame({"qty": [2, 1, 3],
                      "unit_price": prices})
def line_total(row):
    """Return qty times price for one row."""
    return row["qty"] * row["unit_price"]
# apply(f, axis=1) runs f on each row.
by_row = lines.apply(line_total, axis=1)
print(by_row.tolist())
by_column = lines["qty"] * lines["unit_price"]
print(by_column.tolist())
```

Output:

```text
[25.0, 18.0, 28.5]
[25.0, 18.0, 28.5]
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Map gives a missing value for an unknown key | `print(codes.map(names).tolist())` | `print(codes.map(names).fillna("unknown").tolist())` |
| Apply works on columns unless axis=1 | `total = lines.apply(line_total)` | `total = lines.apply(line_total, axis=1)` |

## What you write in this lecture

- `practice_m02_l05.py`: map a lookup; a vectorised total (`product_names`, `line_totals`)
- `test_m02_l05.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
