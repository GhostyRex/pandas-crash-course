# Module 10, Lecture 01: Capstone stage 6: net revenue and segments

*Pandas in 10 Days · Day 10 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 6: net revenue by month, top products, customer segments and one customer's summary.

## Key ideas

- Only completed lines count as sales.
- Only refunds that point to a known order are subtracted, in the month they were paid.
- All twelve months appear, zero where nothing happened.
- Segment rules go in priority order: new, then lapsed, else active.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `pd.period_range` | Every period, such as every month, between two points. | `pd.period_range("2025-01", "2025-12", freq="M")` |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` |
| `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` |
| `.dt` | Date parts for every timestamp. | `s.dt.month` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` |
| `.round()` | Round to a number of decimals. | `s.round(2)` |
| `.rename_axis()` | Name the index or columns axis. | `table.rename_axis("month")` |
| `.nlargest()` | The n largest values. | `totals.nlargest(5)` |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| `.max()` | The largest value. | `s.max()` |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` |
| `.join()` | Join on the index. | `revenue.to_frame().join(refunds, how="left")` |
| `.dt.days` | Whole days in a duration. | `(asof - signup).dt.days` |
| `.isna()` | True where a value is missing. | `df.isna().sum()` |
| `np.select` | Several conditions in order, each with a label, and a default. | `np.select([qty >= 25, qty >= 10], ["wholesale", "bulk"], default="single")` |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` |
| `.nunique()` | How many distinct values. | `df["order_id"].nunique()` |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.tolist()` | A plain list. | `s.tolist()` |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` |

## Examples from the lecture

**The shop's questions, answered** (`example_m10_l01_01.py`)

```python
import sys
sys.path.insert(0, "capstone")
from intake import load_all
from clean_orders import clean_orders
from clean_customers import clean_customers
from enrich import build_order_lines
from analysis import (customer_segments,
                      customer_summary,
                      net_revenue, top_products)
raw = load_all()
products = raw["products"]
orders = clean_orders(raw["orders"], products)
customers = clean_customers(raw["customers"])
lines = build_order_lines(orders["clean"],
                          customers["clean"],
                          products,
                          customers["merged_ids"])
refunds = raw["refunds"]
monthly = net_revenue(lines, refunds)
cols = ["revenue", "cost", "refunds", "net"]
print(monthly[cols].sum().round(2).to_dict())
print(monthly.loc["2025-08"].to_dict())
print(top_products(lines, 3).to_dict())
segments = customer_segments(lines,
                             customers["clean"])
counts = segments["segment"].value_counts()
print(counts.to_dict())
print(customer_summary(lines, refunds, "00005"))
```

Output:

```text
{'revenue': 14818.0, 'cost': 6290.0, 'refunds': 618.0, 'net': 14200.0}
{'revenue': 1700.5, 'cost': 718.0, 'refunds': 514.5, 'gross_margin': 982.5, 'net': 1186.0}
{'Sampler Box': 3815.0, 'Ethiopia': 2286.0, 'Colombia': 1881.0}
{'active': 31, 'lapsed': 8}
{'orders': 16, 'revenue': 979.5, 'refunds': 5.0, 'net': 974.5}
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Np.select takes the first rule that matches: order matters | `rules = [no_orders, new]`<br>`labels = ["lapsed", "new"]`<br>`print(seg.tolist())` | `rules = [new, no_orders]`<br>`labels = ["new", "lapsed"]`<br>`print(seg.tolist())  # ['new']` |

## What you write in this lecture

- `capstone/analysis.py`: capstone stage 6: the analysis (`sold`, `every_month`, `net_revenue`, `top_products`, `customer_segments`, `customer_summary`)
- `capstone/test_analysis.py`: tests for stage 6 (3 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
