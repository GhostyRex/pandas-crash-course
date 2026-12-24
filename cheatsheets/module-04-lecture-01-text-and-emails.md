# Module 04, Lecture 01: Text and email fields

*Pandas in 10 Days · Day 4 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Text methods live under `.str` and work on every value at once.

## Key ideas

- `s.str.strip().str.lower()` tidies text; missing values stay missing.
- `str.contains`, `str.startswith` and `str.len` test text.
- `str.extract(r"@(.+)$")` pulls out a part; `str.split("@", expand=True)` gives columns.
- `str.replace` treats the pattern as plain text unless `regex=True`.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.str.lower()` | Lowercase. | `s.str.lower()` |
| ★ `.str.strip()` | Remove spaces at both ends. | `s.str.strip()` |
| ★ `.str.contains()` | True where the text contains a pattern. | `s.str.contains("@", na=False)` |
| ★ `.str.extract()` | Pull out the part a regex group captures. | `s.str.extract(r"@(.+)$")[0]` |
| ★ `.str.split()` | Split text; expand=True gives columns. | `s.str.split("@", expand=True)` |
| ★ `.str.startswith()` | True where the text starts with something. | `s.str.startswith("ada")` |
| ★ `.str.len()` | The number of characters. | `s.str.len()` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.str` | Text methods for every value. | `s.str.strip()` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.shape` | Rows and columns, as a tuple. | `df.shape` |
| `.index` | The row labels. | `s.index` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.where()` | Keep values where a condition is true; others become missing. | `s.where(s.str.contains("@", na=False))` |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| `.name` | A Series' name. | `s.name` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |

## Examples from the lecture

**Str.strip, str.lower and str.contains** (`example_m04_l01_01.py`)

```python
import pandas as pd
emails = pd.Series([" Ada@Example.com ", None,
                    "bob.example.com"])
# .str.strip() removes outer spaces; .str.lower() lowercases.
tidy = emails.str.strip().str.lower()
print(tidy.tolist())
# .str.contains(text) is True where the text appears.
print(tidy.str.contains("@").tolist())
```

Output:

```text
['ada@example.com', nan, 'bob.example.com']
[True, False, False]
```

**Extract, split, startswith, len and replace** (`example_m04_l01_02.py`)

```python
import pandas as pd
emails = pd.Series(["ada@example.com",
                    "ben@coffee.org"])
# r"@(.+)$" captures everything after the @ to the end.
parts = emails.str.extract(r"@(.+)$")
print(parts[0].tolist())
# .str.split(sep, expand=True) gives one column per piece.
print(emails.str.split("@", expand=True).shape)
# .str.startswith(text) checks the start; .str.len() counts.
print(emails.str.startswith("ada").tolist())
print(emails.str.len().tolist())
dots = pd.Series(["a.b"])
print(dots.str.replace(".", "-").tolist())
# regex=True reads the pattern as a regular expression.
gaps = pd.Series(["a   b"])
one = gaps.str.replace(r"\s+", " ", regex=True)
print(one.tolist())  # ['a b']
```

Output:

```text
['example.com', 'coffee.org']
(2, 2)
[True, False]
[15, 14]
['a-b']
['a b']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Text methods live under .str | `print(names.lower().tolist())` | `print(names.str.lower().tolist())` |
| Replace treats the pattern as plain text unless regex=True | `one = notes.str.replace(r"\s+", " ")` | `one = notes.str.replace(r"\s+", " ", regex=True)` |

## What you write in this lecture

- `practice_m04_l01.py`: tidy emails; their domains (`clean_emails`, `extract_domain`)
- `test_m04_l01.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
