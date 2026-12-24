# Module 08, Lecture 02: Method chains and pipelines

*Pandas in 10 Days · Day 8 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Build pipelines from small named steps, each taking a table and returning a new one.

## Key ideas

- Wrap a method chain in brackets so it can span lines.
- `assign(vat=lambda d: d["revenue"] * 0.2)` sees columns made earlier in the same call.
- `df.pipe(step)` passes the table to a function.
- Every step must `return` its table.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.pipe()` | Pass the table to a function, in a chain. | `orders.pipe(drop_tests).pipe(add_revenue)` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.query()` | Keep rows matching a condition written as text. | `df.query("status == 'completed'")` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.head()` | The first rows. | `df.head(3)` |
| `.ne()` | True where not equal. | `df["status"].ne("TEST")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.idxmax()` | The label of the largest value. | `s.idxmax()` |
| `.size()` | Rows per group. | `df.groupby("status").size()` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.tolist()` | A plain list. | `s.tolist()` |

## Examples from the lecture

**A method chain** (`example_m08_l02_01.py`)

```python
import pandas as pd
def revenue(d):
    """Return qty times unit price, as numbers."""
    qty = pd.to_numeric(d["qty"], errors="coerce")
    price = pd.to_numeric(d["unit_price"],
                          errors="coerce")
    return qty * price
# A chain inside brackets can run over many lines.
summary = (
    pd.read_csv("data/generated/orders.csv")
    .query("status == 'completed'")
    # assign(name=f) calls f with the table at this step.
    .assign(revenue=revenue)
    .groupby("sku")["revenue"].sum()
    .sort_values(ascending=False)
)
print(summary.head(2).round(2).to_dict())
```

Output:

```text
{'SKU-004': 4932.0, 'SKU-008': 3675.0}
```

**Pipe through named steps** (`example_m08_l02_02.py`)

```python
import pandas as pd
def drop_tests(df):
    """Return df without the TEST orders."""
    return df[df["status"].ne("TEST")]
def add_revenue(df):
    """Return df with a revenue column."""
    qty = pd.to_numeric(df["qty"],
                        errors="coerce")
    price = pd.to_numeric(df["unit_price"],
                          errors="coerce")
    return df.assign(revenue=qty * price)
orders = pd.read_csv("data/generated/orders.csv")
# df.pipe(f) is f(df), so the steps read in order.
clean = orders.pipe(drop_tests).pipe(add_revenue)
print(len(orders), len(clean), "revenue" in clean)
```

Output:

```text
419 416 True
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Use a lambda to refer to a column made earlier in assign | `vat=sales["revenue"] * 0.2)` | `vat=lambda d: d["revenue"] * 0.2)` |
| Every pipeline step must return its table | `df = df[df["status"].ne("TEST")]` | `return df[df["status"].ne("TEST")]` |

## What you write in this lecture

- `practice_m08_l02.py`: three steps and a pipeline (`drop_tests`, `add_revenue`, `revenue_by_sku`, `run_pipeline`)
- `test_m08_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
