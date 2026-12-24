# Module 10, Lecture 03: Capstone stage 8: the report and the export

*Pandas in 10 Days · Day 10 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Capstone stage 8: one function runs every stage, checks reconcile the numbers, and Excel gets a sheet per table.

## Key ideas

- `build_report` returns one dictionary with everything the app needs.
- `checks` returns plain sentences, each True or False.
- Compare money rounded to cents.
- One `pd.ExcelWriter` holds every sheet; `python capstone/report.py` runs it all.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `pd.ExcelWriter` | Write several sheets to one Excel file. | `with pd.ExcelWriter(path) as writer: ...` |
| ★ `pd.ExcelFile` | Open an Excel file to list or read its sheets. | `pd.ExcelFile(path).sheet_names` |
| `.eq()` | True where equal; the method form of ==. | `df["status"].eq("completed")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |
| `.rename()` | Rename columns or labels; returns a new table. | `df.rename(columns={"Qty": "qty"})` |
| `.to_frame()` | A one-column DataFrame from a Series. | `s.to_frame()` |
| `.value_counts()` | How often each value occurs, most common first. | `s.value_counts(dropna=False)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| `.to_excel()` | Write a sheet of an Excel file. | `df.to_excel(writer, sheet_name="Monthly")` |
| `.to_string()` | The whole table as text, nothing cut. | `df.to_string(float_format=lambda v: f"{v:,.2f}")` |

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Compare money rounded to cents | `print(by_line == by_month)` | `print(round(by_line, 2) == round(by_month, 2))` |

## What you write in this lecture

- `capstone/report.py`: capstone stage 8: the report (`build_report`, `checks`, `export_excel`)
- `capstone/test_report.py`: tests for stage 8 (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
