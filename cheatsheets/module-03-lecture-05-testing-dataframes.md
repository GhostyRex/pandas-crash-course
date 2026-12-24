# Module 03, Lecture 05: Testing DataFrames

*Pandas in 10 Days · Day 3 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Test whole tables with `pd.testing.assert_frame_equal`, fixtures and parametrize.

## Key ideas

- `assert_frame_equal` checks values, labels, column order and dtypes.
- `check_like=True` ignores the order of rows and columns.
- A `@pytest.fixture` builds test data once for many tests.
- `@pytest.mark.parametrize` runs one test with several inputs.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.ne()` | True where not equal. | `df["status"].ne("TEST")` |
| ★ `.empty` | True if there are no rows. | `df.empty` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `pd.Timedelta` | One length of time. | `pd.Timedelta(days=3)` |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` |
| `.copy()` | An independent copy. | `df.copy()` |

## Examples from the lecture

**Assert_frame_equal and check_dtype** (`example_m03_l05_01.py`)

```python
import pandas as pd
left = pd.DataFrame({"qty": [1, 2]})
right = pd.DataFrame({"qty": [1.0, 2.0]})
# try/except catches an error so the script goes on:
try:
    pd.testing.assert_frame_equal(left, right)
except AssertionError as error:
    # splitlines() splits text into its lines.
    print(str(error).splitlines()[0])
# check_dtype=False compares the values, not the types.
pd.testing.assert_frame_equal(left, right,
                              check_dtype=False)
print("equal values")
```

Output:

```text
Attributes of DataFrame.iloc[:, 0] (column name="qty") are different
equal values
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Assert_frame_equal checks column order unless check_like=True | `assert_frame_equal(a, b)` | `assert_frame_equal(a, b, check_like=True)` |

## What you write in this lecture

- `practice_m03_l05.py`: today's cleaning in one function (`clean_lines`)
- `test_m03_l05.py`: a fixture and parametrize (`good_line`, `test_good_line_survives`, `test_bad_line_is_removed`, `test_resubmission_is_dropped`)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
