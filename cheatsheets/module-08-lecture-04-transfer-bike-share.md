# Module 08, Lecture 04: Transfer: a bike-share export

*Pandas in 10 Days · Day 8 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Use the whole toolkit on a dataset you've never seen: a city bike-share export.

## Key ideas

- You write `data/bike_data.py` and run it.
- Load with `parse_dates`, clean impossible durations and missing ends, casefold labels.
- Merge station names, group by hour, pivot by rider and weekday.
- The same habits work on any data.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.gt()` | True where greater than. | `df["duration_min"].gt(0)` |
| ★ `.dt.hour` | The hour of the day. | `s.dt.hour` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| `pd.to_timedelta` | Turn numbers into durations. | `pd.to_timedelta(minutes, unit="min")` |
| `.strftime()` | Format timestamps as text. | `s.dt.strftime("%d %B %Y")` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `np.random.default_rng` | A seeded random generator: the same seed gives the same data. | `rng = np.random.default_rng(2025)` |
| `.to_csv()` | Write a CSV file; index=False leaves out the row labels. | `df.to_csv(path, index=False)` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `.shape` | Rows and columns, as a tuple. | `df.shape` |
| `.notna()` | True where a value is present. | `s.notna()` |
| `.str.casefold()` | A stronger lowercase, for comparing text. | `s.str.casefold()` |
| `.str` | Text methods for every value. | `s.str.strip()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` |
| `.idxmax()` | The label of the largest value. | `s.idxmax()` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.size()` | Rows per group. | `df.groupby("status").size()` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.day_name()` | The weekday's name. | `s.dt.day_name()` |
| `.pivot_table()` | One key down, one across, aggregated values. | `df.pivot_table(index="month", columns="sku", values="revenue", aggfunc="sum", fill_value=0)` |
| `.nunique()` | How many distinct values. | `df["order_id"].nunique()` |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.mean()` | The average. | `s.mean()` |
| `.str.strip()` | Remove spaces at both ends. | `s.str.strip()` |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` |
| `.head()` | The first rows. | `df.head(3)` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.index` | The row labels. | `s.index` |

## Examples from the lecture

**The same skills on new data** (`example_m08_l04_01.py`)

```python
import pandas as pd
DATA = "data/generated/"
trips = pd.read_csv(DATA + "bike_trips.csv",
                    parse_dates=["start_ts"])
gaps = int(trips["end_station"].isna().sum())
bad = int((trips["duration_min"] <= 0).sum())
print(trips.shape, gaps, bad)
valid = trips["duration_min"].gt(0)
docked = trips["end_station"].notna()
riders = trips["rider"].str.casefold()
clean = trips[valid & docked].assign(rider=riders)
print(len(clean))
print(clean["rider"].value_counts().to_dict())
stations = pd.read_csv(DATA + "bike_stations.csv")
# left_on= and right_on= name the key on each side.
named = clean.merge(
    stations, left_on="start_station",
    right_on="station_id", how="left",
    validate="m:1")
print(named["name"].value_counts().idxmax())
# .dt.hour is the hour of the day, 0 to 23.
hours = clean["start_ts"].dt.hour
print(clean.groupby(hours).size().idxmax())
# .str[:3] keeps the first three characters.
days = clean["start_ts"].dt.day_name().str[:3]
table = clean.pivot_table(
    index="rider", columns=days,
    values="trip_id", aggfunc="count")
print(table.shape)
```

Output:

```text
(600, 6) 2 3
595
{'casual': 301, 'member': 294}
Station Road
10
(2, 7)
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Casefold before you count labels | `print(riders.nunique())` | `print(riders.str.casefold().nunique())` |
| Parse dates before using .dt | `trips = pd.read_csv(src)` | `trips = pd.read_csv(src, parse_dates=["start_ts"])` |

## What you write in this lecture

- `data/bike_data.py`: a generator for the bike-share export (`make_stations`, `make_trips`, `main`)
- `practice_m08_l04.py`: clean trips; busiest stations (`clean_trips`, `busiest_stations`)
- `test_m08_l04.py`: tests for the practice file (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
