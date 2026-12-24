# Module 10, Lecture 05: The Cobalt Control Desk

*Pandas in 10 Days · Day 10 · pandas 3.1.2 · A helper for this lecture: watch it first, then keep this open while you practise.*

The Cobalt Control Desk: a menu loop that checks every answer and never crashes.

## Key ideas

- Run it with `python app/control_desk.py`.
- `ask` turns end of input (Ctrl+D) into `None`, which exits politely.
- Check input with `isdigit()` before `int()`.
- `python -m pytest -q` runs every test you wrote in the course.

## Bug fixes

| The mistake | Wrong | Right |
|---|---|---|
| Check input before converting it | `print(int(answer))` | `print(int(answer) if answer.isdigit() else BAD)` |

## What you write in this lecture

- `app/control_desk.py`: the menu loop (`ask`, `as_count`, `show_products`, `show_customer`, `export`, `run_desk`)
- `app/test_control_desk.py`: tests for the desk (`play`, `fake_input`, `test_bad_input_is_handled`, `test_end_of_input_exits`)

## Practise more

- More bug fixes: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
- More practice: [GrowTechSkill Skill Gym](https://growtechskill.com/skill-gym/)
