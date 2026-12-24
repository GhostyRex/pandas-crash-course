# Module 01, Lecture 03: Make the Cobalt exports

*Pandas in 10 Days · Day 1 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

You write `data/cobalt_data.py`, which makes the four messy Cobalt Coffee exports every later lecture uses.

## Key ideas

- A fixed seed (`np.random.default_rng(2025)`) makes the random data the same every run.
- `f"{n:05d}"` pads numbers with zeros: `00042`.
- `df.to_csv(path, index=False)` writes a table without the row labels.
- `to_csv` never creates folders: `folder.mkdir(parents=True, exist_ok=True)` first.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.to_csv()` | Write a CSV file; index=False leaves out the row labels. | `df.to_csv(path, index=False)` |
| ★ `pd.to_timedelta` | Turn numbers into durations. | `pd.to_timedelta(minutes, unit="min")` |
| ★ `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| ★ `.strftime()` | Format timestamps as text. | `s.dt.strftime("%d %B %Y")` |
| ★ `np.sort` | A sorted copy of an array. | `np.sort(seconds)` |
| ★ `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| ★ `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| ★ `np.repeat` | Repeat each value a number of times. | `np.repeat(ids, lines)` |
| ★ `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| ★ `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| ★ `.sample()` | Random rows; random_state makes it repeatable. | `df.sample(12, random_state=2025)` |
| ★ `pd.Timedelta` | One length of time. | `pd.Timedelta(days=3)` |
| ★ `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| ★ `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| ★ `.query()` | Keep rows matching a condition written as text. | `df.query("status == 'completed'")` |
| ★ `.clip()` | Limit values to a range. | `s.clip(lower=0)` |
| ★ `np.random.default_rng` | A seeded random generator: the same seed gives the same data. | `rng = np.random.default_rng(2025)` |
| ★ `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| ★ `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |

## Examples from the lecture

**Zero-padded labels and to_csv** (`example_m01_l03_01.py`)

```python
from pathlib import Path
import pandas as pd
# In an f-string, {n:03d} pads n with zeros to 3 digits.
print([f"SKU-{n:03d}" for n in range(1, 4)])
table = pd.DataFrame({"sku": ["SKU-001"],
                      "qty": [2]})
# Path(__file__).parent is the folder of this script.
here = Path(__file__).parent
# to_csv(path, index=False) writes the table, no row labels.
path = here / "example_table.csv"
table.to_csv(path, index=False)
# read_text() reads a whole file as one string.
print(path.read_text())
```

Output:

```text
['SKU-001', 'SKU-002', 'SKU-003']
sku,qty
SKU-001,2
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A plain number has no padding | `print(f"SKU-{n}")` | `print(f"SKU-{n:03d}")` |
| To_csv does not create folders |  | `folder.mkdir(exist_ok=True)` |

## What you write in this lecture

- `data/cobalt_data.py`: the seeded generator for the four Cobalt exports (`make_products`, `make_customers`, `make_orders`, `make_refunds`, `main`)
- `test_m01_l03.py`: tests for the generated files (3 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
