# Module 09, Lecture 04: Capstone stage 4: enrich the order lines

*Pandas in 10 Days · Day 9 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 4: attach product and customer details to every clean order line.

## Key ideas

- Move merged customers' orders to the surviving ID before joining.
- Both merges are left and `validate="m:1"`.
- Guests keep their lines with no country.
- Revenue and cost are added per line, rounded to cents.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.replace()` | Swap listed values; others stay unchanged. | `s.replace({"C9": "C2"})` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| `pd.errors.MergeError` | The error a merge raises when validate fails. | `pytest.raises(pd.errors.MergeError)` |

## Examples from the lecture

**Run stage 4** (`example_m09_l04_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from intake import load_all
from clean_orders import clean_orders
from clean_customers import clean_customers
from enrich import build_order_lines
raw = load_all()
products = raw["products"]
orders = clean_orders(raw["orders"], products)
customers = clean_customers(raw["customers"])
lines = build_order_lines(orders["clean"],
                          customers["clean"],
                          products,
                          customers["merged_ids"])
print(len(orders["clean"]), len(lines))
no_country = int(lines["country"].isna().sum())
total = round(lines["revenue"].sum(), 2)
print(no_country, total)
print(lines.columns.tolist()[-6:])
```

Output:

```text
397 397
19 15835.5
['category', 'unit_cost', 'country', 'signup_date', 'revenue', 'cost']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Move merged customers' orders before joining | `ids = lines["customer_id"]` | `ids = lines["customer_id"].replace(merged)` |

## What you write in this lecture

- `capstone/enrich.py`: capstone stage 4: enrich the order lines (`build_order_lines`)
- `capstone/test_enrich.py`: tests for stage 4 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
