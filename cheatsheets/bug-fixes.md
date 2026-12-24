# Bug fixes in Pandas in 10 Days

Every bug the lectures plant on purpose, with the wrong line and the fix, in course order.


## [Module 00, Lecture 02: Environment and setup](module-00-lecture-02-environment-and-setup.md)

| The mistake | Wrong | Right |
|---|---|---|
| A misspelled name: price instead of prices | `print(price.sum())` | `print(prices.sum())` |
| The short name pd was never created | `import pandas` | `import pandas as pd` |

## [Module 00, Lecture 03: Your first test](module-00-lecture-03-your-first-test.md)

| The mistake | Wrong | Right |
|---|---|---|
| The formula forgot to add 32 | `return celsius * 9 / 5` | `return celsius * 9 / 5 + 32` |
| One equals sign assigns; two compare | `assert total = 4` | `assert total == 4` |

## [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md)

| The mistake | Wrong | Right |
|---|---|---|
| Brackets look up a label, and 0 is not a label | `print(prices[0])` | `print(prices.iloc[0])` |
| A Series without an index gets 0, 1, 2 as labels | `prices = pd.Series([12.5, 18.0])` | `prices = pd.Series([12.5, 18.0], index=skus)` |

## [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md)

| The mistake | Wrong | Right |
|---|---|---|
| Two names need a list: double brackets | `print(orders["sku", "qty"].shape)` | `print(orders[["sku", "qty"]].shape)` |
| Every column needs the same number of values | `prices = [12.0, 14.0]` | `prices = [12.0, 14.0, 35.0]` |

## [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md)

| The mistake | Wrong | Right |
|---|---|---|
| A plain number has no padding | `print(f"SKU-{n}")` | `print(f"SKU-{n:03d}")` |
| To_csv does not create folders |  | `folder.mkdir(exist_ok=True)` |

## [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md)

| The mistake | Wrong | Right |
|---|---|---|
| IDs read as numbers lose their leading zeros | `orders = pd.read_csv(path)` | `orders = pd.read_csv(path, dtype=ids)` |
| To_csv writes the row labels as an extra column | `sales.to_csv(path)` | `sales.to_csv(path, index=False)` |

## [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md)

| The mistake | Wrong | Right |
|---|---|---|
| An empty string is not missing | `print(countries.isna().sum())` | `print(countries.replace("", pd.NA).isna().sum())` |
| Nunique skips missing values by default | `print(codes.nunique())` | `print(codes.nunique(dropna=False))` |

## [Module 02, Lecture 01: Columns, rows and the index](module-02-lecture-01-columns-rows-and-the-index.md)

| The mistake | Wrong | Right |
|---|---|---|
| Loc includes its stop label | `print(len(queue.loc[0:2]))` | `print(len(queue.iloc[0:2]))` |
| Reset_index keeps the old labels as a column | `big = big.reset_index()` | `big = big.reset_index(drop=True)` |

## [Module 02, Lecture 02: Boolean masks and query](module-02-lecture-02-masks-and-query.md)

| The mistake | Wrong | Right |
|---|---|---|
| And needs one True or False; a column has many | `print((several and cheap).sum())` | `print((several & cheap).sum())` |
| & binds before >=, so each comparison needs brackets | `print((qty >= 2 & price < 10).sum())` | `print(((qty >= 2) & (price < 10)).sum())` |

## [Module 02, Lecture 03: Sorting, ranking and top-N](module-02-lecture-03-sorting-and-top-n.md)

| The mistake | Wrong | Right |
|---|---|---|
| Sort_values returns a new table | `bags.sort_values("qty")` | `bags = bags.sort_values("qty")` |
| Sorting goes up by default | `ranked = prices.sort_values()` | `ranked = prices.sort_values(ascending=False)` |

## [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md)

| The mistake | Wrong | Right |
|---|---|---|
| Two pairs of brackets edit a temporary copy | `orders[mask]["unit_price"] = 0.0` | `orders.loc[mask, "unit_price"] = 0.0` |
| Rename returns a new table | `orders.rename(columns=new)` | `orders = orders.rename(columns=new)` |

## [Module 02, Lecture 05: map and apply, and when not to](module-02-lecture-05-map-and-apply.md)

| The mistake | Wrong | Right |
|---|---|---|
| Map gives a missing value for an unknown key | `print(codes.map(names).tolist())` | `print(codes.map(names).fillna("unknown").tolist())` |
| Apply works on columns unless axis=1 | `total = lines.apply(line_total)` | `total = lines.apply(line_total, axis=1)` |

## [Module 03, Lecture 01: Missing data](module-03-lecture-01-missing-data.md)

