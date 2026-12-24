# Module 00, Lecture 03: Your first test

*Pandas in 10 Days · Day 0 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

A test is a function whose name starts with `test_` and that uses `assert`; pytest runs every test it finds.

## Key ideas

- Test files and test functions both start with `test_`.
- `pd.testing.assert_series_equal` compares values, labels, name and dtype in one check.
- `python -m pytest -q path/to/test_file.py` runs one file.
- Read the bottom of a failure first: it shows the values pytest compared.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `.tolist()` | A plain list. | `s.tolist()` |
| ★ `pd.testing.assert_series_equal` | A test check that two Series match, with a clear failure message. | `pd.testing.assert_series_equal(result, expected)` |
| ★ `.iloc` | Select by position; slices leave out the end. | `df.iloc[0]` |
| ★ `.round()` | Round to a number of decimals. | `s.round(2)` |
| `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| The formula forgot to add 32 | `return celsius * 9 / 5` | `return celsius * 9 / 5 + 32` |
| One equals sign assigns; two compare | `assert total = 4` | `assert total == 4` |

## What you write in this lecture

- `temperature.py`: the function our first tests check (`to_fahrenheit`)
- `test_temperature.py`: our first two tests (2 tests)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
