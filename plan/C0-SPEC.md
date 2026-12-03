# C0: a certified evaluator of Kneser's tet. Specification

*2026-10-04. Feeds `R2-AUDIT.md` §3 (critical path C0 → C1). This is a specification, not code. Prior
record read first: `halfexp/code/kneser_value_at_zero.py` (the rank-4 Cauchy scheme),
`~/book/numerics/kneser_x1_arb.py` (Arb certificates for `L` and the Koenigs map at `L`), *Abel* Lemma 4.4
(tail), *Uniqueness* Thm 8.2 (TK relative to a domain). Design rule: certify no more of `tet` than the two
downstream proofs consume.*

## 0. What is consumed downstream

| consumer | needs | where `tet` is evaluated | accuracy |
|---|---|---|---|
| M1: `λ = tet′(q₄) > 1` | a bracket `q₄ ∈ [−1.86, −1.84]` and `tet′ > 0.16` on `[−0.86, −0.84]` | through `tet(x) = log tet(x+1)` and `tet(x) = log log tet(x+2)`: **real** `x+2 ∈ [0.13, 0.17]` | ~`10⁻³` absolute suffices (true `tet′(−0.85) ≈ 1.0`) |
| Prop 8.6: `pent_L` regular along `γ + m*` up to `b₁ + m*` | `pent_L = Ψ_{q₄}(λ^{w})`, with `Ψ_{q₄}` from the Taylor data of `tet` at `q₄`, then `tet`-iterates; values up to `pent_L(w_b) = −1.454 + 2.430 i` | **complex** `tet` on a compact set, all reducible by the functional equation to the core box `|Re z| ≤ ½`, `|Im z| ≤ 3` | ~`10⁻⁶` (boundedness and single-valuedness on a circle; the margin is large) |
| C1 (later): input `tet` for the rank-5 Cauchy solve | complex `tet` on the rank-5 frame | the same core box, iterated | to be fixed by C1's own budget |

**So C0's certified output is:** an enclosure of `tet` and `tet′` on the core box `B = {|Re z| ≤ ½, |Im z| ≤ 3}`,
together with a proof that the enclosed function is Kneser's `tet`. Everything else is derived from `B` by
the functional equation in Arb, where exp and principal log are rigorous.

## 1. Why the existing scheme cannot be certified as it stands

- The scheme takes `h_j = F(i y_j)` as unknowns and imposes (a) `Φ(iy) = h` (Cauchy consistency) and (b)
  `Φ(½+iy) = exp Φ(−½+iy)` (the functional equation). That is `2N` equations for `N` unknowns, solved by least
  squares. Newton–Kantorovich needs a square problem.
- (a) alone is square but **does not characterise `tet`**. Its docstring records a quadratically convergent
  spurious root (`κ(0) = 0.4560`).
- In the continuum, (a) also fails to imply the functional equation. The Cauchy integral of arbitrary edge
  data need not have that data as its boundary values.

Decision: reformulate with the functional equation as *the* equation, and make holomorphy structural.

## 2. The formulation: the seam problem

**Domain.** The closed strip `S = {−½ ≤ Re z ≤ ½}`, glued into a cylinder by `z ~ z + 1`. The *seam* is
`σ = {Re z = −½}`, identified with `{Re z = ½}`. Two regions:
- the **core** `S_Y = S ∩ {|Im z| ≤ Y}`;
- the **tails** `S ∩ {|Im z| ≥ Y − η}`, overlapping the core in a band of height `η`.

**Unknowns** `u = (F, p)`:
- `F` holomorphic on a neighbourhood of `S_Y`, conjugate-symmetric (`F(z̄) = conj F(z)`, which makes reality
  on `ℝ` structural);
- `p` holomorphic on a disc `|ξ| ≤ ρ`, `ξ = e^{2πiz}`, with the upper tail `F = Ψ_L(e^{ℓz} p(e^{2πiz}))`.
  Here `Ψ_L` is the Poincaré function of exp at `L` (entire; `χ_L = Ψ_L^{−1}` near `L`), and `ℓ = L`
  (`log L = L`). The lower tail is the conjugate.
- The functional equation holds identically in the tails, since `χ_L ∘ exp = L·χ_L` and `p` is 1-periodic.
  This is *Abel* Lemma 4.4's normal form, built in.

**Equations** `G(u) = 0`:
- (E1) **seam:** `F(½ + iy) − exp F(−½ + iy) = 0` for `|y| ≤ Y`;
- (E2) **matching:** `F − Ψ_L(e^{Lz} p(ξ)) = 0` on the overlap segment `Im z = Y`, `|Re z| ≤ ½`, with
  the conjugate below automatic;
- (E3) **normalisation:** `F(0) − 1 = 0`. This removes the shift `z ↦ z + s`.

**Why this is the right problem.** If `G(u) = 0`, then:
- `F` and its tails glue across the seam into a function holomorphic on the cylinder (Painlevé/Morera
  across `σ`);
- the functional equation extends it to a superexponential on `ℂ ∖ (−∞, −2]`;
- it is real on `ℝ` and tends to `L` at `+i∞`.

## 3. The approximate inverse (the design's key point)

At an exact solution, the linearisation of (E1) is `v(z+1) − e^{F(z)} v(z) = r(z)` on `σ`. Substituting
`v = F′·w` and using `F′(z+1) = e^{F(z)} F′(z)` turns it into the **additive jump problem on the cylinder**:

        w(z + 1) − w(z) = s(z) := r(z) / F′(z + 1)      on σ.

- **Solution.** The periodic Cauchy transform:
  `w(z) = (1/2i) ∫_σ s(t) cot(π(t − z)) dt` (plus a constant).
- **Uniqueness.** Bounded solutions are unique up to that constant. A 1-periodic holomorphic bounded `w` on
  the cylinder is constant (Liouville in `ξ`), and the constant is the shift that (E3) removes. This is the TK
  uniqueness proof, read as an inverse.
- **The approximate inverse.** At the numerical `F₀`, define
  `A := M_{F₀′} ∘ 𝒞_cot ∘ M_{1/F₀′(·+1)}`, completed by the tail and normalisation blocks.
  The defect `F₀′(z+1) − e^{F₀(z)} F₀′(z)` is of the size of the residual. It enters only `‖I − A·DG(u₀)‖`.

## 4. The space and the three Newton–Kantorovich quantities

**Space.** On `σ`, `𝒞_cot` has a principal value, so sup norms are wrong.
- Use the Sobolev space `H¹(σ)`, with an exponential weight `e^{β|y|}`, `0 < β < Im L`, matching the
  decay `F − L ∼ c e^{Lz}`.
- `H¹` in one variable is a Banach algebra, so `exp` is controlled.
- The Hilbert/cot transform is bounded on `H¹` with explicit norm. On `L²` the Hilbert transform is an isometry.
- The core function is determined by its seam data, so the norm of `F` is the norm of its edge traces.
- Tails: the weighted `ℓ¹` norm on the Taylor coefficients of `p`.

**The three certified quantities** (radii-polynomial form):

| quantity | definition | how it is enclosed |
|---|---|---|
| `ε` (residual) | `‖A·G(u₀)‖` | `u₀` = the existing solver's Cauchy sum `Φ_N`, an explicit rational function, holomorphic on `S_Y` (its nodes lie at `Re = ±1`). The seam residual is evaluated in Arb on a cover of `|y| ≤ Y` by intervals, with Taylor models in `y`. The tails `Ψ_L(e^{Lz}p₀)` use the Arb Koenigs certificate at `L` (`kneser_x1_arb.py`) |
| `Z₀, Z₁` (inverse bound) | `‖I − A·DG(u₀)‖ ≤ Z₀ + Z₁ < 1` | a finite part (low modes, a matrix enclosed in Arb) plus a tail part bounded analytically (the smoothing of `𝒞_cot` off the diagonal) |
| `Z₂` (Lipschitz) | `‖A(DG(u) − DG(u₀))‖ ≤ Z₂‖u − u₀‖` on `B(u₀, r*)` | explicit: `exp″ = exp` on the `H¹`-ball gives `‖e^{F₀}‖·e^{c r*}·‖A‖`; `Ψ_L″` on the tail disc from the Koenigs certificate |

**Radii polynomial.** Find `r > 0` with `Z₂ r² − (1 − Z₀ − Z₁) r + ε < 0`. Then there is a unique zero of `G` in
`B(u₀, r)`. Target: `r ≤ 10⁻⁶` in `H¹`, which gives sup-norm `≲ 10⁻⁶` on `B` by the `H¹ ⊂ L^∞` constant and
interior Cauchy estimates (`F′` included).

