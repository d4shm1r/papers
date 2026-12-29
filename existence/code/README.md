# Stress tests for existence.tex (2026-12-11)

All use the standard ladder of `~/book/lab/mejdi_ladder.py` (mpmath, 30-40 digits). Run with system `python3`.

- `stress.py` (~5 min): recursion residual <= 2e-29 and pivot exact at a = 2, e, 3, 1.9, 1.7. Rank order on [1,3]: 0 violations at
  a = 2, e, 3; 166 at a = 1.9 and 309 at a = 1.7 (first at x = 2, as Bases Prop 4.2 predicts). H_z(2) = 4 for all z at a = 2.
  Clock: q(s) = H_{2+s}(a) increasing from a^2 to a^a, q'(1/2) numeric = formula (8 digits) at a = 2.05, e, 2.95.
  N4: resonant coefficient at (1/2, 3/2) = 6.5916737, m(1/2)m(3/2) = m(3/4) = -3.
- `jump.py`: the large relative change over dz = 1e-6 at (z, x) = (4, 2.875), base e, scales linearly in dz (1e-4 ... 1e-12),
  so it is a kink, not a jump: right derivative / left derivative ~ 8e3. Continuity holds.
- `kinks.py`: no rank kinks at non-integer grid points of (2,4) x [0,2.5] at base e.
- `moving.py`, `moving2.py`: rank kinks at non-integer ranks lie on moving curves x*(w), where the x-corner of H_{w-1} at x = 2
  is pulled back. None at base e for w in (3,4) (strip rungs C^1 at e). Present at a = 3, w = 3.5 (dH/dz 0.2169 / 0.2220) and at
  base e, w = 4.5 (dH/dz 1.0332 / 0.5366).

## The smooth ladder (Section 4, Theorem 4.6)
- `smooth_ladder.py` (~10 min): the C-infinity ladder at base e, delta = 0.1. Regular strip ordered in s on x >= 2 (min forward
  difference 0.0488); recursion residual 8e-41; pivot exact; H_3 = a^x to 2e-40; 0 rank-order violations on [1, 2.5], ranks 1..4.5;
  min increment of g_w positive; rank kink at (4, 2.875) before the clock (L 4.6e5, R 1.0e9), none on the old moving curve;
  after the flat clock the rank difference quotients at z = 3, 4 are 0 from both sides.
- `seam_check.py`: one-sided x-derivatives of orders 1-3 at x = 1, 2, 3 (O(h^2) stencils, h = 1e-7, 60 digits) agree to 9 digits
  at ranks 3.5 and 4.25.

## Base 2 (Theorem thm:smooth2)
- `smooth_base2.py` (~10 min): a = 2, delta = 1/8, kappa = 1/4, ramp theta over [3,4]. Recursion residual 1e-40; H_z(1) = 2 and
  H_z(2) = 4 exact for ranks 2..6; every piece increasing (min increment 5e-5 at rank 6: slopes near x = 2 shrink like kappa^rank);
  max slope on [1,2] bounded (28.8 at rank 6, converging); H(y) - y - 1 >= 0.28 on [2,3]; seams agree to 8 digits (orders 1-3).
  The 8 "non-increasing" grid steps are inf vs inf (overflow above 1e30), not failures.
