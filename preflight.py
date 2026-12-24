#!/usr/bin/env python3
"""Check the student environment and optionally run the Python basics check."""

import argparse
import ast
import importlib
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MIN_PYTHON = (3, 11)
PACKAGE_IMPORTS = {
    "pandas": "pandas",
    "numpy": "numpy",
    "matplotlib": "matplotlib",
    "openpyxl": "openpyxl",
    "pytest": "pytest",
}
DATA_FILES = ("orders.csv", "customers.csv", "products.csv", "refunds.csv")


# ---------- Python basics check ----------
# Each answer is judged by what it does, not by its exact spelling, so any correct answer passes.

def _expression(answer):
    """Parse one Python expression; None if it isn't one."""
    try:
        return ast.parse(answer.strip(), mode="eval").body
    except SyntaxError:
        return None


def _safe_eval(node, names):
    """Evaluate a small expression with no builtins, no calls and no attribute access."""
    for part in ast.walk(node):
        if isinstance(part, (ast.Call, ast.Attribute, ast.Lambda, ast.NamedExpr)):
            return None
    try:
        return eval(compile(ast.Expression(node), "<answer>", "eval"), {"__builtins__": {}}, dict(names))
    except Exception:
        return None


def _keyword(expected):
    return lambda answer: answer.strip() == expected


def _evaluates_to(expected, names=None, node_type=None):
    def check(answer):
        node = _expression(answer)
        if node is None or (node_type and not isinstance(node, node_type)):
            return False
        return _safe_eval(node, names or {}) == expected
    return check


def _opens_data_txt_for_reading(answer):
    text = answer.strip()
    if not text.endswith(":"):
        return False
    try:
        tree = ast.parse(text + "\n    pass")
    except SyntaxError:
        return False
    stmt = tree.body[0] if len(tree.body) == 1 else None
    if not isinstance(stmt, ast.With) or len(stmt.items) != 1:
        return False
    item = stmt.items[0]
    call = item.context_expr
    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "open"):
        return False
    if not (isinstance(item.optional_vars, ast.Name) and item.optional_vars.id == "f"):
        return False
    if not call.args or not (isinstance(call.args[0], ast.Constant) and call.args[0].value == "data.txt"):
        return False
    modes = [a.value for a in call.args[1:2] if isinstance(a, ast.Constant)]
    modes += [k.value.value for k in call.keywords if k.arg == "mode" and isinstance(k.value, ast.Constant)]
    return all(m in ("r", "rt") for m in modes)


BASICS_QUESTIONS = (
    ("Which Python keyword starts a function definition?", "def", _keyword("def")),
    ('Given person = {"name": "Ada"}, what expression looks up "Ada"?', 'person["name"]',
     _evaluates_to("Ada", {"person": {"name": "Ada"}}, ast.Subscript)),
    ("For numbers = [1, 2, 3], write a list comprehension that squares each value.", "[x*x for x in numbers]",
     _evaluates_to([1, 4, 9], {"numbers": [1, 2, 3]}, ast.ListComp)),
    ('Write an f-string that produces "Hello, Ada" using a variable named name.', 'f"Hello, {name}"',
     _evaluates_to("Hello, Ada", {"name": "Ada"}, ast.JoinedStr)),
    ("Which keyword adds a condition inside a for loop?", "if", _keyword("if")),
    ('Write the context-manager line that opens "data.txt" for reading as f.', 'with open("data.txt") as f:',
     _opens_data_txt_for_reading),
    ("What does [10, 20, 30, 40][1:3] return?", "[20, 30]", _evaluates_to([20, 30], node_type=ast.List)),
    ("Which exception should you catch when a requested file does not exist?", "FileNotFoundError",
     _keyword("FileNotFoundError")),
)


def check_answer(number, answer):
    """True when the answer to question `number` (1-8) is correct."""
    return BASICS_QUESTIONS[number - 1][2](answer)


# ---------- environment checks ----------

def check_python_version():
    actual = sys.version_info[:2]
    if actual < MIN_PYTHON:
        return False, f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required; found {sys.version.split()[0]}"
    return True, f"Python {sys.version.split()[0]}"