## 5. Identifying the certified solution with Kneser's tet

The zero of `G` is *a* superexponential, holomorphic on the cylinder, real on `ℝ`, `→ L` at `+i∞`, with
`F(0) = 1`. That it is Kneser's needs a uniqueness theorem whose hypotheses can be checked on the enclosure:
- **Trappmann–Kouznetsov.** Their hypotheses include injectivity of the Abel function on a region whose image
  covers a strip. Certify injectivity of `F` on the core strip by Darboux–Picard on certified boundary values:
  a winding-number computation in Arb, as `pent_univalent.py` does in floating point. The tail injectivity
  comes from the `ℓz + log c + O(e^{−2πy})` form.
- **Alternatively**, the uniqueness of the seam problem itself (§3, Liouville) plus TK's characterisation of
  Kneser's tet by the end condition. **Re-read TK's exact hypotheses before relying on either route.**

## 6. Extraction (the deliverables)

1. **`λ > 1`.** Enclose `tet(x)` and `tet′(x)` for `x ∈ [0.13, 0.17]` from the certified `F`. Then
   `tet(x − 2) = log log tet(x)`, giving the sign change of `tet(x) − x` on `[−1.86, −1.84]` (the bracket for
   `q₄`), and `λ = tet′(q₄ + 1)·e^{−q₄} > 1`.
2. **Prop 8.6's compact set.** Enclose the Taylor coefficients of `tet` at `q₄` (Cauchy estimates on a disc
   in `B` after shifting by 2), then `Ψ_{q₄}` on a disc, then `pent_L` along `γ + m*` and on the circles about
   `b₁ + m*`. Single-valuedness: certified winding/argument checks on the circles.
3. **C1 interface.** A function `tet_arb(z)` returning a ball for `z ∈ B` and, by the functional equation,
   anywhere it is needed.

## 7. Risks and open design choices, in order of danger

1. **Fredholm structure of `G`.** §3 shows the linearisation is invertible modulo the shift *at an exact
   solution*. That `‖I − A·DG(u₀)‖ < 1` is achievable at `u₀` is expected (the defect is `~10⁻¹³`) but unverified.
2. **The seam is where the puncture lives?** The Kneser/`θ` route has a puncture at integers. In this
   formulation `F` is holomorphic on the closed strip `|Re z| ≤ ½` (its singularities are at `−2, −3, …`), so
   the puncture should not appear. **Check that no singularity of `tet` lies within the `H¹`-weight's reach of
   `σ`.**
3. **Tail matching (E2).** The overlap must be long enough for `p`'s series to converge with a usable `ρ`.
   The existing scheme uses `Y₀ = 14` with one tail term (error `~10⁻¹⁶`). With `p` as an unknown, `Y ≈ 4–6`
   should do, but `ρ`, `η` and `β` must be chosen together.
4. **Weights versus the inverse.** `1/F₀′(·+1)` grows like `e^{Im L·|y|}` in the core. The tails take over
   before this matters, but `β` and `Y` must make the core block's norm moderate.
5. **Tooling.** python-flint 0.9 (Arb) is in `~/book/numerics/.venv` but numpy is not. Install numpy there,
   or keep the float solver in the system Python and pass `u₀` as exact rationals.

## 8. Order of work

1. Re-read TK's hypotheses (§5). Decide the identification route.
2. Prototype `G`, `DG` and `A` in **floating point** on the seam formulation, starting from `Φ_N`. Measure
   `ε`, `‖I − A·DG‖` and the decay of `A`'s matrix. This decides risks 1–4 before any Arb code.
3. Choose `Y, η, ρ, β` and the discretisation of `H¹(σ)` (Chebyshev on `|y| ≤ Y`, or Fourier after a map).
4. Arb implementation: `ε`, then `Z₀, Z₁`, then `Z₂`, then the radii polynomial.
5. Univalence certificate (§5), then extraction (§6.1 first: it is the cheapest end-to-end test).

## 9. Floating-point prototype, 2026-10-04 (`~/book/numerics/c0_seam_proto.py`, `c0_seam_proto2.py`, `c0_tail_proto.py`)

| risk | result |
|---|---|
| 1, inverse | **Benign, structurally.** With `v = F₀′ w`, `DG(A r) = r + D·w₋` exactly, where `D = F₀′(·+1) − e^{F₀}F₀′` is the defect of the differentiated functional equation. Test: the jump of `w` reproduces `s` to `1.2·10⁻¹⁶`, `DG(A r) = r` holds to `1.1·10⁻¹⁴`, and `sup|w|/sup|s| = 0.89` (contour shifted by 0.2) |
| 2, singularities near the seam | none within reach: the seam residual is uniform on `Re = −½ ± 0.1` |
| 3, tails | **The solver's own tails are unusable**: residual `10⁻⁷` beyond `y ≈ 8` (coarse panels), and `F₀′` hits a noise floor (`≈ 8·10⁻⁶`) above `y ≈ 10`, so `1/F₀′` is meaningless there. **The Koenigs tail is tiny**: `p = χ_L(tet z)e^{−Lz}` has constant term `c = 1.717640195946 − 2.384443011729 i`, stable to 12 digits on `Im z = 2…6`, no negative modes (`10⁻¹²`), and `|a₁| ≈ 0.366`, `|a₂| ≈ 0.21` (radius 1 in `ξ`, from the real-axis puncture). At `Y = 4`, keeping `(c, a₁)` leaves a truncation `≈ 10⁻²³` |
| core resolution | the solve with `hfine = 0.125, n = 20` gives a seam residual `≤ 7.6·10⁻¹⁵` on `|y| ≤ 6`, including `Re = −½ ± 0.1`. The default `hfine = 0.25` fails beyond `y ≈ 4` |
| 4, weights | at `Y = 6`: `sup|1/F₀′| ≈ 8·10²`, `sup|r/F₀′| ≈ 10⁻¹¹` |

**The estimate closes with a wide margin** (float, in the variable `w = v/F₀′`):
- residual `ε ≈ 10⁻¹¹`;
- inverse defect `Z₀ + Z₁ ≈ 10⁻¹¹`;
- `Z₂ ≈ sup|F₀′|·‖cot‖ ≈ 1.5`, since the second-order term is `e^{F₀}(F₀′w)²/2` and dividing by `F₀′(·+1) = e^{F₀}F₀′` leaves `F₀′w²/2`.

The radii polynomial `1.5r² − r + 10⁻¹¹ < 0` holds for every `r` from about `10⁻¹¹` to `0.67`.

**Decisions.**
- Core height `Y = 4`, with an overlap to 6; seam neighbourhood `a = 0.1`.
- Tail unknowns: `(c, a₁)`.
- `u₀` is the Cauchy sum `Φ_N` of the `hfine = 0.125, n = 20` solve. It is an explicit rational function, so
  Arb can evaluate it exactly once its nodes, weights and `h` are rounded to dyadic rationals.
- Norm: weighted sup on the seam neighbourhood. Shifting the contour avoids the principal value, and
  `‖w‖ ≤ ½·sup|cot|·∫|s| + sup|s|`. `H¹` is not needed.

**What remains is rigour, not analysis.** In order of work:
1. Enclose `ε` over the continuum `|y| ≤ Y` with Taylor models, not samples.
2. Enclose `D` the same way.
3. Bound the cot transform rigorously, including the tail where `s ≡ 0` exactly by construction.
4. Enclose `Ψ_L` on the tail disc, starting from the existing Arb certificate at `L`.
5. Identification (§5; re-read TK).
6. Extraction (§6).

## 10. Step 1 done: certified seam residual (2026-10-04)

`~/book/numerics/c0_export_u0.py` writes `u₀ = Φ_N` as 5920 poles and weights in IEEE doubles, i.e. exact dyadic
rationals, in `c0_u0.json`. So `u₀` is a *defined* rational function, exactly conjugate-symmetric (every weight
pair is bitwise conjugate). `~/book/numerics/c0_arb_residual.py` (python-flint/Arb, 160 bits) covers the seam by
discs of radius 0.02:
- exact centre Taylor coefficients to order 30;
- beyond that, majorant tails: the pole part by `Σ|q_j|/d_j·(δ/d_j)ⁿ`, and the exp part by
  `|e^{B₀}|·exp(m(δ′))/δ′ⁿ` with `δ′ = 0.4` (every pole ≥ 0.77 from the left point).

An earlier version enclosed the order-12 coefficient by evaluating it over the cell ball. Arb overestimated it
at about `10⁹`, so that was replaced.

