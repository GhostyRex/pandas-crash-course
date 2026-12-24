# Module 01, Lecture 05: First look and audit

*Pandas in 10 Days · Day 1 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Before cleaning, count what's there: shape, gaps, duplicates, value counts and summary statistics.

## Key ideas

- `df.isna().sum()` counts gaps per column.
- `df.duplicated().sum()` counts exact repeats; `df.duplicated(["order_id", "sku"])` counts repeated keys.
- `value_counts(dropna=False)` includes missing values in the count.
- `nunique()` skips missing values.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| ★ `.describe()` | Summary statistics. | `df["qty"].describe()` |
| ★ `pd.NA` | pandas' missing marker for text and nullable types. | `pd.Series(pd.NA, index=s.index, dtype="string")` |
| ★ `.nunique()` | How many distinct values. | `df["order_id"].nunique()` |
| ★ `.copy()` | An independent copy. | `df.copy()` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.shape` | Rows and columns, as a tuple. | `df.shape` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |

## Examples from the lecture

**Size and missing values per column** (`example_m01_l05_01.py`)

```python
import pandas as pd
ids = {"order_id": "str", "customer_id": "str"}
orders = pd.read_csv("data/generated/orders.csv",
                     dtype=ids,
                     parse_dates=["order_ts"])
print(orders.shape)
# df.isna().sum() counts the gaps in each column.
print(orders.isna().sum())
```

Output:

```text
(419, 8)
order_id           0
customer_id       20
order_ts           0
sku                0
qty                0
unit_price        26
status             0
discount_code    323
dtype: int64
```

**Exact duplicates versus repeated keys** (`example_m01_l05_02.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
ids = {"order_id": "str"}
orders = pd.read_csv(path, dtype=ids)
# df.duplicated() marks a row that repeats an earlier one.
print(orders.duplicated().sum())
# duplicated(cols) compares only those columns.
key = ["order_id", "sku"]
print(orders.duplicated(key).sum())
```

Output:

```text
0
12
```

**Value_counts and describe** (`example_m01_l05_03.py`)

```python
import pandas as pd
orders = pd.read_csv("data/generated/orders.csv")
# value_counts() counts each distinct value, biggest first.
print(orders["status"].value_counts())
# describe() gives count, mean, spread and quartiles.
prices = orders["unit_price"]
print(prices.describe().round(2))
```

Output:

```text
cancelled     29
TEST           3
Name: count, dtype: int64
count    393.00
mean      16.06
std        7.10
min        9.50
25%       12.50
50%       14.00
75%       16.50
max       35.00
Name: unit_price, dtype: float64
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| An empty string is not missing | `print(countries.isna().sum())` | `print(countries.replace("", pd.NA).isna().sum())` |
| Nunique skips missing values by default | `print(codes.nunique())` | `print(codes.nunique(dropna=False))` |

## What you write in this lecture

- `practice_m01_l05.py`: audit any table without changing it (`audit`)
- `test_m01_l05.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
