#!/usr/bin/env bash
# Build one paper, or all of them.
#
#   ./build.sh            every paper that has a source
#   ./build.sh hyperops       just that one
#   ./build.sh hyperops --keep   leave .aux/.log in place
set -euo pipefail
cd "$(dirname "$0")"
PAPERS=(abel halfexp hyperops bases uniqueness linearisation framework abelsets stepcounter twoends selection intuitive consequences quasi lineage contributions openproblems kneser)

build_one() {
  local p="$1"
  [[ -f "$p/$p.tex" ]] || { printf '   %-14s (no source yet)\n' "$p"; return 0; }
  ( cd "$p"
    pdflatex -interaction=nonstopmode "$p.tex" >/dev/null || {
      echo "!! $p: pdflatex failed -- see $p/$p.log" >&2
      grep -A2 '^!' "$p.log" | head -20 >&2; exit 1; }
    if grep -qE '^[[:space:]]*\\bibliography\{' "$p.tex"; then
      bibtex "$p" >/dev/null || { echo "!! $p: bibtex failed" >&2; exit 1; }
      pdflatex -interaction=nonstopmode "$p.tex" >/dev/null
    fi
    pdflatex -interaction=nonstopmode "$p.tex" >/dev/null
    grep -q 'Reference.*undefined' "$p.log" && echo "!! $p: undefined references" >&2
    [[ "${KEEP:-}" == "1" ]] || rm -f "$p".{aux,log,out,toc,blg,bbl}
    printf '   %-14s %s\n' "$p" "$(pdfinfo "$p.pdf" 2>/dev/null | awk '/Pages/{print $2" pp"}')" )
}

[[ "${2:-}" == "--keep" || "${1:-}" == "--keep" ]] && export KEEP=1
if [[ $# -gt 0 && "${1}" != "--keep" ]]; then build_one "$1"; else
  echo ">> building the collection"; for p in "${PAPERS[@]}"; do build_one "$p"; done
fi
