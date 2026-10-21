# data/

- `c0_u0.json`: a copy of `~/book/numerics/c0_u0.json` (written by `c0_export_u0.py`, 2026-10-04). It holds the C0
  approximant u₀(z) = Σⱼ qⱼ / (tⱼ − (s₀ + z)) of Kneser's tet: lists of [re, im] for t and q (5920 each), and s₀.
  Status, from `plan/REGISTER.md` (2026-10-04 cont. 13–15): |tet − u₀| ≤ 2.3·10⁻⁶ on the core |Re z| ≤ ½,
  |Im z| ≤ 4, certified in Arb, conditional on the independent check of the C0 existence lemma (C0-SPEC §15). The
  identification C0 = Kneser's tet is certified by the ζ curve. The Kneser tab evaluates u₀ in floating point;
  those browser numbers are not certified.
- To refresh: copy the file again after re-running `c0_export_u0.py`.
