# Module 03, Lecture 02: Invalid values and quarantine

*Pandas in 10 Days · Day 3 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

An invalid value is present but wrong; quarantine the whole row with one reason.

## Key ideas

- `pd.to_numeric(s, errors="coerce")` turns unreadable text into gaps you can count.
- Check rules in priority order; the first rule that applies wins.
- `reason.mask(rule & reason.isna(), name)` never overwrites an earlier reason.
- Rejected rows are kept, with their reason, not deleted.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| ★ `.mask()` | Replace values where a condition is true. | `reason.mask(rule & reason.isna(), "qty<=0")` |
| ★ `.notna()` | True where a value is present. | `s.notna()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.NA` | pandas' missing marker for text and nullable types. | `pd.Series(pd.NA, index=s.index, dtype="string")` |
| `.index` | The row labels. | `s.index` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |

## Examples from the lecture

**To_numeric with errors='coerce'** (`example_m03_l02_01.py`)

```python
import pandas as pd
qty = pd.Series(["2", "two", "-1", "150"])
# pd.to_numeric(s, errors="coerce"): non-numbers go missing.
numbers = pd.to_numeric(qty, errors="coerce")
print(numbers.tolist())
print((~numbers.between(1, 100)).tolist())
```

Output:

```text
[2.0, nan, -1.0, 150.0]
[False, True, True, True]
```

**One reason per row, in priority order** (`example_m03_l02_02.py`)

```python
import pandas as pd
orders = pd.DataFrame({
    "status": ["completed", "TEST", "completed",
               "completed"],
    "qty": ["2", "0", "two", "150"],
})
qty = pd.to_numeric(orders["qty"],
                    errors="coerce")
# One empty text value per row, with the same labels.
reason = pd.Series(pd.NA, index=orders.index,
                   dtype="string")
test = orders["status"].eq("TEST")
missing = qty.isna()
rules = [("test_order", test),
         ("qty_missing_or_invalid", missing),
         ("qty<=0", qty <= 0),
         ("qty>100", qty > 100)]
# s.mask(cond, value) puts value where cond is True:
for name, rule in rules:
    free = reason.isna()
    reason = reason.mask(rule & free, name)
print(reason.tolist())
```

Output:

```text
[<NA>, 'test_order', 'qty_missing_or_invalid', 'qty>100']
```

**The rules on the real orders** (`example_m03_l02_03.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path, dtype={"qty": "str"})
qty = pd.to_numeric(orders["qty"],
                    errors="coerce")
reason = pd.Series(pd.NA, index=orders.index,
                   dtype="string")
test = orders["status"].eq("TEST")
missing = qty.isna()
rules = [("test_order", test),
         ("qty_missing_or_invalid", missing),
         ("qty<=0", qty <= 0),
         ("qty>100", qty > 100)]
for name, rule in rules:
    free = reason.isna()
    reason = reason.mask(rule & free, name)
print(reason.value_counts())
```

Output:

```text
qty<=0                    3
test_order                3
qty>100                   1
qty_missing_or_invalid    1
Name: count, dtype: Int64
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Text can't be compared with a number | `small = qty <= 0` | `small = pd.to_numeric(qty) <= 0` |
| A later rule overwrote an earlier reason | `zero = orders["qty"] <= 0` | `zero = (orders["qty"] <= 0) & reason.isna()` |

## What you write in this lecture

- `practice_m03_l02.py`: reasons in priority order; valid and quarantined rows (`reject_reasons`, `split_valid`)
- `test_m03_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
