#!/bin/sh
# Rebuild the paper. Numerics are cached in data/cache.json (run gen/compute.py first, once; it only fills gaps).
set -e
cd "$(dirname "$0")"
python3 -I gen/paper.py
for i in 1 2 3; do pdflatex -interaction=nonstopmode -halt-on-error fn.tex > /dev/null; done
grep -E "Overfull|Undefined|Warning" fn.log || true
echo "built fn.pdf"
