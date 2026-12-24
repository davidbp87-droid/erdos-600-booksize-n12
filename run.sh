#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 verify.py
echo "run.sh OK (SAT/CP-SAT reruns: see README.md; they need python-sat / ortools)"
