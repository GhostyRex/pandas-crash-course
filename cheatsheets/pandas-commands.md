# pandas commands used in Pandas in 10 Days

Every pandas function, method and attribute the course uses, with the lecture that first uses it.

| Command | What it does | Example | First used in |
|---|---|---|---|
| `pd.__version__` | The installed pandas version, as text. | `pd.__version__` | [Module 00, Lecture 02: Environment and setup](module-00-lecture-02-environment-and-setup.md) |
| `.add_categories()` | Allow new labels in a category. | `s.cat.add_categories(["refunded"])` | [Module 08, Lecture 03: Memory and dtypes](module-08-lecture-03-memory-and-dtypes.md) |
| `.agg()` | Several statistics at once, each with a name. | `g.agg(revenue=("revenue", "sum"))` | [Module 05, Lecture 02: Several statistics at once](module-05-lecture-02-named-aggregation.md) |
| `.all()` | True if every value is true. | `mask.all()` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `.any()` | True if any value is true; axis=1 checks each row. | `df.isna().any(axis=1)` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.apply()` | Run a function on each value, row or column (slow on rows). | `df.apply(f, axis=1)` | [Module 02, Lecture 05: map and apply, and when not to](module-02-lecture-05-map-and-apply.md) |
| `.assign()` | Add or replace columns; returns a new table. | `df.assign(revenue=lambda d: d["qty"] * d["price"])` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.astype()` | Convert types; returns a new object. | `df.astype({"qty": "int64"})` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.bar()` | Draw bars on an axes. | `ax.bar(labels, values)` | [Module 07, Lecture 04: The Cobalt year in charts](module-07-lecture-04-the-year-in-charts.md) |
| `.between()` | True where a value is between two limits, both included. | `qty.between(1, 100)` | [Module 02, Lecture 02: Boolean masks and query](module-02-lecture-02-masks-and-query.md) |
| `.str.casefold()` | A stronger lowercase, for comparing text. | `s.str.casefold()` | [Module 04, Lecture 02: Standardising categories](module-04-lecture-02-categories.md) |
| `.cat` | Category tools. | `s.cat.categories` | [Module 08, Lecture 03: Memory and dtypes](module-08-lecture-03-memory-and-dtypes.md) |
| `pd.Categorical` | Values from a fixed list of labels, optionally ordered. | `pd.Categorical(s, categories=["small", "large"], ordered=True)` | [Module 04, Lecture 02: Standardising categories](module-04-lecture-02-categories.md) |
| `.categories` | The labels a category column allows. | `s.cat.categories` | [Module 08, Lecture 03: Memory and dtypes](module-08-lecture-03-memory-and-dtypes.md) |
| `.clip()` | Limit values to a range. | `s.clip(lower=0)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.columns` | The column names. | `df.columns.tolist()` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `pd.concat` | Stack tables, or put them side by side with axis=1. | `pd.concat([jan, feb], ignore_index=True)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.str.contains()` | True where the text contains a pattern. | `s.str.contains("@", na=False)` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.copy()` | An independent copy. | `df.copy()` | [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md) |
| `pd.crosstab` | Count how often each pair of values occurs. | `pd.crosstab(day, status)` | [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md) |
| `.cumsum()` | A running total. | `s.cumsum()` | [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md) |
| `pd.DataFrame` | A table: labelled rows and named columns. | `pd.DataFrame({"sku": ["S1"], "qty": [2]})` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.dt.date` | The date without the time. | `s.dt.date` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `pd.date_range` | Every timestamp between two dates at a frequency. | `pd.date_range("2025-01-01", "2025-12-31", freq="D")` | [Module 07, Lecture 01: A time index and resample](module-07-lecture-01-time-index-and-resample.md) |
| `.day_name()` | The weekday's name. | `s.dt.day_name()` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.dt.days` | Whole days in a duration. | `(asof - signup).dt.days` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.describe()` | Summary statistics. | `df["qty"].describe()` | [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md) |
| `.diff()` | The change from the previous row. | `s.diff()` | [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md) |
| `.drop()` | Remove rows or columns. | `df.drop(columns=["discount_code"])` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.drop_duplicates()` | Remove repeated rows or keys. | `df.drop_duplicates(["order_id", "sku"])` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.dropna()` | Drop missing values or rows with them. | `s.dropna()` | [Module 03, Lecture 01: Missing data](module-03-lecture-01-missing-data.md) |
| `.dt` | Date parts for every timestamp. | `s.dt.month` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.dtype` | The type of one Series. | `s.dtype` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.dtypes` | The type of every column. | `df.dtypes` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.duplicated()` | True for rows that repeat an earlier row or key; keep=False marks all of them. | `df.duplicated(["order_id", "sku"], keep=False)` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.empty` | True if there are no rows. | `df.empty` | [Module 03, Lecture 05: Testing DataFrames](module-03-lecture-05-testing-dataframes.md) |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.equals()` | True if two objects hold exactly the same values and labels. | `a.equals(b)` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `pd.errors.MergeError` | The error a merge raises when validate fails. | `pytest.raises(pd.errors.MergeError)` | [Module 06, Lecture 01: Merging on keys](module-06-lecture-01-merging-on-keys.md) |
| `pd.ExcelFile` | Open an Excel file to list or read its sheets. | `pd.ExcelFile(path).sheet_names` | [Module 10, Lecture 03: Capstone stage 8: the report and the export](module-10-lecture-03-report-and-export.md) |
| `pd.ExcelWriter` | Write several sheets to one Excel file. | `with pd.ExcelWriter(path) as writer: ...` | [Module 10, Lecture 03: Capstone stage 8: the report and the export](module-10-lecture-03-report-and-export.md) |
| `.str.extract()` | Pull out the part a regex group captures. | `s.str.extract(r"@(.+)$")[0]` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.ffill()` | Fill gaps with the last value before them. | `s.ffill()` | [Module 03, Lecture 01: Missing data](module-03-lecture-01-missing-data.md) |
| `.fillna()` | Fill missing values. | `s.fillna(catalog_price)` | [Module 02, Lecture 05: map and apply, and when not to](module-02-lecture-05-map-and-apply.md) |
| `.filter()` | Keep whole groups that pass a test. | `g.filter(lambda d: d["order_id"].nunique() >= 2)` | [Module 05, Lecture 03: Transform and filter](module-05-lecture-03-transform-and-filter.md) |
| `.groupby()` | Split rows into groups by a key; dropna=False keeps missing keys. | `df.groupby("sku")["revenue"].sum()` | [Module 05, Lecture 01: Split, apply, combine](module-05-lecture-01-split-apply-combine.md) |
| `.gt()` | True where greater than. | `df["duration_min"].gt(0)` | [Module 08, Lecture 04: Transfer: a bike-share export](module-08-lecture-04-transfer-bike-share.md) |
| `.head()` | The first rows. | `df.head(3)` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.dt.hour` | The hour of the day. | `s.dt.hour` | [Module 08, Lecture 04: Transfer: a bike-share export](module-08-lecture-04-transfer-bike-share.md) |
| `.idxmax()` | The label of the largest value. | `s.idxmax()` | [Module 07, Lecture 01: A time index and resample](module-07-lecture-01-time-index-and-resample.md) |
| `.idxmin()` | The label of the smallest value. | `s.idxmin()` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` | [Module 00, Lecture 03: Your first test](module-00-lecture-03-your-first-test.md) |
| `.index` | The row labels. | `s.index` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.is_unique` | True if every label or value appears once. | `df.index.is_unique` | [Module 06, Lecture 03: Stacking and aligning tables](module-06-lecture-03-stacking-and-aligning.md) |
| `.isin()` | True where a value is in a list. | `df["sku"].isin(products["sku"])` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `pd.isna` | True if a single value is missing. | `pd.isna(value)` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.isna()` | True where a value is missing. | `df.isna().sum()` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.iterrows()` | Rows as Series copies, for a loop (slow). | `for i, row in df.iterrows(): ...` | [Module 08, Lecture 01: Vectorise, don't loop](module-08-lecture-01-vectorise-dont-loop.md) |
| `.itertuples()` | Rows as named tuples, for a loop (slow). | `for row in df.itertuples(): ...` | [Module 08, Lecture 01: Vectorise, don't loop](module-08-lecture-01-vectorise-dont-loop.md) |
| `.join()` | Join on the index. | `revenue.to_frame().join(refunds, how="left")` | [Module 06, Lecture 05: Refunds and net revenue](module-06-lecture-05-refunds-and-net-revenue.md) |
| `.legend()` | Show the labels of the lines. | `ax.legend()` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.str.len()` | The number of characters. | `s.str.len()` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.lines` | The lines drawn on a matplotlib axes. | `len(ax.lines)` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.str.lower()` | Lowercase. | `s.str.lower()` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.map()` | Look each value up in a dictionary or function; unknowns become missing. | `s.map(mapping)` | [Module 02, Lecture 05: map and apply, and when not to](module-02-lecture-05-map-and-apply.md) |
| `.mask()` | Replace values where a condition is true. | `reason.mask(rule & reason.isna(), "qty<=0")` | [Module 03, Lecture 02: Invalid values and quarantine](module-03-lecture-02-invalid-values-and-quarantine.md) |
| `matplotlib.use` | Choose how matplotlib draws; "Agg" draws into files. | `matplotlib.use("Agg")` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.max()` | The largest value. | `s.max()` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `.mean()` | The average. | `s.mean()` | [Module 00, Lecture 02: Environment and setup](module-00-lecture-02-environment-and-setup.md) |
| `.melt()` | Wide to long. | `wide.melt(id_vars="sku", var_name="month", value_name="units")` | [Module 06, Lecture 04: Reshaping long and wide](module-06-lecture-04-long-and-wide.md) |
| `.memory_usage()` | Bytes used by each column; deep=True counts text. | `df.memory_usage(deep=True).sum()` | [Module 08, Lecture 03: Memory and dtypes](module-08-lecture-03-memory-and-dtypes.md) |
| `.merge()` | Join two tables on a key; validate checks the relationship. | `lines.merge(products, on="sku", how="left", validate="m:1")` | [Module 06, Lecture 01: Merging on keys](module-06-lecture-01-merging-on-keys.md) |
| `.min()` | The smallest value. | `s.min()` | [Module 05, Lecture 02: Several statistics at once](module-05-lecture-02-named-aggregation.md) |
| `.dt.month` | The month number. | `s.dt.month` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `pd.MultiIndex.from_tuples` | A two-level index from tuples. | `pd.MultiIndex.from_tuples([("revenue", "S1")])` | [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md) |
| `pd.NA` | pandas' missing marker for text and nullable types. | `pd.Series(pd.NA, index=s.index, dtype="string")` | [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md) |
| `.name` | A Series' name. | `s.name` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `pd.NaT` | Not a time: the missing marker for timestamps. | `pd.Series(pd.NaT, index=s.index)` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.ne()` | True where not equal. | `df["status"].ne("TEST")` | [Module 03, Lecture 05: Testing DataFrames](module-03-lecture-05-testing-dataframes.md) |
| `.nlargest()` | The n largest values. | `totals.nlargest(5)` | [Module 02, Lecture 03: Sorting, ranking and top-N](module-02-lecture-03-sorting-and-top-n.md) |
| `.notna()` | True where a value is present. | `s.notna()` | [Module 03, Lecture 02: Invalid values and quarantine](module-03-lecture-02-invalid-values-and-quarantine.md) |
| `np.random.default_rng` | A seeded random generator: the same seed gives the same data. | `rng = np.random.default_rng(2025)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `np.repeat` | Repeat each value a number of times. | `np.repeat(ids, lines)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `np.select` | Several conditions in order, each with a label, and a default. | `np.select([qty >= 25, qty >= 10], ["wholesale", "bulk"], default="single")` | [Module 08, Lecture 01: Vectorise, don't loop](module-08-lecture-01-vectorise-dont-loop.md) |
| `np.sort` | A sorted copy of an array. | `np.sort(seconds)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `np.where` | Choose between two values for a whole column at once. | `np.where(qty > 10, "bulk", "single")` | [Module 08, Lecture 01: Vectorise, don't loop](module-08-lecture-01-vectorise-dont-loop.md) |
| `.nunique()` | How many distinct values. | `df["order_id"].nunique()` | [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md) |
| `pd.option_context` | Change a display setting inside a with block only. | `with pd.option_context("display.max_rows", 6): ...` | [Module 05, Lecture 05: Report tables for the terminal](module-05-lecture-05-report-tables-for-the-terminal.md) |
| `.patches` | The bars drawn on a matplotlib axes. | `len(ax.patches)` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.pct_change()` | The change from the previous row, as a share. | `s.pct_change()` | [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md) |
| `pd.period_range` | Every period, such as every month, between two points. | `pd.period_range("2025-01", "2025-12", freq="M")` | [Module 06, Lecture 05: Refunds and net revenue](module-06-lecture-05-refunds-and-net-revenue.md) |
| `pd.PeriodIndex` | An index of periods such as months. | `pd.PeriodIndex(["2025-01"], freq="M")` | [Module 06, Lecture 05: Refunds and net revenue](module-06-lecture-05-refunds-and-net-revenue.md) |
| `.pipe()` | Pass the table to a function, in a chain. | `orders.pipe(drop_tests).pipe(add_revenue)` | [Module 08, Lecture 02: Method chains and pipelines](module-08-lecture-02-method-chains-and-pipelines.md) |
| `.pivot()` | Long to wide; refuses repeated pairs. | `long.pivot(index="sku", columns="month", values="units")` | [Module 06, Lecture 04: Reshaping long and wide](module-06-lecture-04-long-and-wide.md) |
| `.pivot_table()` | One key down, one across, aggregated values. | `df.pivot_table(index="month", columns="sku", values="revenue", aggfunc="sum", fill_value=0)` | [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md) |
| `.plot()` | Draw a line chart with matplotlib. | `s.plot(ax=ax)` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.plot.bar()` | Draw a bar chart. | `s.plot.bar(ax=ax, title="Monthly revenue")` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `plt.close` | Free a figure's memory when you're done with it. | `plt.close(fig)` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `plt.subplots` | A figure and one or more axes to draw on. | `fig, ax = plt.subplots(figsize=(8, 3))` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.query()` | Keep rows matching a condition written as text. | `df.query("status == 'completed'")` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.rank()` | The rank of each value. | `s.rank(ascending=False, method="min")` | [Module 02, Lecture 03: Sorting, ranking and top-N](module-02-lecture-03-sorting-and-top-n.md) |
| `pd.read_csv` | Read a CSV file into a DataFrame. | `pd.read_csv(path, dtype={"order_id": "str"})` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `pd.read_excel` | Read a sheet of an Excel file. | `pd.read_excel(path, sheet_name="Monthly")` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `pd.read_sql` | Run a SQL query and get a DataFrame. | `pd.read_sql("SELECT * FROM orders", con)` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `.reindex()` | Put values on a given list of labels, filling gaps. | `s.reindex(months, fill_value=0.0)` | [Module 02, Lecture 01: Columns, rows and the index](module-02-lecture-01-columns-rows-and-the-index.md) |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.rename_axis()` | Name the index or columns axis. | `table.rename_axis("month")` | [Module 02, Lecture 03: Sorting, ranking and top-N](module-02-lecture-03-sorting-and-top-n.md) |
| `.replace()` | Swap listed values; others stay unchanged. | `s.replace({"C9": "C2"})` | [Module 09, Lecture 04: Capstone stage 4: enrich the order lines](module-09-lecture-04-enrich-order-lines.md) |
| `.resample()` | Group by calendar period on a time index or column. | `df.resample("D", on="order_ts")["revenue"].sum()` | [Module 07, Lecture 01: A time index and resample](module-07-lecture-01-time-index-and-resample.md) |
| `.reset_index()` | Turn the row labels back into a column, or drop them. | `df.reset_index(drop=True)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.rolling()` | A moving window, for a rolling mean. | `s.rolling(7, min_periods=7).mean()` | [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md) |
| `.round()` | Round to a number of decimals. | `s.round(2)` | [Module 00, Lecture 03: Your first test](module-00-lecture-03-your-first-test.md) |
| `.sample()` | Random rows; random_state makes it repeatable. | `df.sample(12, random_state=2025)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.savefig()` | Save a figure to an image file. | `fig.savefig(path)` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.select_dtypes()` | Keep columns of some types. | `df.select_dtypes(include=["object", "string"])` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` | [Module 00, Lecture 02: Environment and setup](module-00-lecture-02-environment-and-setup.md) |
| `.set()` | Set a chart's title and axis labels at once. | `ax.set(title="Daily revenue", ylabel="EUR")` | [Module 07, Lecture 03: Charts with matplotlib](module-07-lecture-03-charts-with-matplotlib.md) |
| `.set_axis()` | Replace all labels of an axis. | `df.set_axis(["a", "b"], axis=1)` | [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md) |
| `.set_index()` | Turn a column into the row labels. | `df.set_index("order_ts")` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.shape` | Rows and columns, as a tuple. | `df.shape` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.shift()` | Move values down (1) or up (-1) by rows. | `s.shift(1)` | [Module 07, Lecture 02: Rolling windows and changes](module-07-lecture-02-rolling-and-changes.md) |
| `.size` | The number of values. | `s.size` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `.size()` | Rows per group. | `df.groupby("status").size()` | [Module 05, Lecture 01: Split, apply, combine](module-05-lecture-01-split-apply-combine.md) |
| `.sort_index()` | Sort by labels. | `table.sort_index(axis=1)` | [Module 02, Lecture 03: Sorting, ranking and top-N](module-02-lecture-03-sorting-and-top-n.md) |
| `.sort_values()` | Sort by values; returns a new table. | `df.sort_values("revenue", ascending=False)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.str.split()` | Split text; expand=True gives columns. | `s.str.split("@", expand=True)` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.str.startswith()` | True where the text starts with something. | `s.str.startswith("ada")` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.str` | Text methods for every value. | `s.str.strip()` | [Module 03, Lecture 04: Reliable types](module-03-lecture-04-reliable-types.md) |
| `.strftime()` | Format timestamps as text. | `s.dt.strftime("%d %B %Y")` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.str.strip()` | Remove spaces at both ends. | `s.str.strip()` | [Module 04, Lecture 01: Text and email fields](module-04-lecture-01-text-and-emails.md) |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` | [Module 00, Lecture 02: Environment and setup](module-00-lecture-02-environment-and-setup.md) |
| `.tail()` | The last rows. | `df.tail(3)` | [Module 01, Lecture 02: DataFrame anatomy](module-01-lecture-02-dataframe-anatomy.md) |
| `pd.testing.assert_frame_equal` | A test check that two DataFrames match. | `pd.testing.assert_frame_equal(result, expected, check_dtype=True)` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `pd.testing.assert_series_equal` | A test check that two Series match, with a clear failure message. | `pd.testing.assert_series_equal(result, expected)` | [Module 00, Lecture 03: Your first test](module-00-lecture-03-your-first-test.md) |
| `.tight_layout()` | Space the panels so titles don't overlap. | `fig.tight_layout()` | [Module 07, Lecture 04: The Cobalt year in charts](module-07-lecture-04-the-year-in-charts.md) |
| `pd.Timedelta` | One length of time. | `pd.Timedelta(days=3)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `pd.Timestamp` | One date and time. | `pd.Timestamp("2025-12-31")` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.to_csv()` | Write a CSV file; index=False leaves out the row labels. | `df.to_csv(path, index=False)` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `pd.to_datetime` | Turn text into timestamps; give a format. | `pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")` | [Module 02, Lecture 01: Columns, rows and the index](module-02-lecture-01-columns-rows-and-the-index.md) |
| `.to_dict()` | A plain dictionary. | `s.to_dict()` | [Module 02, Lecture 01: Columns, rows and the index](module-02-lecture-01-columns-rows-and-the-index.md) |
| `.to_excel()` | Write a sheet of an Excel file. | `df.to_excel(writer, sheet_name="Monthly")` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `.to_frame()` | A one-column DataFrame from a Series. | `s.to_frame()` | [Module 06, Lecture 05: Refunds and net revenue](module-06-lecture-05-refunds-and-net-revenue.md) |
| `pd.to_numeric` | Turn text into numbers; errors="coerce" makes bad values missing. | `pd.to_numeric(s, errors="coerce")` | [Module 03, Lecture 02: Invalid values and quarantine](module-03-lecture-02-invalid-values-and-quarantine.md) |
| `.to_numpy()` | A NumPy array. | `s.to_numpy()` | [Module 01, Lecture 01: Series: the labelled column](module-01-lecture-01-series.md) |
| `.to_period()` | Timestamp to calendar period, such as a month. | `s.dt.to_period("M")` | [Module 05, Lecture 01: Split, apply, combine](module-05-lecture-01-split-apply-combine.md) |
| `.to_sql()` | Write a table to a SQL database. | `df.to_sql("orders", con, index=False)` | [Module 01, Lecture 04: Load and save](module-01-lecture-04-load-and-save.md) |
| `.to_string()` | The whole table as text, nothing cut. | `df.to_string(float_format=lambda v: f"{v:,.2f}")` | [Module 05, Lecture 05: Report tables for the terminal](module-05-lecture-05-report-tables-for-the-terminal.md) |
| `pd.to_timedelta` | Turn numbers into durations. | `pd.to_timedelta(minutes, unit="min")` | [Module 01, Lecture 03: Make the Cobalt exports](module-01-lecture-03-make-the-cobalt-exports.md) |
| `.tolist()` | A plain list. | `s.tolist()` | [Module 00, Lecture 03: Your first test](module-00-lecture-03-your-first-test.md) |
| `.transform()` | A group's answer on every row. | `df.groupby("sku")["revenue"].transform("sum")` | [Module 05, Lecture 03: Transform and filter](module-05-lecture-03-transform-and-filter.md) |
| `.tz_convert()` | Show times on another clock. | `s.dt.tz_convert("Europe/Berlin")` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.tz_localize()` | Say which time zone naive times are in. | `s.dt.tz_localize("Europe/London")` | [Module 04, Lecture 03: Dates, times and time zones](module-04-lecture-03-dates-times-and-time-zones.md) |
| `.unique()` | The distinct values. | `s.unique()` | [Module 04, Lecture 02: Standardising categories](module-04-lecture-02-categories.md) |
| `.unstack()` | Move an index level into the columns. | `both.unstack(fill_value=0)` | [Module 05, Lecture 04: Pivot tables, crosstab and MultiIndex](module-05-lecture-04-pivot-crosstab-multiindex.md) |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` | [Module 01, Lecture 05: First look and audit](module-01-lecture-05-first-look-and-audit.md) |
| `.where()` | Keep values where a condition is true; others become missing. | `s.where(s.str.contains("@", na=False))` | [Module 02, Lecture 04: Editing safely](module-02-lecture-04-editing-safely.md) |
| `.str.zfill()` | Pad with leading zeros. | `s.str.zfill(5)` | [Module 03, Lecture 04: Reliable types](module-03-lecture-04-reliable-types.md) |

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
