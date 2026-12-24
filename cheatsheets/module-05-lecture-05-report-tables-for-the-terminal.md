# Module 05, Lecture 05: Report tables for the terminal

*Pandas in 10 Days · Day 5 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Make tables readable: round, format money, and print every row.

## Key ideas

- `df.to_string(float_format=lambda v: f"{v:,.2f}")` never cuts rows.
- `f"EUR {value:,.2f}"` adds thousands separators and two decimals.
- A format code formats one number, not a Series.
- `pd.option_context(...)` changes a display setting inside a `with` block only.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.to_string()` | The whole table as text, nothing cut. | `df.to_string(float_format=lambda v: f"{v:,.2f}")` |
| ★ `pd.option_context` | Change a display setting inside a with block only. | `with pd.option_context("display.max_rows", 6): ...` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |

## Examples from the lecture

**Round, to_string with float_format, and f-string money** (`example_m05_l05_01.py`)

```python
import pandas as pd
monthly = pd.DataFrame(
    {"revenue": [1187.0, 1357.333333],
     "refunds": [0.0, 43.0]},
    index=["2025-01", "2025-02"],
)
print(monthly.round(2))
def money(v):
    """Format v as money, like 1,234.50."""
    # {v:,.2f} adds thousands commas and two decimals.
    return f"{v:,.2f}"
# to_string(float_format=f) formats every decimal with f.
print(monthly.to_string(float_format=money))
total = monthly["revenue"].sum()
print(f"Total: EUR {total:,.2f}")
```

Output:

```text
revenue  refunds
2025-01  1187.00      0.0
2025-02  1357.33     43.0
         revenue  refunds
2025-01 1,187.00     0.00
2025-02 1,357.33    43.00
Total: EUR 2,544.33
```

**Option_context and to_string** (`example_m05_l05_02.py`)

```python
import pandas as pd
long = pd.Series(range(100))
# option_context(name, value) changes a setting in the block:
with pd.option_context("display.max_rows", 6):
    print(long)
print(len(long.to_string().splitlines()))
```

Output:

```text
0      0
1      1
2      2
      ..
97    97
98    98
99    99
Length: 100, dtype: int64
100
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A format code formats one number, not a Series | `print(f"{prices:.2f}")` | `print(prices.round(2).tolist())` |
| The comma in a format adds thousands separators | `print(f"EUR {total:.2f}")` | `print(f"EUR {total:,.2f}")` |

## What you write in this lecture

- `practice_m05_l05.py`: format money; format a table (`money`, `euros`, `money_table`)
- `test_m05_l05.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
