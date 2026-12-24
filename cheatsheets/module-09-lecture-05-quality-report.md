# Module 09, Lecture 05: Capstone stage 5: the quality report

*Pandas in 10 Days · Day 9 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 5: six fixed quality counts on the raw orders, and the pipeline run end to end.

## Key ideas

- The six counts: duplicate_keys, null_required, bad_qty, bad_status, orphan_customers, unknown_skus.
- `all_clear` is true only when every count is zero.
- `all(counts)` asks the wrong question: use `not any(...)` or `count == 0`.
- `python -m pytest -q capstone` runs every stage's tests.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| `.any()` | True if any value is true; axis=1 checks each row. | `df.isna().any(axis=1)` |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |

## Examples from the lecture

**Every stage, end to end** (`example_m09_l05_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from intake import load_all
from clean_orders import clean_orders
from clean_customers import clean_customers
from enrich import build_order_lines
from quality import all_clear, quality_report
raw = load_all()
products = raw["products"]
orders = clean_orders(raw["orders"], products)
customers = clean_customers(raw["customers"])
lines = build_order_lines(orders["clean"],
                          customers["clean"],
                          products,
                          customers["merged_ids"])
report = quality_report(raw["orders"],
                        raw["customers"],
                        products)
print(report)
print(all_clear(report))
total = len(orders["clean"])
total += len(orders["rejected"])
total += orders["duplicates_dropped"]
print(total == len(raw["orders"]), len(lines))
```

Output:

```text
{'duplicate_keys': 24, 'null_required': 0, 'bad_qty': 5, 'bad_status': 3, 'orphan_customers': 0, 'unknown_skus': 2}
False
True 397
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| All of the counts is not the same as all counts zero | `print(all(report.values()))` | `print(not any(report.values()))` |

## What you write in this lecture

- `capstone/quality.py`: capstone stage 5: the quality report (`quality_report`, `all_clear`)
- `capstone/test_quality.py`: tests for stage 5 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
