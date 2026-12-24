# Module 03, Lecture 03: Duplicate submissions

*Pandas in 10 Days · Day 3 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Exact duplicates and repeated keys are different questions; keep the earliest submission.

## Key ideas

- `duplicated()` checks whole rows; `duplicated(["order_id", "sku"])` checks a key.
- `keep=False` marks every copy, `keep="first"` (default) keeps one.
- To keep the earliest: `sort_values("order_ts", kind="stable")`, drop duplicates, then `sort_index()`.
- Count what you dropped, so the totals still add up.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.copy()` | An independent copy. | `df.copy()` |
| `.index` | The row labels. | `s.index` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |

## Examples from the lecture

**Duplicated, keep and drop_duplicates** (`example_m03_l03_01.py`)

```python
import pandas as pd
times = ["2025-03-01 10:00:00",
         "2025-03-01 10:00:02",
         "2025-03-02 09:00:00"]
orders = pd.DataFrame({
    "order_id": ["ORD-1", "ORD-1", "ORD-2"],
    "sku": ["SKU-A", "SKU-A", "SKU-B"],
    "order_ts": pd.to_datetime(times),
})
print(orders.duplicated().sum())
key = ["order_id", "sku"]
# keep=False marks every row of a repeat, the first too.
repeats = orders.duplicated(key, keep=False)
print(repeats.tolist())
# drop_duplicates(subset) keeps the first row of each key.
print(len(orders.drop_duplicates(subset=key)))
```

Output:

```text
0
[True, True, False]
2
```

**Keep the earliest submission, in the original order** (`example_m03_l03_02.py`)

```python
import pandas as pd
times = ["2025-03-01 10:00:02",
         "2025-03-02 09:00:00",
         "2025-03-01 10:00:00"]
orders = pd.DataFrame({
    "order_id": ["ORD-1", "ORD-2", "ORD-1"],
    "sku": ["SKU-A", "SKU-B", "SKU-A"],
    "order_ts": pd.to_datetime(times),
})
by_time = orders.sort_values("order_ts",
                            kind="stable")
key = ["order_id", "sku"]
kept = by_time.drop_duplicates(key)
kept = kept.sort_index()
print(kept)
```

Output:

```text
order_id    sku            order_ts
1    ORD-2  SKU-B 2025-03-02 09:00:00
2    ORD-1  SKU-A 2025-03-01 10:00:00
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Keep=False removes every copy, including the original | `kept = subs.drop_duplicates(keep=False)` | `kept = subs.drop_duplicates(keep="first")` |
| The first row is not always the earliest |  | `subs = subs.sort_values("order_ts")` |

## What you write in this lecture

- `practice_m03_l03.py`: keep the earliest submission of each key (`drop_double_submits`)
- `test_m03_l03.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