| The mistake | Wrong | Right |
|---|---|---|
| A flag must come from the original column | `print(filled.isna().sum())` | `print(prices.isna().sum())` |
| A zero is a price, not a gap | `print(prices.fillna(0).mean())` | `print(prices.mean())` |

## [Module 03, Lecture 02: Invalid values and quarantine](module-03-lecture-02-invalid-values-and-quarantine.md)

| The mistake | Wrong | Right |
|---|---|---|
| Text can't be compared with a number | `small = qty <= 0` | `small = pd.to_numeric(qty) <= 0` |
| A later rule overwrote an earlier reason | `zero = orders["qty"] <= 0` | `zero = (orders["qty"] <= 0) & reason.isna()` |

## [Module 03, Lecture 03: Duplicate submissions](module-03-lecture-03-duplicate-submissions.md)

| The mistake | Wrong | Right |
|---|---|---|
| Keep=False removes every copy, including the original | `kept = subs.drop_duplicates(keep=False)` | `kept = subs.drop_duplicates(keep="first")` |
| The first row is not always the earliest |  | `subs = subs.sort_values("order_ts")` |

## [Module 03, Lecture 04: Reliable types](module-03-lecture-04-reliable-types.md)

| The mistake | Wrong | Right |
|---|---|---|
| Plain int64 can't hold a missing value | `print(qty.astype("int64").tolist())` | `print(qty.astype("Int64").tolist())` |
| A value that was already missing isn't a coercion | `print(int(numbers.isna().sum()))` | `print(int((numbers.isna() & raw.notna()).sum()))` |

## [Module 03, Lecture 05: Testing DataFrames](module-03-lecture-05-testing-dataframes.md)

| The mistake | Wrong | Right |
|---|---|---|
| Assert_frame_equal checks column order unless check_like=True | `assert_frame_equal(a, b)` | `assert_frame_equal(a, b, check_like=True)` |

## [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md)

| The mistake | Wrong | Right |
|---|---|---|
| Text methods live under .str | `print(names.lower().tolist())` | `print(names.str.lower().tolist())` |
| Replace treats the pattern as plain text unless regex=True | `one = notes.str.replace(r"\s+", " ")` | `one = notes.str.replace(r"\s+", " ", regex=True)` |

## [Module 04, Lecture 02: Standardising categories](module-04-lecture-02-categories.md)

| The mistake | Wrong | Right |
|---|---|---|
| UK is not uk until you casefold it | `names = countries.map(mapping)` | `names = countries.str.casefold().map(mapping)` |
| Replace keeps unknown values; map makes them missing | `names = countries.replace(mapping)` | `names = countries.map(mapping)` |

## [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md)

| The mistake | Wrong | Right |
|---|---|---|
| Without a format, slash dates are read month first | `when = pd.to_datetime(delivery)` | `when = pd.to_datetime(delivery, format="%d/%m/%Y")` |
| A Series of durations needs .dt.days | `print((end - signup).days.tolist())` | `print((end - signup).dt.days.tolist())` |

## [Module 04, Lecture 04: Reusable data-quality checks](module-04-lecture-04-quality-checks.md)

| The mistake | Wrong | Right |
|---|---|---|
| Duplicated counts the extra copies unless keep=False | `print(lines.duplicated(key).sum())` | `print(lines.duplicated(key, keep=False).sum())` |
| A guest's missing ID is not an orphan | `print((~lines.isin(known)).sum())` | `print((lines.notna() & ~lines.isin(known)).sum())` |

## [Module 05, Lecture 01: Split, apply, combine](module-05-lecture-01-split-apply-combine.md)

| The mistake | Wrong | Right |
|---|---|---|
| Groupby drops missing keys unless dropna=False | `groups = sales.groupby(key)` | `groups = sales.groupby(key, dropna=False)` |
| Count skips missing values; size counts rows | `print(prices.count()["S1"])` | `print(prices.size()["S1"])` |

## [Module 05, Lecture 02: Several statistics at once](module-05-lecture-02-named-aggregation.md)

| The mistake | Wrong | Right |
|---|---|---|
| An average of group averages weights every group equally | `avg = stores["amount"].mean().mean()` | `avg = sales["amount"].mean()` |
| First means first row, not earliest | `first = ts.first()` | `first = ts.min()` |

## [Module 05, Lecture 03: Transform and filter](module-05-lecture-03-transform-and-filter.md)

| The mistake | Wrong | Right |
|---|---|---|
| A reduction has group labels, not row labels | `sales["sku_total"] = by_sku.sum()` | `sales["sku_total"] = by_sku.transform("sum")` |
| Len counts lines, not orders | `return len(g) >= 2` | `return g["order_id"].nunique() >= 2` |

## [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md)

