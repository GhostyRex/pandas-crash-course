# Module 09, Lecture 01: Capstone stage 1: intake and audit

*Pandas in 10 Days · Day 9 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 1: load the four Cobalt exports with explicit types and audit them.

## Key ideas

- `capstone/intake.py` finds the data folder from `Path(__file__)`, so it works from anywhere.
- Every ID column is read as `str`; only the till's missing tokens count as missing.
- `load_all` returns one dictionary of four tables.
- `audit` returns plain counts: rows, missing cells, repeated rows.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.dropna()` | Drop missing values or rows with them. | `s.dropna()` |
| `.str.len()` | The number of characters. | `s.str.len()` |
| `.str` | Text methods for every value. | `s.str.strip()` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.dtype` | The type of one Series. | `s.dtype` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |

## Examples from the lecture

**Run stage 1 on the real exports** (`example_m09_l01_01.py`)

```python
# sys.path.insert(0, folder) lets Python import from folder.
import sys
sys.path.insert(0, "capstone")
from intake import audit, load_all
raw = load_all()
for name, counts in audit(raw).items():
    print(name, counts)
```

Output:

```text
orders {'rows': 419, 'missing': 369, 'duplicates': 0}
customers {'rows': 40, 'missing': 1, 'duplicates': 0}
products {'rows': 8, 'missing': 0, 'duplicates': 0}
refunds {'rows': 17, 'missing': 0, 'duplicates': 0}
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Every ID column needs dtype str | `ids = {"order_id": "str"}` | `ids = {"order_id": "str", "customer_id": "str"}` |

## What you write in this lecture

- `capstone/intake.py`: capstone stage 1: load and audit (`load_all`, `audit`)
- `capstone/test_intake.py`: tests for stage 1 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
