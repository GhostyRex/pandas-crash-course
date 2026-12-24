# Module 09, Lecture 03: Capstone stage 3: clean the customers

*Pandas in 10 Days · Day 9 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 3: tidy emails, countries and signup dates, and merge customers who share an email.

## Key ideas

- Emails are stripped, lowercased and must contain `@`.
- Countries are mapped; signup dates are parsed from three formats.
- Sort by signup date before `drop_duplicates`, so the earliest customer survives.
- `merged_ids` maps each duplicate to its survivor.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `pd.NaT` | Not a time: the missing marker for timestamps. | `pd.Series(pd.NaT, index=s.index)` |
| `.index` | The row labels. | `s.index` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `.str.strip()` | Remove spaces at both ends. | `s.str.strip()` |
| `.str` | Text methods for every value. | `s.str.strip()` |
| `.str.lower()` | Lowercase. | `s.str.lower()` |
| `.str.contains()` | True where the text contains a pattern. | `s.str.contains("@", na=False)` |
| `.where()` | Keep values where a condition is true; others become missing. | `s.where(s.str.contains("@", na=False))` |
| `.str.casefold()` | A stronger lowercase, for comparing text. | `s.str.casefold()` |
| `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` |

## Examples from the lecture

**Run stage 3 on the real customers** (`example_m09_l03_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from clean_customers import clean_customers
from intake import load_all
result = clean_customers(load_all()["customers"])
clean = result["clean"]
print(len(clean), result["merged_ids"])
print(clean["country"].value_counts().to_dict())
no_email = int(clean["email"].isna().sum())
no_date = int(clean["signup_date"].isna().sum())
print(no_email, no_date)
```

Output:

```text
39 {'00021': '00005'}
{'United Kingdom': 16, 'France': 12, 'Germany': 11}
2 1
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Sort before drop_duplicates to choose the survivor | `print(kept["customer_id"].tolist())` | `df = df.sort_values("signup_date")`<br>`print(kept["customer_id"].tolist())  # ['C2']` |

## What you write in this lecture

- `capstone/clean_customers.py`: capstone stage 3: clean the customers (`parse_mixed_dates`, `clean_customers`)
- `capstone/test_clean_customers.py`: tests for stage 3 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
