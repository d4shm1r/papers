#!/bin/sh
# Rebuild the paper: generate iterates.tex + iterates-exact.csv (all numbers asserted), then three LaTeX passes.
set -e
cd "$(dirname "$0")"
python3 -I gen/iterates.py
for i in 1 2 3; do pdflatex -interaction=nonstopmode -halt-on-error iterates.tex > /dev/null; done
grep -E "Overfull|Undefined|Warning" iterates.log || true
echo "built iterates.pdf"
