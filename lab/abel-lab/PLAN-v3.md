# Abel Lab v3: the complex Abel laboratory (plan, for approval)

2026-10-06. The real-line lab (v1–v2.3) covers four of the five layers: map → domain → coordinate → orbit space.
v3 makes the fifth layer, **selection**, visible in the complex plane, where the register's open problems are
(H/C3, R2, R8). The structure follows those layers, not a feature list.

## 0. Design rules

1. **A chart is an object with a domain, a branch and a provenance.** It is never just a function.
   ```
   Chart = { kind: 'koenigs' | 'fatou' | 'kneser' | 'regular-super' | 'pullback',
             anchor: fixed point or end,      domain: predicate + drawable outline,
             cuts: branch lines (drawn, never crossed by interpolation),
             eval(z) -> u | null,             inv(u) -> z | null,
             normalisation: how the additive constant is fixed,
             provenance: { status: 'certified-arb' | 'lean' | 'computed' | 'heuristic',
                           source: script or theorem id, bound: where it applies } }
   ```
   The renderer asks the chart whether z is in its domain. It never assumes A is single-valued.
2. **Three kinds of evidence are kept apart in the UI**, as v1.1 already does for the real line:
   - *the Abel equation*: the residual R_A(z) = A(f(z)) − A(z) − 1, measured and drawn as a map;
   - *accuracy of the chart*: table, series and cancellation errors;
   - *what the object is*: e.g. "C0 is Kneser's tet: certified, |tet − u₀| ≤ 2.3·10⁻⁶ on the core
     (REGISTER 2026-10-04 cont. 15)" or "existence machine-checked (ocac_2 G259)". These are **references
     shown as badges**, not computations the browser performs. Floating evaluation of a certified object in
     the browser is not itself certified, and the badge says so.
3. **Reuse the research numerics; don't reimplement them.** Kneser's tet comes from the certified C0
   approximant `~/book/numerics/c0_u0.json` (u₀(z) = Σⱼ qⱼ/(tⱼ − (s₀+z)), 5920 poles, 450 KB). Rank-4/5
   objects come from `pent_kneser_cache/` exported to JSON. One export script, `export_for_abel_lab.py`,
   keeps it reproducible.
4. **The real lab stays as it is.** v3 is a separate page sharing a copied core, so the finished real lab
   can't break.

## 1. Milestones

### v3.0: complex engine (no new UI; tested in Node like the real core)
- Complex arithmetic and a complex version of the existing parser (exp, principal Log, sqrt, pow, trig).
- Fixed points: seeded Newton, with an argument-principle count per box as a cross-check (the method of
  `tet_fixed_points_count.py`). Multiplier and type: attracting, repelling, parabolic (with petal count),
  indifferent.
- Koenigs charts for 0 < |λ| < 1 (forward iteration) and |λ| > 1 (a local inverse branch found by Newton
  from p; the branch is recorded). Second-order read-off, as in the real core.
- Fatou charts for parabolic points: complex versions of the order-1 and order-2 formulas already in the
  app, one per petal; petal domains recorded.
- A as multivalued: log φ carries an explicit cut, and eval returns null across it.
- **Acceptance tests (Node):**
  - z² + c for c in the main cardioid: |R_A| ≤ 1e-12 on the basin.
  - e^z − 1 at 0: attracting and repelling petals, and the horn map reproduced against `r8_horn_eta.py`
    run on that map.
  - e^z: fixed point L = 0.31813150520 + 1.33723570143i, with multiplier L.

### v3.1: complex Abel plane (two panes, as in the real lab)
- **Left, the z-plane:** orbit z₀, z₁, …; fixed points with their type; basin and petal domains; an optional
  escape-time Julia rendering; the **pulled-back grid** (level lines of Re A at the integers, and of Im A)
  drawn on the z-plane. It shows the fundamental domains as curvilinear strips.
- **Right, the u-plane:** the same orbit as a horizontal translation u ↦ u + 1; the image of the chart's
  domain; the images of the cuts; the **pushed-forward grid**.
- The bridge between panes and the numbered orbit carry over from v1.
- Rendering: a Web Worker (blob) draws tiles progressively at adaptive resolution. The residual map
  log₁₀|R_A| is one toggle away.
- **Acceptance:** dragging z₀ in a basin keeps the u-orbit horizontal with spacing 1. Grid lines never
  cross a cut. The screenshots read in both themes.

### v3.2: Kneser lab for e^z (the flagship)
- **tet:** u₀ on the base strip |Re z| ≤ 1/2, extended by F(z+1) = exp F(z) and F(z−1) = Log F(z) (principal
  Log, cut (−∞, −2]). This is the same evaluation `tet_fixed_points_wide.py` uses.
- **slog = A:** Newton on tet with branch tracking, restricted to a fundamental region. The residual map shows
  where the floating evaluation is good.
- **On screen:** the Kneser domain, the fundamental domain, L and L̄, orbit lines, and the **comparison between
  candidate charts**: Kneser's slog against the two regular (Koenigs) slogs at L and L̄. Their differences
  Δ are periodic, and they tend to constants at ±i∞. That last property is the TK property made visible.
- Certificate badges with their stated domains: C0 = Kneser's tet (certified); tet′(0) = 1.0917 (certified);
  existence and uniqueness on its region (ocac_2 P6, G259/G261); the real-line Kneser theorem (G264–G266).
  All are shown as references.
- **Acceptance:**
  - tet(0) = 1, tet′(0) = 1.0917…
  - |slog(tet(z)) − z| ≤ 1e-6 on the strip.
  - The fixed points and multipliers agree with `tet_fixed_points.py`.

### v3.3: chart-selection lab
- Δ = A₁ − A₂ drawn as a function on the orbit space, the cylinder C/Z (Re u mod 1): domain colouring,
  Fourier modes cₖ against Im u, and the noise floor measured as in v2. The real-line Compare is the slice
  Im u = 0.
- **Acceptance:** reproduce R8's |c₁(1.2)| = 1.324e-7 through the complex machinery. Show Kneser against
  regular-at-L, with its Fourier decay.

### v3.4: rank-5 bridge
- The map becomes tet itself, with fixed points q₄ (real, λ = 6.461, certified), P and z₆ from the register.
  Regular pentation at q₄ against pent_K (loaded from the exported cache); the rank-4 Mather invariant M₄.
- The **welding question** as the frame (local charts → one coherent global chart). Theorem 4.1, TK
  Criterion 1 and C0 are shown as separate certificates with their hypotheses.
- **Acceptance:** reproduce |c₁(M₄)| = 9.437785e-6 and |c₂| = 3.4417e-10 (`mather_m4.py`).

## 2. Decisions needed before starting
1. **Separate page** (recommended) or a mode inside the current app.
2. **Shipping research data in the page:** c0_u0.json (450 KB) and the pent cache as artifact files. The
   artifact is private, but the data travels with any share.
3. **Order:** v3.0 → v3.1 → v3.2 as written (recommended), or v3.0 → v3.2 first with a minimal renderer,
   to reach Kneser sooner.

## 3. Risks
- **Speed of u₀:** 5920 poles per evaluation is about 30 µs, so a 200² tile is about 1.2 s in a worker. If
  that is too slow, the export script precomputes Taylor patches on a disk cover of the strip.
- **Branches of slog:** wrong branch choices give plausible but wrong pictures. Every chart carries its cuts,
  and the residual map is the check.
- **Over-reading certificates:** badges state their domains. Anything outside them is marked "floating,
  uncertified".
- **Scope:** v3.0 and v3.1 together are about the size of v1 and v2 together. v3.2 is the first research
  payoff.