| The mistake | Wrong | Right |
|---|---|---|
| Pivot_table averages unless you say sum | `values="revenue")` | `values="revenue", aggfunc="sum")` |
| A missing combination is NaN unless fill_value | `aggfunc="sum")` | `aggfunc="sum", fill_value=0)` |

## [Module 05, Lecture 05: Report tables for the terminal](module-05-lecture-05-report-tables-for-the-terminal.md)

| The mistake | Wrong | Right |
|---|---|---|
| A format code formats one number, not a Series | `print(f"{prices:.2f}")` | `print(prices.round(2).tolist())` |
| The comma in a format adds thousands separators | `print(f"EUR {total:.2f}")` | `print(f"EUR {total:,.2f}")` |

## [Module 06, Lecture 01: Merging on keys](module-06-lecture-01-merging-on-keys.md)

| The mistake | Wrong | Right |
|---|---|---|
| Merge is inner by default | `kept = lines.merge(products, on="sku")` | `kept = lines.merge(products, on="sku", how="left")` |
| A repeated key on the lookup side multiplies rows |  | `products = products.drop_duplicates("sku")` |

## [Module 06, Lecture 02: Joining the Cobalt tables](module-06-lecture-02-joining-the-cobalt-tables.md)

| The mistake | Wrong | Right |
|---|---|---|
| Both keys must have the same type | `customers = pd.read_csv(path)` | `customers = pd.read_csv(path, dtype="str")` |
| Clashing columns get _x and _y unless you name them | `promo, on="sku")` | `promo, on="sku", suffixes=("", "_promo"))` |

## [Module 06, Lecture 03: Stacking and aligning tables](module-06-lecture-03-stacking-and-aligning.md)

| The mistake | Wrong | Right |
|---|---|---|
| Concat keeps the old labels unless ignore_index | `both = pd.concat([jan, feb])` | `both = pd.concat([jan, feb], ignore_index=True)` |
| Concat matches columns by exact name |  | `feb = feb.rename(columns=str.lower)` |

## [Module 06, Lecture 04: Reshaping long and wide](module-06-lecture-04-long-and-wide.md)

| The mistake | Wrong | Right |
|---|---|---|
| Pivot needs unique pairs; pivot_table aggregates | `table = long.pivot(`<br>`values="units")` | `table = long.pivot_table(`<br>`values="units", aggfunc="sum")` |
| Melt without id_vars melts the ID too | `long = wide.melt(var_name="month")` | `long = wide.melt(id_vars="sku", var_name="month")` |

## [Module 06, Lecture 05: Refunds and net revenue](module-06-lecture-05-refunds-and-net-revenue.md)

| The mistake | Wrong | Right |
|---|---|---|
| An inner join keeps only months with refunds | `table = frame.join(refunds, how="inner")` | `table = frame.join(refunds, how="left")` |
| Only traceable refunds are subtracted | `print(refunds["amount"].sum())` | `print(refunds.loc[known, "amount"].sum())` |

## [Module 07, Lecture 01: A time index and resample](module-07-lecture-01-time-index-and-resample.md)

| The mistake | Wrong | Right |
|---|---|---|
| Resample needs a time index, or on= | `daily = sales.resample("D").sum()` | `daily = sales.resample("D", on="ts").sum()` |
| Grouping by date skips days with no sales | `amounts = sales.groupby(day)["amount"]` | `amounts = sales.resample("D", on="ts")["amount"]` |

## [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md)

| The mistake | Wrong | Right |
|---|---|---|
| Shift(1) looks back; shift(-1) looks ahead | `growth = monthly / monthly.shift(-1) - 1` | `growth = monthly / monthly.shift(1) - 1` |
| A rolling window needs min_periods to start early | `avg = daily.rolling(3).mean()` | `avg = daily.rolling(3, min_periods=1).mean()` |

## [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md)

| The mistake | Wrong | Right |
|---|---|---|
| You can't plot text | `ax = prices.plot()` | `ax = pd.to_numeric(prices).plot()` |
| Set_title is a method: call it | `ax.set_title = "Daily revenue"` | `ax.set_title("Daily revenue")` |

## [Module 07, Lecture 04: The Cobalt year in charts](module-07-lecture-04-the-year-in-charts.md)

| The mistake | Wrong | Right |
|---|---|---|
| With several panels, axes is an array: pick one | `axes.plot([1, 2, 3])` | `axes[1].plot([1, 2, 3])` |
| Resample only covers first to last sale | `daily = by_day.sum()` | `daily = by_day.sum().reindex(year, fill_value=0.0)` |

## [Module 08, Lecture 01: Vectorise, don't loop](module-08-lecture-01-vectorise-dont-loop.md)

