# Module 06, Lecture 04: Reshaping long and wide

*Pandas in 10 Days · Day 6 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

`melt` makes a table long, `pivot` makes it wide.

## Key ideas

- `melt(id_vars="sku", var_name="month", value_name="units")`.
- Without `id_vars`, `melt` melts the ID column too.
- `pivot` refuses repeated pairs; `pivot_table` aggregates them.
- Long to wide and back should give the original table: test the round trip.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.melt()` | Wide to long. | `wide.melt(id_vars="sku", var_name="month", value_name="units")` |
| ★ `.pivot()` | Long to wide; refuses repeated pairs. | `long.pivot(index="sku", columns="month", values="units")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.columns` | The column names. | `df.columns.tolist()` |
| `.pivot_table()` | One key down, one across, aggregated values. | `df.pivot_table(index="month", columns="sku", values="revenue", aggfunc="sum", fill_value=0)` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.rename_axis()` | Name the index or columns axis. | `table.rename_axis("month")` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |

## Examples from the lecture

**Melt and pivot** (`example_m06_l04_01.py`)

```python
import pandas as pd
wide = pd.DataFrame({
    "sku": ["S1", "S2"],
    "Jan": [3, 1], "Feb": [4, 0],
})
# melt(id_vars, var_name, value_name) makes it long.
long = wide.melt(id_vars="sku", var_name="month",
                 value_name="units")
print(long)
# pivot(index, columns, values) makes it wide again.
back = long.pivot(index="sku", columns="month",
                  values="units")
print(back.columns.tolist())
```

Output:

```text
sku month  units
0  S1   Jan      3
1  S2   Jan      1
2  S1   Feb      4
3  S2   Feb      0
['Feb', 'Jan']
```

**Pivot refuses duplicates; pivot_table combines them** (`example_m06_l04_02.py`)

```python
import pandas as pd
long = pd.DataFrame({"sku": ["S1", "S1"],
                     "month": ["Jan", "Jan"],
                     "units": [3, 2]})
try:
    long.pivot(index="sku", columns="month",
               values="units")
except ValueError as error:
    print(error)
summed = long.pivot_table(
    index="sku", columns="month",
    values="units", aggfunc="sum")
print(summed)
```

Output:

```text
Index contains duplicate entries, cannot reshape
month  Jan
sku       
S1       5
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Pivot needs unique pairs; pivot_table aggregates | `table = long.pivot(`<br>`values="units")` | `table = long.pivot_table(`<br>`values="units", aggfunc="sum")` |
| Melt without id_vars melts the ID too | `long = wide.melt(var_name="month")` | `long = wide.melt(id_vars="sku", var_name="month")` |

## What you write in this lecture

- `practice_m06_l04.py`: long and wide, both ways (`to_long`, `to_wide`)
- `test_m06_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
