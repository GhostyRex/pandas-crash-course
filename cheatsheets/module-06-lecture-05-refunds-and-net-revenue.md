# Module 06, Lecture 05: Refunds and net revenue

*Pandas in 10 Days · Day 6 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Combine sales and refunds into one monthly table with every month present.

## Key ideas

- Check refunds against real orders; report orphans, don't subtract them.
- `pd.period_range(...)` lists every month; `reindex(months, fill_value=0.0)` fills quiet ones.
- An inner join keeps only months with refunds: use left.
- Net is revenue minus traceable refunds, per month.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `pd.PeriodIndex` | An index of periods such as months. | `pd.PeriodIndex(["2025-01"], freq="M")` |
| ★ `pd.period_range` | Every period, such as every month, between two points. | `pd.period_range("2025-01", "2025-12", freq="M")` |
| ★ `.to_frame()` | A one-column DataFrame from a Series. | `s.to_frame()` |
| ★ `.join()` | Join on the index. | `revenue.to_frame().join(refunds, how="left")` |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` |
| `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.rename_axis()` | Name the index or columns axis. | `table.rename_axis("month")` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |

## Examples from the lecture

**Check that refunds point to real orders** (`example_m06_l05_01.py`)

```python
import pandas as pd
DATA = "data/generated/"
ids = {"order_id": "str"}
orders = pd.read_csv(DATA + "orders.csv",
                     dtype=ids)
refunds = pd.read_csv(DATA + "refunds.csv",
                      dtype=ids,
                      parse_dates=["refund_ts"])
known = orders[["order_id"]].drop_duplicates()
found = refunds.merge(known, on="order_id",
                      how="left", indicator=True)
print(found["_merge"].value_counts().to_dict())
alone = found["_merge"].eq("left_only")
print(found.loc[alone, "order_id"].tolist())
```

Output:

```text
{'both': 15, 'left_only': 2, 'right_only': 0}
['999901', '999902']
```

**Every month present, with reindex** (`example_m06_l05_02.py`)

```python
import pandas as pd
# pd.PeriodIndex(texts, freq="M") is a row of months.
jan_mar = pd.PeriodIndex(["2025-01", "2025-03"],
                         freq="M")
revenue = pd.Series([100.0, 120.0], index=jan_mar)
march = pd.PeriodIndex(["2025-03"], freq="M")
refunds = pd.Series([10.0], index=march)
# period_range(start, end, freq="M") lists every month.
months = pd.period_range("2025-01", "2025-04",
                         freq="M")
# reindex(labels, fill_value=0.0) puts 0.0 on new labels.
rev = revenue.reindex(months, fill_value=0.0)
ref = refunds.reindex(months, fill_value=0.0)
table = pd.DataFrame({"revenue": rev,
                      "refunds": ref})
table["net"] = table["revenue"] - table["refunds"]
print(table)
```

Output:

```text
revenue  refunds    net
2025-01    100.0      0.0  100.0
2025-02      0.0      0.0    0.0
2025-03    120.0     10.0  110.0
2025-04      0.0      0.0    0.0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| An inner join keeps only months with refunds | `table = frame.join(refunds, how="inner")` | `table = frame.join(refunds, how="left")` |
| Only traceable refunds are subtracted | `print(refunds["amount"].sum())` | `print(refunds.loc[known, "amount"].sum())` |

## What you write in this lecture

- `practice_m06_l05.py`: revenue, refunds and net for every month (`by_month`, `every_month`, `monthly_net`)
- `test_m06_l05.py`: tests for the practice file (1 test)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
