#!/usr/bin/env bash
# Student setup for Pandas in 10 Days. Safe to run again.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

echo "== Checking Python =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 was not found. Install Python 3.11 or newer."
  exit 1
fi
if ! python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"; then
  echo "ERROR: Python 3.11 or newer is required. Found: $(python3 --version)"
  exit 1
fi
if ! python3 -c "import venv, ensurepip" >/dev/null 2>&1; then
  echo "ERROR: Python's venv package is missing."
  echo "On Ubuntu/WSL run: sudo apt install -y python3-venv"
  exit 1
fi
echo "Found $(python3 --version)"

echo "== Creating or reusing .venv =="
if [ ! -d .venv ]; then
  python3 -m venv .venv
  echo "Created .venv"
else
  echo "Reusing .venv"
fi

# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install -r requirements.txt

echo "== Running the environment pre-flight =="
python preflight.py --environment-only

echo
echo "Setup complete. In each new terminal, run:"
echo "    source .venv/bin/activate"
echo
echo "Then run the full pre-flight, including the Python basics check:"
echo "    python preflight.py"
echo "and continue with Module 00, Lecture 03 (your first test)."
echo
echo "A cheatsheet for every lecture is in the cheatsheets folder: start with cheatsheets/README.md."
