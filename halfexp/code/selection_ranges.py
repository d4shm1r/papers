#!/usr/bin/env python3
"""selection_ranges.py -- the table of construction.tex, Remark (selection ranges).  2026-09-26.

Runs halfiterate_selection.verified_extreme for each shape property, J <= 8, with a feasibility
margin of 2.5e-4 on the 42000-point grid.  Needs tet_table.npz (python3 make_tet_table.py).
verified_extreme2 (strict margin on the core grid only) gives identical ranges.

About 15 minutes.  The ranges are INNER approximations: explicit feasible solutions found by a
local optimiser (scipy SLSQP) over spline fits, so lower bounds on how far each property lets
g(0) move, not certified extrema.
"""
import time
import halfiterate_selection as H

ROBUST, JMAX = 2.5e-4, 8


def main():
    t0 = time.time()
    for prop in ('convex', 'schwarz', 'logconcave'):
        lo = H.verified_extreme(prop, JMAX, +1, robust=ROBUST)
        hi = H.verified_extreme(prop, JMAX, -1, robust=ROBUST)
        print(f"{prop:10s}: [{lo[0]:.6f}, {hi[0]:.6f}]  width {hi[0] - lo[0]:.2e}  "
              f"margins {lo[1]:.1e}/{hi[1]:.1e}  shrink {lo[2]:.3f}/{hi[2]:.3f}  [{time.time() - t0:.0f}s]",
              flush=True)


if __name__ == "__main__":
    main()
