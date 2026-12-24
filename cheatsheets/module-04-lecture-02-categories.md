# Module 04, Lecture 02: Standardising categories

*Pandas in 10 Days · Day 4 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Decide the approved labels, tidy the text, then map every known spelling to one label.

## Key ideas

- `s.str.strip().str.casefold().map(mapping)`.
- `map` makes unknown values missing; `replace` leaves them unchanged.
- Report unmapped values instead of guessing.
- `pd.Categorical(..., ordered=True)` sorts in business order, not alphabetical.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.str.casefold()` | A stronger lowercase, for comparing text. | `s.str.casefold()` |
| ★ `pd.Categorical` | Values from a fixed list of labels, optionally ordered. | `pd.Categorical(s, categories=["small", "large"], ordered=True)` |
| ★ `.unique()` | The distinct values. | `s.unique()` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.str.strip()` | Remove spaces at both ends. | `s.str.strip()` |
| `.str` | Text methods for every value. | `s.str.strip()` |
| `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.name` | A Series' name. | `s.name` |

## Examples from the lecture

**Map every spelling to one approved label** (`example_m04_l02_01.py`)

```python
import pandas as pd
path = "data/generated/customers.csv"
customers = pd.read_csv(path, dtype="str")
# s.to_dict() gives {label: value} for a Series.
counts = customers["country"].value_counts()
print(counts.to_dict())
UK, DE, FR = "United Kingdom", "Germany", "France"
mapping = {"united kingdom": UK, "uk": UK,
           "gb": UK, "germany": DE, "de": DE,
           "france": FR, "fr": FR}
# .str.casefold() is a stronger lower(), made for comparing.
tidy = customers["country"].str.strip()
tidy = tidy.str.casefold().map(mapping)
print(tidy.value_counts(dropna=False).to_dict())
```

Output:

```text
{'FR': 8, 'gb': 8, 'Germany': 6, 'DE': 5, 'UK': 5, 'France': 4, 'United Kingdom': 4}
{'United Kingdom': 17, 'France': 12, 'Germany': 11}
```

**Ordered categories and value_counts(normalize=True)** (`example_m04_l02_02.py`)

```python
import pandas as pd
sizes = pd.Series(["large", "small", "medium",
                   "small"])
order = ["small", "medium", "large"]
# pd.Categorical(values, categories, ordered=True): ranked labels.
ordered = pd.Categorical(sizes, categories=order,
                         ordered=True)
print(pd.Series(ordered).sort_values().tolist())
# value_counts(normalize=True) gives shares, not counts.
shares = sizes.value_counts(normalize=True)
print(shares.to_dict())
```

Output:

```text
['small', 'small', 'medium', 'large']
{'small': 0.5, 'large': 0.25, 'medium': 0.25}
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| UK is not uk until you casefold it | `names = countries.map(mapping)` | `names = countries.str.casefold().map(mapping)` |
| Replace keeps unknown values; map makes them missing | `names = countries.replace(mapping)` | `names = countries.map(mapping)` |

## What you write in this lecture

- `practice_m04_l02.py`: normalise countries; report the ones we can't (`normalise_country`, `unmapped_values`)
- `test_m04_l02.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