| range | `sup|r|` | `sup|D|` | `inf|F₀′(z+1)|` | `sup|r/F₀′(z+1)|` |
|---|---|---|---|---|
| `|Im z| ≤ 4` | `1.56·10⁻¹⁶` | `6.4·10⁻¹⁶` | `0.0220` | `2.71·10⁻¹⁵` |
| `|Im z| ≤ 6` | `2.05·10⁻¹⁶` | `7.3·10⁻¹⁶` | `0.00151` | `8.82·10⁻¹⁴` |

Also `|F₀(0) − 1| ≤ 3.03·10⁻¹⁵`. Run times are 49 s and 73 s. **These are rigorous for the seam line itself.**

Still to do for `ε`:
- the same on the boundary of the seam neighbourhood `Re z = −½ ± a`, `a = 0.1` (maximum principle), if the
  norm is the neighbourhood sup;
- the tail matching (E2), which needs `Ψ_L` enclosed (from `kneser_x1_arb.py`).

**Neighbourhood (certified, same day).** On the boundary of `|Re z + ½| ≤ 0.1`, `|Im z| ≤ 6` (313 cells), hence
on the whole rectangle by the maximum principle:
- `sup|r| ≤ 1.63·10⁻¹⁴`;
- `sup|D| ≤ 4.01·10⁻¹²`;
- `inf|F₀′(z+1)| ≥ 0.00146`;
- `sup|r/F₀′(z+1)| ≤ 8.76·10⁻¹²`.

Run: `c0_arb_residual.py 6.0 nbhd`, 108 s.

**The closure, with the certified numbers.** Shift the contour by `c′ = 0.05` inside the neighbourhood. Then
`|cot(π(t−z))| ≤ 1/sin(πc′) ≈ 6.39`. The seam residual vanishes beyond `Y` in the C0 formulation, where the tail
form is exact. So `‖w‖ ≤ ½·6.39·2Y·sup|s| + sup|s|`, i.e. `‖A‖ ≲ 40` in the `w`-norm. Hence:
- `ε ≲ 40 · 8.8·10⁻¹² ≈ 3.5·10⁻¹⁰`;
- `Z₀ + Z₁ ≲ 40 · (4·10⁻¹² / 0.00146) ≈ 1.1·10⁻⁷`;
- `Z₂ ≈ 40 · sup|F₀′| ≈ 64`.

The radii polynomial `64r² − (1 − 10⁻⁷)r + 3.5·10⁻¹⁰ < 0` holds for `r ∈ (3.5·10⁻¹⁰, 0.0156)`. **Not yet a
proof**, for three reasons:
1. the inverse lemma (the cot construction on the cylinder, with the tail and normalisation blocks) must be
   written out with its exact constants;
2. the tail matching (E2) needs `Ψ_L` enclosed;
3. `sup|F₀′|` must itself be certified (it comes out of the same series).

## 11. Identification with Kneser's tet: TK's hypotheses, read (2026-10-04)

Source: Trappmann–Kouznetsov, *Uniqueness of holomorphic Abel functions at a complex fixed point pair*,
arXiv:1006.3981.
- **Definition 3.** An *initial curve* `γ` joins two fixed points of `F`; `γ` and `F∘γ` are injective and
  disjoint. The *initial region* `H` is bounded by `γ ∪ F(γ)`.
- **Lemma 4.** For `exp` (any `b > e^{1/e}`), the segment `ℓ(t) = Re L + i Im L·t`, `−1 < t < 1`, is an initial
  curve.
- **Criterion 1.** `α` is holomorphic and injective on `H`, `α(d) = 0`, and `⋃_k (α(H) + k) = ℂ`.
- **Theorem 1.** At most one `α` satisfies Criterion 1. (The proof: `α₂∘α₁⁻¹` commutes with `+1`, hence it is
  entire with an entire inverse, hence linear.)
- **Theorem 5.** Kneser's `Ψ` satisfies Criterion 1 on `H = {Re z ≥ Re L, |z| ≤ |L|} ∖ {L, L̄}`, with `d = 1`.
- **Criterion 2** (`γ` rectifiable): if `ζ = α∘γ` is injective, `ζ ∩ (ζ+1) = ∅` and `Im ζ(t) → ±∞`, then
  Criterion 1 holds. Boundary injectivity gives univalence on `H`.
- **Criterion 3:** `Im α(γ(t))` strictly increasing with limits `±∞` implies Criterion 2.

**Consequence for C0. §5's univalence certificate is replaced by a curve certificate.** Let `F` be the
certified solution (cylinder strip, extended by the functional equation). Certify a continuous curve `ζ` with
`F(ζ(t)) = ℓ(t)` for all `t ∈ (−1, 1)` and `Im ζ` strictly increasing to `±∞`:
- interval Newton (Krawczyk) on a grid in `t`, plus continuation between grid points;
- near `t = ±1`, use the Koenigs tail form `F = Ψ_L(e^{Lw} p(ξ))`, which gives `Im ζ → ±∞`.

Then:
- `F` maps `∂R` (`R` the region between `ζ` and `ζ+1`) onto `∂H` once: `ζ ↦ ℓ` by construction,
  `ζ+1 ↦ exp∘ℓ` by the functional equation, and the ends to `L, L̄`;
- by the argument principle `F : R → H` is biholomorphic, so `α = F⁻¹` is holomorphic and injective on `H`;
- `α(1) = 0` because `F(0) = 1`;
- Criterion 3 holds, so Criterion 1 holds, so by Theorem 1 `α` is Kneser's slog and `F` is Kneser's tet.

`ζ` passes near `Re w ≈ −0.6` (`F(−0.6) ≈ Re L = 0.318`), left of the seam. There `F = Log F(·+1)`, principal
branch, by continuity from `ℝ`.

