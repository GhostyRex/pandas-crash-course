# Module 01, Lecture 02: DataFrame anatomy

*Pandas in 10 Days · Day 1 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

A DataFrame is named columns that share one set of row labels.

## Key ideas

- `df["col"]` gives a Series; `df[["a", "b"]]` gives a DataFrame.
- `df.shape`, `df.columns`, `df.index` and `df.dtypes` describe a table.
- `len(df)` counts rows.
- A missing value shows as `NaN` and turns a whole-number column into floats.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| ★ `.shape` | Rows and columns, as a tuple. | `df.shape` |
| ★ `.dtypes` | The type of every column. | `df.dtypes` |
| ★ `.size` | The number of values. | `s.size` |
| ★ `.head()` | The first rows. | `df.head(3)` |
| ★ `.tail()` | The last rows. | `df.tail(3)` |
| ★ `.isna()` | True where a value is missing. | `df.isna().sum()` |
| ★ `.columns` | The column names. | `df.columns.tolist()` |
| ★ `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| ★ `.select_dtypes()` | Keep columns of some types. | `df.select_dtypes(include=["object", "string"])` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.tolist()` | A plain list. | `s.tolist()` |

## Examples from the lecture

**A DataFrame, its shape and its column types** (`example_m01_l02_01.py`)

```python
import pandas as pd
# A DataFrame from a dict: each key becomes a column.
orders = pd.DataFrame({"sku": ["SKU-001",
                               "SKU-002",
                               "SKU-001"],
                       "qty": [2, 1, 3],
                       "unit_price": [12.5, 18.0,
                                      12.5]})
print(orders)
# shape gives (rows, columns).
print(orders.shape)
# dtypes gives the type of each column.
print(orders.dtypes)
```

Output:

```text
sku  qty  unit_price
0  SKU-001    2        12.5
1  SKU-002    1        18.0
2  SKU-001    3        12.5
(3, 3)
sku               str
qty             int64
unit_price    float64
dtype: object
```

**One column versus a one-column table** (`example_m01_l02_02.py`)

```python
import pandas as pd
orders = pd.DataFrame({"sku": ["SKU-001",
                               "SKU-002"],
                       "qty": [2, 1]})
# type(x).__name__ gives the name of the type of x.
print(type(orders["sku"]).__name__,
      orders["sku"].shape)
# A list of names inside the brackets gives a table.
one = orders[["sku"]]
print("Two brackets:", type(one).__name__,
      one.shape)
```

Output:

```text
Series (2,)
Two brackets: DataFrame (2, 1)
```

**Rows, cells, head and tail** (`example_m01_l02_03.py`)

```python
import pandas as pd
orders = pd.DataFrame({"sku": ["A", "B", "C",
                               "D"],
                       "qty": [2, 1, 3, 5]})
# len() counts rows; .size counts every cell.
print(len(orders), orders.size)
# head(n) shows the first n rows; tail(n) the last n.
print(orders.head(2))
print(orders.tail(1))
```

Output:

```text
4 8
  sku  qty
0   A    2
1   B    1
  sku  qty
3   D    5
```

**Rows as dictionaries; a missing key becomes missing** (`example_m01_l02_04.py`)

```python
import pandas as pd
rows = [{"sku": "SKU-001", "qty": 2,
         "discount": "SPRING"},
        {"sku": "SKU-002", "qty": 1}]
print(pd.DataFrame(rows))
# isna() is True where a value is missing.
print(pd.DataFrame(rows)["discount"].isna().sum())
```

Output:

```text
sku  qty discount
0  SKU-001    2   SPRING
1  SKU-002    1      NaN
1
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Two names need a list: double brackets | `print(orders["sku", "qty"].shape)` | `print(orders[["sku", "qty"]].shape)` |
| Every column needs the same number of values | `prices = [12.0, 14.0]` | `prices = [12.0, 14.0, 35.0]` |

## What you write in this lecture

- `practice_m01_l02.py`: summarise any table (`describe_frame`)
- `test_m01_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