def check_virtual_environment():
    if sys.prefix != sys.base_prefix:
        return True, f"Virtual environment active: {sys.prefix}"
    return False, "No virtual environment is active. Run: source .venv/bin/activate"


def pinned_versions():
    pins = {}
    for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([A-Za-z0-9_.-]+)==([A-Za-z0-9_.+-]+)", line.strip())
        if match:
            pins[match.group(1).lower().replace("-", "_")] = match.group(2)
    return pins


def check_dependencies():
    pins = pinned_versions()
    errors, found = [], []
    for package, module_name in PACKAGE_IMPORTS.items():
        try:
            module = importlib.import_module(module_name)
        except ImportError as exc:
            errors.append(f"{package} could not be imported ({exc})")
            continue
        actual = getattr(module, "__version__", None)
        if actual != pins.get(package):
            errors.append(f"{package} version {actual}; requirements.txt pins {pins.get(package)}")
        found.append(f"{package} {actual}")
    if errors:
        return False, "; ".join(errors)
    return True, ", ".join(found)


def check_course_data():
    generator = ROOT / "data" / "cobalt_data.py"
    expected = [ROOT / "data" / "generated" / name for name in DATA_FILES]
    if not generator.exists():
        return None, "You write data/cobalt_data.py in Module 01, Lecture 03."
    if not all(path.exists() for path in expected):
        run = subprocess.run([sys.executable, str(generator)], cwd=ROOT, capture_output=True, text=True, check=False)
        if run.returncode:
            detail = run.stderr.strip() or run.stdout.strip() or "generator exited with an error"
            return False, f"Could not generate course data: {detail.splitlines()[-1]}"
    missing = [path.name for path in expected if not path.exists()]
    if missing:
        return False, f"Generated course data is incomplete: {', '.join(missing)}"
    return True, "Cobalt Coffee CSV files are present."


def check_pytest_collection():
    run = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q"], cwd=ROOT,
                         capture_output=True, text=True, check=False)
    if run.returncode == 5:  # pytest's exit code for "no tests collected"
        return None, "No tests yet. You write your first in Module 00, Lecture 03."
    if run.returncode:
        details = (run.stdout + run.stderr).strip().splitlines()
        return False, details[-1] if details else "pytest collection failed"
    summary = next((line.strip() for line in reversed(run.stdout.splitlines()) if "test" in line.lower()),
                   "pytest collection succeeded")
    return True, summary


def run_basics_check():
    print("\nPython basics check: answer each briefly (8 questions).")
    score = 0
    for number, (question, example, _) in enumerate(BASICS_QUESTIONS, 1):
        answer = input(f"{number}. {question}\n> ")
        if check_answer(number, answer):
            score += 1
            print("  Correct")
        else:
            print(f"  Not quite. One correct answer: {example}")
    print(f"\nScore: {score}/8")
    if score < 6:
        print("Before Module 01, review Python functions, collections, loops, files, slicing and exceptions.")
        return False
    print("Basics check passed. You are ready to start Module 01.")
    return True


def report(label, result):
    passed, detail = result
    print(f"[{'PASS' if passed else 'FAIL'}] {label}: {detail}")
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment-only", action="store_true", help="Skip the interactive Python basics check.")
    parser.add_argument("--quiz", action="store_true",
                        help="Run the interactive Python basics check even when stdin is not a terminal.")
    args = parser.parse_args()

    checks = [
        ("Python version", check_python_version()),
        ("Virtual environment", check_virtual_environment()),
        ("Pinned dependencies", check_dependencies()),
        ("Course data", check_course_data()),
        ("pytest collection", check_pytest_collection()),
    ]
    passed = True
    for label, result in checks:
        if result[0] is None:
            print(f"[SKIP] {label}: {result[1]}")
        else:
            passed = report(label, result) and passed

    if not args.environment_only and (args.quiz or sys.stdin.isatty()):
        passed = run_basics_check() and passed
    elif not args.environment_only:
        print("[SKIP] Python basics quiz: run `python preflight.py --quiz` in an interactive terminal.")

    print("\nPre-flight passed." if passed else "\nPre-flight failed. Fix the failures above and run again.")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