| The mistake | Wrong | Right |
|---|---|---|
| A row from iterrows is a copy | `row["total"] = total` | `sales.loc[i, "total"] = total` |
| Choices and default must share a type | `bands = np.select([qty >= 10], ["bulk"], 0)` | `bands = np.select([qty >= 10], ["bulk"], "single")` |

## [Module 08, Lecture 02: Method chains and pipelines](module-08-lecture-02-method-chains-and-pipelines.md)

| The mistake | Wrong | Right |
|---|---|---|
| Use a lambda to refer to a column made earlier in assign | `vat=sales["revenue"] * 0.2)` | `vat=lambda d: d["revenue"] * 0.2)` |
| Every pipeline step must return its table | `df = df[df["status"].ne("TEST")]` | `return df[df["status"].ne("TEST")]` |

## [Module 08, Lecture 03: Memory and dtypes](module-08-lecture-03-memory-and-dtypes.md)

| The mistake | Wrong | Right |
|---|---|---|
| A category only accepts labels it knows |  | `status = status.cat.add_categories(["refunded"])` |
| Add each chunk to the total; don't replace it | `total = part.sum()` | `total += part.sum()` |

## [Module 08, Lecture 04: Transfer: a bike-share export](module-08-lecture-04-transfer-bike-share.md)

| The mistake | Wrong | Right |
|---|---|---|
| Casefold before you count labels | `print(riders.nunique())` | `print(riders.str.casefold().nunique())` |
| Parse dates before using .dt | `trips = pd.read_csv(src)` | `trips = pd.read_csv(src, parse_dates=["start_ts"])` |

## [Module 09, Lecture 01: Capstone stage 1: intake and audit](module-09-lecture-01-intake-and-audit.md)

| The mistake | Wrong | Right |
|---|---|---|
| Every ID column needs dtype str | `ids = {"order_id": "str"}` | `ids = {"order_id": "str", "customer_id": "str"}` |

## [Module 09, Lecture 02: Capstone stage 2: clean the orders](module-09-lecture-02-clean-orders.md)

| The mistake | Wrong | Right |
|---|---|---|
| Reject bad values before casting the type | `print(qty.astype("int64").tolist())` | `print(valid.astype("int64").tolist())` |

## [Module 09, Lecture 03: Capstone stage 3: clean the customers](module-09-lecture-03-clean-customers.md)

| The mistake | Wrong | Right |
|---|---|---|
| Sort before drop_duplicates to choose the survivor | `print(kept["customer_id"].tolist())` | `df = df.sort_values("signup_date")`<br>`print(kept["customer_id"].tolist())  # ['C2']` |

## [Module 09, Lecture 04: Capstone stage 4: enrich the order lines](module-09-lecture-04-enrich-order-lines.md)

| The mistake | Wrong | Right |
|---|---|---|
| Move merged customers' orders before joining | `ids = lines["customer_id"]` | `ids = lines["customer_id"].replace(merged)` |

## [Module 09, Lecture 05: Capstone stage 5: the quality report](module-09-lecture-05-quality-report.md)

| The mistake | Wrong | Right |
|---|---|---|
| All of the counts is not the same as all counts zero | `print(all(report.values()))` | `print(not any(report.values()))` |

## [Module 10, Lecture 01: Capstone stage 6: net revenue and segments](module-10-lecture-01-net-revenue-and-segments.md)

| The mistake | Wrong | Right |
|---|---|---|
| Np.select takes the first rule that matches: order matters | `rules = [no_orders, new]`<br>`labels = ["lapsed", "new"]`<br>`print(seg.tolist())` | `rules = [new, no_orders]`<br>`labels = ["new", "lapsed"]`<br>`print(seg.tolist())  # ['new']` |

## [Module 10, Lecture 02: Capstone stage 7: trends and charts](module-10-lecture-02-trends-and-charts.md)

| The mistake | Wrong | Right |
|---|---|---|
| Matplotlib bars need text or numbers, not periods | `labels = monthly.index` | `labels = monthly.index.astype(str)` |

## [Module 10, Lecture 03: Capstone stage 8: the report and the export](module-10-lecture-03-report-and-export.md)

| The mistake | Wrong | Right |
|---|---|---|
| Compare money rounded to cents | `print(by_line == by_month)` | `print(round(by_line, 2) == round(by_month, 2))` |

## [Module 10, Lecture 04: The app: service and views](module-10-lecture-04-app-service-and-views.md)

| The mistake | Wrong | Right |
|---|---|---|
| A view must send its lines to emit, not print | `print(f"Total: {total}")` | `emit(f"Total: {total}")` |

## [Module 10, Lecture 05: The Cobalt Control Desk](module-10-lecture-05-cobalt-control-desk.md)

| The mistake | Wrong | Right |
|---|---|---|
| Check input before converting it | `print(int(answer))` | `print(int(answer) if answer.isdigit() else BAD)` |

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
