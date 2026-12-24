# Module 03, Lecture 01: Missing data

*Pandas in 10 Days · Day 3 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Find every kind of gap, flag it from the original column, and fill only from a trusted source.

## Key ideas

- `isna()` finds `NaN`, `None` and `NaT`.
- `fillna` and `dropna` return new data.
- Make the flag before filling: afterwards there is nothing left to flag.
- A gap is not a zero: fill a price from the catalogue, not with 0.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.dropna()` | Drop missing values or rows with them. | `s.dropna()` |
| ★ `.ffill()` | Fill gaps with the last value before them. | `s.ffill()` |
| `pd.NA` | pandas' missing marker for text and nullable types. | `pd.Series(pd.NA, index=s.index, dtype="string")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.mean()` | The average. | `s.mean()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.copy()` | An independent copy. | `df.copy()` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |

## Examples from the lecture

**Kinds of missing; fillna and dropna** (`example_m03_l01_01.py`)

```python
import pandas as pd
# float("nan"), None and pd.NA all mean missing.
gaps = [float("nan"), None, pd.NA]
prices = pd.Series([10.0] + gaps, dtype="object")
print(prices.isna().tolist())
print(prices.fillna(0).tolist())
# dropna() removes the missing values.
print(len(prices.dropna()))
```

Output:

```text
[False, True, True, True]
[10.0, 0, 0, 0]
1
```

**Ffill and dropna with a subset** (`example_m03_l01_02.py`)

```python
import pandas as pd
readings = pd.Series([21.0, None, None, 23.0])
# ffill() fills a gap with the last value before it.
print(readings.ffill().tolist())
lines = pd.DataFrame({
    "sku": ["SKU-1", None],
    "discount_code": [None, "SPRING"],
})
# dropna(subset=cols) looks only at those columns.
print(len(lines.dropna(subset=["sku"])))
```

Output:

```text
[21.0, 21.0, 21.0, 23.0]
1
```

**Flag, then fill from the catalogue** (`example_m03_l01_03.py`)

```python
import pandas as pd
orders = pd.read_csv("data/generated/orders.csv")
path = "data/generated/products.csv"
products = pd.read_csv(path)
catalog = products.set_index("sku")["list_price"]
# df[new_col] = values adds a column to df.
prices = orders["unit_price"]
orders["price_missing"] = prices.isna()
# fillna(series) fills each gap from the same row label.
list_prices = orders["sku"].map(catalog)
filled = prices.fillna(list_prices)
orders["unit_price"] = filled
print(orders["price_missing"].sum())
print(orders["unit_price"].isna().sum())
```

Output:

```text
26
0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A flag must come from the original column | `print(filled.isna().sum())` | `print(prices.isna().sum())` |
| A zero is a price, not a gap | `print(prices.fillna(0).mean())` | `print(prices.mean())` |

## What you write in this lecture

- `practice_m03_l01.py`: flag the gaps; fill them from the catalogue (`flag_missing_prices`, `fill_price_from_catalog`)
- `test_m03_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
