# Module 09, Lecture 02: Capstone stage 2: clean the orders

*Pandas in 10 Days · Day 9 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 2: every order line ends up clean, rejected with a reason, or dropped as a resubmission.

## Key ideas

- Rules in priority order give one reason per rejected line.
- Resubmissions keep the earliest copy.
- Cast `qty` to `int64` only after rejecting bad values.
- Missing prices are flagged, then filled from the catalogue; clean + rejected + dropped = input.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `pd.NA` | pandas' missing marker for text and nullable types. | `pd.Series(pd.NA, index=s.index, dtype="string")` |
| `.index` | The row labels. | `s.index` |
| `.mask()` | Replace values where a condition is true. | `reason.mask(rule & reason.isna(), "qty<=0")` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.dtype` | The type of one Series. | `s.dtype` |
| `.all()` | True if every value is true. | `mask.all()` |

## Examples from the lecture

**Run stage 2 on the real orders** (`example_m09_l02_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from clean_orders import clean_orders
from intake import load_all
raw = load_all()
orders, products = raw["orders"], raw["products"]
result = clean_orders(orders, products)
clean = result["clean"]
rejected = result["rejected"]
dropped = result["duplicates_dropped"]
print(len(clean), len(rejected), dropped)
print(rejected["reason"].value_counts().to_dict())
flagged = int(clean["price_missing"].sum())
print(flagged, clean["unit_price"].isna().sum())
```

Output:

```text
397 10 12
{'qty<=0': 3, 'test_order': 3, 'unknown_sku': 2, 'qty>100': 1, 'qty_missing_or_invalid': 1}
25 0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Reject bad values before casting the type | `print(qty.astype("int64").tolist())` | `print(valid.astype("int64").tolist())` |

## What you write in this lecture

- `capstone/clean_orders.py`: capstone stage 2: clean the orders (`reject_reasons`, `clean_orders`)
- `capstone/test_clean_orders.py`: tests for stage 2 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
