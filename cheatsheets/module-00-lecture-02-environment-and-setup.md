# Module 00, Lecture 02: Environment and setup

*Pandas in 10 Days · Day 0 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

Set up the course environment once, activate it in every new terminal, and check it with the pre-flight script.

## Key ideas

- Every command in the course is bash: on Windows, run it in WSL's Ubuntu terminal; on Ubuntu, in your normal terminal.
- Get the course once: open your course folder, `pandas-in-10-days`, in VS Code, and in its terminal run `git init -b starter`, `git remote add -t starter origin https://github.com/GhostyRex/pandas-crash-course.git`, `git fetch origin` and `git switch starter`.
- `bash setup.sh` creates `.venv` and installs the pinned packages. It is safe to run again.
- Every new terminal needs `source .venv/bin/activate` before `python`.
- `python preflight.py --quiz` checks your Python basics; `--environment-only` checks the install.
- `import pandas as pd` is the convention every example uses.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| ★ `pd.__version__` | The installed pandas version, as text. | `pd.__version__` |
| ★ `pd.Series` | A labelled column of values. | `pd.Series([12.5, 9.5], index=["Decaf", "Tea"])` |
| ★ `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| ★ `.mean()` | The average. | `s.mean()` |

## Examples from the lecture

**Proves pandas imports and can add up a column** (`check_setup.py`)

```python
# import loads a library; as pd gives it a short name.
import pandas as pd
# pd.__version__ holds the installed version as text.
print("pandas", pd.__version__)
# A Series is one labelled column of values.
prices = pd.Series([12.5, 18.0, 9.5])
# sum() adds up every value in the Series.
print("total:", prices.sum())
```

Output:

```text
pandas 3.1.2
total: 40.0
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A misspelled name: price instead of prices | `print(price.sum())` | `print(prices.sum())` |
| The short name pd was never created | `import pandas` | `import pandas as pd` |

## What you write in this lecture

- `check_setup.py`: proves pandas imports and can add up a column
- `setup_exercise_1.py`: a Series, its sum and mean

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
