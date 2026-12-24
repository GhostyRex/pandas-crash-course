# Module 10, Lecture 04: The app: service and views

*Pandas in 10 Days · Day 10 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

The app asks the capstone for the report and only formats it; every line goes through `emit`.

## Key ideas

- `app/application.py` is the one bridge to the pipeline.
- Views never clean or analyse data.
- `emit=print` by default; tests pass `lines.append` to collect the lines.
- A view that calls `print` directly can't be tested.

## pandas commands in this lecture

★ = new in this lecture. The others come from earlier lectures.

| Command | What it does | Example |
|---|---|---|
| `.to_string()` | The whole table as text, nothing cut. | `df.to_string(float_format=lambda v: f"{v:,.2f}")` |
| `.sum()` | Add the values; min_count=1 keeps all-missing as missing. | `df["revenue"].sum()` |
| `.items()` | Label and value pairs, for a loop. | `for label, value in s.items(): ...` |
| `.index` | The row labels. | `s.index` |
| `.loc` | Select by label; slices include the end. | `df.loc[3, "price"]` |

## Examples from the lecture

**The views on the real report** (`example_m10_l04_01.py`)

```python
import sys
sys.path.insert(0, "app")
from application import create_report
from views import (render_customer,
                   render_top_products)
report = create_report()
render_top_products(report, 3)
render_customer(report, "00005")
render_customer(report, "12345")
```

Output:

```text
Top 3 products by revenue
  1. Sampler Box: EUR 3,815.00
  2. Ethiopia: EUR 2,286.00
  3. Colombia: EUR 1,881.00
Customer 00005 (active): 16 orders, EUR 974.50 net
No customer with ID 12345.
```

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| A view must send its lines to emit, not print | `print(f"Total: {total}")` | `emit(f"Total: {total}")` |

## What you write in this lecture

- `app/application.py`: the bridge to the pipeline (`create_report`)
- `app/views.py`: text views (`euros`, `money`, `render_monthly`, `render_top_products`, `render_customer`, `render_quality`)
- `app/test_views.py`: tests for the views (`collect`, `test_views`, `test_render_quality`)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