**Literature dependence.** This uses TK Theorem 1 (a proved theorem) and Theorem 5 (that Kneser's function
satisfies Criterion 1; TK prove it from Kneser's construction). It does not need (H) or the Lean development.

## 12. Tail certified (2026-10-04, `~/book/numerics/c0_arb_tail.py`, 4 s)

The tail form is `F = Ψ_L(e^{Lz} p₀(ξ))` with `p₀ = c + a₁ξ`, where `c` and `a₁` are exact doubles in
`c0_tail_p0.json`:
- `c = 1.7176401959461 − 2.3844430117300 i`, stable to 11 digits across fits on `Im z = 2, 2.5, 3`;
- `a₁ = −0.153712 + 0.332368 i`.

Like `u₀`, these are part of the definition of the approximate solution.

| item | certified |
|---|---|
| `L` | Krawczyk enclosure, radius `~10⁻²¹` |
| (T1) Koenigs bound at `r₀ = 0.1` | `K_T ≤ 1.8306`; `Ψ_L` holomorphic and univalent on `|v| < ρ = 0.08169` (Rouché) |
| (T2) the tail lands in the disc | `sup_{Im z ≥ 4, |Re z| ≤ 0.6} |e^{Lz}p₀(ξ)| ≤ 0.01691 < ρ`, so the tail is defined and satisfies the functional equation exactly |
| (T3) matching on `Im z = 4`, `|Re z| ≤ 0.6` | `sup|χ(u₀) − e^{Lz}p₀| ≤ 4.44·10⁻¹²` (32 cells; `χ` by its Koenigs series to order 30, coefficients exact, remainder from `|b_k| ≤ (r₀ + K_T r₀²)/r₀ᵏ`); `sup|u₀ − L| ≤ 0.0190` there |

**C0 status.** The residual blocks are all certified:
- seam: `≤ 8.8·10⁻¹²` weighted, on the neighbourhood;
- matching: `≤ 4.4·10⁻¹²` in `χ`;
- normalisation: `≤ 3.0·10⁻¹⁵`.

The identification route is fixed (§11). Remaining:
1. **the inverse lemma, written out with exact constants.** The cot construction on the cylinder with the
   matching block (the tail perturbation enters through `p`, a 2-dimensional unknown `δc, δa₁`, plus `δp`'s higher
   modes, which are zero in the ansatz) and the normalisation block;
2. a certified `sup|F₀′|` on the neighbourhood (for `Z₂`);
3. the Newton–Kantorovich assembly;
4. the curve `ζ = F⁻¹(ℓ)`, certified;
5. extraction: `λ > 1`, then Prop 8.6's compact set.

## 13. The existence lemma: a contraction, with explicit constants (2026-10-04)

§3's Newton–Kantorovich operator, written out, has two defects. Both are repaired here, and the result is a plain
contraction for a *shift correction* `φ`.

**Setting.** Work on the cylinder `𝒵 = ℂ/ℤ`, with fundamental strip `−½ ≤ Re z ≤ ½`.
- The **core** is `|Im z| ≤ Y`, with `F₀ = u₀`; the **caps** are `|Im z| ≥ Y`, with `F₀ = F_t := Ψ_L(e^{Lz}p₀(ξ))`
  (conjugate below).
- The **cut** `Γ` consists of the seam segment `σ_Y = {Re z = −½, |Im z| ≤ Y}` and the two interface circles
  `C_{±Y} = {Im z = ±Y}`. They meet at the corners `−½ ± iY`.
- The unknown `φ` is holomorphic and bounded on `𝒵 ∖ Γ`, continuous up to `Γ` from each side. Norm: `‖φ‖ = sup|φ|`.
- The candidate is `F := F₀ ∘ (id + φ)`, sector by sector.

**The exact jump relations.** `F` is a superfunction (holomorphic on the cylinder, `F(z+1) = exp F(z)`) iff:
- on `σ_Y`: `u₀(z + 1 + φ_R) = exp u₀(z + φ_L)`, where `φ_R, φ_L` are the values from the right and left edges of
  the strip. Equivalently, `Δ := φ_R − φ_L` solves `u₀(w + 1 + Δ) − u₀(w + 1) = −r(w)` at `w = z + φ_L`;
- on `C_{±Y}`: `F_t(z + φ_cap) = u₀(z + φ_core)`. Equivalently, `Δ₂ := φ_cap − φ_core` solves
  `F_t(w + Δ₂) − F_t(w) = μ(w)` at `w = z + φ_core`, where `μ := u₀ − F_t` (the matching defect in `F`-coordinates).

In the caps the functional equation is exact and `φ` is 1-periodic, so there is no jump there.

**Defect 1 (domain loss), and its repair.** The jump at a point `z` depends on `φ` only through the *one-sided
value at the same point*, inside the explicit functions `r` and `u₀′`. Those are rational and certified on a
neighbourhood. The left value continued across `σ` is `φ − Δ`, by the jump relation itself, so `Δ(z)` is
defined pointwise for `z ∈ N_a` by a scalar implicit equation. That equation is a contraction, because
`|∂Δ/∂Δ| ≲ |r′|/|u₀′| ≤ 3·10⁻⁹`. The Cauchy transform then needs the jump on `N_a` and returns `φ` on all of
`𝒵 ∖ Γ`. Nothing shrinks.

**Defect 2 (corners), and its repair.** For a general input `φ` the computed jumps at a corner need not sum to
zero, and the Cauchy transform of non-compatible jump data is log-singular there. Fix: let `β` be a fixed
function, analytic on `N_a`, supported near the corner on `σ_Y`, with `β(corner) = 1`, and use the jump data
`J(φ) − s(φ) β`, where `s(φ)` is the corner sum of the computed jumps. The modified data is compatible, so the
transform is bounded.

At a fixed point, `s = 0` automatically. Matching (both halves of `C_Y`) and the cap's functional equation are
exact, so the chain
`F(A) = F(B)`, `F(C) = exp F(B)`, `F(D) = F(C)`
gives `F(D) = exp F(A)` at the corner: the core seam relation holds there exactly. So the fixed points of the
modified map are exactly the true solutions.

**The map.** `T(φ) := 𝒞_Γ[J(φ) − s(φ)β] + κ(φ)`, where:
- `𝒞_Γ[j](z) = (1/2i)∫_Γ j(t) cot(π(t − z)) dt` is the cylinder Cauchy transform;
- the constant `κ(φ)` enforces `F(0) = 1`, as the scalar root of `u₀(𝒞[⋯](0) + κ) = 1`.

The map preserves conjugate symmetry, so the fixed point is real on `ℝ`.

**Lemma (contraction).** Write `ℓ_a = 2Y + 2a + 2` for the length of `Γ` deformed by `a` inside `N_a`, and
`κ_a = max(1/sin πa, coth πa)` for the kernel bound at distance `a`. Set:
- `C_Γ = 1 + ½ κ_a ℓ_a` (the bound on `𝒞_Γ`, by shifting the contour away from `z` by `a`);
- `C_T = C_Γ (1 + 4‖β‖) + 1/inf|u₀′(0)|` (the corner term, plus the normalisation);
- `j₀ = sup_{N_a} |J(0)|`, bounded by `2 sup|r/u₀′(·+1)|` on the seam and `2 sup|μ/F_t′|` on `C_{±Y}`, by Rouché
  from `|r|, |μ| ≪ inf|u₀′|²/sup|u₀″|`;
- `Λ = sup_{N_a} |∂J/∂φ|`, bounded by `(sup|r′| + sup|r| sup|u₀″|/inf|u₀′|)/inf|u₀′|` on the seam, and likewise
  with `μ, F_t` on `C_{±Y}`.

If `q := C_T Λ < 1` and `ϱ := C_T j₀/(1 − q)` is small enough that the shifts `z + φ` stay inside the certified
neighbourhoods, then `T` has a unique fixed point in `{‖φ‖ ≤ ϱ}`. That fixed point gives Kneser-type
superfunction data `F` with `|F − F₀| ≤ sup|F₀′| ϱ (1 + o(1))`.

**Numbers with `Y = 4`, `a = 0.1`, `‖β‖ = 1`:**
- `κ_a = coth(0.1π) = 3.29`, `ℓ_a = 10.2`, so `C_Γ = 17.8` and `C_T ≈ 90`;
- seam: `j₀ ≤ 2 · 8.8·10⁻¹²` and `Λ ≤ 3·10⁻⁹`;
- interface: `μ` in `F`-coordinates is `≤ |Ψ_L′| · 4.4·10⁻¹² ≈ 5·10⁻¹²` on the segment, and `inf|F_t′| ≈ 0.02`,
  so `j₀ ≲ 5·10⁻¹⁰`. **Still to certify on the band `|Im z − Y| ≤ a`**, not just the segment.
- Hence `q ≈ 3·10⁻⁷` and `ϱ ≈ 4.5·10⁻⁸`, so `|tet − u₀| ≲ 10⁻⁷`. That is ample for `λ > 1` (needs `10⁻³`) and
  for Prop 8.6 (`~10⁻⁶`).

**To certify before the lemma is a proof:**
- (i) `μ` in `F`-coordinates on the interface band, with `inf|F_t′|` and `sup|Ψ_L′|`;
- (ii) `sup|u₀″|` and `sup|u₀′|` on `N_a`, from the same Taylor series;
- (iii) an explicit `β`, e.g. a polynomial in `(z − corner)` on `σ_Y`;
- (iv) the corner deformation argument written once: compatible jump data on a graph can be deformed within
  `N_a` with the jump transported, so the contour-shift bound applies near corners too.

## 14. The lemma's inputs, certified, and the assembly (2026-10-04)

`~/book/numerics/c0_arb_bounds.py` (seam neighbourhood: 2-D cover, 550 discs, 4 min; interface band: 44 s) and
`c0_assemble.py`:

| input | certified |
|---|---|
| seam neighbourhood, at `z+1`: `inf|u₀′|`, `sup|u₀′|`, `sup|u₀″|` | `≥ 1.419·10⁻³`, `≤ 1.826`, `≤ 2.064` (2-D cover). **`u₀′(·+1)` is zero-free on `N`**, which justifies the maximum-principle step behind `sup|r/u₀′(·+1)|` (§10) |
| seam neighbourhood, at `z` | `inf|u₀′| ≥ 1.03·10⁻³`, `sup|u₀″| ≤ 0.536` |
| interface band `|Re z| ≤ 0.6`, `|Im z − 4| ≤ 0.15` | `sup|χ(u₀) − e^{Lz}p₀| ≤ 5.54·10⁻¹²`; `sup|Ψ_L′| ≤ 1.739`; **`sup|u₀ − F_t| ≤ 9.63·10⁻¹²`** |
| inner band `|Im z − 4| ≤ 0.075` | `inf|F_t′| ≥ 0.01219`, `sup|F_t″| ≤ 0.0419`, `sup|(u₀ − F_t)′| ≤ 1.28·10⁻¹⁰` |
| normalisation | `|u₀(0) − 1| ≤ 3.03·10⁻¹⁵`; `|u₀′| ≥ 1.0807` on `|z| ≤ 0.02` |

**Assembly** (Arb, inputs rounded outward):
- jumps: seam `≤ 2.33·10⁻¹¹`, interface `≤ 1.59·10⁻⁹`;
- Lipschitz constants: seam `≤ 3.99·10⁻⁸`, interface `≤ 2.69·10⁻⁸`;
- `a = 0.075`: `C_Γ ≤ 22.94`, `C_T ≤ 209.1`;
- **`q ≤ 8.34·10⁻⁶ < 1`**, **`ϱ ≤ 3.33·10⁻⁷`**, hence **`|tet − u₀| ≤ 6.1·10⁻⁷` on the core**.

`β` is the linear function on `σ_Y` equal to 1 at one corner and 0 at the other, `sup_{N_a}|β| ≤ 1 + a/2Y`.

**What is a proof and what is not yet.** Every *number* in the lemma is certified. The lemma's *argument* (§13) is
mine and has not been checked by anyone else. Before it is relied on:
1. Write the Rouché steps for the two scalar jump equations exactly. The factor 2 in `|Δ| ≤ 2|r|/inf|u₀′|` and in
   the Lipschitz bounds must be derived, not asserted.
2. Write the corner deformation argument (compatible jump data on a graph, contour shift near a corner).
3. Check that `𝒞_Γ` maps bounded compatible data to bounded holomorphic functions on `𝒵 ∖ Γ`, tending to
   constants at `±i∞`.
4. Check that the normalisation `κ` and the corner projection keep `T` a self-map of the ball. They enter `C_T`;
   verify that the composition is a contraction, not just each piece.

Then: the `ζ`-curve certificate (§11, the identification with Kneser's tet), and extraction (§6).

## 15. Proof of the existence lemma (items 1–4 of §14). Written 2026-10-04; **needs an independent check**

Notation is that of §13. `N_a` is the closed `a`-neighbourhood of `Γ` on `𝒵`, with `a = 0.075`. All `sup` are
over `N_a` unless stated.

**Lemma A (scalar jump equations).** Let `g` be holomorphic on `D(w₀, R)`, with `|g′(w₀)| ≥ m > 0` and `|g″| ≤ M`
there, and let `|e| ≤ m²/(2M)` and `2|e|/m < R`. Then `g(w₀ + Δ) − g(w₀) = e` has a unique solution with
`|Δ| ≤ 2|e|/m`. On that disc `|g′(w₀ + Δ)| ≥ m/2`. If `e = e(w₀)` is holomorphic, then
`|∂Δ/∂w₀| ≤ 2(|e′| + 2M|e|/m)/m`.

*Proof.* `Δ ↦ (e − [g(w₀+Δ) − g(w₀) − g′(w₀)Δ])/g′(w₀)` maps `|Δ| ≤ ρ := 2|e|/m` into itself, since
`|e|/m + Mρ²/2m ≤ ρ` iff `|e| ≤ m²/2M`. It contracts with factor `≤ Mρ/m ≤ ½`. Also `|g′(w₀+Δ)| ≥ m − Mρ ≥ m/2`.
Differentiating the equation in `w₀` gives `∂Δ/∂w₀ = (e′ − g′(w₀+Δ) + g′(w₀))/g′(w₀+Δ)`, and
`|g′(w₀+Δ) − g′(w₀)| ≤ Mρ`. ∎

*Applied:*
- seam: `g = u₀(·+1)` at `w₀ = z + φ_L(z)`, `e = −r`, `m = inf|u₀′(·+1)|`, `M = sup|u₀″(·+1)|`;
- interface: `g = F_t` at `w₀ = z + φ_core(z)`, `e = μ = u₀ − F_t`, `m = inf|F_t′|`, `M = sup|F_t″|`.

Both hypotheses hold by a margin of `10⁵` or more (§14 numbers). The continued left value `φ_L = φ − Δ` (right
of `σ`) makes the jump at `z` the solution of a scalar fixed-point equation with Lipschitz constant `Λ ≤ 10⁻⁷`,
uniquely solvable, with `|∂J/∂φ| ≤ Λ/(1 − Λ)`.

**Lemma B (Cauchy transform away from the nodes).** For `j` holomorphic on the tube `N_a` around an arc `γ ⊂ Γ`,
and `z ∈ 𝒵 ∖ Γ` at distance `≥ a/2` from the arc's endpoints, deform the arc inside the tube away from `z`, with
the endpoints fixed. This adds `±j(z)` if `z` is crossed. Then `|𝒞_γ j(z)| ≤ (½ κ_{a/2} ℓ(γ_def) + 1) sup|j|`,
with `κ_s = max(1/sin πs, coth πs)`.

**Lemma C (nodes).** At a node `c` where the arcs `γ₁, γ₂, γ₃` meet (`σ` below `c`, and the two halves of `C_Y`),
suppose `Σ_k ±j_k(c) = 0`. For `z` within `a/2` of `c`:
- **far parts** (`|t − c| ≥ a`): `≤ ½ κ_{a/2} ℓ sup|j|`;
- **constant parts:** `(1/2i)Σ_k ±j_k(c)∫_{near γ_k} cot(π(t − z)) dt`. The `log sin(π(c − z))` terms cancel by
  the node condition, which leaves `≤ (3/2π)(|log sin(πa/2)| + π) sup|j|`;
- **varying parts** `f_k = j_k − j_k(c)`, with `|f_k′| ≤ 2 sup|j|/a` (Cauchy on discs of radius `a/2` in the tube).
  Write `ρ = |z − c|` and detour around `z` on a half-circle of radius `ρ/2`. The pieces are: the detour
  (`≤ 0.75 F′ρ`), the crossing term (`≤ F′ρ`), the inner segment (`≤ F′ρ/π`), and the outer segment
  (`≤ (F′/2π)(a + 2a/e)`, using `ρ log(2a/ρ) ≤ 2a/e`). With `ρ ≤ a/2` each arc contributes `≤ 1.31 F′a ≤ 2.62 sup|j|`.
- The kernel correction `|π cot πw − 1/w| ≤ (π²/3)|w|·1.1` for `|w| ≤ 0.15` adds a factor `≤ 1.1`.

Total near a node: `≤ (½ κ_{a/2} ℓ + 1.1·3·2.62 + (3/2π)(|log sin(πa/2)| + π)) sup|j| =: C_node sup|j|`.
With `a = 0.075`: `κ_{a/2} = 8.50`, `ℓ = 10.15`, so `C_node ≤ 43.2 + 8.7 + 2.5 ≈ 54.4`. Hence
`C_Γ^eff := max(C_Γ, C_node) + 1 ≈ 55.4` bounds `‖𝒞_Γ j‖` over all of `𝒵 ∖ Γ`, for node-compatible `j`. ∎

**Lemma D (outputs).** For node-compatible analytic `j`, `𝒞_Γ j` is:
- holomorphic on `𝒵 ∖ Γ` with jump `j` across `Γ` (Plemelj, using analyticity);
- 1-periodic;
- bounded by Lemmas B and C;
- convergent to the constants `∓½∫_Γ j` as `Im z → ±∞`, since `cot → ∓i` uniformly.

**Theorem (contraction).** `T(φ) = 𝒞_Γ[Pj(φ)] + κ(φ)`, where:
- `P` is the node projection: subtract `s_c β_c` at each of the two nodes, with `β_c` linear on `σ_Y`. Then
  `‖Pj‖ ≤ (1 + 2·3·(1 + a/2Y)) sup|j| ≤ 7.06 sup|j|`;
- `κ(φ) = w* − 𝒞_Γ[Pj(φ)](0)`, with `u₀(w*) = 1`, so `|w*| ≤ 2|u₀(0) − 1|/|u₀′| ≤ 5.7·10⁻¹⁵` (Lemma A).

`T` is a contraction on `{‖φ‖ ≤ ϱ}` with:
- `C_T = 2·7.06·C_Γ^eff ≈ 782`;
- `q = C_T Λ/(1 − Λ)`;
- `ϱ = (C_T j₀ + |w*|)/(1 − q)`.

At the fixed point, `P` acts trivially (§13: the node sums vanish), so `F = F₀∘(id + φ)` is a superfunction of
`exp`. It is real on `ℝ` (`T` commutes with conjugation), has `F(0) = 1`, and has `F → L` at `+i∞` (the caps,
with `φ → const`). ∎

**Checker's list** (where an error would most likely be):
- (a) the node-compatibility claim at fixed points (§13: matching and the cap's functional equation are exact, so
  the core seam relation holds exactly at the node);
- (b) Lemma C's detour estimates;
- (c) that `P`'s modification does not destroy the fixed-point equivalence;
- (d) that `κ(φ)` uses `𝒞[⋯](0)` with `0` off `Γ`. True: `0` is at distance `½` from `σ` and `4` from `C_Y`.

## 16. The identification curve (TK Criterion 3), 2026-10-04

**Reformulation.** TK's curve is `ζ = tet⁻¹∘ℓ`. Certify its translate `ζ′ = ζ + 1`, which solves
`tet(ζ′(t)) = exp(ℓ(t)) = e^{Re L} e^{i Im L t}`. Translation preserves Criterion 3, and `ζ′` starts at
`ζ′(0) = 0.31218` (real), inside the core. Differentiating, `dζ′/dt = i Im L · exp(ℓ)/tet′(ζ′)`, so

        d Im ζ′/dt = Im L · Re(tet/tet′)(ζ′(t)),

and Criterion 3 is `Re(tet/tet′) > 0` along the curve, together with `Im ζ′ → ±∞`. Conjugate symmetry gives
`ζ′(−t) = conj ζ′(t)`, so only `t ≥ 0` is certified.

**Floating-point trace.** `Re(tet/tet′) ≥ 1.03` along the whole curve. It stays at `Re ≥ −0.42` while
`Im ≤ 3.97` (`t ≤ 0.993`) and crosses the seam only at `Im ≈ 4.36`, in the cap, where the cylinder
representation has no seam.

**Core part, `t ∈ [0, 0.993]`** (`~/book/numerics/c0_arb_zeta.py`):
- adaptive `t`-cells, each with a Krawczyk test on `G(w,t) = tet(w) − exp(ℓ(t))`;
- `tet = u₀∘(id + φ̃)` with `|φ̃| ≤ 1.26·10⁻⁶` and `|φ̃′| ≤ 1.2·10⁻⁵`. The latter is a Cauchy bound: the curve
  stays at least 0.105 from the edge of the region where the lemma's one-sided continuations hold;
- box radius kept `≤ 5·10⁻³`. A first run allowed radii up to about 0.6 where the curve moves fast, and the ratio
  enclosure failed at `t ≈ 0.9545` (true value about 10);
- on each box, `Re(tet/tet′) > 0` is checked.

*Result (certified, 81 min):* **4838 cells**, a unique curve point in every box, and **`Re(tet/tet′) ≥ 1.021`** along
`t ∈ [0, 0.993]`. It ends at `ζ′(0.993) ≈ −0.4103 + 3.9614 i`. The last box reaches down to `Im ≥ 3.956`, inside the
cap representation's range (`Im ≥ 3.925`). The cap half was re-run with `|φ_c′| ≤ 5·10⁻⁵`, the Cauchy bound at
distance 0.031, and is unchanged: `0.950`.

**Cap part, `t ∈ [0.993, 1)`** (`c0_arb_zeta_cap.py`, certified):
- in the cap, `tet = Ψ_L(u_t)∘(id + φ_c)`; on the curve, `u = χ(tet) = L χ(ℓ(t))`;
- `tet/tet′ = (1/u)(1 + δ)`;
- `Ψ_L` uses exact Taylor coefficients (reversion of the Koenigs series) plus a Cauchy tail. The crude Cauchy
  bound for `Ψ_L′` alone was too weak (about 0.7);
- for `s = 1 − t ≤ 0.007`: `|u| ≤ 0.01309`, `|Ψ_L′ − 1| ≤ 0.00877`, `|δ| ≤ 0.01854`, and
  `arg u ∈ −0.23356 ± 0.0174`, since `arg L = Im L`;
- hence **`Re(tet/tet′)·|u| ≥ 0.950 > 0`**, and `Im ζ′ → +∞` because `Im((log u)/L) = (Re L arg u − Im L log|u|)/|L|²`.

**Conclusion (both halves certified 2026-10-04).** `ζ = ζ′ − 1` satisfies TK's Criterion 3 for `α = tet⁻¹` on the initial
region `H` bounded by `ℓ` and `exp∘ℓ`. Then:
- `tet` maps the region between `ζ` and `ζ + 1` onto `H` with degree 1 (argument principle; the ends go to
  `L, L̄` through the cap form);
- `α(1) = 0`, since `tet(0) = 1`;
- by TK Theorem 1 (with Theorem 5), `α` is Kneser's slog. **The certified function is Kneser's tet.**

This uses literature results (TK Theorems 1 and 5) and the C0 lemma (§15, pending its independent check).

## 17. Extraction 1: `λ = tet′(q₄) > 1`, certified (2026-10-04, `~/book/numerics/c0_extract_lambda.py`)

From the C0 enclosure (`tet = u₀∘(id + φ̃)`, `|φ̃| ≤ 1.26·10⁻⁶`; `|φ̃′| ≤ 2.5·10⁻⁶` near the real point 0.15), using
`tet(x) = log log tet(x+2)` and `tet′(x) = tet′(x+2)/(tet(x+2) tet(x+1))`:
- `tet(−1.86) + 1.86 = −0.05482 ± 10⁻⁵ < 0 < 0.05428 ± 10⁻⁵ = tet(−1.84) + 1.84`;
- `tet′ > 1` on all of `[−1.86, −1.84]` (40 sub-intervals), so `tet − id` is strictly increasing there and `q₄` is
  the unique fixed point in the bracket;
- bisection gives **`q₄ ∈ [−1.8503564, −1.8503516]`** and **`λ = tet′(q₄) = 6.461 ± 0.0006`**.

This settles R2-AUDIT M1(a), subject to two conditions:
1. the C0 lemma (§15, pending an independent check);
2. the identification with Kneser's tet (§16, pending the core curve run).

## 18. Independent check of the existence lemma (§§13–15), 2026-12-02

*Checker: a separate Claude session, which had not seen the lemma before. This is a careful machine-session reading, not
a human one, so FZ4's "independent reading" should still be done by a person. Verdict: **the lemma's conclusion holds**.
The proof has one structural gap and three small constant errors. All are repaired below, and the repaired bound is tighter.*

### 18.1 Inputs reproduced

All certified inputs were re-run on 2026-12-02 (`c0_arb_tail.py`, `c0_arb_bounds.py both`, `c0_arb_residual.py 6.0 nbhd`).
Every number agrees with §§10, 12, 14. Every hand-rounded value in `c0_assemble.py` is on the safe side:

| input | assembly | rerun |
|---|---|---|
| `sup|r|`, `sup|D|` | 1.64e-14, 4.02e-12 | 1.626e-14, 4.012e-12 |
| `inf|u₀′(·+1)|`, `sup|u₀″(·+1)|` (2-D cover) | 1.41e-3, 2.07 | 1.419e-3, 2.064 |
| `sup|μ_F|`, `sup|μ_F′|` | 9.64e-12, 1.29e-10 | 9.633e-12, 1.284e-10 |
| `inf|F_t′|`, `sup|F_t″|` | 1.21e-2, 4.20e-2 | 1.219e-2, 4.193e-2 |
| `|u₀(0)−1|`, `inf|u₀′|` on `|z| ≤ 0.02` | 3.04e-15, 1.08 | 3.03e-15, 1.0804 (§14 says 1.0807; harmless) |

### 18.2 Findings

**G1 (structural; repaired).** Lemmas B and C need the jump data to be holomorphic on a *two-sided* tube around each arc:
- Lemma B shifts the contour to either side;
- Lemma C uses Cauchy estimates on full discs about arc points.

§13 ("Defect 1") gets the other side by continuing the one-sided value as `φ − Δ`, with `Δ` the *new* jump. This gives an
implicit equation. For an input that is not a fixed point, the two one-sided definitions disagree on σ:
- from A: `Δ*(z + φ_A)`;
- from B: the root of `Δ = Δ*(z + φ_B − Δ)`.

They agree only if `φ_B − φ_A = Δ`. So the jump data of a general input jumps across σ itself, and `T` is not defined on
the space with the claimed bounds.

**Repair.** Take the jump density as the unknown, and continue with the *current* jump.
- Let `X` be the set of triples `j = (j_σ, j_{C+}, j_{C−})`. Each is holomorphic and bounded on the open `a`-tube of its
  arc, and they are node-compatible at both nodes. `X` is complete in the sup norm.
- Put `φ = 𝒞_Γ[j] + κ`. By Plemelj and Painlevé, `φ_A` continues across σ as `φ_B ∓ j_σ`, and likewise across `C_{±Y}`.
  Around a node the continuation is single-valued (compatibility) and bounded, so it is holomorphic at the node.
  Hence `|φ^cont| ≤ ‖φ‖ + 2‖j‖` on every tube.
- The new data `J(j)(z) = Δ*(z + φ^cont(z))` (Lemma A's solution map, explicit in `w₀`) are holomorphic on the whole
  two-sided tube.
- The map is `j ↦ P J(j)`. Its Lipschitz constant is `‖P‖ Λ (2C + 2)`, since `‖φ₁ − φ₂‖ ≤ 2C‖j₁ − j₂‖` (κ included)
  plus the continuation term.
- Every value of the map has norm `≤ ‖P‖ j₀`, so the ball of that radius is invariant.
- At the fixed point `P` acts trivially (G4), so `‖j*‖ ≤ j₀`, and **`sup|φ*| ≤ 2C j₀ + |w*|`**. §15 had the cruder
  `(C_T j₀ + |w*|)/(1−q)` with `C_T = 2‖P‖C`; at a fixed point the factor `‖P‖` is not needed.

**G2 (constant; Lemma C, varying parts).** The outer-segment bound `ρ log(2a/ρ) ≤ 2a/e` assumes `z` lies on the segment.
For `z` off the segment, the integral of `ρ/|t − z|` over `|t − c| ≥ ρ`, `|t − z| ≥ ρ/2` is at most
`ρ + ρ log(2(a−ρ)/ρ)`. On `ρ ≤ a/2` its maximum is `0.8527a` (at `ρ ≈ 0.46a`), not `0.736a`. So one arc's varying part is
`≤ 2.658 sup|j|`, not 2.62. Everything else in that estimate checks: the detour `0.75F′ρ`, the crossing `F′ρ`, the
inner `F′ρ/(2π) ≤ F′ρ/π`, and the cot correction, which is in fact additive and `≤ 0.012F′a`, so the factor 1.1 is ample.

**G3 (constant; Lemma C, constant parts).** The change of `arg sin(π(t − z))` along a near segment can exceed π by up to
`2·0.0208`, from `arg(sin πw/πw)` with `|w| ≤ 1.5a`. Add 0.05 to the π. The `|log|`-part holds:
`|sin πw| ≥ sin π|w|` was checked on `a/2 ≤ |w| ≤ 3a/2`.

**G4 (checker's item (a); holds, one step added).** At a fixed point, the seam relation at the node follows from the exact
interface relations, the cap's functional equation (`Ψ_L(Lv) = exp Ψ_L(v)`, with `Lv` in the disc by (T2) on
`|Re z| ≤ 0.6`) and the periodicity of `φ_C`. To conclude that the computed seam jump equals `φ_B − φ_A`, one needs
uniqueness of the root in a disc containing both. Lemma A gives it only in `|Δ| ≤ 2|e|/m ≈ 2·10⁻¹¹`. The larger disc
`|Δ| < m/M = 6.8·10⁻⁴` (where `u₀(·+1)` is injective) is the right one, and `|φ_B − φ_A| ≤ 2 sup|φ*| ≈ 3.5·10⁻⁷` lies in it.
So `s = 0` and `P` acts trivially.

**G5 (Lemma B; holds as repaired).** A point `z` at distance `≥ a/2` from the nodes can be within `a/2` of two arcs, for
example just below a node, near σ and near `C_Y`. Deform each arc's integral separately in its own tube. The arcs do not
need to avoid each other, because the integrals are separate. That costs at most two crossing terms:
`C_B = ½κ_{a/2}ℓ + 2 = 45.3`. `c0_assemble.py` computed `C_Γ` with `κ_a` instead of `κ_{a/2}` (22.9), but the result was
masked by `max(C_Γ, C_node)`.

**Checker's list.**
- (a) holds, with G4.
- (b) holds, with G2 and G3.
- (c) holds: the fixed points of `j ↦ PJ(j)` are exactly the true solutions (G4 both ways).
- (d) holds: 0 is at distance ½ from σ and 4 from `C_Y`.

Also checked:
- Lemma A, including the derivative formula;
- Lemma D, including the limit `F → L` through the caps;
- conjugation symmetry: `u₀` is exactly symmetric, the nodes' β are mirror images, and `w*` is real;
- the kernel bound `sup_{dist(w,ℤ)≥s}|cot πw| = max(1/sin πs, coth πs)`, attained at `w = is`;
- the cover geometry of `cover_2d`, with spacing `≤ √2·δ`.

### 18.3 Re-assembly (`~/book/numerics/c0_assemble_check.py`, Arb)

| quantity | value |
|---|---|
| `j₀`, `Λ` | `1.59·10⁻⁹`, `7.40·10⁻⁸` |
| `C_B`, `C_node`, `‖P‖` | `45.28`, `54.59`, `7.056` |
| **contraction factor** `q = ‖P‖Λ(2C+2)` | **`5.81·10⁻⁵`** |
| ball radius, `sup|φ^cont|` on it | `1.12·10⁻⁸`, `1.25·10⁻⁶` |
| **fixed point** `sup|φ*|` | **`≤ 1.74·10⁻⁷`** |

So the CE function is Kneser's tet with `tet = u₀∘(id + φ)`, `|φ| ≤ 1.74·10⁻⁷` on the core. Every downstream use of
`RHO_T = 1.26·10⁻⁶` is valid, and conservative:
- §16, the identification curve;
- §17, `λ`;
- the width-4 strip certificate;
- hexp Thm `convex` (`c0_extract_cv.py`).

None needs re-running.

**Still owed:** a human reading of §15 together with §18. Beyond that, CE rests only on TK Theorems 1 and 5 (literature).

## 19. The interface: audit, a higher-order tail, a lower interface (2026-12-03)

*Scripts in `~/book/numerics`: `c0_tail_audit.py` (float), `c0_tail_fit.py`, `c0_arb_interface.py`, `c0_ce_height.py`,
`c0_ce_transfer.py` (Arb).*

### 19.1 Audit of the record's interface H = 4

The record's radius `sup|φ| ≤ 1.74e-7` (§18) is set by the interface jump `j_int = 2 sup|μ_F| / inf|F_t′| = 1.59e-9`, and
the seam jump is `2.3e-11`. Here `μ_F = u₀ − F_t = Ψ_L′·μ_χ` and `inf|F_t′| = 0.0122`. The certified
`sup|μ_χ| = 5.54e-12` decomposes as follows (float audit against an independent Cauchy–Newton reference, and certified
cells):

| component of `μ_χ = χ(u₀) − e^{Lz}p₀` on the band | size |
|---|---|
| certification overhead: one cell at `Re z = 0.6`, 0.128 from u₀'s poles at `Re = 0.728`, where the order-20 Taylor model's Cauchy tail is loose | `≈ 5.4e-12` (**97%**) |
| true defect at the band bottom `Im z = 3.85` | `1.8e-13` |
| ↳ **`a₁` has the wrong sign** in `c0_tail_p0.json` (stored `−0.15371 + 0.33237i`, true `+0.153704 − 0.332334i`) | `1.6e-13` |
| ↳ `c` fit error (`3.0e-12`, times `|e^{Lz}|`) | `2.1e-14` |
| ↳ u₀'s own error (`|u₀ − tet| ≤ 4.1e-15` at Im 4) | `4.4e-15` |
| ↳ modes `n ≥ 2` | `1e-24` |

Every cell away from `Re z = 0.6` certifies at the float value. The tail is part of the approximant's *definition*, so the
sign error never made the record wrong; it made the bound about 10³ worse than needed. Beyond the band itself,
`j_int` multiplies `μ_χ` by `2 sup|Ψ_L′|/inf|F_t′| = 2·1.74/0.0122 ≈ 285`, because at Im 4 tet is already
exponentially close to L.

### 19.2 The tail to all orders

The tail function is defined by `p(ξ) = χ(tet(z)) e^{−Lz}`, with `ξ = e^{2πiz}`.
- Because `χ∘exp = L·χ` and `tet(z+1) = exp tet(z)`, `p` is 1-periodic.
- So `tet(z) = Ψ_L(e^{Lz} p(ξ))`, where `Ψ_L = χ⁻¹` is entire and satisfies `Ψ_L(Lv) = exp Ψ_L(v)`.
- Hence the cap can be evaluated at *any* height as `F_t(z) = exp^k(Ψ_L(e^{L(z−k)} p₀(ξ)))`, with k chosen per cell so
  that the argument lies in Ψ_L's certified disc. The old restriction `|e^{Lz}p₀| < ρ = 0.0817`, which forced `H ≳ 3`,
  disappears.

Fits of `p` from the independent reference agree on `H = 0.6, 1, 1.5, 2, 3` to the fit residual (5e-14). So `p` is
holomorphic at least on `|ξ| < e^{−1.2π}`. Modes (from H = 0.6):
`|a_n| = 2.94, 0.366, 0.176, 0.112, 0.081, 0.063, 0.051, …`. They decay slowly, consistent with radius 1 in ξ (the
real-axis puncture).

The truncation error of `N` modes at height `y` is about `|e^{Lz}| Σ_{n≥N} |a_n| e^{−2πny}`. At `y = 1.915` (the bottom
of the H = 2 band) six modes give `≈ 4e-19`. The tails used now are least-squares fits to u₀ near `Im z = H`. The
coefficients are universal, so for `H ≥ 4` the well-conditioned H = 2 fit is reused; fitting at H = 5–6 is
ill-conditioned.

### 19.3 Height scan, certified

`c0_ce_height.py H` re-certifies every input of the repaired lemma (§18) for interface H. It certifies:
- the interface band with 40-term Taylor models and a 2-D cover;
- the seam residual and seam derivatives on `|Im z| ≤ H + 0.1`.

Then it assembles the lemma with `Y = H`.

| H | j_seam | j_int | C(H) | q | **certified sup\|φ\|** |
|---|---|---|---|---|---|
| 1.5 | 1.0e-15 | 2.95e-14 | 33.3 | 1.8e-10 | 1.97e-12 |
| **2.0** | **1.9e-15** | **2.29e-14** | **37.5** | **1.7e-10** | **1.73e-12** |
| 2.5 | 4.0e-15 | 3.51e-14 | 41.8 | 2.6e-10 | 2.94e-12 |
| 3.0 | 7.7e-15 | 2.60e-14 | 46.1 | 3.7e-10 | 2.40e-12 |
| 4.0 | 1.39e-12 | 1.16e-12 | 54.6 | 5.2e-7 | 1.52e-10 |
| 5.0 | 7.0e-12 | 4.4e-12 | 63.1 | 7.1e-6 | 8.85e-10 |
| 6.0 | 2.6e-11 | 1.7e-11 | 71.7 | 9.7e-5 | 3.78e-9 |
| 8.0 | — | — | — | — | **fails**: Lemma A's hypothesis fails at the seam (u₀'s residual near Im 8 is ~1e-10) |
| record (4, old tail) | 2.3e-11 | 1.59e-9 | 54.6 | 5.8e-5 | 1.74e-7 |

Raising the interface does not help. u₀'s own seam residual grows with height (2.4e-16 on `|Im| ≤ 2.1`, 1.3e-14 on
`|Im| ≤ 4.1`), `inf|u₀′|` falls like `e^{−Im L·H}`, and the cut gets longer. The best choice is
**H = 2: `sup|φ| ≤ 1.73·10⁻¹²`, five orders tighter than the record.**

Certified inputs at H = 2:
- band: `sup|μ| ≤ 2.08e-15`, `sup|μ′| ≤ 1.58e-14`, `inf|F_t′| ≥ 0.1816`, `sup|F_t″| ≤ 0.5321`;
- seam (`|Im| ≤ 2.1`): `sup|r| ≤ 2.43e-16`, `sup|D| ≤ 2.92e-15`, `inf|u₀′(·+1)| ≥ 0.2537`.

### 19.4 Identification of the H = 2 fixed point (`c0_ce_transfer.py`)

Read the H = 2 fixed point F in the record's configuration (interface 4, old tail):
- on `|Im| ≤ 2` its shift is the same;
- on `2 ≤ Im ≤ 4`, Lemma A with `g = u₀` gives a shift `≤ 2(sup|u₀ − F_t| + sup|F_t′|ρ)/inf|u₀′| + ρ`, using
  `sup|u₀ − F_t| ≤ 1.27e-14` on `[−0.6, 0.6] × [2, 4.1]` and `inf|u₀′| ≥ 0.0130` there;
- on `Im ≥ 4` both tails have the form `Ψ_L(e^{Lz}p(ξ))`, `|p_new/p_old − 1| ≤ 4.1e-12`, so the shifts differ by
  `≤ 5.9e-12`.

So F's shift in the old configuration is `≤ 9.8·10⁻¹¹`, and its jumps are exact Lemma-A roots. By the uniqueness of the
record's contraction (§18; valid for shifts up to 1e-4), **F is the record's fixed point, i.e. Kneser's tet** (§16).
Hence `tet = u₀∘(id + φ)` on `|Re w| ≤ ½, |Im w| ≤ 2` and `tet = F_t∘(id + φ_c)` above, with `|φ|, |φ_c| ≤ 1.73·10⁻¹²`.

Status: every number is certified. The argument is §15 and §18 (machine-session reading) plus this section's transfer,
which is new and unread.

## 20. A Cauchy coefficient certifier for κ (2026-12-03)

*Script: `~/book/numerics/c0_kappa_taylor.py` (Arb, 12 min). Output: `c0_kappa_taylor.out`, `.json`. The only input is
CE at H = 2 (§19). It is independent of the glued chart and of `kneser_series.npz`, which are used only for the final
comparison.*

1. **Enclosure.** `D = tet − u₀` is holomorphic on `R″ = [−0.58, 0.58] × [−2.3, 2.3]`. Its boundary pieces are bounded as
   follows:
   - for `|Im w| ≥ 2`: the cap, `ρ·sup|F_t′| + sup|u₀ − F_t|`;
   - on the right side, `|Im w| ≤ 2`: `tet(w) = exp tet(w−1)`, with the certified seam residual `2.43e-16`;
   - on the left side, `|Im w| ≤ 2`: `tet(w) = Log tet(w+1)`. The principal branch is justified on a 2-D cover:
     `Re tet(w+1) ≥ 0.536` on `[−0.596, −0.5] × [0, 2]`.

   By the maximum principle, **`|tet − u₀| ≤ 2.98e-12` on `R″`**, and `|tet′ − u₀′| ≤ E/dist` inside it.
2. **Values on `|z| = 1`.** `σ = slog z + k` solves `tet(σ) = exp^k(z)`, with level `k ∈ {0, 1, 2}` chosen so that
   `Re σ ∈ [−0.46, 0.54]`; it is found by Krawczyk with the enclosure of step 1. Then `exp^k(κ(z)) = tet(σ + ½)` or
   `exp tet(σ − ½)`, with no branch issue in that direction, and κ follows by k principal logarithms. The branches are
   certified over 1200 arc cells on `θ ∈ [0, π]`:
   - **base:** at θ = 0, a conjugation-symmetric point box holds the real root `S(r)`;
   - **linking:** consecutive cells are linked by point Krawczyk at the shared angle, which also handles level changes
     `σ ↦ σ ± 1`;
   - **logarithms:** every Log argument avoids the negative axis on its cell;
   - **stage balls:** consecutive cells' stage balls overlap and have diameter < π, so a 2πi offset is impossible;
   - **nodes:** the 129 nodes' root boxes lie in their cells' boxes.

   `κ(z̄) = conj κ(z)` gives the rest of the circle.
3. **Coefficients.** A 256-point trapezoid rule gives `κ_n = (1/M)Σ κ(z_j) ω^{−jn} − Σ_{m≥1} κ_{n+mM}`. The aliasing
   term is `≤ sup_{|z|=1.15}|κ| · 1.15^{−n} x/(1−x)`, with `x = 1.15^{−256}`, and `sup_{|z|=1.15}|κ| ≤ 1.874` is
   certified by a second, branch-tracked pass at radius 1.15. Radius 1.25 failed: one root box there came within 0.005 of
   the edge of `R″`.

**Result: κ₀, …, κ₁₂ certified, every radius ≤ 1.61e-11.**

| n | κ_n | radius | digits |
|---|---|---|---|
| 0 | 0.498563287941114 | 1.25e-11 | 10.6 |
| 1 | 0.876336132224813 | 1.61e-11 | 10.7 |
| 2 | 0.247552187310898 | 1.61e-11 | 10.2 |
| 3 | 0.024571811696903 | 1.60e-11 | 9.2 |
| 4 | −0.000952136380204 | 1.60e-11 | 7.8 |
| 5 | 0.000253339819009 | 1.60e-11 | 7.2 |
| 6 | 7.09275516367e-05 | 1.60e-11 | 6.6 |
| 7 | −4.81808433402e-05 | 1.60e-11 | 6.5 |
| 8 | 2.63228465404e-06 | 1.59e-11 | 5.2 |
| 9 | 5.96598826775e-06 | 1.60e-11 | 5.6 |
| 10 | −1.30879479720e-06 | 1.60e-11 | 4.9 |
| 11 | −7.47165552017e-07 | 1.60e-11 | 4.7 |
| 12 | 2.68510892325e-07 | 1.59e-11 | 4.2 |

Every ball contains the glued-chart value and the independent Cauchy–Newton value (hexp `cauchy_check.out`, which agree
to 7.8e-14).

**Conditions.**
- §15 and §18: the existence lemma and its repair, read by a machine session only.
- §19.4: the transfer to the identified solution (new).
- This section's branch argument (new).
- TK Theorems 1 and 5.

hexp: Theorem `taylor-cert`.
