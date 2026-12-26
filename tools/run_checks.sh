#!/usr/bin/env bash
# Run the same checks locally and on main. Report every failure in one pass.
set -eu
cd "$(dirname "$0")/.."
status=0
for check in tools/check_*.py; do
    echo "Running $check"
    python3 "$check" || status=1
done
echo "Running tools/tests"
python3 -m unittest discover -s tools/tests || status=1
exit "$status"
