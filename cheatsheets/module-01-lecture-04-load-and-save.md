# Module 01, Lecture 04: Load and save

*Pandas in 10 Days · Day 1 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`read_csv` guesses types, so tell it about IDs, dates and missing spellings.

## Key ideas

- `dtype={"order_id": "str"}` keeps leading zeros.
- `parse_dates=["order_ts"]` gives real timestamps.
- `na_values=[...]` lists every spelling of missing your source uses.
- Excel (`to_excel`/`read_excel`) and SQLite (`to_sql`/`read_sql`) round trips work the same way.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.to_excel()` | Write a sheet of an Excel file. | `df.to_excel(writer, sheet_name="Monthly")` |
| ★ `.equals()` | True if two objects hold exactly the same values and labels. | `a.equals(b)` |
| ★ `pd.read_excel` | Read a sheet of an Excel file. | `pd.read_excel(path, sheet_name="Monthly")` |
| ★ `.to_sql()` | Write a table to a SQL database. | `df.to_sql("orders", con, index=False)` |
| ★ `pd.read_sql` | Run a SQL query and get a DataFrame. | `pd.read_sql("SELECT * FROM orders", con)` |
| ★ `.max()` | The largest value. | `s.max()` |
| ★ `.all()` | True if every value is true. | `mask.all()` |
| ★ `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.head()` | The first rows. | `df.head(3)` |
| `.dtype` | The type of one Series. | `s.dtype` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.to_csv()` | Write a CSV file; index=False leaves out the row labels. | `df.to_csv(path, index=False)` |

## Examples from the lecture

**What read_csv guesses on its own** (`example_m01_l04_01.py`)

```python
import pandas as pd
path = "data/generated/orders.csv"
orders = pd.read_csv(path)
print(orders["order_id"].head(3).tolist())
print(orders["customer_id"].head(3).tolist())
print(orders["order_ts"].dtype)
```

Output:

```text
[1, 1, 2]
[8.0, 8.0, 15.0]
str
```

**Dtype, parse_dates and na_values** (`example_m01_l04_02.py`)

```python
import pandas as pd
ids = {"order_id": "str", "customer_id": "str"}
gaps = ["", "NA", "n/a", "null"]
# dtype= sets types, parse_dates= reads dates, na_values= gaps.
orders = pd.read_csv("data/generated/orders.csv",
                     dtype=ids,
                     parse_dates=["order_ts"],
                     na_values=gaps)
print(orders["order_id"].head(3).tolist())
print(orders["order_ts"].dtype)
print(orders["unit_price"].isna().sum())
```

Output:

```text
['000001', '000001', '000002']
datetime64[us]
26
```

**The byte order mark, and utf-8-sig** (`example_m01_l04_03.py`)

```python
import pandas as pd
path = "data/generated/customers.csv"
# open() reads a file; repr() shows hidden characters:
with open(path, encoding="utf-8") as f:
    print(repr(f.readline()[:12]))
ids = {"customer_id": "str"}
customers = pd.read_csv(path, dtype=ids,
                        encoding="utf-8-sig")
print(customers.columns[0])
```

Output:

```text
'\ufeffcustomer_id'
customer_id
```

**Excel and SQLite round trips** (`example_m01_l04_04.py`)

```python
# sqlite3 is a small database that comes with Python.
import sqlite3
from pathlib import Path
import pandas as pd
sales = pd.DataFrame({"sku": ["SKU-001",
                              "SKU-002"],
                      "qty": [2, 1]})
# to_excel() writes an Excel file; read_excel() reads one.
here = Path(__file__).parent
path = here / "example_sales.xlsx"
sales.to_excel(path, index=False)
# equals() is True when two tables match exactly.
print(pd.read_excel(path).equals(sales))
# connect(":memory:") opens a database kept in memory.
con = sqlite3.connect(":memory:")
# to_sql() writes a table into a database.
sales.to_sql("sales", con, index=False)
query = "SELECT sku, qty FROM sales WHERE qty > 1"
# read_sql() runs a query and returns a DataFrame.
print(pd.read_sql(query, con))
```

Output:

```text
True
       sku  qty
0  SKU-001    2
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| IDs read as numbers lose their leading zeros | `orders = pd.read_csv(path)` | `orders = pd.read_csv(path, dtype=ids)` |
| To_csv writes the row labels as an extra column | `sales.to_csv(path)` | `sales.to_csv(path, index=False)` |

## What you write in this lecture

- `practice_m01_l04.py`: load the orders properly; save and reload (`load_orders`, `round_trip_csv`)
- `test_m01_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
