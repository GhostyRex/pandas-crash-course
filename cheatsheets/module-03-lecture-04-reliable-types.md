# Module 03, Lecture 04: Reliable types

*Pandas in 10 Days · Day 3 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Give each column the type that says what it means, and count every value a conversion breaks.

## Key ideas

- `Int64` (capital I) holds whole numbers with gaps; `int64` can't.
- `str` for text IDs, `category` for a few repeated labels, `to_datetime` for dates.
- Count coercions: `(converted.isna() & raw.notna()).sum()`.
- `astype` returns a new object: keep it.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.str.zfill()` | Pad with leading zeros. | `s.str.zfill(5)` |
| ★ `.str` | Text methods for every value. | `s.str.strip()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.dtypes` | The type of every column. | `df.dtypes` |
| `.dtype` | The type of one Series. | `s.dtype` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |

## Examples from the lecture

**Count what coercion turned into gaps** (`example_m03_l04_01.py`)

```python
import pandas as pd
raw = pd.Series(["2", "two", None, "1000"])
numbers = pd.to_numeric(raw, errors="coerce")
print(numbers.tolist())
lost = numbers.isna() & raw.notna()
print(int(lost.sum()))
```

Output:

```text
[2.0, nan, nan, 1000.0]
1
```

**Astype with nullable Int64, string, category and datetime** (`example_m03_l04_02.py`)

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": ["000001", "000002"],
    "qty": ["2", None],
    "status": ["completed", "cancelled"],
    "order_ts": ["2025-03-01 10:00",
                 "2025-03-02 11:30"],
})
# astype({col: type}) changes the type of those columns.
# "category" suits a few labels that repeat.
typed = orders.astype({"order_id": "string",
                       "status": "category"})
# "Int64" is a whole-number type that allows gaps.
qty = pd.to_numeric(typed["qty"])
typed["qty"] = qty.astype("Int64")
ts = typed["order_ts"]
typed["order_ts"] = pd.to_datetime(ts)
print(typed.dtypes)
print(typed["qty"].tolist())
```

Output:

```text
order_id            string
qty                  Int64
status            category
order_ts    datetime64[us]
dtype: object
[2, <NA>]
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Plain int64 can't hold a missing value | `print(qty.astype("int64").tolist())` | `print(qty.astype("Int64").tolist())` |
| A value that was already missing isn't a coercion | `print(int(numbers.isna().sum()))` | `print(int((numbers.isna() & raw.notna()).sum()))` |

## What you write in this lecture

- `practice_m03_l04.py`: fix every column's type; count coercions (`fix_types`, `count_coerced`)
- `test_m03_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
