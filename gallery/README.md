# gallery — figures only (2026-11-06)

`gallery.pdf`: 24 figures, captions only, no title or text. Curves first (Figs 1–19), statistics after (20–24).

```
code/core.py         Kneser tet (Chebyshev table on [-1,0] from ~/book/numerics/kneser_complex_tet.py), slog, exp^t, regular tet_b, style
code/figs_a.py       tet, tet', slog, exp^t, half-exp, time orbits, Schwarzian, Chebyshev decay
code/figs_b.py       disc condition along the flow and for huge bases, towers / b*, t_n (tn.out), small bases, CM derivatives
code/figs_c.py       K1/K2 Arb certificate statistics (~/book/numerics logs), Monte Carlo over random ladders
code/figs_d.py       two ends of sqrt2^x: Abel functions, 1-periodic transition, amplitude sweep; the rank ladder
code/twoends_*.py    mpmath data for figs_d (80 / 110 digits)
data/                computed tables
build.sh             regenerate everything
```

Floating point except where a source certificate is cited. Two observations made here and not in the record:
the transition amplitude |θ₁| for b^x (1<b<η) follows log₁₀|θ₁| ≈ −17.04/(ln μ − ln λ) + 0.41, compared with −4π²/ln10 = −17.15 (Fig. 19);
the Monte Carlo fractions in Figs 20–21 depend on the seed model, but their endpoints are theorems (window, a ≥ 2).
