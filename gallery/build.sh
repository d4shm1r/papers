#!/usr/bin/env bash
# Regenerate every figure and the PDF. build_tet.py (Kneser table) and twoends_*.py (mpmath, ~2 min) are run only if their data is missing.
set -e; cd "$(dirname "$0")/code"
[ -f ../data/tet_cheb.npz ] || python3 build_tet.py
[ -f ../data/twoends_sqrt2.npz ] || python3 twoends_data.py
[ -f ../data/twoends_sweep.npy ] || python3 twoends_sweep.py
for f in figs_a figs_b figs_c figs_d; do python3 $f.py; done
cd .. && pdflatex -interaction=nonstopmode gallery.tex >/dev/null && pdflatex -interaction=nonstopmode gallery.tex | grep Output; rm -f gallery.aux gallery.log
