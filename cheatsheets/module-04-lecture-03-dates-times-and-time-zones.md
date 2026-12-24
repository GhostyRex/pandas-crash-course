# Module 04, Lecture 03: Dates, times and time zones

*Pandas in 10 Days · Day 4 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Tell `to_datetime` the format; slash dates are read month first otherwise.

## Key ideas

- `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")`; count the `NaT`s.
- Several known formats: try each in turn and `fillna` only the gaps.
- Date parts live under `.dt`; durations need `.dt.days`.
- `tz_localize` names a naive time's zone; `tz_convert` shows it on another clock.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.dt` | Date parts for every timestamp. | `s.dt.month` |
| ★ `pd.NaT` | Not a time: the missing marker for timestamps. | `pd.Series(pd.NaT, index=s.index)` |
| ★ `.dt.date` | The date without the time. | `s.dt.date` |
| ★ `.day_name()` | The weekday's name. | `s.dt.day_name()` |
| ★ `.dt.month` | The month number. | `s.dt.month` |
| ★ `.dt.days` | Whole days in a duration. | `(asof - signup).dt.days` |
| ★ `.tz_localize()` | Say which time zone naive times are in. | `s.dt.tz_localize("Europe/London")` |
| ★ `.tz_convert()` | Show times on another clock. | `s.dt.tz_convert("Europe/Berlin")` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.strftime()` | Format timestamps as text. | `s.dt.strftime("%d %B %Y")` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.index` | The row labels. | `s.index` |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` |
| `.head()` | The first rows. | `df.head(3)` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` |
| `.all()` | True if every value is true. | `mask.all()` |
| `.dtype` | The type of one Series. | `s.dtype` |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` |

## Examples from the lecture

**Explicit formats, and errors='coerce'** (`example_m04_l03_01.py`)

```python
import pandas as pd
dates = pd.Series(["03/04/2025"])
parsed = pd.to_datetime(dates)
# s.dt gives date methods, the way s.str gives text ones.
print(parsed.dt.strftime("%d %B %Y").tolist())
mixed = pd.Series(["03/04/2025", "2025-04-03",
                   "soon"])
fmt = "%d/%m/%Y"
# format= gives the exact layout; errors="coerce" gives NaT.
day_first = pd.to_datetime(mixed, format=fmt,
                           errors="coerce")
print(day_first.tolist())
```

Output:

```text
['04 March 2025']
[Timestamp('2025-04-03 00:00:00'), NaT, NaT]
```

**Parse several known formats** (`example_m04_l03_02.py`)

```python
import pandas as pd
path = "data/generated/customers.csv"
customers = pd.read_csv(path, dtype="str")
raw = customers["signup_date"]
# pd.NaT is the missing value for dates.
parsed = pd.Series(pd.NaT, index=raw.index,
                   dtype="datetime64[us]")
for fmt in ["%Y-%m-%d", "%d/%m/%Y", "%d %B %Y"]:
    found = pd.to_datetime(raw, format=fmt,
                           errors="coerce")
    parsed = parsed.fillna(found)
print(raw.head(3).tolist())
# .dt.date gives the date part of each timestamp.
print(parsed.head(3).dt.date.tolist())
print(parsed.isna().sum())
```

Output:

```text
['2024-04-06', '25/05/2024', '10 April 2024']
[datetime.date(2024, 4, 6), datetime.date(2024, 5, 25), datetime.date(2024, 4, 10)]
1
```

**The .dt accessor, durations and time zones** (`example_m04_l03_03.py`)

```python
import pandas as pd
times = pd.Series(["2025-03-01 09:30",
                   "2025-03-03 18:00"])
ts = pd.to_datetime(times)
# .dt.day_name() and .dt.month give weekday and month.
print(ts.dt.day_name().tolist())
print(ts.dt.month.tolist())
# Date minus date gives a duration; .dt.days counts days.
end = pd.Timestamp("2025-12-31")
print((end - ts).dt.days.tolist())
# tz_localize(zone) says which clock; tz_convert moves it.
london = ts.dt.tz_localize("Europe/London")
berlin = london.dt.tz_convert("Europe/Berlin")
print(berlin.dt.strftime("%H:%M").tolist())
```

Output:

```text
['Saturday', 'Monday']
[3, 3]
[304, 302]
['10:30', '19:00']
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Without a format, slash dates are read month first | `when = pd.to_datetime(delivery)` | `when = pd.to_datetime(delivery, format="%d/%m/%Y")` |
| A Series of durations needs .dt.days | `print((end - signup).days.tolist())` | `print((end - signup).dt.days.tolist())` |

## What you write in this lecture

- `practice_m04_l03.py`: parse three formats; tenure in days (`parse_mixed_dates`, `tenure_days`)
- `test_m04_l03.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
