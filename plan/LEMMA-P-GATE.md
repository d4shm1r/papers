# Lemma P from the gate: existence of a good ⋄-chart near e^{1/e} from near-parabolic Fatou coordinates

*2026-11-21. Register ids: END/S1 (Lemma P), B5. Status: **HAND, unread**. It rests on one external input, (G) below. Prior record
checked first: `selection/selection.tex` §7.1 (six pieces), `~/book/record/KNESER-INPUT.md` (Lemma P formulation, P1–P3),
`LITERATURE-2026-10.md` §§8–9 (no source on Kneser and implosion), the Lean definitions `DiamondChart`, `Criterion1`, `OrbitClosed`,
`EndProper` (`~/ocac_2/OCAC/DiamondGeneric.lean`, `TKUniqueness.lean`).*

## 0. The point

The record attacks Lemma P through Kneser's construction: the renormalised collar band of `arg χ` must converge to an
Écalle-cylinder limit (P1), with strict limit inequalities (P2). This note takes a different route. The ⋄-definition is **local**:
a good chart may live on any open, connected, conjugation-closed region meeting ℝ. Near `η = e^{1/e}`, classical parabolic implosion
supplies such a region, the *gate* between `L_b` and `L̄_b`, together with a univalent Abel coordinate on it. The proposition below
shows that this coordinate is a **good ⋄-chart**. So Lemma P follows from implosion theory, and the existence proof does not use
Kneser's construction at all.

## 1. The input (G)

Let `f` be real on ℝ and holomorphic near a repelling conjugate pair `L, L̄` with `Im L > 0`. Let `ℓ = Log f'(L)` be the principal
logarithm, with `Im ℓ > 0` and `|ℓ − πi| < π`.

**(G) Gate coordinate.** There are a Jordan domain `P` and a univalent map `Φ : P → S = {0 < Re w < k}` (onto) such that:

- (G1) `P` is conjugation-symmetric, `P ∩ ℝ ≠ ∅`, and `L, L̄ ∈ ∂P`;
- (G2) if `z ∈ P` and `Re Φ(z) < k − 1`, then `f(z) ∈ P` and `Φ(f(z)) = Φ(z) + 1`;
- (G3) `Im Φ(z) → +∞` as `z → L` and `→ −∞` as `z → L̄`, within `P`;
- (G4) a branch of `arg(z − L)` is bounded on `P` near `L`;
- (G5) `k ≥ k₀`, an absolute constant fixed in §2 (Step 4; `k₀ = 64` is ample; Step 1 needs only `k > 2`).

**Where (G) comes from.** This is the perturbed (near-parabolic) Fatou coordinate of Douady–Lavaurs and Shishikura, for a
perturbation `f_ε → f₀` of a parabolic germ `f₀(z) = z + z² + O(z³)` whose fixed point splits into two.

- The version read here is X. Zhang, arXiv:2202.12372, Prop. 3.11. It is stated after Shishikura (*Bifurcation of parabolic fixed
  points*, LMS LN 274, 2000) and Inou–Shishikura. Its items are: (1) a Jordan domain bounded by two arcs joining the fixed points, with
  bounded argument; (2) `Φ_f(P_f) = {0 < Re w < 1/α_f − R}`, the Abel relation when `Re Φ < 1/α_f − R − 1`, and `Im Φ → ±∞` at the
  two fixed points; (3) Lavaurs convergence.
- That version takes `α` **real**: the multipliers lie on the unit circle. Here the pair is **repelling**, with `α = ℓ/(2πi)`
  complex but `arg α → 0` (table in §4). This is the classical Douady–Lavaurs direction: `z² + 1/4 + ε` with real `ε > 0` has the
  repelling pair `1/2 ± i√ε`, with multipliers `1 ± 2i√ε`. Shishikura (2000) is believed to state the coordinate for `α` in a cone
  around the positive reals. **Owed: pin the exact reference and hypothesis for complex `α`**, and the symmetric choice of `P` for a
  real map (G1).
- For `f_b(z) = b^z`, the conjugation `z = e + 2e·v` gives `v ↦ v + v² + O(v³)` at `b = η`, so the normal form holds. `f_b → f_η`
  uniformly near `e` as `b ↓ η`, and the width is `k_b = Re(1/α_b) − R = π√(2/(eσ)) + O(1) → ∞`, where `σ = ln b − 1/e`. So (G)
  holds for every `b ∈ (η, η + δ)`, with `δ > 0` **not explicit**.

## 2. Proposition (the gate chart is a good ⋄-chart)

*Under (G), let `Φ̃` be `Φ` shifted as in Step 5, so that `Φ̃(z̄) = conj Φ̃(z)`. Put `U = Φ̃^{-1}({0 < Re w < k − 1})` and take
`x₀ ∈ U ∩ ℝ`. Then `A = Φ̃ − Φ̃(x₀)` is a good ⋄-chart of `f` on `U`, with end `(L, ℓ)`.*

**Proof.**

1. **(T1), (T2) and the region.** `U` is the preimage of a vertical strip of width `k − 1 > 1`. It is open, connected and,
   by Step 5, conjugation-symmetric. It meets ℝ: if `w ∈ (0, k − 1)` is real, then `Φ̃^{-1}(w)` is fixed by conjugation, hence real.
   Every `z ∈ U` has `Re Φ̃(z) < k − 1`, so by (G2) `f(z) ∈ P` and `Φ̃(f z) = Φ̃(z) + 1`. In particular the Abel relation holds whenever
   `z, f(z) ∈ U`, which is `IsAbelOn`. (On all of `P` it could fail at the right edge; that is why the region is shrunk.) `Φ̃` is
   holomorphic and injective, and the translates of a strip of width `> 1` cover ℂ.

2. **Orbit-closed.** Let `u, v ∈ U` with `Φ̃(v) = Φ̃(u) + n`. The segment `Φ̃(u) + [0, n]` lies in the strip `Φ̃(U)`, which is
   convex. By (G2) and induction, `f^i(u) = Φ̃^{-1}(Φ̃(u) + i) ∈ U` for every `i ≤ n`.

3. **End-proper.** `P` is a Jordan domain, so `Φ^{-1}` extends continuously to the closure of `S` in the extended sense, by
   Carathéodory: the strip is a disc, and its end `+i∞` is one boundary point. That point is `L`, by (G3). So `Im Φ(z) ≥ Y` forces
   `|z − L| < ε(Y) → 0`. Take `D = Φ^{-1}({Im w > M})`, which for large `M` lies in a disc around `L` where the Koenigs map `K = K_L`
   is univalent.

4. **(T3).** This is the main step. `D` is simply connected and avoids `L`, so a branch `Ψ = log K / ℓ` exists on `D`.

   - **Branch.** For `z, f(z) ∈ D`, `Ψ(f z) = Ψ(z) + 1 + 2πim/ℓ`, with `m ∈ ℤ` constant on the connected set
     `{0 < Re Φ < k − 1, Im Φ > M}`. Take `w` with `Re w = k/2`. The path `γ(t) = Φ^{-1}(w + t)`, `t ∈ [0, 1]`, joins `z` to `f(z)`.
     By Koebe, `|(Φ^{-1})'| ≤ 4·dist(z, ∂P)/dist(w, ∂S) ≤ 8|z − L|/k`, with distortion bounded on the disc of radius `k/4`. So
     `length(γ) ≤ C|z − L|/k < |z − L|/2` once `k ≥ k₀`. Then `γ` does not wind around `L`, and `K∘γ` does not wind around `0`. The
     angle swept is `arg f'(L) + 2πm` with `|arg f'(L)| < π`, so `m = 0`.
   - **Periodic part.** `Φ − Ψ` is `f`-invariant on `D`, so `Φ − Ψ = G∘Φ` with `G` holomorphic on `{0 < Re w < k, Im w > M}` and
     `G(w + 1) = G(w)`. Since `k > 1`, `G` extends to a 1-periodic function on `{Im w > M}`: `G(w) = Σ_n a_n e^{2πinw}`.
   - **Growth, so no negative modes.** On the central band `|Re w − k/2| ≤ 1`, the hyperbolic distance in `S` is
     `d_S(w₀, w) ≤ π·Im w/k + C`. `Φ` is an isometry `P → S`, and `P ⊂ ℂ∖{L, L̄}`, so for `ρ = |Φ^{-1}(w) − L|`,
     `log log(1/ρ) − C' ≤ d_{ℂ∖{L,L̄}} ≤ d_P = d_S ≤ π·Im w/k + C`. With (G4) this gives
     `|Ψ(Φ^{-1}w)| ≤ C''·e^{π Im w/k}`, and hence `|G(w)| ≤ |w| + C''·e^{π Im w/k}`. Since `π/k < 2π`, the coefficients `a_{−n}`
     (`n ≥ 1`) vanish: `|a_{−n}| ≤ sup_{Im w = Y} |G|·e^{−2πnY} → 0`.
   - **Conclusion.** `G` is bounded on `{Im w > M + 1}`, so `Φ − Ψ` is bounded on `D` near `L`. That is (T3).

5. **(T4).** `Φ*(z) = conj Φ(z̄)` is a univalent coordinate of the same kind, with the same orientation: as `z → L`, `z̄ → L̄`, so
   `Im Φ* → +∞`. Then `Φ* − Φ = H∘Φ` with `H` 1-periodic on `S`, hence on ℂ. `H` is bounded at both ends of the cylinder, by Step 4
   at `L` and its mirror at `L̄`, so `H` is constant by Liouville on ℂ*. So `conj Φ(x) = Φ(x) + c` on `P ∩ ℝ`, with `c` imaginary.
   Shifting by `c/2` and normalising at `x₀` makes `A` real on `P ∩ ℝ` with `A(x₀) = 0`.

6. **Disc and input class.** `|ℓ − πi| < π` iff `|ℓ|² < 2π Im ℓ`. This holds for small `ℓ ≈ iy`, and is checked numerically for `b^x`
   in §4. The pair is repelling, since `|f'(L)| = 1 + y²/6 + …`. ∎

**Remarks.**

- **Orientation is forced.** The `+i∞` end must sit at the fixed point with `Im ℓ > 0`, which is `L`. This agrees with
  `thm:accessibility-dw`: the forced end is the Denjoy–Wolff point.
- **Only the end condition was used.** The argument needs only injectivity, (G2), and the qualitative end behaviour (G3). The (T3)
  bound then comes for free from hyperbolic geometry. It is the same mechanism as "the end kills `p`", run in reverse: a univalent
  coordinate on a strip of width `> 1/2` cannot carry negative modes.

## 3. Consequences

1. **Lemma P holds, non-effectively.** There is `b_par > η` such that every `b^x` with `b ∈ (η, b_par]` has a good ⋄-chart. This
   covers all transition bases `β_n < b_par`, because the gate route has no puncture and no entry index. Lemma T is then needed only at
   the finitely many `β_n` above `b_par`.

2. **Gap left by non-effectivity.** `b_par` comes from Shishikura's compactness, so it is not explicit. The assembly of S1 on
   `(η, 1.9]` therefore still needs **either** an explicit `b_par` reaching some `β_N` that certificate runs can handle, **or** a
   check of (G) at an explicit base by interval arithmetic (see 5). New sub-items:
   - **P-eff:** make `δ` explicit for the family `b^z`;
   - **G-cert:** certify (G) for one base `b₁`, then propagate.

3. **Conjecture 2 of `MathProblem.md`, for the ⋄-chart.** Lavaurs convergence (Zhang Prop. 3.11(3), in the complex-α form owed
   above) gives two limits:
   - `A_b → Φ_att` on the attracting basin of `η^x`;
   - `A_b − 1/α_b → Φ_rep + c` on the repelling side.

   Here `Re(1/α_b) = π√(2/(eσ)) + O(√σ)` (§4) and `Im(1/α_b) = 2π Re ℓ/|ℓ|² → π/3`. The limit `π/3` is the record's
   `Im τ → π(1 − ι)` with `ι = 2/3` (`LITERATURE-2026-10.md`, Bases `prop:torus-at-eta`), a consistency check. So items 1–2 of
   Conjecture 2 hold for the ⋄-chart, with `T_b = Re(1/α_b) + θ`.

   **What remains conjectural is the identification with Kneser's construction near `η`.** That is S2 at these bases. It follows
   either from `diamond_unique` (Lean, any map), if Kneser's chart restricts to a ⋄-chart on `P`, or from `thm:uniqueness-kdw`, if the
   gate chart's canonical map `ψ` is injective.

4. **S2 near `η`: done in §6** (Theorem 6.3, Corollary 6.4). The gate chart's `ψ` is injective, so the good chart is unique at every gate base.

5. **Beyond `η`, a general existence criterion (to explore).** The proposition never uses `b` near `η`. *Any* `f ∈ 𝒦_TK` with a
   gate (G), for some width `k ≥ k₀`, has a good ⋄-chart. Step 4 needs `k ≥ k₀` only for the branch (`m = 0`). With a direct winding
   check, `k > 1` would do.

   For `exp`, `Re(1/α) = 2π Im ℓ/|ℓ|² ≈ 3.98`. So (G) with a small certified width might give a construction-free route to (E′) on
   `𝒦_DW`, and to Lemma H. **Open:** is there an a-priori gate for every `f ∈ 𝒦_DW` with the exponent in the disc? That would be
   Conjecture 1(1) of `MathProblem.md`.

## 4. Numbers (mpmath, 40 digits; `σ = ln b − 1/e`)

| σ | `|μ| − 1` | `Re ℓ / y²` | `y / √(2eσ)` | `Re(1/α)` | `π√(2/(eσ))` | `arg α` | `|ℓ − πi| − π` |
|---|---|---|---|---|---|---|---|
| 1e−2 | 8.97e−3 | 0.16697 | 0.99182 | 27.1292 | 26.9474 | −0.0386 | −0.2312 |
| 1e−4 | 9.06e−5 | 0.16667 | 0.99992 | 269.4928 | 269.4745 | −0.0039 | −0.0233 |
| 1e−6 | 9.06e−7 | 0.16667 | 0.999999 | 2694.7466 | 2694.7447 | −3.9e−4 | −0.0023 |
| 1e−8 | 9.06e−9 | 0.16667 | 1.000000 | 26947.4474 | 26947.4472 | −3.9e−5 | −0.0002 |

So `Re ℓ → y²/6` (`|μ|² = 1 + y²/3 + …`), `arg α → 0`, `Re(1/α) − π√(2/(eσ)) = O(√σ)`, and the disc holds strictly, with margin
shrinking like `y`.

## 5. Owed, in order

1. **Reference:** the exact statement of Shishikura (2000), or Oudkerk, or Lavaurs, for complex `α` in a cone, including (G4) and the
   symmetric `P`.
2. **Steps 3–4 on `U`** rather than `P`: `D` should be taken inside `U`. This is harmless, because `U` contains the top of the central band.
3. **Independent reading** of Steps 3–5.
4. **Grade:** NEW PROOF OR ROLE (dashed). The ingredients are classical. The reading — the gate coordinate is a good ⋄-chart, so Lemma P
   holds — has no prior in the record's literature passes. A literature pass is owed before grading.
5. **P-eff or G-cert,** to connect `b_par` with the certified range.

## 6. Uniqueness across regions (S2) at the gate bases (2026-11-21, added)

S2 on `𝒦_DW` is `thm:uniqueness-kdw` (HAND): every good chart agrees with one good chart near `x₀`, **if that chart's canonical map
`ψ` is injective**, and then every good chart has injective `ψ`. Where it currently stands:

- **`exp`:** `e^{2πiψ_K} = λ_K Φ^{-1}`, a Riemann map, so `ψ_K` is injective.
- **`b^x` on the certified range:** Kneser's construction (X8a) gives the same Riemann-map form (`KNESER-INPUT.md` l. 331, "automatic in
  Kneser's construction").
- **Near `η`:** the chart now comes from the gate (§2), not from Kneser's construction, so its `ψ` is not a Riemann map. **`ψ`-injectivity
  for the gate chart is the missing piece of S2 at these bases.**

**Lemma 6.1 (collisions are inverse orbits; proved here).** Let `(U, A)` be a good chart of `f ∈ 𝒦_DW`, with `F = A^{-1}` and
`U⁺ = {z ∈ U : Im A(z) > 0}`. Let `u = log χ/ℓ`, where `χ` is the Koenigs function of `g` on `ℍ`, which is injective there
(`lem:chi-injective-class`). If `ψ(w₁) = ψ(w₂) + n` with `w₁, w₂ ∈ A(U⁺)`, then `F(w₂) = g^{∘m}(F(w₁))` for some `m ≥ 0` (or with the
roles exchanged), and

  `ψ(w₁) − ψ(w₂) = m + kτ`,  `τ = 2πi/ℓ`,  `k ∈ ℤ`.

So `n = m` and `k = 0`.

*Proof.* By `prop:canonical-psi`, `ψ ≡ u∘F` mod `ℤ + τℤ` on each vertex. So `χ(Fw₁) ∈ μ^ℤ χ(Fw₂)`, with `μ = g'(q)`. `χ∘g = μχ` and `χ`
is injective on `ℍ`, which gives the orbit relation. The increment of `u` along `m` steps of `g` is `−m` modulo `τℤ`. `Im τ > 0` and
`n ∈ ℝ` force `k = 0`, `n = m`. ∎

**Corollary 6.2 (injectivity criterion).** `ψ` is injective if and only if there is **no zero-winding re-entry**: no `z, z' = g^{∘m}(z)`
in `U⁺` with winding `k(z, m) = 0` whose orbit segment `z', f z', …, f^m z' = z` leaves `U`.

*Proof.* Suppose such a segment stays in `U`. Then `A(z) = A(z') + m` by the Abel relation, so `w₁ = w₂ + m` and nothing collides.
Conversely, suppose `A(z) = A(z') + m`. Orbit-closedness keeps the segment in `U`. So a collision with `w₁ ≠ w₂ + m` is exactly a
segment that leaves `U` and returns with `k = 0`. ∎

**Theorem 6.3 (strip charts have injective `ψ`; proved here, HAND, unread).** Let `f ∈ 𝒦_DW` satisfy (D4), and let `(U, A)` be a good
⋄-chart with `F = A^{-1}`. Assume:

- (Σ) `A(U)` contains a vertical strip piece `{a < Re w < a + 3, Im w > −δ}` for some real `a` and some `δ > 0`;
- (B) `F({a < Re w < a + 3, Im w > 0}) ⊂ B₀ = g(ℍ)`.

Then the canonical map `ψ` of `(U, A)` is injective. Hence, by `thm:uniqueness-kdw`, every good ⋄-chart of `f` coincides with `A` near
`x₀` (S2).

*Proof.* Put `c₀ = a + 1`.

1. **The cut.** `Γ* = F({c₀ + it : t > 0})` is a Jordan arc from the real point `x* = F(c₀)` to `q`: the end at `q` by end-properness,
   the real end by (Σ) and reality. So `E* = ℍ ∖ Γ*` is simply connected. It does not contain `q`, the only zero of `χ`, since `χ` is
   injective on `ℍ` (`lem:chi-injective-class`). Hence `u* = log χ/ℓ` is single-valued and injective on `E*`.

2. **Jump function.** For `ζ ∈ B₀` with `ζ ∉ Γ* ∪ g(Γ*)`, put `h*(ζ) = u*(fζ) − u*(ζ) − 1`. Since `χ(fζ) = e^{ℓ}χ(ζ)`, `h*` takes values
   in `τℤ`. It is continuous, hence locally constant. Note `fζ ∈ Γ*` iff `ζ ∈ g(Γ*)`, because `f : B₀ → ℍ` is a bijection with inverse
   `g`.

3. **Two components.** By the Abel relation of the chart (Lemma `good-chart-basic`(a)) and (B), `g(F(w)) = F(w − 1)` for `w, w − 1` in
   the strip piece. So `g(Γ*) = F({c₀ − 1 + it : t > 0})`, which is the arc at `Re w = a`. The two arcs join `ℝ` to `q` and meet only
   at `q`. They cut `B₀` into two components:
   - the **column** `C = F({a < Re w < c₀, Im w > 0})`;
   - `O = B₀ ∖ cl C`, which is connected.

4. **Values of `h*`.** `h* = 0` on `O`, and `h* = τ*` on `C`, a single value `τ* ∈ {±τ}`, which is nonzero.
   - Near `q` take `W = log χ/ℓ`. By (T3) and §2 Step 4, `A = W + c + ε(W)` with `ε, ε' → 0` as `Im W → ∞`. So near `q` the lifts of
     `Γ*` are graphs `Re W ≈ const`, spaced `Re τ ≫ 1` apart, and `g(Γ*)` is their translate by `−1`.
   - The path `t ↦ χ^{-1}(e^{tℓ}χ(ζ))`, `t ∈ [0, 1]`, joins `ζ` to `fζ`. In `W` it is the horizontal segment `[W, W + 1]`, and `log χ`
     increases along it by exactly `ℓ`. So `h*(ζ)` is `±τ` times the number of times this segment crosses a lift of `Γ*`.
   - That number is 1 if `W` lies in the band between a lift and its translate by `−1`, which near `q` is `C`. It is 0 otherwise.
   - `h*` is locally constant, and `C`, `O` are connected, which proves the claim.

5. **A collision forces a visit to `C`.** Let `N = F({c₀ < Re w < c₀ + 2})`, the two columns to the right of `Γ*`. `N⁺ ⊂ O`, so
   `ψ = u*∘F` on `N⁺` up to a constant, and `ψ(w + 1) = ψ(w) + 1` there. (This is the `m = 0` of §2 Step 4, now without Koebe.)
   - **Reduction.** Suppose `ψ(w₁) = ψ(w₂)` with `w₁ ≠ w₂`. Reduce to `v₁, v₂` with `c₀ < Re v ≤ c₀ + 1`:
     `ψ(v₁) = ψ(v₂) + n`. Here `n ≠ 0`, because `ψ` is injective on the strip piece. Take `n ≥ 1`; the case `n ≤ −1` is the same with
     the roles exchanged.
   - **An orbit segment.** With `z_i = F(v_i)`, we get `χ(z₁) = e^{nℓ}χ(z₂)`, so `g^{∘n}(z₁) = z₂`. Let `ζ_j = f^{∘j}(z₂)` for
     `j = 0, …, n`. Then `ζ_j ∈ B₀` for `j < n`, and `ζ_n = z₁`. By a small perturbation of `v₁` (ψ is a local biholomorphism), no
     `ζ_j` lies on `Γ* ∪ g(Γ*)`.
   - **Telescoping.** `n = ψ(v₁) − ψ(v₂) = u*(z₁) − u*(z₂) = n + Σ_{j<n} h*(ζ_j)`. Hence `Σ h*(ζ_j) = 0`. Since `h* ∈ {0, τ*}`, the
     segment never visits `C`.
   - **Last exit.** If every `ζ_j` were in `N⁺`, the Abel relation would give `v₁ = v₂ + n`, impossible because `Re v₁, Re v₂` both
     lie in `(c₀, c₀ + 1]` and `n ≥ 1`. So let `j₁ < n` be the last index with `ζ_{j₁} ∉ N⁺`, and put `w' = A(ζ_{j₁+1})`.
     `ζ_{j₁} ∈ B₀`, so `ζ_{j₁} = g(ζ_{j₁+1}) = F(w' − 1)` by Step 3.
   - **Contradiction.** `F(w' − 1) ∉ N⁺` and `Re w' < c₀ + 2`, so `a < Re(w' − 1) ≤ c₀`. Thus `ζ_{j₁} ∈ C`, a visit to `C`. ∎

So **every re-entry passes through the column just before the cut**, and crossing that column always carries winding `τ* ≠ 0`. The
earlier case analysis — returns near the end, near-real returns, returns through the puncture — is not needed: the theorem covers all
three. Numerics agree: at `σ = 10^{-2}` and `10^{-3}`, 3 910 sampled orbits leave a box around `e`, go past `e + 2` and come back, and
every one visits `R_up` (scratch script `reentry.py`).

**Corollary 6.4 (S2-gate, proved, modulo (G) and `thm:uniqueness-kdw`).** For `b ∈ (η, b_par]`, the gate chart of `b^x` satisfies (Σ),
because its image is the strip `{0 < Re w < k − 1}` with `k − 1 > 3`, and (B), because `U⁺` is near `e`, inside `{0 < Im < π/λ}`. So
its `ψ` is injective. Hence:

- every good ⋄-chart of `b^x` coincides with the gate chart near `x₀` (S2);
- with §2, `b^x` has **exactly one** good ⋄-chart at every gate base (`∃!`, S1 + S2);
- the near-parabolic Fatou coordinate *is* the ⋄-chart, so Conjecture 2 of `MathProblem.md` holds for the ⋄-chart. Its identification
  with *Kneser's construction* holds exactly when that construction yields a good ⋄-chart at these bases, since any good chart equals
  the gate chart.

**Scope of Theorem 6.3.** It needs a chart whose image contains a vertical strip of width 3 down to `ℝ`, and whose upper half lies in
`g(ℍ)`. Gate charts have this. Kneser's chart of `exp` does not; its `ψ` is injective for a different reason, being a Riemann map. A
direct check of (Σ) and (B) for some chart of a general `f ∈ 𝒦_DW` would give S2 on the whole class without injectivity as a separate
hypothesis. That is the natural next target.

## 7. S2 on the class: the column criterion (2026-11-21, added)

Theorem 6.3 needed a straight strip of width 3. The same mechanism needs much less.

**Definition.** A *column* of a good chart `(U, A)` is a closed set `K = {x + iy : φ(y) − 1 ≤ x ≤ φ(y), y ≥ 0}` such that:

- `φ : [0, ∞) → ℝ` is continuous and eventually constant;
- `K ⊂ A(U)`;
- `F(K) ⊂ B₀ = g(ℍ)`, where `F = A^{-1}`.

The last condition holds automatically when `K + 1 ⊂ A(U)`, by the band lemma for the class. A *column chart* is a good chart with a
column.

**Theorem 7.1 (column criterion; HAND, unread).** Let `f ∈ 𝒦_DW` satisfy (D4). If some good ⋄-chart of `f` has a column, then its
canonical map `ψ` is injective. So every good ⋄-chart of `f` agrees with it near `x₀` (S2), by `thm:uniqueness-kdw`. And every good
⋄-chart of `f` has injective `ψ`.

*Proof.* Write `γ(y) = φ(y) + iy` for the right edge of `K` and `γ − 1` for the left edge.

1. **Cut and branch.** `Γ' = F(γ)` is a Jordan arc from `ℝ` to `q`: the real end because `F` is real on real points, the end at `q` by
   end-properness. `u' = log χ/ℓ` is single-valued and injective on `ℍ ∖ Γ'`. It jumps across `Γ'` by a fixed `τ' ∈ {±τ}`, the monodromy
   of one turn around `q`, so `τ' ≠ 0`.
2. **The second arc.** The pair `(γ − 1, γ)` lies in `A(U)`. By orbit-closedness, `F(γ) = f(F(γ − 1))`, and `F(γ − 1) ∈ B₀`, so
   `g(Γ') = F(γ − 1)`. The two arcs meet only at `q`. Since `F(K) ⊂ B₀`, they cut `B₀` into the column `C = F(int K)` and the
   connected rest `O`.
3. **Jumps.** Let `h' = u'∘f − u' − 1` on `C ∪ O`. It takes values in `τℤ` and is constant on each of `C`, `O`.
   - Near `q` use `W = log χ/ℓ`. There `A = W + c + ε(W)` with `ε → 0` (the cusp of `prop:canonical-psi`), and the `f`-step is exactly
     `W ↦ W + 1`.
   - Near the top the lifts of `Γ'` are near-vertical graphs, spaced `Re τ` apart. The disc condition `|ℓ − πi| ≤ π` is
     equivalent to `Re τ ≥ 1`, so a unit step crosses at most one lift, and always from left to right.
   - Hence `h' = τ'` on `C`, which near `q` is the band of width 1 to the left of a lift, and `h' ∈ {0, τ'}` on `O`.
4. **No collision.** Suppose `ψ(v₁) = ψ(v₂) + n`, with `v₁, v₂ ∈ int K` (a fundamental domain; perturb to generic) and `n ≥ 1`.
   - `ψ = u'∘F + const` on `int K`. `u'` and `F` are injective, so `n ≠ 0`.
   - With `z_i = F(v_i)`, `χ(z₁) = e^{nℓ}χ(z₂)`, so `z₂ = g^{∘n}(z₁)`. Put `ζ_j = f^{∘j}(z₂)` for `j = 0, …, n`; then `ζ_j ∈ B₀` for
     `j < n`.
   - Telescoping: `n = u'(z₁) − u'(z₂) = n + Σ_{j<n} h'(ζ_j)`.
   - But `ζ₀ = z₂ ∈ C` contributes `τ'`, and every other term lies in `{0, τ'}`. So the sum is `mτ'` with `m ≥ 1`, which is not 0.
     Contradiction. The case `n ≤ −1` follows by exchanging the roles. ∎

*Remarks.*

- **What the proof shows.** An orbit that starts in the column picks up one turn around `q` before it can come back, and turns are
  never undone, because every step crosses the cut in the same direction.
- **Compared with Theorem 6.3.** The last-exit argument and the second column are not needed; Theorem 6.3 is the case
  `K = {c₀ − 1 ≤ Re w ≤ c₀}`.
- **The exponent.** The proof uses only that consecutive lifts of `Γ'` near `q` are more than one unit apart. *Corrected
  2026-11-21 (§8):* this is not the disc. A vertical column forces `Re τ ≥ 2` through (T1) (Lemma 8.1), so the theorem is vacuous
  for `1 ≤ Re τ < 2`. §8 removes the restriction with slanted columns.

**Corollary 7.2 (S2 wherever S1 is known).** Uniqueness across regions holds for:

| f | why some good chart has injective `ψ` |
|---|---|
| `exp` and its real affine conjugates | Kneser's `ψ` is a Riemann map (`thm:uniqueness-exp`) |
| `b^x`, `b ∈ [1.9, 4.75]` | the X8a construction gives the same Riemann-map form |
| `b^x`, `b ∈ (η, b_par]` | the gate chart is a column chart (Theorem 7.1, (G)) |

Any later existence proof that produces either a Riemann-map `ψ` (Kneser-type) or a column (gate- or strip-type) gives S2 at once, with
no further work.

**What remains for the whole class: the Column Conjecture.** *Every `f ∈ 𝒦_DW` with a good ⋄-chart has a column chart.*
**Withdrawn as stated (2026-11-21, §8):** for `1 ≤ Re τ < 2` no ⋄-chart has a vertical column, so there the statement would say that
no good chart exists. It is replaced by the Slanted Column Conjecture of §8.

- By Theorem 7.1 together with `thm:uniqueness-kdw` ("injective for one iff for all"), the Column Conjecture implies S2 on all of
  `𝒦_DW`.
- **Why it is not automatic.** A good chart's region may be pathological. At some height its image can be a union of short intervals
  whose integer translates still cover the line, and orbit-closedness does not obviously forbid this, so a given chart need not contain
  a column.
- **What one would need.** It is enough to produce *one* column chart from *some* good chart. The two ends are fine: near `q` the chart
  continues along the Koenigs sheet, of width `Re τ ≥ 1`, and near ℝ along the real Abel function `Ã`. The open part is the middle
  heights.
- **Status.** S2 is therefore proved for every `f` at which existence is proved. The remaining case is an `f` whose only good charts
  come from a construction not yet known and contain no column.

## 8. Attack on the Column Conjecture: (T1) at the top, slanted columns (2026-11-21, added)

The conjecture was attacked by asking what a good chart's image can look like at large heights. The answer refutes the conjecture
as stated on part of the class, and points to the right form.

**Notation.** `τ = 2πi/ℓ`, so `Im τ > 0`. For a direction `d = e^{iθ}` with `Im d > 0`, the *offset* of a vector `v` from `ℝd` is
`s_d(v) = Re v − cot θ · Im v`, so `v ∈ s_d(v) + ℝd`. Put `r(d) = s_d(τ) = Re τ − cot θ · Im τ`. A band reaching the cusp has
`Re(ℓd) < 0`, which means `θ ∈ (arg τ, π)`, and there `r(d) > 0`. For a vertical band, `r = Re τ`.

**Lemma 8.1 ((T1) at the top; proved here).** Let `f` be holomorphic near a repelling fixed point `q` with exponent `ℓ`. Let `(U, A)`
be a good ⋄-chart, `Ω = A(U)`, `F = A^{-1}`. Suppose that above some height, `Ω` contains a band of direction `d` and horizontal
width 1, `B = {td + s : t > t₀, x₀ < s < x₀ + 1}`. Then `r(d) ≥ 2`. In particular, if `Ω` contains a vertical strip of width 1 above
some height, then

  `Re τ ≥ 2`,  equivalently  `|ℓ − πi/2| ≤ π/2`  (half of the disc `|ℓ − πi| ≤ π`).

More generally, a band of width `W` forces `r(d) ≥ W + 1`.

*Proof.* Let `Koe` be the Koenigs function of `f` at `q`, so `Koe∘f = e^{ℓ} Koe` near `q`, and `Koe` is injective near `q`.

1. **The end.** As in `prop:canonical-psi`, `E(w) = Koe(F(w)) e^{−ℓw}` is 1-periodic on pairs. It descends to the punctured disc
   `ζ = e^{2πiw}` and extends across `ζ = 0` with a value `E₀ ≠ 0`. So `Koe(F(w)) = e^{ℓw}(E₀ + o(1))` uniformly as `Im w → ∞` in `Ω`.
2. **Two points.** Suppose `0 < r(d) < 2`. The vector `1 − τ` has offset `s_d(1 − τ) = 1 − r(d) ∈ (−1, 1)`. So there are points
   `w₀ ∈ B`, at any height, with `w₀ + 1 − τ ∈ B` and both at horizontal distance `≥ δ > 0` from `∂B`.
3. **Rouché.** On a small disc about `w₀ + 1 − τ`, compare `Koe(F(w)) − e^{ℓ}Koe(F(w₀))` with `E₀(e^{ℓw} − e^{ℓ(w₀+1)})`. The second
   has a simple zero at the centre, because `e^{−ℓτ} = 1`. For `w₀` high enough, the first has a zero `w'` in the disc.
4. **Contradiction.** `Koe(F(w')) = e^{ℓ}Koe(z₀) = Koe(f(z₀))` with `z₀ = F(w₀)`. Both points are near `q`, by end-properness and
   continuity of `f` at `q`. Injectivity of `Koe` gives `F(w') = f(z₀)`. So `z₀ ∈ U`, `f(z₀) ∈ U`, and `A(f z₀) = w'`, which lies near
   `w₀ + 1 − τ` and so differs from `A(z₀) + 1`. This contradicts (T1).

The width-`W` version is the same argument: the offset `1 − r(d)` must have modulus `≥ W`. ∎

*Remarks.*

- **Sharpness and the record.** `thm:end-exponent-disc` and `thm:endchart`(ii) use only injectivity, the vector `τ`, which gives
  `r ≥ 1`. (T1) adds the vector `1 − τ`, which gives `r ≥ 2`. Both theorems remain true as stated; they are not sharp for ⋄-charts.
- **Numbers.**
  - `bˣ`: `Re τ = 2πy/(ln²(y/sin y) + y²)`, which is decreasing, equals 2 at `y = 2.43044`, `ln b = 62.5352`, and equals 1 at `b⋄`.
  - Kneser's flow: `Re τ_t = t*/t`, so `Re τ_t ≥ 2` iff `t ≤ t*/2 = 2.22348`.
  - Earlier results are consistent with the lemma. Theorem 6.3's strip of width 3 forces `Re τ ≥ 4`, which the gate has
    (`Re τ ≈ k + R`). Cor. 7.2 is unaffected: `Re τ = 4.447` for `exp` and `≥ 3.70` on `[1.9, 4.75]`.
- **Numerical check** (`plan/t1_top_collision.py`, Kneser's `tet` from `~/book/numerics/kneser_normalized_c7.py`). Take
  `f = exp^{∘3}` and the chart `A/3` on `tet(S)`, `S = {−1.9 ≤ Re w ≤ 1.1}`. Here `tet` is injective on `S`, which lies inside the
  certified width-4 strip, and `A(U)/3` is a vertical strip of width 1.
  - With `w = −0.425 + 3i`, the point `w' = −1.8715 + 1.9421i ∈ S` has `tet(w') = exp³(tet(w))` to `6·10⁻¹⁷`.
  - So `z = tet(w)` and `exp³(z)` both lie in `U`, but `A(exp³z)/3 − A(z)/3 = 1 − 1.4823 − 0.3526i = 1 − τ/3`.
  - The same holds at heights 2, 3, 4 and for `n = 4`. For `n = 2` no collision exists, as predicted (`2 < 2.2235`).

**Corrections the lemma forces in the book (not made; the author's decision).**

1. `prop:flowreach`(iii)–(iv) is **false as stated for `t*/2 < t ≤ 4.44`**. `A/t` on `tet` of a vertical strip of width `t`
   satisfies (T2), but violates (T1) at the top. (T1) on `tet` of a width-`t` strip needs injectivity of `tet` on width `2t`. So the
   statement is certified for `0 < t ≤ 2` (width 4) and numerical to `t*/2 = 2.2235` (width 4.44). For
   `t ∈ (t*/2, t*]` the exponent `tL` is admissible, and any good chart must be `A/t` by `thm:endchart`(i). Such a chart can only
   live on a region that is slanted at the top, and its existence is open.
2. "For `Exp^{∘n}` the selected chart is `A/n` for `n ≤ 4` (certified)" holds for `n ≤ 2`. For `n = 3, 4` the certified chart fails
   (T1), as checked above, and existence is open.
3. `rem:disc-is-a-choice` and the comment after `def:diamond` say that the disc "admits exactly the ends at which a vertical strip
   works". Vertical strips work exactly on the half disc `|ℓ − πi/2| ≤ π/2`. The disc is the set of ends at which some region (a
   strip of direction `d` with `r(d) ≥ 2`) can be injective and Abel at the top, and that holds for every `ℓ`
   (`prop:end-cannot-decide`). So the stated rationale for D-END-3 needs rewording; the decision itself is not affected.
4. **Not affected:**
   - the half-disc and TK-region charts of `bˣ`, which are slanted at the top along `−ℓ̄` with `r = 2π/Im ℓ > 2`;
   - Lemma H, which is on that construction;
   - the certified S1 window;
   - `b⋄`, which is where the disc of Definition (I) ends;
   - the gaps of `prop:flowreach`(ii).

**Definition (slanted column).** Let `γ` be a Jordan arc in the closed upper half-plane, from a real point to `∞`, with
`γ ∩ (γ + n) = ∅` for every `n ≠ 0`, and eventually a ray of some direction `d` with `Im d > 0`. Let `K` be the closed region
between `γ − 1` and `γ`, so that `K + ℤ` is the closed upper half-plane. `K` is a *slanted column* of `(U, A)` if `K ⊂ Ω` and
`F(K) ⊂ B₀`. The columns of §7 are the case `d = i`.

**Theorem 8.2 (column criterion, slanted; HAND, unread).** Theorem 7.1 holds with "column" replaced by "slanted column", with no
condition on `ℓ` beyond Definition (I).

*Proof.* The proof of 7.1 goes through unchanged, except for one point in Step 3. Near `q`, in `W = log χ/ℓ`, the lifts of
`Γ' = F(γ)` are rays of direction `d`, and consecutive lifts are at horizontal offset `r(d)`. Lemma 8.1 gives `r(d) ≥ 2 > 1`. So a
unit horizontal step crosses at most one lift, and always from left to right. Hence `h' = τ'` on `C` and `h' = 0` on `O`. Step 4
uses only `K + ℤ = closed upper half-plane`. ∎

**Corollary 8.3 (S2 for `bˣ` from the TK region; conditional).** Let `b ∈ (η, b₁]` with `ln b₁ = 26.30803`, and assume Kneser's `Ψ_b` is biholomorphic on
Trappmann and Kouznetsov's initial region `G_b` (the hypothesis of `prop:disc-not-necessary`, asserted in TK Cor. 1 for every
`b > η`). Then every good ⋄-chart of `bˣ` coincides with `Ψ_b` near `x₀`: S2, and with S1, `∃!`.

*Proof.* By `prop:disc-not-necessary`, `Ψ_b` on a neighbourhood of `G_b` is a good chart, and it is a ⋄-chart because `b ≤ b⋄`.

- **The column.** The image of the boundary arc is the image of the segment plus 1, so every horizontal line meets `Ψ_b(G_b)` in an
  interval of length one. Hence `K = Ψ_b(G_b) ∩ {Im w ≥ 0}` is the region between `γ − 1` and `γ`, with `γ` a graph over the height,
  eventually of direction `−ℓ̄_b`.
- **`F(K) ⊂ B₀ = {0 < Im z < π/ln b}`.** Write `y = ln b · Im L_b = arg L_b`.
  - If `y ≤ π/2`: `G_b ⊂ {|Im z| ≤ Im L_b}` and `y < π`.
  - If `y > π/2`: the arc `b^{[L̄_b, L_b]} ⊂ {|z| = |L_b|}` rises to height `|L_b|`, and `ln b · |L_b| = y/sin y`. This is `≤ π`
    exactly for `ln b ≤ 26.30803` (`y ≤ 2.31373`).
  - Beyond `b₁` part of `G_b` leaves `B₀`, and the column must be moved. This is the record's own threshold for the deck lift
    (Lemma H2, `KNESER-INPUT.md`).
- **Conclusion.** Theorem 8.2 gives an injective `ψ`, and `thm:uniqueness-kdw` gives S2. ∎

So on `(η, e^{26.308}]`, **S2 for `bˣ` follows from S1 whenever S1 is proved by the TK region**. That range includes
`(e^{π/2}, e^{26.308}]`, where `Re L_b < 0`. On `(e^{26.308}, b⋄]` a column inside `B₀` is still owed;
this is the deck-lift range, and it contains the range `ln b > 62.535` where no vertical column exists.

**Slanted Column Conjecture (replaces §7's; no longer needed for S2, see §9).** *Every `f ∈ 𝒦_DW` with a good ⋄-chart has a good chart with a slanted column.* By
Theorem 8.2 and `thm:uniqueness-kdw`, it implies S2 on all of `𝒦_DW`.

**Status: not proved.**

- Lemma 8.1 pins the top: any column must run along a direction with `r(d) ≥ 2`, and such directions exist for every `ℓ`.
- Near `ℝ` the real chain gives the bottom.
- The open part is still the middle heights of an arbitrary good region.
- The gluing route was also tried: glue a fundamental domain `C` bounded by an arc `Γ` and `g(Γ)`, then uniformise the double. It
  produces (T2)–(T4), orbit-closedness and end-properness for free. It needs `f(C) ∩ C = ∅` for (T1), and that is exactly where an
  arbitrary `Γ` can fail. An arc `Γ` with that property would prove S1 and S2 on `𝒦_DW` together, which is floor V1, so this route
  is not easier than existence.

## 9. S2 without a column: fundamental arcs (2026-11-21, added)

The attack on the Slanted Column Conjecture showed that the column interior is never used. Neither is the chart region, nor the
geometry at `q`. Theorem 8.2 needs only the two edges, and those can be drawn in the `z`-plane without any chart.

**Definition.** Let `f ∈ 𝒦_DW` satisfy (D4). A *fundamental arc* is a Jordan arc `Γ` from a real point `x* > a`, `x* ∉ P` (the
puncture class), to `q`, such that:

- `Γ ∖ {x*} ⊂ B₀ = g(ℍ)`;
- `Γ` is `C¹` and transverse to `ℝ` near `x*`;
- `Γ ∩ g(Γ) = {q}`, equivalently `Γ ∩ f(Γ) = {q}`.

No condition is imposed at `q`, and no chart is involved.

**Theorem 9.1 (S2 from a fundamental arc; HAND, unread).** Let `f ∈ 𝒦_DW` satisfy (D4) and have a fundamental arc. Then:

- every good ⋄-chart of `f` has injective `ψ`;
- any two good ⋄-charts normalised at the same `x₀` coincide near `x₀`.

Both hold with or without the disc. All good charts equal, near `x₀`, the real Abel function `Ã_Γ` built from `Γ` below.

*Proof.* Put `ℓ = ℓ_ℝ(f)`, `τ = 2πi/ℓ`.

0. **The region.** `g` is continuous up to `(a, ∞)` and real there (D3), so it reflects to a conformal bijection
   `G : ℂ ∖ (−∞, a] → B₀ ∪ ℝ ∪ B̄₀`, a simply connected set. The curve `J = [g x*, x*] ∪ Γ ∪ gΓ` is a Jordan curve in that set.
   - So its interior `C` lies in it. `C` contains no point of the lower half-plane, which is connected, unbounded and disjoint from
     `J`. Hence `C ⊂ B₀`.
   - `Γ ∪ gΓ` is a cross-cut of `B₀`, so `B₀ ∖ (Γ ∪ gΓ) = C ⊔ O` with `O` connected.
1. **The branch.** `u' = log χ/ℓ` is single-valued and injective on the slit domain `ℍ ∖ Γ`. It jumps by a fixed `±τ` across `Γ`.
2. **The jump function.** For `ζ ∈ C ∪ O`, put `h(ζ) = u'(fζ) − u'(ζ) − 1 ∈ τℤ`. Here `fζ ∉ Γ` because `ζ ∉ gΓ`. `h` is constant on
   `C` and on `O`.
3. **The values of `h`, read at the real axis.** Take a thin neighbourhood `N` of `ℝ` in `ℍ` below the minimum height of
   `Γ ∖ (disc at x*)`. Then `N ∖ Γ` has a left part and a right part, and `u' − s_N/ℓ` is constant on each. By the definition of
   `ℓ_ℝ`, `s_N(fζ) − s_N(ζ) = ℓ_ℝ = ℓ` for `ζ ∈ N₁`.
   - `O`: for `ζ` just above `x > x*`, both `ζ` and `fζ` are on the right, so `h = ℓ_ℝ/ℓ − 1 = 0`.
   - `C`: for `ζ` just above `x ∈ (g x*, x*)`, `ζ` is on the left and `fζ` on the right, so `h = τ'`, the jump, which is `±τ ≠ 0`.

   This step uses neither the disc nor any property of `q`.
4. **Gluing.** Identify `gΓ` with `Γ` by `f`, and `g x*` with `x*`.
   - `f` maps the `C`-side of `gΓ` to the non-`C`-side of `Γ`. This holds near `ℝ` because `f` is real and increasing, and it
     persists along the arc. So near a point `p ∈ Γ` the glued surface is the plane disc `(Δ ∩ C̄) ∪ f(g(Δ) ∩ C̄) = Δ`, and no
     regularity of `Γ` is needed.
   - Near `x*` the two sectors make a half-disc.
   - The result `S` is an annulus: its boundary is the real circle `[g x*, x*]/∼`, analytic, and its other end is at `q`.
   - Uniformise the double. This gives `A_Γ : S → {0 < Im w < H}/ℤ`, conformal, real-analytic and increasing on the real circle,
     with `A_Γ(f z) = A_Γ(z) + 1` across the glued edge.
5. **The map `ψ_Γ`.** Put `ψ_Γ = u'∘A_Γ^{-1}` on `A_Γ(C)`. By Step 3, `u'` from the `C`-side at `fz ∈ Γ` equals `u'(z) + 1`. In
   the glued disc `Δ`, both sides equal the continuation of `u'` from `C`. So `ψ_Γ` is holomorphic on the strip and satisfies
   `ψ_Γ(w + 1) = ψ_Γ(w) + 1`.
6. **Injectivity.** Suppose `ψ_Γ(v₁) = ψ_Γ(v₂) + n`. Perturb so that `v₁, v₂` lie in `A_Γ(C)` and the orbit below avoids the cut.
   - If `n = 0`, then `v₁ = v₂`, since `u'` is injective.
   - If `n ≥ 1`, then `χ(z₂) = μⁿχ(z₁)`, so `z₂ = gⁿ(z₁)`. With `ζ_j = g^{n−j}(z₁) ∈ B₀` for `j < n`, telescoping gives
     `Σ_{j<n} h(ζ_j) = 0`.
   - But `h(ζ₀) = τ'` because `ζ₀ ∈ C`, and every other term is in `{0, τ'}`. Contradiction.

   So `ψ_Γ` is injective modulo `ℤ`.
7. **The end at `q` is a puncture, and `ψ_Γ − w → c`.**
   - At the `q`-end `|χ| → 0`, so `Re(ℓφ) → −∞` for the 1-periodic `φ = ψ_Γ − w`, uniformly on a period if `H < ∞`. A harmonic
     function cannot tend to `−∞` uniformly at a boundary circle (harmonic measure), so `H = ∞`.
   - Then `e^{2πiψ_Γ}` is injective on the punctured disc. Its singularity at 0 is not essential (Casorati–Weierstrass), and it
     winds once positively, so it has a simple zero at 0.
8. **Comparison.** `ψ_Γ` has exactly the properties of a reference chart that `thm:uniqueness-kdw` uses:
   - `e^{2πiψ_Γ}` is conformal on `𝔻` with a simple zero at 0;
   - its boundary values are `Q` on the fundamental interval `[g x*, x*)`, traced once, continuous off one puncture-class point;
   - its cluster set at that point is `Q` on a relative neighbourhood in `ℍ` of a point of `P`;
   - its real Abel function is `Ã_Γ`, which extends `A_Γ|[g x*, x*]` by the Abel equation.

   Every good chart has exponent `ℓ_ℝ` (`thm:exponent-forced`), so its `ψ` is built from the same `u`. The counting argument of
   `thm:uniqueness-kdw` then shows that its `ψ` is injective and equals `ψ_Γ(· + s) + n`, so the chart is `Ã_Γ − Ã_Γ(x₀)` near
   `x₀`. ∎

**Lemma 9.2 (where fundamental arcs come from).**

- (a) If a good chart has a slanted column `K` with right edge `γ`, then `F(γ)` is a fundamental arc.
- (b) More generally, take a good chart and an arc `γ ⊂ Ω⁺ ∪ {a}` from a real point to the cusp with `F(γ) ⊂ B₀` and
  `γ ∩ (γ + 1) = ∅`. Then `F(γ)` is a fundamental arc. Indeed, `F(w₁) = g(F(w₂))` gives `F(w₂) = f(F(w₁))`, and (T1) then forces
  `w₂ = w₁ + 1`.

So Theorem 9.1 contains Theorems 7.1 and 8.2.

**Theorem 9.3 (`bˣ`: the straight segment is a fundamental arc; proved here).** Let `f(z) = e^{λz}` with `λ > 1/e`. Let `L` be its
principal fixed point, `y = arg L = λ Im L ∈ (0, π)`, and take `x* > 0`, `x* ∉ P`. Then `Γ = [x*, L]` is a fundamental arc.

*Proof.*

- **`Γ ⊂ B₀`.** `Γ ∖ {x*}` lies in the strip `0 < λ Im z ≤ y < π`, which is `B₀`.
- **Polar form.** Both `Γ` and `f(Γ)` are polar graphs over `θ ∈ [0, y]`. `Γ` is a line not through 0, so `arg` is monotone on it.
  `f(x* + t(L − x*))` has argument `ty`.
  - `log R_f(θ) = λx* + (θ/y)(λ Re L − λx*)` is linear.
  - `log R_Γ(θ) = log p − log cos(θ − θ₀)` is convex.
- **No crossing.** `D = log R_Γ − log R_f` is convex, with `D(0) = log x* − λx* < 0`, since `e^{λx} > x` for `λ > 1/e`, and
  `D(y) = 0`, since `|L| = e^{λ Re L}`. Hence `D < 0` on `[0, y)`, and `f(Γ) ∩ Γ = {L}`.
- **`Γ ∩ gΓ = {L}`.** If `z ∈ Γ ∩ gΓ`, then `f(z) ∈ f(Γ) ∩ Γ = {L}`, so `z = L`.
- **The real end.** Transversality at `x*` is clear, and (D4) holds for `bˣ`. ∎

**Corollary 9.4 (S2 for `bˣ` at every base; HAND, unread, modulo `thm:uniqueness-kdw` and `thm:exponent-forced`).** For every
`b > e^{1/e}`, any two good ⋄-charts of `bˣ` (with or without the disc), normalised at the same `x₀`, coincide near `x₀`. In
particular, (S2) of the Selection Theorem holds on all of `𝒦_b = (η, b⋄]`.

- **What this replaces.** It needs no existence result, no Kneser chart, no (G) and no column.
- **What it supersedes.** Corollaries 6.4 (its S2 part), 7.2 (the `bˣ` rows) and 8.3.
- **What stays open.** Existence (S1) off `[1.9, 4.75]`. Where S1 holds, `∃!` follows at once.

**The class.** S2 on `𝒦_DW` now reduces to the **Fundamental Arc Conjecture**: *every `f ∈ 𝒦_DW` with (D4) and an interior
Denjoy–Wolff point has a fundamental arc.* This is a statement about `f` alone.

- **Evidence.** Numerically the straight segment `[x*, q]` works for `e^z + εe^{2z}`, `ε ∈ {0.01, 0.1, 0.5, 2}`, at four starting
  points each: the segment lies in `B₀` and `f(S) ∩ S = ∅` away from `q` (`plan/fundamental_arc_check.py`).
- **How it could fail.** A map with no segment fundamental arc needs `f(S)` to cross `S` for every `x*`.
- **Status.** The Slanted Column Conjecture is no longer needed for S2. It remains open as a statement about charts.

**A route to existence (corrected and tested 2026-11-22).** Take `U = C ∪ Γ ∪ f(V)`, symmetrised, where `V ⊂ C` is a thin
neighbourhood of `gΓ`, so the collar lies on the `Γ` side only. The glued chart `A_Γ` on `U` satisfies (T2)–(T4), orbit-closedness and
end-properness. It satisfies (T1) as soon as:

- (i) `f(C) ∩ C = ∅`;
- (ii) near `L`, the offset `r = 2π/Im ℓ > 2`. For the segment this holds, since `Im ℓ = y < π`.

Why this is enough:

- `f(V) ∩ V = ∅` follows from (i).
- `f²(V)` lies near `fΓ`, and `fΓ ∩ C̄ = {L}`. Here `fΓ` does not enter `C`, by (i); it meets `Γ` only at `L` (Thm 9.3); and it misses the
  real segment.
- Near `L`, (ii) handles the rest in `W`-coordinates.

The earlier condition `f²(C) ∩ C = ∅` is **not** needed. Numerically (`plan/glue_t1_check.py`, `ln b ∈ {0.38, …, 1000}`, `x*/|L| ∈ {0.3, 1, 2}`,
grids of about 10⁵ points of `C`) the picture is:

- `f(C) ∩ C = ∅` in every case;
- `f²(C) ∩ C ≠ ∅` for `ln b ≥ 20`, consistent with `r < 3` near `L`;
- `f²(Γ)` crosses `Γ` away from `L` for some `x*` at `ln b ≥ 10`. Both are harmless for this `U`.

**Proof target (Lemma G):** `f(C) ∩ C = ∅` for `C` bounded by `[g x*, x*]`, `[x*, L]` and `g([x*, L])`.

- Take `x* > 1`, so that `g x* > 0`.
- It suffices that `gΓ` is radially inside `Γ` in polar coordinates about 0. Then `C` is radially inside `Γ`, while `f(C)` is radially
  outside it by Theorem 9.3.
- A proof gives S1 by hand on `(η, b⋄]`, hence `∃!`. For `ln b → 2·10¹¹` it needs an asymptotic argument, not numerics.

## 10. Lemma G proved; S1 for `bˣ` at every base by gluing (2026-11-22, added)

The §9 target was `f(C) ∩ C = ∅`, by showing that `gΓ` is radially inside `Γ`, with `x* > 1`. Polar coordinates are not needed.
The line through `x*` and `L` separates `C` from `f(C)` for every `x* > 0` and every `λ > 1/e`.

**Notation.** `f(z) = e^{λz}`, `λ > 1/e`, `g = Log/λ`, `L` the principal fixed point, `y = λ Im L ∈ (0, π)`. Take `x* > 0`, `x* ∉ P`,
`Γ = [x*, L]`, `d = L − x*`, `w_t = x* + td`. Let `l` be the line `x* + ℝd`, and `H₀` the open half-plane bounded by `l` that contains
`0`. In the coordinate `s = (z − x*)/d`, `H₀ = {Im s > 0}`: indeed `Im(−x*/d) = x* Im L/|d|² > 0`.
`J = [g x*, x*] ∪ Γ ∪ gΓ`, and `C = int J`.

**Lemma G (proved).** `C ⊂ H₀` and `f(C) ∩ H̄₀ = ∅`. Hence `f(C) ∩ C = ∅`, and moreover `f(C̄) ∩ C̄ = Γ`.

*Proof.*

1. **`gΓ ∖ {L} ⊂ H₀`.** Put `G(t) = (g(w_t) − x*)/d`. Then `G'(t) = g'(w_t) = 1/(λ w_t)`, so
   `d/dt Im G(t) = −Im w_t/(λ|w_t|²) = −t Im L/(λ|w_t|²) < 0` for `t ∈ (0, 1]`. Also `G(1) = 1`, because `g(L) = L`: `Log L = λL`
   since `λ Im L ∈ (0, π)`. So `Im G` decreases strictly to `0`, and `Im G(t) > 0` on `[0, 1)`.
2. **`J ⊂ H̄₀` and `C ⊂ H₀`.** `Γ ⊂ l`; `gΓ` is covered by step 1; and every real number `< x*` lies in `H₀`, because `l` meets `ℝ`
   only at `x*` and `0 ∈ H₀`. A bounded Jordan domain lies in the convex hull of its boundary, which here is in `H̄₀`. An open subset
   of `H̄₀` lies in `H₀`.
3. **`f(C) = int f(J)`.** `J`, and hence `C̄`, lies in the closed strip `0 ≤ λ Im z ≤ y`. On `Γ`, `λ Im = ty`; on `gΓ`,
   `λ Im g(w) = arg w ∈ [0, y]`. `f` is injective on that strip, because `y < π < 2π`. So `f : C̄ → f(C̄)` is a homeomorphism, and
   `f(C) = int f(J)`, with `f(J) = [x*, e^{λx*}] ∪ fΓ ∪ Γ` (`f(gΓ) = Γ`).
4. **`f(J) ⊂ ℂ ∖ H₀`, with `f(J) ∩ l = Γ`.**
   - `fΓ ∖ {L}`: by Thm 9.3, `R_f(θ) > R_Γ(θ)` for `θ = ty ∈ [0, y)`. On the ray of argument `θ ∈ [0, y]`, which meets `l` at
     distance `R_Γ(θ)`, the points beyond `R_Γ(θ)` are outside `H̄₀`.
   - `[x*, e^{λx*}]`: real and `≥ x*`, so outside `H₀`, and on `l` only at `x*`.
   - So `f(C) ⊂ ℂ ∖ H̄₀`, by the convex-hull argument of step 2. ∎

The same computation gives `g(C̄) ∩ Γ = {L}` and `fΓ ∩ C̄ = {L}`. The numerics agree (`plan/lemma_g_check.py`, 40 digits):
`λ ∈ {0.3679, …, 62.535, 10³, 10⁶, 10⁹, 1.99·10¹¹}`, `x*/|L| ∈ {0.05, 0.3, 1, 2, 10}`. `Im G(t)/(1−t)` and the signed distance of
`f(w_t)` beyond `l` divided by `(1−t)` stay positive, with minima `8.7·10⁻⁴` and `3.9·10⁻³`. `r = 2π/y` falls from 594 (`λ = 0.3679`)
to 2.087 (`λ = 1.99·10¹¹`). It stays above 2, since `y < π`.

**Theorem 10.1 (S1 for `bˣ` at every base; HAND, unread).** For every `b ∈ (e^{1/e}, b⋄]` and `x* > 0`, `x* ∉ P`, the glued chart
`A_Γ` of Thm 9.1 Step 4, on `U = C ∪ Γ° ∪ f(V) ∪ (g x*, x* + ε) ∪` conjugates, is a good ⋄-chart of `bˣ` with end `L`. Here `V ⊂ C` is a thin
one-sided neighbourhood of `gΓ ∪ {g x*}`. With Cor 9.4, `𝔄⋄[bˣ]` exists and is unique on all of `𝒦_b`.

*Proof.* Steps 4 and 7 of Thm 9.1 give `A_Γ : S → {Im w > 0}/ℤ` (the `L`-end is a puncture), and its double
`S ∪ S̄ ≅ ℂ/ℤ`. That is the only input from §9.

- **Well defined on `U`.** Put `A_Γ(fz) = A_Γ(z) + 1` on `f(V)`. Then `f(V) ⊂ f(C)` misses `C` (Lemma G) and `Γ` (`Γ ⊂ ∂f(C)`). On the
  glued disc at `p ∈ Γ`, both sides are one holomorphic function (Step 4). Near `x*` the two sectors make a half-disc. `U` is open,
  connected, conjugation-closed, and `U ∩ ℝ = (g x*, x* + ε)`.
- **(T1), injectivity.** `C ∪ Γ°` injects into `S`. Let `F₀ = A_Γ(C ∪ Γ°)`. Then `A_Γ(f(V)) = A_Γ(V) + 1 ⊂ F₀ + 1`, and the translates
  `F₀ + k` are pairwise disjoint. The two halves map to the two half-planes.
- **(T1), Abel whenever `z, fz ∈ U`.** By symmetry take `Im z ≥ 0`.
  - `z ∈ V`: holds by definition.
  - `z ∈ C ∖ V`: `fz ∈ f(C)`, which misses `C`, `Γ` and the lower half. And `fz ∈ f(V)` would force `z ∈ V`, by injectivity on the
    strip. So `fz ∉ U`.
  - `z ∈ Γ°`: `fz ∈ fΓ`, which misses `C̄ ∖ {L}` (Lemma G) and `f(V)` (injectivity, `V ∩ Γ = ∅`). So `fz ∉ U`.
  - `z ∈ f(V)`: we need `f²(V) ∩ U = ∅`.
    - `f²(V) ∩ f(V) = f(f(V) ∩ V) = ∅`.
    - `f²(V) ∩ Γ = f(f(V) ∩ gΓ) = ∅`, because `gΓ ⊂ H₀ ∪ {L}` and `f(V) ⊂ ℂ ∖ H̄₀`.
    - `f²(V) ∩ C = ∅` ⟸ `f(V) ∩ g(C) = ∅` (if `fz ∈ C ⊂ B₀`, then `z = g(fz)`, as `z` lies in the strip). Away from `L`, this holds
      for thin `V`, because `g(C̄) ∩ Γ = {L}` and `g(C̄) ∩ ℝ = [g²x*, g x*]`.
    - Near `L`, in `ζ = log χ` (with `f : ζ ↦ ζ + ℓ` and `Im ℓ = y`), the curves `Γ + kℓ` are asymptotically horizontal at heights
      `θ_Γ + ky`. `C` is the band `(θ_Γ − y, θ_Γ)`: it must be the short sector, since the long one would meet `f(C)`, contradicting
      Lemma G. `f(V)` is `(θ_Γ, θ_Γ + δ)` and `f²(V)` is `(θ_Γ + y, θ_Γ + y + δ)`, all mod `2π`. These miss `C`, `Γ` and `f(V)` iff
      `2y + δ < 2π` and `δ < y`. As `y < π` (condition (ii) of §9, `r > 2`), some `δ > 0` works.
- **(T2).** `F₀ ∪ (A(V)+1) ∪` conjugates, together with the real interval, contains a fundamental domain of `ℂ/ℤ`.
- **(T3).** Step 7 gives `log χ/ℓ − A_Γ → c` at `L`, on the simply connected sector `D = U ∩ B(L, ρ)`. Here `ℓ = ℓ_ℝ`, the
  exponent forced by `thm:exponent-forced`, and it lies in the disc exactly for `b ≤ b⋄`.
- **(T4).** `A_Γ` is real on the real circle, and is normalised at `x₀`.
- **Orbit-closed.** `A(U) ⊂ F₀ ∪ (F₀ + 1)` together with the conjugates. So `A(v) = A(u) + n` with `n ≥ 1` forces `n = 1`, `v ∈ f(V)`,
  `v = f(u)`.
- **End-proper.** Large `Im A_Γ` on `F₀` means a neighbourhood of the puncture of `S`, that is `C ∩ B(L, ε)`. On `f(V)` it means
  `f` of such a point. ∎

**What this changes.**

- **S1 on `(η, b⋄]`, by hand.** It needs no Lean, no Arb, no Lemma P, no input (G), no Lemma T, and none of the six off-window pieces.
  The window ends `(1.88394, 1.9)` and `(4.75, e^{π/2})` are covered. Together with Cor 9.4, `∃!𝔄⋄[bˣ]` holds on all of `𝒦_b`.
  It rests on the hand Steps 3–7 of Thm 9.1, `thm:exponent-forced` (machine-read), and, for the `!`, `thm:uniqueness-kdw`.
- **Dependencies at `b = e`.** At `b = e` the theorem is independent of Kneser's chart. The P6 certificates (K1 chord, K2 band) become
  a second proof there.
- **The Paulsen–Cowgill gap** (LIT §3a: simple connectivity of `R_b`, shown only by a figure at `b = e`) is filled by a different
  route. The fundamental domain is drawn in the `z`-plane, and its injectivity is Lemma G, a one-line monotonicity.
  **Grade: NEW** (the method is Kneser's; the domain and the lemma are not in the sources read). Regrade at the next literature pass.
- **The class.** The same proof works for any `f ∈ 𝒦_DW` with a fundamental arc `Γ`, if the region `C` it cuts off satisfies
  `f(C) ∩ C = ∅` and the end rotation `y = Im ℓ < π`. That is (E′) on `𝒦_DW`, reduced to a **Separated Fundamental Arc Conjecture**.
  For `e^z + εe^{2z}` the segment is the candidate (numerics owed: a `lemma_g_check` variant).
- **Owed.**
  - A human reading of Thm 9.1 Steps 3–7 and of Thm 10.1; these now carry both S1 and S2 for `bˣ`.
  - The book (`thm:selection-target`, the existence section) and the selection report `sec:existence`, `sec:split`: not edited.
  - The off-window split (Lemmas T/P/H) becomes a second route, no longer needed for `bˣ`.
  - ~~Check whether `𝔄_Γ` equals Kneser's chart at `b = e`.~~ **Done 2026-11-22** (`plan/glued_chart_compare.py`, NUM, not
    certified). The glued chart was computed directly from `D = C ∪ C̄`, the gluing `log w ↦ w` on `Γ`, and Koenigs asymptotics at
    `L, L̄`. It uses the strip-coordinate least-squares method of `kneser_lean_window.py`, and no Kneser, TK or `H` data.
    - The domain was `x* ∈ {1.5, 2, 2.5}`; the gluing residual was `≤ 2·10⁻¹¹`.
    - `φ(0)` matches TK to `≤ 3.8·10⁻¹³` and `tet(1/2)` to `≤ 6.4·10⁻¹³`.
    - `A(x) − A(0)` matches the Lean-window chart on `[−3, 12]` to `≤ 1.6·10⁻¹¹`.
    - So three different arcs give one chart, Kneser's, as Cor 9.4 predicts.
- **Supersedes** the §9 sketch ("`gΓ` radially inside `Γ`, `x* > 1`, asymptotics for `ln b → 2·10¹¹`"): `x* > 0` suffices, and no
  asymptotics are needed.

**Lean, 2026-11-25: Lemma G and Theorem 9.3 machine-checked at every base** (`~/ocac_base/OcacBase/Glue/`: `FixedPoint`,
`LemmaG`, `LemmaGBase`, `Slices`; no `sorry`, standard axioms only).

- **The statement.** `lemmaG_base`: for every `λ > 1/e` and `x* > 0` there is a fixed point `L` with `0 < λ Im L < π` such that:
  - `C` is nonempty;
  - `C ⊂ H₀` and `f(C) ∩ H̄₀ = ∅`, so `f(C) ∩ C = ∅`;
  - `fΓ ∩ Γ = {L}`;
  - `C ⊂ {0 ≤ λ Im z ≤ π}`, and `f` is injective on that strip.
- **The fixed point.** `exists_fixedPoint_base` is restated word for word from `ocac_2` `KoenigsBase` §3, whose module imports
  certificate-dependent files.
- **The proof is shorter than the hand proof above.** Put `σ z = Im((z − x*) conj d)`, so that `H₀ = {σ > 0}`.
  - *The region.* `C` is defined by its horizontal slices: the open interval from `g(w_t)` to the line `l`, for
    `t ∈ (0,1)` (`mem_C_iff`). `t ↦ Im g(w_t)` has derivative `x* Im L/(λ|w_t|²) > 0` (`Slices`), so `gΓ` is a graph over
    the height and `C = int J`. No Jordan curve theorem is used, and no convex hull.
  - *`f(C)` beyond `l`* (replaces steps 3–4). `f` maps the horizontal line through `g(u)`, `u ∈ Γ`, onto the ray through
    `u`. A point `r > 0` to the right goes to `ρu` with `ρ = e^{λr} > 1`, and `σ(ρu) = x* Im L (1 − ρ) < 0`.
  - *Theorem 9.3.* `fΓ ∖ {L}` lies beyond `l` by the same identity: every height of `Γ` is a height of `gΓ` (IVT), and
    `gΓ ⊂ H₀` (step 1). The convexity of `log R_Γ` is not needed.
- **What stays by hand.** Thm 9.1 Steps 3–8 and Thm 10.1, i.e. the gluing and uniformisation. Next in Lean: the fibre
  hypothesis of `SqrtDescent` from Lemma G, with `D = C ∪ Γ ∪` collar.

**Lean, 2026-11-25 (later): the fibre core, Thm 9.1 Steps 1–6, at every base.** Modules in `~/ocac_base/OcacBase/Glue/`:
`Telescope`, `Koenigs`, `Region`, `Jump`. No `sorry`, standard axioms only.

- **The statement.** `fibre_core_base`: for every `λ > 1/e` and `x* > 0` there are:
  - the Koenigs function `χ` of `g` on `ℍ`;
  - a holomorphic `Φ` with `e^Φ = dslope χ L`;
  - `ℓ ≠ 0` with `e^ℓ = λL`.

  Put `lχ = Log((z − L)/d) + Φ + Log d` and `Kf(ζ) = lχ(fζ) − lχ(ζ)`. Then:
  - `Kf = ℓ − 2πi` on `F = C ∪ Γ°`;
  - `Kf = ℓ` on `O = B₀ ∖ (F ∪ {L})`;
  - `exp(2πi lχ/ℓ)` is injective on `F`.
- **How the proof is organised.**
  - *The branch.* `Im((z − L)/d) = σ(z)/|d|²`, so `Log((z − L)/d)` is cut exactly along `Γ`. No simple-connectivity argument
    is needed. `Φ` comes from `exists_holomorphicLog` on the convex `ℍ`.
  - *The Koenigs function.* `χ(z) = χ_N(λz)`, with `χ_N` from the normal-form port, which needs no window and no certificate.
  - *Constancy.* `Kf` is continuous within `F` and within `O`, and both are preconnected (`Region`).
    - At `gΓ°`, continuity holds because points of `O` nearby lie left of `gΓ`, which is the polar identity.
    - `O` is preconnected because each point joins the top band by a horizontal and a vertical segment, going left past
      `Re = M₀` or right past `l`.
  - *The jump.* The two constants differ by `2πi`, read at `w(1/2)` from both sides with Mathlib's one-sided limits of `Log`.
  - *Injectivity.* `Telescope.injOn_exp` is the abstract counting argument. It takes the jump `−2πi/ℓ` on `F` and `0` off `F`,
    and needs neither `ℓ = ℓ_ℝ` nor the disc.
- **Still owed for the descent (`SqrtDescent.hasHolomorphicSqrt_of_descent`), on `D = F ∪ f(V)`, `E = V ⊂ C`:**
  - (a) *The holomorphic `h` on `D`.* Use the forward-ray branch `û = (Log((L − z)/d) + Φ + Log d)/ℓ`. It equals `u − iπ/ℓ`
    on `F` and `u + iπ/ℓ` on `f(C)`. So `û∘f − û − 1 = J + 2πi/ℓ = 0` on `C`: the deck relation `h∘f = h`.
  - (b) *The fibres on `D`.* Reduce `f(V)` to `V` by one deck step, then use `fibre_core`.
  - (c) *The other hypotheses.* Openness of `D`, square roots on `D`, local injectivity, the cusp at `L` (`hcusp`, `hlim`),
    `0 ∉ h(D)`, and `D ∩ B(L, ρ)` preconnected. For the square roots, either show that `C` is convex (`X(h)` is a convex
    function of the height) and glue `C` to `f(V'')`, or use the overlap lemma.

**Lean, 2026-11-27: item (a), the deck relation, at every base** (`~/ocac_base/OcacBase/Glue/Deck.lean`; no `sorry`).

- **The statement.** `deck_base`: for every `λ > 1/e` and `x* > 0` there are `S`, `κ` and `ℓ ≠ 0` with `e^ℓ = λL` such that
  the forward-ray branch `û = (Log(−sl z) + Φ + Log d)/ℓ` and `h = exp(2πi û)` satisfy:
  - `û(fζ) = û(ζ) + 1` and `h(fζ) = h(ζ)` for all `ζ ∈ F = C ∪ Γ°`, so on all of `F`, not only on `C`;
  - `h` is injective on `F`;
  - `h` is holomorphic at every point of `F` and of `f(F)`;
  - `h` never vanishes.
- **The proof.** `Log(−s) = Log s − iπ` for `Im s > 0` or `s < 0` (`log_neg_of_upper`), and `Log(−s) = Log s + iπ` for `Im s < 0`.
  So `ℓû = lχ − iπ` on `F` and `ℓû = lχ + iπ` beyond `l`, which contains `f(F)` (`σ_f_neg_of_mem_F`). The forward jump is then
  `Kf + 2πi = ℓ`. On `F`, `h = e^{2π²/ℓ}·exp(2πi lχ/ℓ)`, so injectivity is the injectivity in `fibre_core`.
- **Consequences for (c).** `0 ∉ h(D)` holds for every `D`, with `v₀ = 0`. The deck relation and `ContinuousOn f E` hold for every
  `E ⊆ F`, so `E` can be chosen for the other hypotheses (preconnected, `L ∈ closure E`, `f → L` within `E`).
- **Still owed.** (b) the fibres; (c) openness of `D`, square roots on `D`, local injectivity on `f(V)`, the limit `h → 0` at `L`,
  the cusp covering `hcusp`, and preconnectedness of `D ∩ B(L, ρ)`.

**Lean, 2026-11-27 (later): the exponent is principal** (`~/ocac_base/OcacBase/Glue/Exponent.lean`; no `sorry`).

- **The statement.** If the raw jump is constantly `ℓ` on `O`, then `ℓ = Log(−iλL) + iπ/2` (`jump_eq_of_O`). Hence
  `0 < Im ℓ < π` (`im_jump_mem`), and with `e^ℓ = λL`, `ℓ = Log(λL)` and `Im ℓ = λ Im L` (`jump_eq_log`). Packaged as
  `fibre_core_base_principal`; `deck_base` now carries `ℓ = Log(λL)` and `0 < Im ℓ < π`.
- **The proof.** Read `Kf` at `L` along the ray `ζ_r = L − i r d`, which lies in `O` for small `r > 0`: it is beyond `l` and
  inside `B₀`. Since `sl ζ_r = −ir` and `sl(fζ_r) = r·(−i·slope f L ζ_r)`, we get
  `Kf ζ_r = Log(−i·slope) + iπ/2 + Φ(fζ_r) − Φ(ζ_r) → Log(−iλL) + iπ/2`, using `f′(L) = λL`. Finally
  `Re(−iλL) = λ Im L > 0`, so `|arg(−iλL)| < π/2`.
- **Consequence.** This is the identity `ℓ = ℓ_ℝ` at the level of the branch. With `Im ℓ > 0`, `|h| = exp(−2π Im û)` and
  `Im(log|χ|/ℓ) = −log|χ|·Im ℓ/|ℓ|² → +∞` at `L`, so `h → 0` at `L` is now a limit computation.

**Lean, 2026-11-27 (later still): `h → 0` at `L`, the descent hypothesis `hlim`** (`~/ocac_base/OcacBase/Glue/Cusp.lean`; no `sorry`).

- **The statement.** `tendsto_hq_L`: if `Im ℓ > 0`, then `h → 0` on the whole punctured neighbourhood of `L`. `tendsto_hq_L_within`
  gives the same limit within any `D ∌ L`. `deck_cusp_base` adds this, at every base, to the package of `deck_base`.
- **The proof.** Write `w = lχf`. Then `|h| = exp(−2π Im û)` and `Im û = (Im w·Re ℓ − Re w·Im ℓ)/|ℓ|²`. Near `L`:
  - `|Im w| ≤ 2π + |Im Φ(L)| + 1`, since `arg ∈ (−π, π]` and `Φ` is continuous at `L`;
  - `Re w = log|sl| + Re Φ + log|d| → −∞`.

  With `Im ℓ > 0`, `Im û → +∞`. No geometry of `D` is used.
- **The descent hypotheses now done in Lean:** `hgh` (the deck relation), `hgc`, `hv₀`, `hlim`, and holomorphy of `h` on
  `F ∪ f(F)`. **Still owed:** (b) the fibres `hfib`; `D` open, `HasHolomorphicSqrt D`, local injectivity `hloc` on `f(V)`;
  `E` preconnected with `L ∈ closure E` and `hgcl`; `hDc`; `hcusp`.

**Lean, 2026-11-28: `D`, `E` and the fibre hypothesis, at every base** (`~/ocac_base/OcacBase/Glue/Descent.lean`; no `sorry`).

- **The choice.** `E = C` and `D = F ∪ f(C) = C ∪ Γ° ∪ f(C)`, with deck step `f`, `c = L`, `v₀ = 0`.
  - Since `h(fv) = h(v)`, `h(D) = h(F)` for any `V ⊆ C` used in place of `C`.
  - So the thin collar `V` of Thm 10.1 is not needed for the descent, and `V = C` is the simplest choice.
- **The open description of `C`** (`mem_C_iff_open`): `C = {σ > 0, 0 < Im z < Im L, σ(fz) < 0}`. By the polar identity, a point
  level with `gΓ` lies right of it iff `f` puts it beyond `l`. Hence `C` is open, `f(C) = slitPlane ∩ g⁻¹(C)` is open, and `D` is
  open. At `p ∈ Γ°`, a nearby point lies in `C`, `Γ°` or `f(C)` according to the sign of `σ`.
- **`hfib`** (`KData.fib`): every `z ∈ D` is one deck step from a point of `F` with the same `h`-value. `h` is injective on `F`, so
  `h z = h z'` forces `z ~ z'`.
- **Also proved:** `hcE` (`L ∈ closure C`, via `Γ°`), `hgcl`, `L ∉ D`, holomorphy of `h` on `D`.
- **Packaged:** `descent_core_base` holds every hypothesis of `hasHolomorphicSqrt_of_descent` except four.
- **Still owed:**
  - `hsqD`, square roots on `D`. `D` is two triangles glued along `Γ°`. Either an overlap lemma for `C ∪ (collar of Γ°)` and
    `f(C)`, or star-shapedness.
  - ~~`hloc`~~ **done 2026-11-28** (`KData.loc`). Equal `h`-values on `D` mean `z = z'`, `z = g z'` or `z' = g z` (`eq_or_eq_g`).
    No point of `D` is `g`-fixed (`g_ne_self`), so by continuity of `g` a small ball in `D` misses `g` of itself
    (`exists_ball_sep`). `descent_core_base` now includes `hloc`.
  - `hDc`: `D ∩ B(L, ρ)` preconnected for every `ρ`.
  - ~~`hcusp`~~ **done 2026-11-28** (`Glue/CuspCover.lean`, `KData.cusp`; packaged in `descent_base`). See the note below.

**Lean, 2026-11-28 (later): `hcusp`, the cusp covers a punctured disc** (`~/ocac_base/OcacBase/Glue/CuspCover.lean`; no `sorry`).
The route is that of `OCAC.KneserCuspCover`, with the half-disk replaced by a sector.

- **The sector lies in `D`** (`sector_subset_D`). In `s = (z − L)/d`, `Γ` is the negative real axis. Near `L`, every point with
  `|arg(−s)| ≤ ¾ y` lies in `D`, where `y = λ Im L = Im ℓ`:
  - `arg(−s) = 0`: on `Γ°`;
  - `arg(−s) < 0`: in `C`, using `f z − L ≈ λL(z − L)`;
  - `arg(−s) > 0`: in `f(C)`, using `g z − L ≈ (z − L)/λL`.

  The four sign conditions have uniform margins on the closed arcs of directions (`exists_margin`, by compactness), and these
  absorb the first-order errors. The margins need `arg d > y` (`arg_d_gt`), which follows from `Im(d/λL) = λx*·Im L/|λL|² > 0`.
- **The sheet** (`exists_sheet`). For `ζ ≠ 0` there is `W` with `exp(2πi W/ℓ) = ζ` and `|Im W − θc| ≤ y/2`, and the exact
  identity `y·Re W = Im W·Re ℓ + |ℓ|² log|ζ|/2π` holds. So `Re W → −∞` as `ζ → 0`.
- **Inverting `χ`.** Since `χ′(L) = λ ≠ 0`, `χ` maps `𝓝 L` onto `𝓝 0`. So `−e^W = χ z` for some `z` near `L`. Then
  `exp(lχf z) = −χ z = e^W` (`exp_lχf`), hence `lχf z = W + 2πij`. The bounds `|arg| ≤ π`, `|Im Φ z − Im Φ L| < y/4` and the
  band force `j = 0`. Then `|arg(−sl z)| ≤ ¾ y`, so `z ∈ D`, and `h z = ζ`.
- **The descent now owes exactly two hypotheses:** `hsqD` (square roots on `D`) and `hDc` (`D ∩ B(L, ρ)` preconnected for every
  `ρ`).

**Lean, 2026-11-28 (later still): `hDc`, in local form** (`~/ocac_base/OcacBase/Glue/SqrtDescentLoc.lean`, `Glue/LocalConn.lean`;
no `sorry`).

- **`hDc` as stated is global, and the proof only needs it locally.** ocac_2's descent asks `D ∩ B(L, ρ)` to be preconnected for
  *every* `ρ`. Its proof uses this once, in `exists_tendsto_sqrt`, at one small radius, to fix the sign of the root near `L`. For
  intermediate `ρ` the claim would need the global shape of `gΓ` and `fΓ` relative to `L`, which is not proved and not needed.
- **The local descent.** `SqrtDescentLoc.hasHolomorphicSqrt_of_descent_loc` is ocac_2's proof with one change: for every `ρ` there
  are `ρ′ > 0` and a preconnected `U` with `D ∩ B(L, ρ′) ⊆ U ⊆ D ∩ B(L, ρ)`. The global form implies this, with `U = D ∩ B(L, ρ)`.
  ocac_2 is not modified.
- **`locConn_D`.** Every `z ∈ D` near `L` is joined inside `D` to a point `p ∈ Γ°`, and then along `Γ` to a fixed `x₀ ∈ Γ°`:
  - `z ∈ C`: by the horizontal segment in its slice, ending at `p = w(Im z/Im L)`. Here `|p − L| ≤ (|d|/Im L)|z − L|`.
  - `z = f(c) ∈ f(C)`: by the radial segment `[w_t, z]`, which is the `f`-image of `c`'s slice. Here `z = R·w_t` with `R > 1`, and
    `Im((z − L)·conj w_t) = (t − 1)x*·Im L` is exact, so `|w_t − L| ≤ ((x* + |d|)|d|/(x* Im L))|z − L|`.

  The ball is convex, so the broken segments stay in `B(L, ρ)`.
- **Packaged.** `descent_base_loc` holds every hypothesis of the local descent except `hsqD`. **Only `hsqD` (square roots on `D`)
  is left.**

**Lean, 2026-11-28 (last): `hsqD`, and the descent closed at every base** (`~/ocac_base/OcacBase/Glue/StarConvex.lean`; no `sorry`).

- **Numerics first** (`plan/descent_star_check.py`, `plan/descent_convex_check.py`). For `λ ∈ [1/e + 10⁻³, 10⁵]` and
  `x*/|L| ∈ [0.05, 10]`, `C` and `f(C)` are each convex, and `D` is star-convex about every point of `Γ°`. Controls: centres
  outside `D` fail, and centres inside `C` near `gΓ` fail at large `λ`.
- **`C` is convex** (`convex_Ct`). With `u = λ Re z`, `v = λ Im z`, `α = arg d`, the identity
  `σ(fz) = x* Im L − e^u |d| sin(α − v)` holds (`σ_f_formula`). On the heights of `C`, `α − v ∈ [0, π]`, because `α > y`. So the
  condition `σ(fz) < 0` is a superlevel set of `e^u·(concave)`, and it is convex by the concavity of `sin` and the convexity of
  `exp`.
- **`f(C)` is convex** (`convex_Tt`). In polar form `ζ = e^{u+iv}`, `f(C)` is the intersection of:
  - `{σ < 0}`;
  - the sector `0 < v < y`, with `y < π`;
  - the inside of the log spiral `u < λx* + v(Re L − x*)/Im L`.

  The spiral region is convex. Each of its points lies strictly inside the tangent half-plane in every direction within `π`. This
  is `e^X(b sin θ − cos θ) + 1 > 0` for `X < bθ`, `|θ| < π` (`spiral_key`), from
  `ψ(θ) = e^{bθ}(b sin θ − cos θ) + 1 ≥ 0`, `ψ′ = e^{bθ}(1 + b²) sin θ` (`spiral_psi_nonneg`).
- **`D` is star-convex about `w(1/2)`** (`starConvex_D`). Points of `Γ°` satisfy both pieces' inequalities: `fΓ` is beyond `l`,
  and `gΓ ⊂ H₀`. Then `OCAC.hasHolomorphicSqrt_of_starConvex` gives `hsqD`.
- **`hasHolomorphicSqrt_quotient_base`:** for every `λ > 1/e` and `x* > 0`, `h(D) ∪ {0}` has holomorphic square roots. Its axioms
  are `propext`, `Classical.choice`, `Quot.sound`. **Thm 9.1's descent is machine-checked at every base.**
- **Next: Step 7.** Riemann-map `V = h(D) ∪ {0}` (done below).

**Lean, 2026-11-28: Step 7, the quotient uniformised by the punctured disc** (`~/ocac_base/OcacBase/Glue/RiemannMap.lean`; no `sorry`).

- **`V ≠ ℂ`** (`KData.V_ne_univ`). This is the soft argument of ocac_2 `Q2FromFibres`; no bound on `|h|` is used. Take a real
  `x₀ ∈ (0, 1) ∩ (g x*, x*)`, which needs `x* < e^λ`.
  - *The continuation.* Since `g x₀ < 0`, `g∘g` continues across `x₀` as `G₂ = (Log(−g z) + iπ)/λ` (`g_g_eq_G2`). So
    `χ = (λL)²·χ∘G₂` continues `χ`, and the continuation is nonzero because `Im G₂ x₀ = π/λ > Im L`.
  - *The limit.* On a half-disc at `x₀`, `Φ` equals a holomorphic log of the continued `χ/(z − L)`, up to a constant. So
    `h → c ≠ 0` as `z → x₀` from `ℍ` (`exists_boundary_limit`).
  - *`c ∉ V`.* If `c = h(p)`, then `h` is open at `p`, so `h(z) = h(q)` for `z ∈ C` near `x₀` and `q` near `p`. By `eq_or_eq_g`,
    `q ∈ {z, g z, f z}`, and all three have small `Im`.
- **`V` is open and preconnected** (ocac_2 cusp lemmas, `D` star-convex) and has square roots (the descent). So ocac_2's
  `riemannMapNormalized_of_hasHolomorphicSqrt` gives `φ : V → 𝔻`, biholomorphic with `φ(0) = 0`.
- **`riemannMap_quotient_base`.** For every `λ > 1/e` and `0 < x* < e^λ`, `Ψ = φ∘h` satisfies:
  - `Ψ` is holomorphic on `D`;
  - `Ψ∘f = Ψ` on `C`;
  - `Ψ` is injective on `F`;
  - `Ψ(D) = 𝔻∖{0}`;
  - `Ψ → 0` at `L`.

  So the glued annulus `S = F/∼` is conformally `𝔻∖{0}`, with the `L`-end as the puncture. This is the Lean form of Steps 4 and 7.
- **The restriction `x* < e^λ`** (that is, `g x* < 1`) only serves to place `x₀` with `g x₀ < 0`. For S1 we choose `x*`. Any `x*`
  would work with more iterates of `g` before the orbit turns negative.
- **What Thm 10.1 still needs.** Define the chart from `Ψ`:
  - `A = log Ψ/(2πi)` on `D`, with `A∘f = A + 1` (the winding of `Ψ` along one deck step);
  - realness: `|Ψ| → 1` on the real fundamental interval, which is the boundary correspondence at the real end;
  - the ⋄-goodness conditions (T1)–(T3) on `U`.

  The realness is the next real analytic input.

**Lean, 2026-11-28: Thm 10.1 scoped; part (a), the normalised chart, done** (`~/ocac_base/OcacBase/Glue/NormChart.lean`; no `sorry`).

- **The target.** ocac_2 `GoodDiamond F q ψ D U d α` requires:
  - `U` open, preconnected, conjugation-closed and meeting `ℝ`;
  - `α` a `DiamondChart`: `Criterion1` (D1–D4) on `U`, **real on `U ∩ ℝ`**, and `α − ψ` bounded near `q` on `D` (T3);
  - `OrbitClosed` and `EndProper`.

  `Criterion1` needs `α` holomorphic on an open `U` containing real points. So the chart must be **continued across the real
  fundamental interval** `(g x*, x*)`.
- **(a) Done: `normChart_base`.** For `λ > 1/e` and `0 < x* < e^λ`, let `A = û + G(h)/2πi`, where `e^G = dslope φ 0` is taken
  through the Riemann map (ocac_2 `exists_log_of_riemannMap`). Then:
  - `A` is holomorphic on `D`;
  - `A∘f = A + 1` on `F`, with no winding integer;
  - `A` is injective mod `ℤ` on `F`;
  - `Im A > 0` on `D`;
  - `A(F) + ℤ` is the whole upper half-plane;
  - `A − û` is bounded near `L`;
  - `Im A → +∞` at `L`.
- **(b) DONE in Lean, 2026-11-28** (`tendsto_norm_one_of_fibres`; `normChart_base` now concludes it). At every `x` of the real
  interval `(g x*, x*)`, including the puncture-class point `0`, points of `ℍ` near `x` lie in `C`, and **`Im A → 0` as `z → x`
  from `ℍ`**. No boundary continuation of `h` is used.
  - The abstract lemma: let `Ψ = φ∘h` map `D` onto `𝔻∖{0}` and be open at every point of `D`, and let its small values be
    attained only near `L` (`hcusp` through `φ⁻¹`). Then `|Ψ| → 1`.
  - Its key input is the fibre fact: for `z ∈ C`, the fibre of `Ψ` lies in `{z, f z}`, since `h` is injective on `F` and a point
    `f c ∈ f(C)` has `h(f c) = h(c)`. So `g z` never enters, and `x = 0` needs no special case.
  - The compactness step: cover the annulus `{δ ≤ |w| ≤ r}` by finitely many `Ψ(B(pᵢ, Im pᵢ/2))`. Then `Im z, Im f z → 0` keep the
    fibre point out of every `B(pᵢ, ·)`.
  - The earlier sketch below is superseded:
  - Cover `φ⁻¹({r₀ ≤ |w| ≤ r})` by finitely many `h(B_v)`, where the balls `B_v ⊂ D` are centred in `F`, have `Im > m`, and lie
    below `Im L + δ`.
  - Small values of `|Ψ|` are attained only near `L` (`hcusp`).
  - For `z → x` from `ℍ`, all of `z`, `f z` and `g z` avoid the `B_v`: `Im z, Im f z → 0`; `Im g z → π/λ > Im L` if `x < 0`;
    `|g z| → ∞` if `x = 0`; `Im g z → 0` if `x > 0`.
- **(c) The real gap: harmonic reflection.** If `F` is holomorphic on an upper half-disc at a real point and `Im F → 0` on the
  diameter, then `F` continues across, with `F(z̄) = conj F(z)`.
  - Mathlib (in this build) has harmonic functions, their mean value property, and the Poisson formula for harmonic functions.
    It does **not** have the Dirichlet problem on a disc: that the Poisson integral of continuous boundary data is harmonic and
    attains its boundary values.
  - ocac_2's `ReflectionGluing` assumes continuity across the arc, so it does not apply here.
  - *Refined 2026-11-28.* ocac_2 **proves** `ReflectionGluing` (`SchwarzReflection.lean`, `reflectionGluing`), in its continuous
    form. So (c) is exactly: from `Im A → 0` on the interval, get that `A` extends continuously, real on it. That step is harmonic
    reflection of `v = Im A`. Its Lean pieces:
    - (D) the Dirichlet problem on a disc. **Done 2026-11-28** (`~/ocac_base/OcacBase/Harmonic/Dirichlet.lean`,
      `exists_dirichlet`; standard axioms). For `φ` continuous on the circle, `u = P φ` inside and `u = φ` on the circle is
      harmonic inside and continuous on the closed disc.
      - *Harmonic:* by partial fractions `(z−c)⁻¹·herglotz = 2(z−w)⁻¹ − (z−c)⁻¹`, so `P φ = Re(2C(w) − C(c))` with `C` the Cauchy
        integral of `φ`, analytic by `hasFPowerSeriesOn_cauchy_integral`.
      - *Kernel average 1:* `C ≡ 1` for `φ = 1`.
      - *Boundary values* (`tendsto_poissonIntegral`): approximate identity, with `K ≤ 4(R² − |w−c|²)/δ²` away from `ζ₀`;
    - (M) the weak maximum principle for harmonic functions, from Mathlib's mean value property. **Done 2026-11-28**
      (`~/ocac_base/OcacBase/Harmonic/MaxPrinciple.lean`, `le_of_forall_mem_frontier_le`; also the minimum principle and
      `eqOn_closure_of_eqOn_frontier`; standard axioms). The statement: `U` bounded and open, `u` harmonic on `U` and continuous
      on `closure U`, no connectedness assumed. The set where the maximum is attained is open (mean value property, plus a
      positive integral of `m − u` on a circle). A nonempty bounded open subset of `ℂ` is not closed, so the maximum is also
      attained on `frontier U`;
    - (S) the symmetry `P_ṽ(z̄) = −P_ṽ(z)` for odd `ṽ`. **Done 2026-11-28** (`~/ocac_base/OcacBase/Harmonic/Symmetry.lean`;
      standard axioms). `poissonIntegral_conj`: for a real centre, `conj(circleMap θ) = circleMap(−θ)` and `K(w̄, ζ̄) = K(w, ζ)`,
      then `θ ↦ −θ` and the period shift. `exists_dirichlet_odd`: the Dirichlet solution of odd data is odd on the closed disc and
      vanishes at its real points;
    - (R) the local assembly. **Done 2026-11-28** (`~/ocac_base/OcacBase/Harmonic/Reflection.lean`, `exists_reflection`;
      standard axioms). This is the Schwarz reflection principle from the imaginary part alone. Let `F` be holomorphic on
      `B(x₀, r) ∩ ℍ` with `x₀` real, and `Im F → 0` at the real points. Then on `B(x₀, r/2)` there is `G` holomorphic, equal to
      `F` above the axis, real on the axis, with `G(z̄) = conj G(z)`. The steps:
      - the odd extension `oddIm F` is continuous;
      - it equals the odd Dirichlet solution: on the upper half by M, on the lower half by oddness;
      - so it is harmonic, and equal to `Im K` with `K` holomorphic;
      - `F − K` is a real constant above the axis;
      - the symmetry comes from `G − conj∘G∘conj`, a real constant that is `0` at `x₀`.

    **Part (c) closed 2026-11-28** (`~/ocac_base/OcacBase/Glue/Reflect.lean`, `normChart_reflect_base`). At every `x₀` of the
    real interval `(g x*, x*)` there is a disc whose upper half lies in `C`, and a holomorphic continuation `G` of `A` across the
    axis, real there and conjugation-symmetric. What Thm 10.1 still needs is (d), the assembly of `GoodDiamond`.

    **Plan for (d), 2026-11-28: a region that needs no asymptotics at `L`.**
    - *The region.* `U⁺ = C ∪ gΓ° ∪ (g(C) ∩ H₀)`, with `α = A∘f − 1`; on `C` this is `A`. `U = U⁺ ∪ J ∪ conj U⁺`, with
      `J = (g x* − δ, x*)`.
    - *Abel.* All of `U⁺` lies in `H₀ = {σ > 0}`, while `f(C)` and `f(Γ°)` lie in `{σ ≤ 0}`. So the only Abel step inside `U⁺` is
      `g(C) ∩ H₀ → C`, and it holds by construction. The thin collar and the `f²(V)` analysis near `L` of the hand Thm 10.1 are
      not needed.
    - *Injectivity.* `A` is injective on `D` (injective mod `ℤ` on `F`, and `A∘f = A + 1`), so `α` is injective on `U⁺`.
      Injectivity on `J` comes from the open mapping theorem plus injectivity above.
    - *Covers.* `α(C ∪ gΓ°) + ℤ = A(F) + ℤ = ℍ`. On `ℝ`, `α([g x*, x*)) = [A(x*) − 1, A(x*))`.
    - *Orbit-closed.* `α` is injective mod `ℤ` on `F' = C ∪ gΓ° ∪ [g x*, x*) ∪ conj`, and the rest of `U` maps into `F'` by `f`
      with `α = α∘f − 1`.
    - *End-proper.* Small `|Ψ|` occurs only near `L` (cusp plus fibres).
    - *(T3).* Against `ψ = û∘f − 1`, a branch of `log χ/ℓ` up to a constant.
    - *Needed first, (d0).* `Im A → 0` also on `[x*, f x*)`, in particular at the corner `x*`, because `α(g x*) = A(x*) − 1`.
      For real `x ∈ (max(0, g x*), f x*)`, the upper half-plane near `x` lies in `D`, and the fibre of `Ψ` lies in
      `{z, f z, g z}`. All three tend to `ℝ` because `x > 0`, so the compactness argument of (b) applies.
    - *Then (d1).* Reflection on all of `(g x*, f x*)`.

    Estimated 800–1300 lines, Kneser-free and upstreamable.

    **Part (d) closed 2026-11-29: Thm 10.1 in Lean** (`~/ocac_base/OcacBase/Glue/Chart.lean`, `Chart2.lean`, `Chart3.lean`, about
    1200 lines; standard axioms). `goodDiamond_base`: for `λ > 1/e`, `0 < x* < e^λ`,
    `GoodDiamond (z ↦ e^{λz}) L (û_ℓ ∘ f) U⁺ U d α` with `ℓ = Log(λL)`. Changes from the plan above:
    - *The region.* `U⁺ = connectedComponentIn W c₀`, with `W = {z ∈ B₀ : σ z > 0, f z ∈ D}` (open) and `c₀ ∈ C`. It contains
      `C ∪ gΓ°`, which is preconnected. Then `U = U⁺ ∪ J ∪ conj U⁺` with `J = (g x* − ε₁, x*)`. `ε₁` is chosen (`Eps`) with `2ε₁ < x* − g x*`, the upper half of
      `B(g x*, 2ε₁)` inside `U⁺`, and `e^{λx} > g x*` for `|x − g x*| < 2ε₁`, so that `f(J) ⊆ (g x*, f x*)`.
    - *The chart.* `α = A∘f − 1` on `U⁺`, `conj∘α∘conj` below, `Â(e^{λx}) − 1` on `J`, with `Â` the boundary limit of `A` on
      `(g x*, f x*)`. Near each point of `J`, `α` agrees with `G∘f − 1`, `G` the (d1) reflection, so `α` is holomorphic on `U`.
      The base point is `d = g x*` and `α − α(g x*)` is the chart.
    - *One transfer lemma* (`Eps.transfer`). If `α v = α u + n` for `u, v ∈ J`, open mapping of the local continuations gives
      `z, z' ∈ U⁺`, arbitrarily close to `u, v`, with `α z' = α z + n`. With `αp_shift` (from injectivity of `A` on `D`) this gives
      injectivity on `U`, `OrbitClosed` (`n ∈ {0, 1}`, and `n = 1 ⇒ f u = v` by a limit), and kills mixed cases by the sign of `Im α`.
    - *Covers.* `A(F) + ℤ = ℍ` with `F = C ∪ Γ°`; a point `z₀ ∈ Γ°` is reached through `g z₀ ∈ gΓ° ⊆ U⁺`. On `ℝ`, by the
      intermediate value theorem on `J` (`covers_real`).
    - *End-proper and (T3).* From `Im A → ∞` at `L` and (T3) for `A − û` on `D`, through `f(U⁺) ⊆ D` and continuity of `f` and `g` at `L`.
    - **Owed.** `ψ = û∘f` and `D = U⁺` are this proof's model at `L`, not ocac_2's TK model (`KneserHalfDisk`). Matching the
      window results (`DiamondExistsN`) needs `diamond_unique` across the two models.
  - The plan: the Poisson integral as the real part of a Cauchy-type integral, which is holomorphic (Mathlib power series);
    boundary convergence by an approximate-identity argument; then the odd-extension uniqueness via the maximum principle (Re of
    a holomorphic function on the half-disc). This is self-contained and could be upstreamed to Mathlib.
- **(d) Assembly.** (Superseded by the 2026-11-29 entry above; kept for the record.)
  - Continue `A` by reflection to a conjugation-closed `U = C ∪ Γ° ∪ f(V) ∪ (g x*, x* + ε) ∪ conj`, as in hand Thm 10.1.
  - Check `Criterion1` there (`covers` from (a), injectivity from (a) plus the hand (T1) case split, already in §10), then
    `OrbitClosed` and `EndProper`.
  - The model: `û` against the TK `ψ = log χ_N/log L_N` under `z ↦ λz` (the branch differs by a constant).
  - The `D` of `GoodDiamond` must be our sector at `L`, not ocac_2's `KneserHalfDisk`. Comparing with the window results
    (`DiamondExistsN`) then needs `diamond_unique` across the two models.
- **Mathlib note.** In this build (ocac_2 toolchain v4.29), `ContinuousSMul ℝ ℂ` and `IsBoundedSMul ℝ ℂ` do not synthesize, even
  with `import Mathlib`, although `NormedSpace ℝ ℂ` does. So `Convex.isPreconnected` is unusable on `ℂ`. Segments are handled as
  images of `[0, 1]` (`isPreconnected_segment_C`).

## 11. The segment is separated for `e^z + εe^{2z}`; Lemma G for the class (2026-11-22, added)

The §10 remark "the class" asked whether the segment is a *separated* fundamental arc for the test map
`f_ε(z) = e^z + εe^{2z}`, `ε ≥ 0`. It is, for every `ε`, and the reason is a version of Lemma G that needs only the sign of `Im f′`.
Numerics: `plan/sep_arc_check.py` (results in its header).

**Notation.** `f ∈ 𝒦_DW` with (D4), inverse branch `g : ℍ → ℍ`, Denjoy–Wolff point `q`, `x* > a` real, `x* ∉ P`, `Γ = [x*, q]`,
`d = q − x*`, `w_t = x* + td`, `l = x* + ℝd`, `H₀` the side of `l` containing the real points `< x*`, `J = [g x*, x*] ∪ Γ ∪ gΓ`, `C = int J`,
`y = Im Log f′(q)`.

**Lemma G′ (class version; HAND, unread).** Assume
- (P1) `Im f′(w) > 0` for `w ∈ Γ ∖ {x*}`;
- (P2) `Im f′(g(w)) > 0` for `w ∈ Γ ∖ {x*}`;
- (P3) `Im f(w) > 0` for `w ∈ Γ ∖ {x*}`;
- (P4) `Γ ∖ {x*} ⊂ B₀`.

Then `Γ` is a fundamental arc, `C ⊂ H₀`, `f` is injective on `C̄`, `f(C̄) ∩ C̄ = Γ`, and `y ∈ (0, π)`.

*Proof.*
1. **`gΓ` inside.** `G(t) = (g(w_t) − x*)/d` has `G′(t) = g′(w_t) = 1/f′(g w_t)`, so `Im G′ < 0` by (P2), and `G(1) = 1`.
   Hence `Im G > 0` on `[0, 1)`: `gΓ ∖ {q} ⊂ H₀`.
2. **`fΓ` beyond.** `F(t) = (f(w_t) − x*)/d` has `F′(t) = f′(w_t)`, so `Im F′ > 0` by (P1), and `F(1) = 1`. Hence `Im F < 0` on `[0, 1)`:
   `fΓ ∖ {q}` lies strictly beyond `l`. `F` is injective, as `Im F` is strictly monotone.
3. **`J` and `f(J)` are Jordan curves.** `gΓ ∖ {g x*} ⊂ ℍ` (`g : ℍ → ℍ`), so `gΓ` meets `[g x*, x*]` only at `g x*`, and `Γ ⊂ l` only at `q`
   (step 1). `f(J) = [x*, f x*] ∪ fΓ ∪ Γ`: `fΓ ∖ {f x*} ⊂ ℍ` by (P3), so it misses the real segment, and it meets `l ⊃ Γ` only at `q` (step 2).
   `f` is injective on each piece (on `gΓ` since `f ∘ g = id`), so `f|J` is a homeomorphism onto `f(J)`.
4. **Injectivity and separation.** By Darboux–Picard, `f` is injective on `C̄` and `f(C) = int f(J)`. `J ⊂ H̄₀` and `f(J) ⊂ ℂ ∖ H₀`, both
   closed half-planes, so `C ⊂ H₀` and `f(C) ⊂ ℂ ∖ H̄₀`. And `J ∩ l = f(J) ∩ l = Γ`, so `f(C̄) ∩ C̄ = Γ`.
5. **Fundamental arc.** `Γ ∩ gΓ = {q}` by step 1, with (P4). Transversality at `x*`: `Im d > 0`.
6. **`y`.** `q ∈ Γ ∖ {x*}`, so (P1) gives `Im f′(q) > 0`, i.e. `y = arg f′(q) ∈ (0, π)`. ∎

So, under (P1)–(P4), `Γ` satisfies both conditions of §10 ("The class"): (i) `f(C) ∩ C = ∅`, and (ii) `y < π`.

**The bˣ case.** `f′(w_t) = λ e^{λ Re w_t} e^{i t y}`, so (P1) is `sin(ty) > 0`. Step 2 therefore replaces the polar-convexity argument of
Lemma G step 4 (Thm 9.3) by one line. (P2) is the computation in Lemma G step 1. (P3) is (P1) without the `λ`.

**Theorem 11.1 (`f_ε`: the segment is separated; HAND, unread).** Let `ε ≥ 0` and `f = f_ε`. Then `0 < Im q < π/2`. If `Re q ≥ 0`, take any
`x* > 0`; if `Re q < 0`, take `x* = |Re q|`. In either case `x* ∉ P` is also needed (a countable exclusion: perturb `x*` slightly, see the
remark). Then (P1)–(P4) hold, so `Γ = [x*, q]` is a separated fundamental arc.

*Proof.* Here `u(w) = e^{g(w)} = 2w/(1 + s)` with `s = √(1 + 4εw)`, so `w = u + εu²`, `B₀ = {0 < Im z < π, Re e^z > −1/(2ε)}`, and `a = 0`.

1. **`0 < Im q < π/2`.** Write `θ = Im q ∈ (0, π)` (`q = Log u(q)`, `u(q) ∈ ℍ`), `r = |e^q|`, so `ln r = Re q`. From `q = u + εu²`:
   - `θ = r sin θ (1 + 2εr cos θ)`;
   - `Re q = r cos θ (1 + 2εr cos θ) − εr²`.
   
   Suppose `θ ≥ π/2`, so `cos θ ≤ 0`. The first equation gives `1 + 2εr cos θ > 0`. That factor is `≤ 1`, so `θ ≤ r sin θ`, i.e. `r ≥ θ / sin θ > 1`
   and `Re q > 0`. The second equation gives `Re q ≤ −εr² ≤ 0`. This is a contradiction.
2. **(P1), (P3), (P4).** On `Γ`, `b = Im w_t = t Im q ∈ (0, π/2)`. So `Im f′ = e^a sin b + 2εe^{2a} sin 2b > 0` and
   `Im f = e^a sin b + εe^{2a} sin 2b > 0`. Also `arg e^{w_t} = b < π/2`, so `Re e^{w_t} > 0` and `w_t ∈ B₀`.
3. **(P2) ⟺ `Re s > 1/2`.** `f′(g w) = u + 2εu² = 2w − u`. With `w = (s² − 1)/(4ε)` and `u = (s − 1)/(2ε)`,
   `Im(2w − u) = (Im s/2ε)(2 Re s − 1)`, and `Im s > 0` for `w ∈ ℍ`. Writing `ζ = 1 + 4εw`, the set `Re √ζ > 1/2` is the region right of
   the parabola `Re ζ = 1/4 − (Im ζ)²`. So (P2) on `Γ` is
   `E(t) := 3/4 + 4ε(x* − tA + 4εB²t²) > 0`, with `A = x* − Re q` and `B = Im q`.
   - If `Re q ≥ 0`: `x* − tA = (1−t)x* + t Re q ≥ 0`, so `E ≥ 3/4`.
   - If `Re q < 0`, put `ρ = |Re q|` and `x* = ρ`. Then `x* − tA + 4εB²t² = ρ(1 − 2t) + 4εB²t²`, which is `≥ 0` on `ℝ` iff `ρ ≤ 4εB²`.
     Now `ln r = Re q < 0` gives `r < 1`, and
     `ρ = −r cos θ − εr² cos 2θ < −εr² cos 2θ`, since `cos θ > 0` by step 1.
     So `cos 2θ < 0`, i.e. `θ > π/4`, and `ρ < εr² < ε < 4εθ²` (as `4θ² > π²/4 > 1`). Hence `E ≥ 3/4`.
4. **`y ∈ (0, π)`.** `Im f′(q) = e^{Re q} sin θ + 2εe^{2Re q} sin 2θ > 0` by step 1. ∎

*Remark (the choice of `x*`).* The proof needs some `x*`, not all. Numerically the segment is separated for every `x*` tried, including
`x* = 10⁻⁹|q|` at `ε = 10⁴`, where (P2) fails pointwise near `t = 2.5·10⁻⁵` but `Im G > 0` still holds (the integrated form). The admissible set
`{x* : E > 0 on [0,1]}` is open and contains `|Re q|`, so `x* ∉ P` is arranged by moving `x*` slightly. (P1), (P3) and (P4) hold for every
`x* > 0`.

**What it gives (HAND, unread; conditional on the class version of Thm 10.1).**
- The proof of Thm 10.1 uses three `bˣ`-specific facts:
  - injectivity of `f` on a strip: replaced by Darboux–Picard (step 4 of Lemma G′);
  - Thm 9.3: replaced by step 2 of Lemma G′;
  - `f(V) ⊂ B₀` near `Γ`: from (P4).
- The rest of the proof is class-level: Thm 9.1 Steps 4 and 7, `thm:exponent-forced`, and the band analysis at `q` with `y < π`.
- So `A_Γ` is a good ⋄-chart of `f_ε` whenever `ℓ_ℝ` lies in the disc. With `thm:uniqueness-kdw`, `∃!𝔄⋄[f_ε]`.
- This is the first existence proof outside exponential type; LEDGER §119 had it only NUM, for `ε ≤ 2`.

**The disc.** `ℓ_ℝ(f_ε) = Log f′(q_ε)`, by winding of `log χ` along `ℝ` (NUM: clean unwrap for `ε ≤ 10⁴`, coarse up to `10¹¹`). Then
`|ℓ − πi|` falls from `1.832` (`ε = 0`) to `1.267` (`ε ≈ 2.5`), and rises after that (unimodal on a `10^{k/10}` grid). The disc fails
exactly beyond
`ε⋄ = 9.9775754508·10¹⁰` (`q = −11.44024 + 1.50538i`, `y = 3.0108`). This is the analogue of `b⋄`. So, for `ε ∈ [0, ε⋄]`, `∃!𝔄⋄[f_ε]`, by hand,
modulo the readings. For `ε > ε⋄` there is no good ⋄-chart under Def (I), since the end is forced (A), just as for `b > b⋄`.

**Numerics** (`plan/sep_arc_check.py`, 30 digits, 50 values of `ε ∈ {0} ∪ [10⁻⁶, 10¹⁰]`, `x*/|q| ∈ {0.05, 0.3, 1, 2, 10}`):
- `min Im G/(1−t) = 0.0069`, `min −Im F/(1−t) = 0.726`, `Γ ⊂ B₀` to `4·10⁻³¹`;
- a direct grid test on `C` (1.1–2.1·10⁵ points per case, 10 values of `ε` up to `10⁸`) finds no point with `f(z) ∈ C`, and no point of `C` off `B₀`;
- the opening of `C` at `q` equals `y` to `10⁻³`, i.e. `C` is the short sector.

**Owed.**
- A reading of Lemma G′, Thm 11.1, and the class version of Thm 10.1 (the three substitutions above).
- `ℓ_ℝ = Log f′(q)` for `f_ε` by proof. Likely route: the glued chart's band at `q` has opening `y`, so its exponent has `Im ℓ = y`, and
  `thm:exponent-forced` identifies it with `ℓ_ℝ`.
- Monotonicity of `|ℓ − πi|` past its minimum, so that the disc range is exactly `[0, ε⋄]`.
- **The conjecture on 𝒦_DW.** (P1)–(P3) are open conditions on the segment. The conjecture now asks for which `f ∈ 𝒦_DW` some `x*` gives
  `Im f′ > 0` on `Γ ∪ gΓ` and `Im f > 0` on `Γ`. The sum of exponentials `Σ_{k ≤ K} c_k e^{kz}` with `c_k ≥ 0` is the next family:
  - (P1) and (P3) hold termwise whenever `Im q < π/K` (`K` the top degree), since then every `sin(kb) > 0`;
  - for `K = 2` this is step 1 of Thm 11.1. For `K ≥ 3` it needs `Im q < π/3 ≈ 1.047`, while `Im q ≈ 1.2–1.5` for `f_ε`. So the termwise
    argument can break there, and the sign of `Im f′` must come from the sum. That is the real test of the conjecture.

## 12. The glued chart off the window, numerically (2026-11-22, added)

`plan/glued_chart_bases.py` generalises `glued_chart_compare.py` to `f = e^{λz}`. It computes the glued chart at bases where the tile
(machine) route fails, and tests arc independence (Cor 9.4). The arcs are the segment `[x*, L]` for several values of `x*`, and the tile arc `|z| = |L|`,
whose `g`-image is the chord `Re z = Re L` (that is, Kneser's tile `H` taken as one more glued fundamental domain). The method is the strip coordinate with
Koenigs asymptotics `τ/ℓ` and `−τ/ℓ̄`, `ℓ = Log(λL)`.

| `b` | `n` | `y` | `φ_b(0)` | spread over arcs |
|---|---|---|---|---|
| 1.4447 | 283 | 0.011 | 0.62207084 | 3·10⁻⁸ (only arcs near `\|L\|` converge) |
| 1.446 | 42 | 0.040 | 0.621782472400 | 2·10⁻¹² |
| 1.45 | 20 | 0.141 | 0.620900626084 | 3·10⁻¹² |
| 1.5 | 5 | 0.439 | 0.6105216246997 | 4·10⁻¹³ |
| 1.7 | 2 | 0.839 | 0.5779085217744 | 1.3·10⁻¹¹ |
| 1.88 | 2 | 1.008 | 0.5564330571141 | 1.2·10⁻¹² |
| 1.89 | 1 | 1.016 | 0.5553914410396 | 3.8·10⁻¹³ |
| `e` | 1 | 1.337 | 0.4985632879411 | 1.5·10⁻¹² (= TK) |
| 4.78 | 1 | 1.569 | 0.4419779840690 | 7·10⁻¹¹ |
| 4.85 | 0 | 1.573 | 0.4408152114272 | 8·10⁻¹¹ |
| 10 | 0 | 1.728 | 0.3939269895501 | 6·10⁻¹⁰ |
| 30 | 0 | 1.862 | 0.34707790896 | 7·10⁻⁹ |
| 100 | 0 | 1.952 | 0.31230110971 | 2·10⁻⁸ |

**Reading.**
- Both uncertified window ends, `1.89 ∈ (1.88394, 1.9)` and `4.78 ∈ (4.75, e^{π/2})`, agree to 10⁻¹². So do bases on both sides of the transitions `β₁` and `β₀`, at entry indices 0, 2, 5, 20 and 42.
- In every case the chart is real on the window (to 2·10⁻¹⁴) and increasing.
- The spread follows the worst gluing residual. Wide segments at large `b` have tall `τ`-images, and the fit there is limited by mode growth.
- **The parabolic edge is resolved by the proof, not by these numerics.** At `b = 1.4447` (`n = 283`, `y = 0.011`) only the narrow domains converge: the corner band is 0.011 high, and Fourier modes on a box of width 30 do not resolve it. Parabolic (Écalle) coordinates would be needed. This is the numerical shadow of Lemma P; the Thm 10.1 proof is uniform in `λ`.
- **The tile works off the window.** For `b > e^{π/2}` the tile converges best, even though 0, the singular point of `g`, lies in its window there (`n = 0`). So the tile is a valid fundamental domain off the window. What stops the machine route is its proof technique, which locates the puncture on the seam, not the geometry.

**Status.** NUM, not certified. Arc independence is a consistency check (Cor 9.4). Off `b = e` there is no independent reference; the Cauchy (TK) scheme at a few bases would provide one.

## 13. The K = 3 test: `e^z + c₂e^{2z} + c₃e^{3z}` (2026-12-05, added)

The §11 Owed list named `Σ_{k≤K} c_k e^{kz}` with `K ≥ 3` as the real test of the Separated Fundamental Arc Conjecture. There the termwise
argument for (P1), (P3) needs `Im q < π/K`, and the sign must otherwise come from the sum. Script: `plan/k3_arc_check.py` (results in its
header; output `plan/k3_arc_check.out`). NUM, double precision.

**Class (HAND).** Write `u = e^z` and `P(u) = u + c₂u² + c₃u³`. If `c₂² < 3c₃`, then `P′ > 0` on all of ℝ. The component of `{Im P > 0}` just above
ℝ then reaches ∞ in both sectors `arg u ∈ (0, π/3)` and `(2π/3, π)`. So `P` maps it onto ℍ with degree 2, and the critical point of `P` in ℍ lies inside
it. No inverse branch `g : ℍ → ℍ` satisfies (D3), so `f ∉ 𝒦_DW`. If `c₂² ≥ 3c₃`, the critical points `u₁ ≤ u₂ < 0` are real. Each component of
`{Im P > 0} ∩ ℍ` is simply connected and contains no critical point, so `P` maps it onto ℍ with degree 1 (Riemann–Hurwitz), and (D2)–(D4) hold.
So the K = 3 family of the class is `c₂² ≥ 3c₃`; in particular `e^z + ce^{3z}` is **not** in the class. The test parametrises it by
`c₃ = s c₂²/3`, `0 < s ≤ 1`. At `s = 1`, `f = ((1 + c e^z)³ − 1)/(3c)` and `g` is explicit; this is used to check the continuation, which agrees to 6e-16.
The same argument gives a sufficient condition for every `K`: if all roots of `P′` are real, `f` is in the class.

**Results** (66 maps: `s ∈ {.05, .25, .5, .75, .9, 1}`, `c₂ ∈ [10⁻³, 10⁴]`; 192 more with `s ∈ [10⁻³, 0.1]`, `c₂ ∈ [30, 10⁶]`):
- **`q` and `y`.** `q` is continued from `L`, and `g(q) = q` holds on the branch to 1e-15. `Im q` falls from 1.337 to about 1.0 and exceeds `π/3` in 48 of the 66 maps,
  so the termwise argument fails there. `y` rises from 1.339 to 2.992, staying below `π`. The disc holds in every case.
- **With `x* ≤ |q|` or `x* = |Re q|`,** in all 258 maps:
  - the line criterion (a), (b) holds (min Im G/(1−t) = 0.0037, min −Im F/(1−t) = 0.73);
  - AS1–AS3 hold pointwise;
  - the grid test (21 maps, 3 values of `x*`, 4–11·10⁴ points each) finds 0 f-hits and 0 points off B₀, and the opening of C at q equals y to 3e-4.
- **Large `x*` fails** (new; it does not occur for K ≤ 2).
  - At `(c₂, s) = (10³, 0.05)` and `x* = 10|q|`, (b) and AS1 fail: the cubic term dominates where `t Im q` crosses `π/3`. The grid test still finds the
    segment separated with C ⊂ B₀, but Lemma G′ no longer applies.
  - At `x* = 20|q|`, AS3 fails and Γ leaves B₀ (`Im f < 0` on a patch near `Re ∈ [−1.6, 3]`, `Im ≈ 1.05–1.13`). The segment is then **not** a
    fundamental arc.
  - The probe (`--probe`) finds failures in 44 of 105 cases, all with `x* ≥ 3|q|` and `s ≤ 0.1`.
  - So for K = 3 the analogue of Thm 11.1 must *choose* `x*`; "every `x* > 0`" is false.
- **Monotonicity (`--mono`).** For `x* ∈ {0.05, 0.3, 1}|q|` and `|Re q|`, `arg f′(w_t)` and `arg f(w_t)` increase in `t` in every case (min slopes 0.85 and 0.63).
  `arg f′(g(w_t))` is not monotone (min slope −0.07), but it stays positive.

**What it suggests for a proof (K = 3, and any K with real-rooted P′).**
1. In the class `P′(u) = Kc_K Π(u − u_i)` with `u_i < 0`, so `arg f′(w) = arg u + Σ_i arg(u − u_i)`, each term in `(0, arg u)`. Likewise
   `arg f(w) = arg u + Σ arg(u − r_j)` over the roots `r_j` of `P(u)/u` (real roots in the left half-plane when they are real; otherwise in conjugate pairs).
2. *Target lemma (M).* For `x* ≤ |q|`, `t ↦ arg f′(w_t)` is increasing. Then AS1 ⟺ `y < π`, and AS3 holds because `arg f(q) = arg q ∈ (0, π)`.
   `w_t` runs along a log-spiral in u (`|u|` monotone, `arg u = t Im q`), and each `arg(u − u_i)` is monotone along it when `|u|` is not too large
   compared with `|u_i|`. This is where `x* ≤ |q|` enters.
3. AS2 is the remaining sign. For K = 2 it reduced to `Re √(1+4εw) > 1/2`. For K = 3 the explicit `g` exists only at `s = 1`. In general one can bound
   `arg f′(g(w)) = arg U + Σ arg(U − u_i)` from below, using `U(w) ∈ U₀`.
4. `y < π`: `y = Im q + Σ arg(e^q − u_i)`. It holds numerically with margin ≥ 0.15. It needs an argument (for K = 2 it came from `Im q < π/2`).

**Owed.** Lemma (M); AS2 for the K = 3 class; `y < π`; then Thm 11.1's analogue with the choice `x* = min(|q|, …)`. A disc range (the analogue of
`ε⋄`) was not searched: the disc held throughout the tested range.

## 14. Lemma M: monotonicity of `arg f′` along the segment (2026-12-05, added)

Setting of §13: `f = e^z + c₂e^{2z} + c₃e^{3z}` in the class, i.e. `c₂² ≥ 3c₃`. Then `P′(u) = 1 + 2c₂u + 3c₃u² = 3c₃(u + ρ₁)(u + ρ₂)` with
`ρ₁ ≥ ρ₂ > 0`, and with `c₃ = s c₂²/3`, `ρ_{1,2} = (1 ± √(1−s))/(s c₂)`. Let `θ = Im q`, `x* > 0`, `A = x* − Re q`, `d = q − x* = −A + iθ`,
`w_t = x* + td`, `u_t = e^{w_t} = r_t e^{itθ}` (`log r_t = x* − tA`), and
`h(t) = tθ + arg(u_t + ρ₁) + arg(u_t + ρ₂)`, `β = π − arg d ∈ (0, π)`.
Here `u_t + ρ_i` stays in the closed upper half-plane, so its principal argument is continuous, and `h(t)` is a continuous branch of
`arg f′(w_t)` (`f′ = uP′(u)`) with `h(0) = 0`.

**H1 (now proved, §15).** `θ < π/2`. On the grids of §13 and of `lemma_m_check.py`, `θ ∈ [0.998, 1.372]`. With H1, `u_t` lies in the open first quadrant for `t ∈ (0, 1]`.

**Lemma M1 (identity; HAND).** `h′(t) = Σ_{i=1,2} Im(d·(½ + m_i))`, where `m_i = u_t/(u_t + ρ_i)` and `½ + m_i = (3/2)(u_t + ρ_i/3)/(u_t + ρ_i)`.
*Proof.* `d/dt (tθ) = θ = Im(d/2 + d/2)`, and `d/dt arg(u_t + ρ) = Im(u̇_t/(u_t + ρ)) = Im(d u_t/(u_t + ρ))` since `u̇_t = d u_t`. ∎

**Lemma M2 (angle form; HAND).** `Im(d(½ + m_i)) > 0` iff `α_i(t) < β`, where `α_i(t) = arg(u_t + ρ_i/3) − arg(u_t + ρ_i) ∈ [0, π)` is the angle at `u_t`
subtended by the real segment `[−ρ_i, −ρ_i/3]`.
*Proof.* `arg(½ + m_i) = α_i`, and `Im(d e^{iα}) > 0` iff `arg d + α ∈ (0, π)`. ∎

**Lemma M3 (the angle bound; HAND).** For `Re u ≥ 0`, `Im u ≥ 0`, `|u| = r`, `x = r/ρ`, the angle `α` subtended by `[−ρ, −ρ/3]` is acute, and
`sin α = (2ρ/3)·r sin(arg u)/(|u + ρ/3||u + ρ|) ≤ S(x)·sin(arg u)`, where `S(x) = (2/3)x/√((x² + 1/9)(x² + 1)) ≤ ½`.
So `α ≤ π/6`, with equality only at `u = iρ/√3`.
*Proof.*
- The sine is `Im((u + ρ/3)(ū + ρ))/(|u + ρ/3||u + ρ|)`.
- For `Re u ≥ 0`, `|u + a|² ≥ r² + a²`. The cosine has numerator `r² + (4ρ/3) r cos(arg u) + ρ²/3 > 0`.
- AM–GM gives `x⁴ + 1/9 ≥ (2/3)x²`, so `(x² + 1/9)(x² + 1) ≥ (16/9)x²`, hence `S ≤ ½`.
- Equality needs `x = 1/√3` and `arg u = π/2`. ∎

**Theorem M (HAND, given H1).** If `0 < x* ≤ Re q + √3 θ`, then `h` is strictly increasing on `[0, 1]`. Consequently:
- AS1 holds on `Γ ∖ {x*}` iff `y := h(1) < π`;
- `y = θ + Σ arg(e^q + ρ_i) ∈ (θ, 3θ)`, and when `y < π` it equals `Im Log f′(q)`.

*Proof.*
- `A ≤ √3θ` gives `arg d ≤ 5π/6`, so `β ≥ π/6`.
- By H1, `arg u_t = tθ < π/2`, so M3 gives `α_i(t) < π/6 ≤ β` for `t ∈ (0, 1]`, and `α_i(0) = 0`.
- M2 and M1 then give `h′ > 0`.
- `h(0) = 0` and `h` is increasing, so `h(t) ∈ (0, y]` on `(0, 1]`. ∎

The case `Re q > 0` is included: there `x* = Re q` makes the segment vertical, `β = π/2`, and Theorem M applies with room to spare.

**AS3 by the same proof (HAND, given H1, for `s ≤ 3/4`; superseded by §18, which covers every `s` with a simpler argument).**
- `P(u) = c₃ u (u + σ₁)(u + σ₂)`, with `σ_j > 0` real iff `c₂² ≥ 4c₃`, i.e. `s ≤ 3/4`.
- Then `arg f(w_t) = tθ + Σ arg(u_t + σ_j)`, and M1–M3 apply with `σ` in place of `ρ`.
- So under the same hypothesis on `x*`, `arg f(w_t)` increases from 0 to `arg f(q) = arg q ∈ (0, π)`, and AS3 holds.
- For `3/4 < s ≤ 1` the `σ_j` are a conjugate pair with `Re σ > 0`; the segment `[−σ, −σ/3]` is then not real, and M3 needs a complex version (owed).

**Where Theorem M does not reach: `Re q < −√3θ`.** Since `x* > 0` (`x* > a = 0`), `A > |Re q|` and `β < π/6` there. That happens for `c₂` beyond
about 1–30, depending on `s`; it covers 89 of the 161 maps on the grid. Lemma M1–M3 still give the sufficient criterion:

**(M★)** For every `t ∈ (0, 1]` there are weights `w₁ + w₂ = 1`, `w_i > 0`, with `max_i (1 − λ_i) x_i sin(tθ)/√((x_i² + λ_i²)(x_i² + 1)) < sin β`, where
`x_i = r_t/ρ_i` and `λ_i = w_i/(1 + w_i)`.

This is the weighted M1, the segment `[−ρ, −λρ]`, and M3's bound. (M★) involves only `(q, c₂, s, x*)`. With certified enclosures of `q` it becomes a
computer-assisted proof for each map, and with parameter boxes and Lipschitz bounds for the family.

**Numerics** (`plan/lemma_m_check.py`, `plan/lemma_m_check.out`; 161 maps, `s ∈ [10⁻³, 1]`, `c₂ ∈ [10⁻³, 10⁸]`; `x* = Re q` if `Re q > 0`, else `x* = 10⁻⁶`):
- The identity M1 matches a finite difference of `h`, and H1 holds in all 161 maps.
- Theorem M's hypothesis holds in 72 maps (42 of them vertical).
- (M★) certifies 155 of the 161. In the cheaper forms: equal weights 142; best weights without `sin(tθ)` 152.
- The exact `h′` is positive in all 161, with `min h′/θ = 0.755`.
- (M★) does not certify six maps: `s = 10⁻³`, `c₂ ∈ [10⁵, 10⁷]`, and `s = 10⁻²`, `c₂ = 10⁴`. There `ρ₁ = 2/(sc₂)` puts the critical scale
  `r ≈ ρ₁/√3` on the last part of the spiral, where `tθ` is near `θ`. The bound is lossy there, but the exact `h′` is still positive.

**Large `c₂` (sketch, HAND-level, unchecked).** Put `v = c₂u` and `Q_s(v) = v + v² + (s/3)v³`, so that `f = Q_s(v)/c₂`.
- The fixed-point equation gives `|v_q|³ ~ (3/s) c₂ log c₂`.
- So `x_min = e^{Re q}/ρ₁ ≍ s|v_q| → ∞`, and M3's bound decays like `x_min⁻¹ ~ (c₂ log c₂)^{−1/3}`.
- Meanwhile `sin β ≍ θ/log c₂` decays more slowly. So (M★) holds for `c₂ ≥ c₀(s)`.
- `c₀(s)` grows as `s → 0`, which is where the six uncertified maps lie.

**Status of Lemma M (K = 3).**
- **Proved** (hand, given H1) for `0 < x* ≤ Re q + √3θ`, which needs `Re q > −√3θ`; AS3 too for `s ≤ 3/4`.
- **Reduced to (M★)** elsewhere: NUM-verified on 155 of the 161 grid maps, exact `h′ > 0` on all 161, large-`c₂` asymptotics sketched.
- **Owed:**
  1. H1 by hand.
  2. A rigorous proof in the region `Re q < −√3θ`: interval arithmetic over parameter boxes (q by Krawczyk, then (M★)), or a sharper analytic location of `e^{Re q}` relative to `ρ₁`. The hard corner is small `s` with large `c₂`.
  3. The complex-σ version of M3 for AS3 when `3/4 < s ≤ 1`.
  4. AS2 and `y < π` (§13).

## 15. H1 proved: `0 < Im q < π/2` on the whole K = 3 class, and `q` exists (2026-12-06, added)

Notation of §§13–14. Let `Par = {(c₂, c₃) : c₂ ≥ 0, 0 ≤ c₃ ≤ c₂²/3}`, the K ≤ 3 class (§13). It contains `e^z` at `(0,0)` and the K = 2 family `c₃ = 0`.
Write `f_c = P_c(e^z)`, `P_c(u) = u + c₂u² + c₃u³`, `R_c(u) = P_c(u)/u = 1 + c₂u + c₃u²`, `g_c = Log ∘ U_c` the inverse branch of (D2)–(D3).

**Theorem H1 (HAND).** For every `c ∈ Par`, `g_c` has a fixed point `q_c` in ℍ (so the Denjoy–Wolff point is interior), and `0 < Im q_c < π/2`.
Moreover `c ↦ q_c` is continuous, and `|e^{q_c}| < 3.92`.

**Lemma B (band; HAND).** No fixed point `z` of `f_c`, `c ∈ Par`, has `Im z ∈ [π/2, 2π/3]`.
*Proof.* Write `z = ln r + iθ`, `u = e^z = re^{iθ}`, `κ = cos θ ∈ [−½, 0]`. Then `f(z) = z` means `Im P(u) = θ` and `Re P(u) = ln r`. By `sin 2θ = 2κ sin θ` and
`sin 3θ = (4κ² − 1) sin θ`,
- `Im P(u) = r sin θ · B`, with `B = 1 + 2c₂rκ + c₃r²(4κ² − 1)`;
- `Re P(u) = rκB − c₂r² − 2c₃r³κ` (expand both sides).

The steps:
1. **`B` lies in `(0, 1]` and `r > 1`.** Both correction terms of `B` are `≤ 0`, so `B ≤ 1`, and `θ = r sin θ · B > 0` forces `B > 0`. Then `θ ≤ r sin θ`, so
   `r ≥ θ/sin θ ≥ π/2 > 1`, and `ln r > 0`.
2. **`c₂r|κ| > 3/2`.** `0 < ln r = −r|κ|B − c₂r² + 2c₃r³|κ|` gives `2c₃r³|κ| > c₂r²`. Hence `c₃ > 0` and `|κ| > 0`, and so `c₂ > 0` (because
   `3c₃ ≤ c₂²`) and `2c₃r|κ| > c₂`. With `c₃ ≤ c₂²/3` this gives `c₂r|κ| > 3/2`.
3. **`c₂r|κ| < 1/2`.** `B > 0` gives `2c₂r|κ| < 1 − c₃r²(1 − 4κ²) ≤ 1`.

Steps 2 and 3 contradict each other. ∎

(Fixed points with `Im z ∈ (2π/3, π)` do exist, e.g. `c₂ = 40.4`, `s = 0.95`: `z = −1.566 + 2.830i`. They lie outside B₀. So Lemma B alone cannot give H1, and the
proof below follows the Denjoy–Wolff point by continuity from `e^z`.)

**Lemma R (HAND).** `|R_c(u)| ≥ 3/4` for `u` in the closed first quadrant, for every `c ∈ Par`.
*Proof.*
- **Where the roots of `R_c` lie.** For `c₃ > 0` they are real and negative, or a conjugate pair `ζ, ζ̄` with `Re ζ = −c₂/(2c₃)` and `|ζ|² = 1/c₃`. Then
  `cos(π − arg ζ) = c₂/(2√c₃) ≥ √3/2`. Either way `|arg ζ − π| ≤ π/6`.
- **Distance from the first quadrant.** For `u` in the first quadrant, the angle `φ` between `u` and `ζ` is `≥ π/3`. So
  `|u − ζ|² ≥ |u|² + |ζ|² − |u||ζ| ≥ ¾ max(|u|, |ζ|)²`.
- **The bound.** `|R_c(u)| = c₃|u − ζ₁||u − ζ₂| ≥ ¾ c₃|ζ₁ζ₂| = ¾`.
- **Degenerate cases.** For `c₃ = 0`, `|1 + c₂u| = c₂|u + 1/c₂| ≥ 1`; for `c = 0`, `R = 1`.

(NUM: the minimum is 1.) ∎

**Lemma C (continuity; HAND).** `(c, w) ↦ U_c(w)` is continuous on `Par × ℍ` and holomorphic in `w`.
*Proof.*
- **The roots are simple.** For `w ∈ ℍ`, every root of `P_c(u) = w` is simple: the critical points of `P_c` are real (§13), and `P_c` is real on ℝ.
- **The branch by continuation.** For fixed `c`, `U_c(w)` is the continuation of the positive root of `P_c(u) = 1` along `γ(τ) = 1 + τ(w − 1)`, `τ ∈ [0, 1]`.
  The positive root is simple. By (D3), `U_c(γ(τ))` tends to it as `τ → 0⁺`, so `U_c` agrees with the continued root for small `τ`, and then along all of `γ`.
- **Joint continuity.** Continuing a root that stays simple along a path is jointly continuous in `(c, w, τ)`, by Rouché in small discs, which needs only
  locally uniform convergence of `P_c`. This includes the boundary `c₃ = 0`, where the degree drops but the continued root stays bounded. ∎

**Proof of Theorem H1.** Let `Ω₀ = {c ∈ Par : g_c has a fixed point q_c ∈ ℍ with Im q_c < π/2}`. Par is path-connected: `(λc₂, λ²c₃)`, `λ ∈ [0, 1]`,
joins `c` to 0 inside Par. So it suffices to show that `Ω₀` is non-empty, open and closed.
1. **Non-empty.** `0 ∈ Ω₀`: `g = Log`, `q = L = 0.3181 + 1.3372i`.
2. **Open.**
   - Let `c₀ ∈ Ω₀`. `g_{c₀}` is not an automorphism, so by Schwarz–Pick `|g′_{c₀}(q₀)| < 1`, and `q₀` is a simple zero of `g_{c₀}(z) − z`.
   - On a small circle around `q₀`, `|g_{c₀}(z) − z| ≥ δ > 0`. By Lemma C, `g_c → g_{c₀}` uniformly on that circle, so for `c` near `c₀` Rouché gives a
     fixed point `q_c` of `g_c` near `q₀`. It is the unique interior fixed point.
   - So `c ↦ q_c` is continuous near `c₀`, and `Im q_c < π/2` persists.
3. **Closed in Par.** Let `c_n ∈ Ω₀`, `c_n → c₀ ∈ Par`, and write `q_n = ln r_n + iθ_n`, `θ_n ∈ (0, π/2)`.
   - **`r_n` is bounded above.** `|q_n| = |P(e^{q_n})| = r_n|R(e^{q_n})| ≥ ¾ r_n` by Lemma R, while `|q_n| ≤ |ln r_n| + π/2`. So `r_n < 3.92` (the root of `¾r = ln r + π/2` is 3.914).
   - **`r_n` is bounded below.** `|q_n| ≤ r_n(1 + Cr_n + Cr_n²)`, with `C` bounding the coefficients, and `|q_n| ≥ |ln r_n|`.
   - **A limit `q₀` exists and is a fixed point of `f_{c₀}`.** So `Re q_n` is bounded, and a subsequence has `q_n → q₀` with `Im q₀ ∈ [0, π/2]` and `f_{c₀}(q₀) = q₀`.
   - **`q₀` is not real.** `Im q₀ = 0` is impossible, since `f_{c₀}(x) > x` on ℝ.
   - **`Im q₀ < π/2`.** `Im q₀ = π/2` is impossible by Lemma B.
   - **`q₀` is the fixed point of `g`.** So `q₀ ∈ ℍ`, and `g_{c₀}(q₀) = lim g_{c_n}(q_n) = q₀` by Lemma C. Hence `c₀ ∈ Ω₀`. ∎

**Consequences.**
- **Theorem M and the existence of `q`.** Theorem M (§14) and the AS3 statement now hold with no hypothesis, for every map of the family with
  `0 < x* ≤ Re q + √3θ`. Existence of the interior Denjoy–Wolff point, which §13 and §14 took from numerics, is now proved for the whole
  family `c₂² ≥ 3c₃`, the K = 2 family included.
- **K = 2.** At `c₃ = 0` this reproves `Im q < π/2` (Thm 11.1 step 1) by a different route.
- **Where H1's proof is specific to K ≤ 3.** Lemma B is the only K-specific step; it uses `sin 3θ = (4κ² − 1) sin θ` and the class bound `c₃ ≤ c₂²/3`. Lemma R holds
  whenever the roots of `R` lie within `π/6` of the negative axis. A general-K version needs a band lemma at some `θ₀ < π/2` and the root sector.

Numerical side-checks: `plan/h1_check.py`.
- Lemma R: the minimum of `|R|` is 1.000 over 3000 random classes.
- Lemma B: of 1,032,665 converged fixed points (300 random classes), none lies in the band.

**Owed.** A human reading of §§13–15. The remaining open items of §14 are unchanged except H1: (M★) rigorous where `Re q < −√3θ`; the complex-σ
version of M3 (AS3 for `s > 3/4`); AS2; `y < π`.

## 16. AS2 for the K = 3 class (2026-12-06, added)

Notation of §§13–15. `z_t = g(w_t)` traces `gΓ`, `U_t = e^{z_t}`, `Θ(z) = Im z + Σ_i arg(e^z + ρ_i)`. Θ is a single-valued continuous branch of `arg f′`
on `B₀`, because `B₀` lies in the strip `0 < Im z < π` and `e^z + ρ_i ∈ ℍ`. Put `H(t) = Θ(z_t)`. Then `H(0) = 0`, `H(1) = Θ(q) = y`, and
`Im z_t < H(t) < 3 Im z_t`. So **AS2 ⟺ `H < π` on `(0, 1]`**; the lower bound `H > 0` is automatic.

**Lemma A1 (derivative; HAND).** `H′(t) = Im(M(U_t)·ż_t) = |M||ż| sin(arg M + arg d − H)`, where `ż_t = d/f′(z_t)` and
`M(u) = 1 + Σ u/(u + ρ_i)` (the `M` of §14).
*Proof.* `(log f′)′(z) = 1 + Σ e^z/(e^z + ρ_i) = M(e^z)`, and `ż = g′(w)d = d/f′(z)`. Then use `arg ż = arg d − Θ`. ∎

**Lemma A2 (first crossing; HAND).** Suppose `y < π`, and `arg M(U_t) < β = π − arg d` at every `t` with `H(t) = π`. Then `H < π` on `[0, 1]`, so AS2 holds.
*Proof.* Otherwise let `t₁ ∈ (0, 1)` be the first time with `H = π`; then `H′(t₁) ≥ 0`. But `arg M ≥ 0` (each `u/(u+ρ)` lies in ℍ) and `arg M + arg d < π`,
so `H′(t₁) = −|M||ż| sin(arg M + arg d) < 0`. ∎

**Lemma A3 (`Im g(w) ≤ arg w`; HAND).** `Im g − arg w` is bounded and harmonic on ℍ. Its boundary values are `0` on `(0, ∞)` (g is real there) and
`arg U(x) − π ≤ 0` on `(−∞, 0)` (`U(x) ∈ ∂U₀ ⊂ closed ℍ_u`). By the maximum principle for bounded harmonic functions it is `≤ 0`. ∎
So `U(w)` lies in the closed first quadrant whenever `Re w ≥ 0`.

**The bump (HAND).** Let `Bump = {w ∈ ℍ : Re U(w) ≤ 0}`.
- `P` is univalent on `U₀`, and the boundary of `U₀ ∩ {Re u < 0}` consists of the segment `i(0, 1/√c₃)`, the interval `(u₂, 0)`, and the arc of `γ_P`
  from `u₂` to `i/√c₃`. So `Bump = {−c₂/c₃ < Re w < 0, Im w < h(Re w)}`, with `h(v) = y − c₃y³` and `y = √(−v/c₂)`. Its upper edge is the arc
  `P(iy) = −c₂y² + i(y − c₃y³)`.
- Hence `Bump ⊂ {Re w < −c₂(Im w)²}` and `Bump ⊂ {Im w ≤ Y_b = 2/(3√(3c₃))}`.
- For `c₃ = 0` it is exactly `{Re w < −c₂(Im w)²}`; for `e^z` it is `{Re w < 0}`.

**Theorem AS2 (HAND, given `y < π`).**
- (a) **Vertical case.** If `Re q > 0` and `x* = Re q`, AS2 holds.
- (b) **Theorem M region.** If `0 < x* < Re q + √3θ` and `Γ ∩ Bump = ∅`, AS2 holds. `Γ ∩ Bump = ∅` holds if, at every point of Γ with `Re w < 0`,
  `Im w ≥ h(Re w)`. Each of the following is sufficient:
  - `Im w > Y_b` there;
  - `θx*/A ≥ √(−Re q/c₂)` (Γ crosses `Re w = 0` above the parabola's height at `Re q`);
  - `4θ²x*c₂ ≥ A²`, by AM–GM against the parabola.

*Proof.*
- In both cases `β ≥ π/6`, with `β > π/6` in (b): in (a) the segment is vertical and `β = π/2`; in (b) `A < √3θ`.
- Where `Re U_t ≥ 0`, Lemma M3 and the decomposition `M = Σ(½ + m_i)` of Lemma M1 give `arg M(U_t) ≤ max_i α_i ≤ π/6`. Equality would force
  `U_t = iρ_i/√3` for both `i`, so it cannot hold together with `β > π/6`; in (a), `Re U_t > 0` by Lemma A3, since `Re w_t > 0`.
- So Lemma A2 applies, provided `Re U_t ≥ 0` along Γ. In (a) that is Lemma A3. In (b) it is `Γ ∩ Bump = ∅`. ∎

**AS4 is free.** `Γ ∖ {x*}` is connected and lies in `{Im f > 0}` by AS3, and as `t → 0` it approaches `x*` with `Im f > 0`, hence inside `B₀` (§5 class facts).
So it lies in the one component `B₀`. Hence `AS3 ⇒ AS4`. (This also corrects §13's NOTE: the AS4 test is redundant given AS3.)

**Numerics** (`plan/as2_check.py`, `plan/as2_check.out`, `plan/as2_bump_check.py`; 133 maps, `s ∈ [10⁻³, 1]`, `c₂ ∈ [10⁻³, 10⁶]`, 513 `(map, x*)` pairs):
- AS2 holds in all 513 pairs, and `y < π` in all.
- The vertical case: 42 maps, all certified.
- The Theorem M region with `x* = Re q + √3θ`: 30 maps. The exact hill test and the parabola/box test pass in all 30.
- For every one of the 133 maps, the criterion of Lemma A2 certifies some `x*`. Where `Re q < −√3θ` this uses `x* = 0.05|q|`: `arg M` stays below the
  small `β`, because `|U_t| ≫ ρ_i` along gΓ.
- `H` is not monotone. For example, at `s = .75`, `c₂ = 31.6`, `max H = 2.809 > y = 2.763`, but it stays below π. A2 needs no monotonicity.

**Status after §§14–16.** For every map of the K = 3 class (the K = 2 case `c₃ = 0` included):
- **`Re q > 0`.** The vertical segment satisfies AS1 and AS2 iff `y < π` (Theorem M, Theorem AS2(a)), and AS3 and AS4 for `s ≤ 3/4`.
- **`−√3θ < Re q ≤ 0`.** The same holds for `x* = Re q + √3θ`, given the explicit bump inequality (NUM in all 30 test maps).
- **`Re q < −√3θ`.** Everything rests on the criteria (M★) (§14) and A2, both NUM.

**Owed:**
1. `y < π` (the one condition everything now reduces to).
2. The bump inequality by hand in the middle region; it needs a lower bound on `Re q + √3θ` in terms of `c₂`.
3. (M★) and A2 rigorous for `Re q < −√3θ`.
4. AS3 for `s > 3/4`.

## 17. `y < π`: true except in a thin window, and false there (2026-12-06, added)

Notation of §§13–16. `y = Θ(q) = θ + Σ_i arg(e^q + ρ_i)`. By H1, `θ < π/2`, so `y ∈ (θ, 3θ) ⊂ (0, 3π/2)`, and **`y < π ⟺ Im f′(q) > 0`**.
When `θ ≤ π/3`, `y < 3θ ≤ π` automatically. (For K = 2 the same reasoning gives `y < 2θ < π` always, as in Thm 11.1.)

**Reduction (HAND).** Let `z = ln r + iθ` be a fixed point of `f` with `θ ∈ (π/3, π/2)` and `Im f′(z) = 0`. Put `κ = cos θ ∈ (0, ½)`, `a = c₂r`, `b = c₃r²`.
- **`Im f′(z) = 0`.** `Im f′ = r sin θ · B′` with `B′ = 1 + 4aκ + 3b(4κ² − 1)`. So `Im f′ = 0` iff `b = (1 + 4aκ)/(3(1 − 4κ²))`.
- **The class condition.** `b ≤ a²/3` becomes `a ≥ a_min = 1/(1 − 2κ)`.
- **The imaginary part of the fixed-point equation.** It reads `θ = r sin θ · B` with `B = (B′ + 2 + 2aκ)/3 = (2 + 2aκ)/3`. So `r = 3θ/(2 sin θ (1 + aκ))`.
- **The real part.** It reads `ln r = r(κB − a − 2bκ) = rE`, with `E = −(8κ³ + a p)/(3(1 − 4κ²))` and `p = 3 − 6κ² + 8κ⁴ ∈ (2, 3)`. So `E < 0`, and hence `r < 1`.
- **One equation.** The three equations together are equivalent to `a = G(a, κ)`, where
  `G(a, κ) = [(3θ/(2 sin θ)) · exp(θ(8κ³ + a p)/(2 sin θ (1 + aκ)(1 − 4κ²))) − 1]/κ`.
- **Monotonicity.** `G` is increasing in `a`: `d/da[(8κ³ + ap)/(1 + aκ)] ∝ p − 8κ⁴ = 3 − 6κ² > 0`. So `a_{n+1} = G(a_n, κ)` with `a₀ = a_min` gives lower bounds for
  every root.
- **From `a` back to the parameters.** `c₂ = 2a sin θ (1 + aκ)/(3θ)` is increasing in `a`, and `s = 3c₃/c₂² = (1 + 4aκ)/((1 − 4κ²)a²)` is decreasing in `a`.

**Theorem Y (CAP + HAND).** If `y(c) = π` for some `c` in the class, then `s ≤ 8.82·10⁻⁵` and `c₂ ≥ 1.62·10⁸`. Consequently `y < π` for every map of the K = 3
class with `s ≥ 8.82·10⁻⁵`, or with `c₂ ≤ 1.62·10⁸`. In particular this holds for every K = 2 map, every map with `c₃ ≥ 2.94·10⁻⁵ c₂²`, and every map with
`c₂ ≤ 1.6·10⁸`.

*Proof.*
- **The bounds on the curve.** At such a `c`, `q` solves the system above.
  - For `κ ∈ [0.001, 0.499]`, `plan/ypi_check.py` (Part 1) iterates `G` in mpmath interval arithmetic on 4000 κ-boxes and obtains `s ≤ 8.818·10⁻⁵` and
    `c₂ ≥ 1.620·10⁸`. The worst boxes are near `κ ≈ 0.357` and `κ ≈ 0.334`, where `a ≥ 3.1·10⁴`.
  - For `κ < 0.001`, two iterations give `a ≥ 2.3·10⁴`, then an exponent `≥ θp/(4κ sin θ) ≥ 1170`, so `a ≥ e^{1170}`.
  - For `κ > 0.499`, `a_min ≥ 500`, and the exponent is `≥ 1.19 a_min ≥ 595`, so `a ≥ e^{595}`.
  - In both end ranges `s ≤ 3a_min/a` is negligible and `c₂ ≥ a` is huge.
- **The continuity argument.** The parameter set `{s ≥ 8.82·10⁻⁵} ∪ {c₂ ≤ 1.62·10⁸}` is connected, and it meets every neighbourhood of `e^z`, where `y = 1.337`.
  On it `y` is continuous (§15: `q` is continuous) and never equals π, so `y < π` there. ∎

**Theorem Y is sharp in kind: `y > π` happens (NUM, `plan/ypi_check.py` Part 2).**
- **Where.** For `s ∈ (0, 8.8·10⁻⁵)` there is a window of `c₂` with `y > π`. It moves to larger `c₂` as `s → 0`:
  - `s = 10⁻⁶`: `c₂ ∈ [10¹¹, 1.8·10¹³]`, with max `y = 3.187`;
  - `s = 10⁻⁵`: `[3.2·10⁹, 5.6·10¹⁰]`;
  - `s = 3·10⁻⁵`: `[5.6·10⁸, 5.6·10⁹]`;
  - `s = 8·10⁻⁵`: `[1.8·10⁸, 3.2·10⁸]`.

  These are K = 2 maps `e^z + c₂e^{2z}` with `c₂` near `ε⋄`, where `y ≈ 3.0` already, plus a cubic term of relative size `s`. That term pushes `y` past π.
- **The curve itself.** By the reduction above, the solutions on the curve `y = π` are exactly the Denjoy–Wolff points: four sample κ were checked against `q` by
  continuation, and all agree.
- **The disc still holds there.** Several maps in the window have an admissible exponent: `|ℓ − πi| = ln|f′(q)| ≤ π`. Examples:
  - `s = 10⁻⁵`, `c₂ = 3.2·10⁹`;
  - `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`;
  - `s = 8·10⁻⁵`, `c₂ = 1.8·10⁸` and `3.2·10⁸`.

  On the curve, `ln|f′(q)| ≤ π` exactly for `κ ∈ [0.225, 0.37]`.

**Consequences for Problem 1.**
1. **The record has to change.**
   - The Separated Fundamental Arc Conjecture, as stated in REGISTER 2026-11-22 (8) and the compendium (`conj:arcs`(b), with `Im ℓ < π` built into "separated"), is
     **false** in the K = 3 class: at the maps above no separated fundamental arc can exist, because `Im ℓ = y ≥ π`.
   - This assumes `ℓ_ℝ = Θ(q)`, the continuous branch along B₀, as for K = 2. That identity is still owed by proof (§11 Owed).
   - The gluing theorem (Thm 10.1, class version) needs `Im ℓ < π` for KT1 at `q`. So for these maps the existence of a Kneser chart is **open**, even though the exponent
     is admissible.
2. **New open question (B_y).** Does an `f ∈ 𝒦_DW` with interior Denjoy–Wolff point and admissible exponent with `π ≤ Im ℓ < 2π` have a good ⋄-chart?
   - If **no**, the true boundary of Kneser selection in the class is `y < π`, together with the disc. In the exponential family `y = arg L < π/2` and only the disc binds;
     here `y` binds first.
   - If **yes**, the chart near `q` cannot come from a fundamental domain bounded by a separated arc, and a new construction is needed.
3. **Corrected conjecture.** Every `f ∈ 𝒦_DW` with (D4), an interior Denjoy–Wolff point and `y < π` has a separated fundamental arc. On the K = 3 class:
   - by §§14–16 this holds by hand where `Re q > 0` (vertical segment, AS3 for `s ≤ 3/4`);
   - in the Theorem M region it holds given the bump inequality;
   - it is NUM elsewhere.

**Owed.**
1. Decide question (B_y), at least numerically: run the Kouznetsov/Paulsen-type construction at one window map, e.g. `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`.
2. Restate `conj:arcs` (compendium) and the REGISTER (E′) reduction with `y < π` as a hypothesis.
3. Prove `ℓ_ℝ = Θ(q)` for the class.
4. Optionally, an Arb version of Part 1.

## 18. AS3 (and AS4) for the K = 3 class, every `s ∈ (0, 1]` (2026-12-06, added)

This replaces the AS3 paragraph of §14, which used real `σ_j` and needed `s ≤ 3/4`. The complex-σ version of M3 is no longer needed.

**Theorem AS3 (HAND).** Let `f` be in the K = 3 class. Suppose `h(t) = arg f′(w_t)` (the continuous branch of §14) is increasing on `[0, 1]`, and `arg d + y < 2π`.
Then `Im f(w_t) > 0` for `t ∈ (0, 1]`, i.e. AS3 holds. So AS4 holds too (§16).

*Proof.*
- **The derivative.** `d/dt Im f(w_t) = Im(f′(w_t) d) = |f′(w_t)||d| sin(h(t) + arg d)`.
- **Unimodality.** The angle `h + arg d` increases from `arg d ∈ (0, π)` to `arg d + y < 2π`. So the derivative is positive before the first time `t_π` where the
  angle reaches π (if it does), and non-positive after it. Hence `t ↦ Im f(w_t)` increases strictly on `[0, t_π]` and decreases on `[t_π, 1]`.
- **Endpoint values.** `Im f(w₀) = Im f(x*) = 0` and `Im f(w₁) = Im q = θ > 0`.
- **Positivity.** On `(0, t_π]`, `Im f > 0`. On `[t_π, 1]`, `Im f ≥ θ > 0`. ∎

**Corollary (HAND).** AS1, AS3 and AS4 hold, for every `s ∈ (0, 1]`, on every segment with `0 < x* ≤ Re q + √3θ`, given `y < π`.
- `h` is increasing by Theorem M (§14).
- `arg d < π` and `y < π`.
- `y < π` holds by Theorem Y (§17), since `Re q > −√3θ` forces `c₂ ≤ 1.62·10⁸`. Indeed `Re q ≈ −ln c₂` for large `c₂` (§17's window lies at `Re q < −11`).
- AS2 holds there too: in the vertical case `Re q > 0` by Theorem AS2(a); in the rest of that region given the bump inequality (§16).
- Where `Re q < −√3θ`, any certificate that `h` is increasing ((M★) of §14) gives AS3 by the same proof.

*Caveat on the step "`Re q > −√3θ` ⇒ `c₂ ≤ 1.62·10⁸`".* It is numerical: along the computed `q`, `Re q` decreases in `c₂` and passes `−√3θ` near
`c₂ ≈ 3–30`. By hand one needs a crude bound such as "`c₂ ≥ 10³` ⇒ `Re q < −2.8`". The fixed-point equation gives this: `|q| ≥ c₂r²|…|` forces
`r = |e^q|` small. That bound is owed.

**Numerics** (`plan/as3_check.py`, `plan/as3_check.out`; 152 maps, 234 `(map, x*)` pairs, the Theorem M segments plus `x* = 0.05|q|`):
- `d/dt Im f(w_t)` changes sign at most once in every pair.
- `Im f(w_t) > 0` on `(0, 1]` in every pair; the minimum of `Im f/t` is 0.998.

**Status of the four conditions on K = 3 (after §§13–18).**
- **Region `Re q > 0`, vertical segment `x* = Re q`:** AS1–AS4 all hold, by hand.
  - It uses Theorem Y. It also needs the owed crude bound linking `Re q > 0` to `c₂ ≤ 1.62·10⁸`, which is trivial here, since `Re q > 0` forces `c₂ < 1` (NUM;
    by hand from `r > 1`).
- **Region `−√3θ < Re q ≤ 0`, `x* = Re q + √3θ`:** AS1, AS3 and AS4 hold by hand. AS2 holds given the bump inequality (NUM in all 30 test maps).
- **Region `Re q < −√3θ`:** AS1 and AS3 rest on (M★), AS2 on criterion A2, `y < π` on Theorem Y. Theorem Y fails in the window of §17, where `y > π`
  and the segment route cannot work.

**Owed.**
1. The crude location bound (`c₂` large ⇒ `Re q < −√3θ`).
2. The bump inequality by hand.
3. (M★) and A2 rigorous for `Re q < −√3θ`.
4. Question (B_y).
5. A human reading of §§13–18.

## 19. Location of `q` in `c₂` (Lemma L); `x*` must not be small (2026-12-06, added)

**Lemma L (HAND).** For every map of the K ≤ 3 class, `|q| ≥ (3/8) c₂ |e^q|²`. Consequently:
- if `Re q ≥ −m`, then `c₂ ≤ (8/3)(m + π/2) e^{2m}`;
- `Re q > 0` implies `c₂ < 7.9`;
- `Re q > −√3θ` implies `c₂ < 2640`, which settles §18's caveat, because 2640 is well below Theorem Y's `1.62·10⁸`.

*Proof.*
- Write `u = e^q = re^{iθ}` with `θ ∈ (0, π/2)` (H1) and `R(u) = 1 + c₂u + c₃u² = c₃(u − ζ₁)(u − ζ₂)`.
- As in Lemma R, `|u − ζ_j| ≥ (√3/2) max(r, |ζ_j|)`. So `|R(u)| ≥ ¾ c₃ |ζ₁| r`, where `|ζ₁|` is the larger root modulus.
- `|ζ₁| ≥ c₂/(2c₃)`: for real roots `|ζ₁| = (c₂ + √(c₂² − 4c₃))/(2c₃)`; for a complex pair `|ζ₁| = 1/√c₃ ≥ c₂/(2c₃)` because `c₂² < 4c₃`.
- Hence `|R(u)| ≥ (3/8) c₂ r`, and `|q| = |P(u)| = r|R(u)| ≥ (3/8) c₂ r²`. For `c₃ = 0`, `|1 + c₂u| ≥ c₂r` directly.
- If `Re q = ln r ≥ −m`, then `r ≥ e^{−m}`. Also `|q| ≤ |Re q| + θ ≤ m + π/2`, using `ln r ≤ ln 3.92 < m` when `m ≥ 1.37` (§15); for `m = 0` use `|q| ≤ 1.37 + π/2`.
- With `m = √3θ < √3π/2` this gives `c₂ < 2640`; with `m = 0`, `c₂ < 7.9`. ∎

NUM (`plan/lemma_l_check.py`):
- The ratio `|q|/((3/8)c₂|e^q|²)` is at least 2.67 over 1448 maps.
- `Re q` crosses 0 at `c₂ = 0.447`, independent of `s`.
- `Re q` crosses `−√3θ` at `c₂ = 31.6` (`s = 1`), rising to `c₂ = 282` (`s = 10⁻⁴`).

**`x*` must not be small (NUM; new).** AS2 fails on segments that start too close to 0 when `Re q` is moderately negative.
- At `s = 0.5`, `c₂ = 44` (`Re q = −1.83`): `max H = 2.93, 3.14, 3.19, 3.196` for `x* = 10⁻², 10⁻³, 10⁻⁴, 10⁻⁶`. So AS2 fails for `x* ≲ 10⁻³`.
- At `c₂ = 40` the same happens; at `c₂ = 10` it does not (`max H → 2.83`); at `s = 0.05`, `c₂ = 100`, `max H → 3.09`.
- Mechanism: as `x* → 0`, Γ starts at 0 in the direction `arg d`, near `5π/6` close to the boundary `Re q = −√3θ`. Along it `H ≈ arg w` plus the ρ-terms, which push `H` past π.
- No earlier test used such small `x*`: the smallest was `0.05|q|`. Lemma M's check used `x* = 10⁻⁶` for AS1 only, which is unaffected.
- Consequence: Theorem M allows `0 < x* ≤ Re q + √3θ`, while AS2 needs `x*` bounded below. Near the boundary `Re q = −√3θ` the window closes:
  - at `s = 0.5`, `c₂ = 44`, `x*_max = 0.0017`, and the bump test fails;
  - at `c₂ ≤ 43` the bump test passes with `x* = x*_max`.

  Near that boundary the hand route does not apply. AS1 and AS2 there hold only through larger `x*` (e.g. `0.05|q|`), certified numerically by (M★) and A2.

**Hand coverage of Problem 1 on K = 3, corrected.**
- **Fully by hand** (modulo reading): `Re q > 0`, i.e. NUM `c₂ < 0.447`, and by Lemma L in any case `c₂ < 7.9`. The vertical segment satisfies AS1–AS4 (Theorems M, AS2(a), AS3, Y).
- **By hand plus the explicit bump test:** `−√3θ < Re q ≤ 0` away from the boundary. The test passes with `x* = Re q + √3θ` at all 30 grid maps, and fails only very close to
  the boundary.
- **NUM only:** a neighbourhood of `Re q = −√3θ`, and all of `Re q < −√3θ` (`c₂ ≳ 30–280`).
- **False:** the window of §17 (`y > π`).

**What a complete proof needs next.**
1. A computer-assisted proof (CAP) over the compact parameter region left between the hand regions and the asymptotic regime: certified `q` (Krawczyk) on boxes in
   `(c₂, s)`, then (M★) and A2 on each box, with one `x*` per box.
2. An asymptotic proof for large `c₂` that (M★) and A2 hold with `x* = κ|q|` (sketched in §14 for (M★)).
3. Question (B_y).

## 20. Question (B_y): spiralling arcs remove the `y < π` obstruction (2026-12-06, added)

**Local theory (HAND).**
- **Coordinates near `q`.** Let `ζ = log χ`, where `χ` is the Koenigs coordinate at `q`: `χ(f z) = μχ(z)`, `μ = f′(q) = e^ℓ`, with `ℓ = ln|μ| + iy` the forced exponent.
  Take an arc Γ whose ζ-image near `q` is a ray of direction `δ = ℓ(k + i)`, with `Re δ < 0`, i.e. `k < y/Re ℓ`.
- **The strip.** In ζ, `gΓ` is that ray translated by `−ℓ`, so near `q` the region C is a strip between the two. Its vertical width (the angular width in χ) is
  `V(k) = |Im(ℓ δ̄)|/|Re δ| = |ℓ|²/(y − k Re ℓ)`. The image `f(C)` is the adjacent strip.
- **Overlap.** `C` and `f(C)` overlap modulo `2πi`, i.e. in the plane near `q`, iff `2V > 2π`. So near `q`, separation ⟺ `V < π`, and C itself embeds iff `V < 2π`.
- **Radial arcs.** An arc reaching `q` along a fixed direction has a horizontal ζ-ray: `k = −Re ℓ/y` and `V = y`. This is where §17's `y < π` came from, and the
  "offset 2π/Im ℓ > 2" in the gluing theorem (compendium §6) is this radial case.
- **Spiralling arcs.** An arc spiralling into `q` with `k < (y − |ℓ|²/π)/Re ℓ` has `V < π` for every `ℓ` with `Re ℓ > 0`. So `y > π` obstructs only radial arcs.

**Numerical test (`plan/by_test.py`, `plan/by_test.out`).** Two window maps of §17, both with `y > π` and admissible exponent:
`(c₂, s) = (5.6·10⁸, 3·10⁻⁵)` with `y − π = 0.0059`, and `(2.5·10⁸, 8·10⁻⁵)` with `y − π = 0.0012`.
- **The arc.** Γ is the segment from `x* = 0.05|q|` to `z₁ = w_{0.9}`, followed by the spiral `Ψ(exp(log χ(z₁) + sδ))` truncated at `|χ| = 10⁻⁴`. Here `Ψ = χ^{-1}` is the
  Poincaré function, computed in mpmath. `gΓ` is computed by continuing `g` along Γ, and matches `Ψ(e^{ζ−ℓ})` at the inner end. The boundary J of C (with a rung at the
  truncation) is a simple closed curve in all cases.
- **Radial choice (`V = y > π`).** The global grid is clean, but a polar grid around `q` (6000 angles, log-spaced radii) finds 3610 and 1101 points of C mapped into C,
  at `|z − q| ∈ [3·10⁻⁴, 2.3·10⁻²]`. This is the predicted overlap wedge of angle `2y − 2π`.
- **Spiral choices `V = 0.95π, 0.8π, 0.6π`.** No point of C is mapped into C, either on the global grid (1.7–1.8·10⁵ points) or on the local grid (1.1–1.8·10⁶ points),
  and `C ⊂ B₀`.

**Answer to (B_y), NUM.** Both maps have a separated fundamental arc: segment plus spiral end, with `V < π`. The gluing construction (Thm 10.1, class version) then gives a
Kneser chart, provided its near-`q` KT1 step is redone for spiral ends. That step is the same argument in the rotated coordinate, with offset `2π/V > 2` in place of
`2π/Im ℓ > 2`. This is owed; it is routine.
So **`y < π` is not a boundary of Kneser selection.** It was an artefact of radial arcs.

**Corrections to §17 and the record.**
- §17's statement that "the Separated Fundamental Arc Conjecture as stated is false" stands only for the version with `Im ℓ < π` built in.
- The right formulation drops `Im ℓ < π` and allows arcs that spiral into `q`, with the near-`q` condition `V < π`.
- In that form the conjecture holds numerically at the window maps, and the **(B_y) question is answered: yes (NUM)**.
- Theorem Y keeps its value as a statement about where the *straight segment* works.
- In the corrected formulation, the K = 3 strategy is:
  - a straight segment where `y < π`, by §§14–19;
  - segment plus spiral end otherwise, which needs the AS-type conditions only on the straight part plus `V < π` at the end.
- Since `V(k)` can be made small for every `ℓ` with `Re ℓ > 0`, the spiral end also bears on inadmissible exponents: past the disc the compendium already notes
  KT1–KT6 charts for `bˣ` with an inadmissible exponent. Whether admissibility should stay in Def (I) is DE3, decided "keep" on 2026-11-03, and is unaffected.

**Owed.**
1. ~~Rewrite the near-`q` step of Thm 10.1 for spiral ends (`V < π`).~~ Done in §21 (Theorem S).
2. Restate `conj:arcs`(b) in the compendium and the REGISTER (E′) reduction: separated arcs may spiral, and the condition is `V < π` rather than `Im ℓ < π`. Author's
   decision.
3. Optionally, a direct numerical construction of the glued chart at one window map, as `glued_chart_compare.py` did at `b = e`.

## 21. The near-`q` step of the gluing theorem for spiral ends (2026-12-06, added)

This generalises the near-`L` part of the proof of Thm 10.1 (§10, "(T1), Abel whenever `z, fz ∈ U`", last bullet), which assumed Γ reaches `q` radially, so
that its `ζ`-image is asymptotically horizontal. Condition (ii) of §9, "offset `2π/Im ℓ > 2`", becomes `2π/V > 2`.

**Setting.**
- **The map and its exponent.** `f ∈ 𝒦_DW` with (D4) and interior Denjoy–Wolff point `q`. `ℓ = ρ + iy` is the forced exponent (`thm:exponent-forced`), with
  `e^ℓ = f′(q)`, `ρ > 0`, `y > 0`.
- **Koenigs coordinates.** `χ` is the Koenigs function at `q` (injective on a disc `B(q, r₀)`, with `χ∘f = e^ℓ χ` where both sides are defined). `ζ = log χ`,
  continued along curves in `B(q, r₀) ∖ {q}`. In `ζ`, `f` acts as `ζ ↦ ζ + ℓ`, and points of `B(q, r₀)` correspond to `ζ` modulo `2πi`.
- **The end of Γ.** The arc Γ is a separated fundamental arc: `f(C̄) ∩ C̄ = Γ`, and hence `Γ ∩ gΓ = {q}`. Its `ζ`-image near `q` is asymptotic to a line of
  slope `s`: `Im ζ − s Re ζ → Y₀` as `Re ζ → −∞` along Γ. Radial ends have `s = 0`. The §20 spirals have `s = Im δ/Re δ` with `δ = ℓ(k + i)`, and there
  the convergence is exact.
- **The end width.** Put `V := y − sρ`.

**Lemma S (shear).** The map `σ(X + iY) = X + i(Y − sX)` is a real-linear bijection of ℂ that commutes with `ζ ↦ ζ + 2πi`. It maps:
- lines of slope `s` to horizontal lines;
- the translation `ζ ↦ ζ + ℓ` to the translation by `ρ + iV`.

So in the coordinate `ζ′ = σ(ζ)`, near `q`:
- the curves `f^kΓ` (`k ∈ ℤ`) are asymptotically horizontal at heights `Y₀ + kV`;
- `f` raises heights by `V`;
- `B(q, r₀)` is still `{Re ζ′ < log r₀}` modulo `2πi`.
*Proof.* Linear algebra: `σ(ℓ) = ρ + i(y − sρ)`, and `σ(2πi) = 2πi`. ∎

**Theorem S (near-`q` injectivity for spiral ends; HAND).** In the setting above, suppose `0 < V < π`. Then for a thin enough neighbourhood `V_δ ⊂ C` of `gΓ`,
the glued chart `A_Γ` on `U = C ∪ Γ° ∪ f(V_δ)` (symmetrised) satisfies (T1) near `q`: it is injective there, and Abel whenever `z, fz ∈ U ∩ B(q, r)`.
Moreover it satisfies (T3) with exponent `ℓ`, and it is end-proper. Away from `q`, (T1) needs only the separation hypotheses already used in Thm 10.1,
listed below. So the class version of Thm 10.1 holds for every separated fundamental arc with an end of width `V < π`, radial or spiralling.

*Proof.*
1. **Bands.** By Lemma S, near `q` and modulo `2π` in height:
   - `gΓ`, `Γ`, `fΓ`, `f²Γ` lie at heights `Y₀ − V`, `Y₀`, `Y₀ + V`, `Y₀ + 2V`, up to `o(1)` as `Re ζ′ → −∞`;
   - `C` is a band between `gΓ` and `Γ`: either `(Y₀ − V, Y₀)`, of width `V`, or the complementary band, of width `2π − V`.
2. **`C` is the short band.** In the long band, `f(C)` (its shift by `V`) would meet `C`, since `V < 2π − V`. That contradicts separation.
   So `C = (Y₀ − V, Y₀)`, `f(V_δ) = (Y₀, Y₀ + δ)` and `f²(V_δ) = (Y₀ + V, Y₀ + V + δ)`.
3. **Injectivity near `q`.** `C ∪ Γ ∪ f(V_δ)` is the band `(Y₀ − V, Y₀ + δ)`. It embeds modulo `2π` iff `V + δ < 2π`. `ζ ↦ z` is injective on it, because `χ` is
   injective on `B(q, r₀)`. `A_Γ` is injective on `C ∪ Γ°` (it is a chart of the glued surface), and maps `f(V_δ)` into `A_Γ(V_δ) + 1`, disjoint from
   `A_Γ(C ∪ Γ°)` as in §10.
4. **Abel near `q`.** For `z ∈ f(V_δ)` we need `f²(V_δ) ∩ U = ∅` near `q`. The band `(Y₀ + V, Y₀ + V + δ)` misses `(Y₀ − V, Y₀ + δ)` modulo `2π` iff
   `δ < V` and `2V + δ < 2π`. For `z ∈ C ∖ V_δ` and `z ∈ Γ°`, the cases are as in §10, using `f(C) ∩ C = ∅` and `fΓ ∩ C̄ = {q}`.
   Since `V < π`, some `δ ∈ (0, min(V, 2π − 2V))` works. This is §10's condition with `y` replaced by `V`.
5. **(T3) and end-properness.**
   - Put `W = ζ/ℓ`. Lines of slope `s` in `ζ` have `W`-direction `(1 + is)/ℓ`; for the end of Γ, approached with `Re ζ → −∞`, this is a direction with
     `Im W → +∞`. Indeed for `δ = ℓ(k + i)`, `δ/ℓ = k + i`. Generally `Im((−1 − is)/ℓ) = (y − sρ)/|ℓ|² = V/|ℓ|² > 0`.
   - So in `W` the band `C` is a band of horizontal width 1 between `c − 1` and `c`, where `c = W(Γ)` runs to `i∞`. The gluing `gΓ ~ Γ` by `f` is `W ↦ W + 1`.
     The glued end is therefore a standard half-cylinder `{Im W > T}/ℤ`, with coordinate `e^{2πiW}` near the puncture.
   - Uniformising, `A_Γ − W` is holomorphic and 1-periodic on that end and bounded (Step 7 of Thm 9.1), so it tends to a constant. That is (T3) with exponent `ℓ`.
   - End-properness: large `Im A_Γ` means large `Im W`, i.e. `|χ|` small, i.e. `z` near `q`.
6. **Consistency with Lemma 8.1.** The top of `Ω = A_Γ(U)` is a band of direction `d ∝ (1 + is)/ℓ` and width `1 + δ′`. Lemma 8.1 requires `r(d) ≥ 2 + δ′`.
   Here `r(d) = s_d(2πi/ℓ) = 2π/V`, by the same computation as §9 with `y → V`. So Lemma 8.1's necessary condition reads `V ≤ π/(1 + δ′/2)`, which is the
   condition of Step 4. ∎

**Away from `q`.** These are the same as in §10, with the line argument replaced by the arc properties:
- `f(V_δ) ∩ C = ∅` and `f(V_δ) ∩ Γ = ∅`, from `f(C̄) ∩ C̄ = Γ` and thinness;
- `f²(V_δ) ∩ f(V_δ) = f(f(V_δ) ∩ V_δ) = ∅`;
- `f²(V_δ) ∩ Γ = f(f(V_δ) ∩ gΓ) = ∅` and `f²(V_δ) ∩ C = ∅`, both because `g(C̄) ∩ (C̄ ∪ f(V_δ))` is `{q}` together with the part of the real segment, away from
  `q`. This follows from `f(C̄) ∩ C̄ = Γ`, applied to `g(C̄)`, and thinness.

§10's use of the line `l` (`gΓ ⊂ H₀`, `f(V) ⊂ ℂ ∖ H̄₀`) was a segment-specific way of getting `f(V_δ) ∩ gΓ = ∅`. The fundamental-arc property `Γ ∩ gΓ = {q}`
with `δ` small gives it away from `q`, and Step 4 gives it near `q`.

**Consequences.**
- **(E′) on the class, corrected statement (HAND, modulo the readings of §10 and Thm 9.1).** If `f ∈ 𝒦_DW` with (D4) and interior Denjoy–Wolff point has a
  separated fundamental arc whose end at `q` has width `V < π`, then the glued chart is a good ⋄-chart with exponent `ℓ_ℝ`. With the disc, it is a Kneser chart.
- **The window maps of §17.** The §20 spiral arcs have `V/π ∈ {0.95, 0.8, 0.6}` and are separated (NUM). So these maps have Kneser charts (HAND reduction + NUM arc).
  This answers (B_y) at those maps, subject to the same readings.
- **What "separated" should mean.** The Separated Fundamental Arc Conjecture, restated: every `f ∈ 𝒦_DW` with (D4) and an interior Denjoy–Wolff point has a
  separated fundamental arc whose end has width `V < π`. The old form (`Im ℓ < π`) is its radial special case. Since `V = |ℓ|²/(y − kρ)` can be made small by
  spiralling, the end condition is never the obstruction. What remains is global separation.
- **Compendium.** The sentence in §6 ("near `q` it needs the offset `2π/Im ℓ > 2`, which holds because `Im ℓ < π`") should read: "near `q` it needs the end width
  `V` of the arc to be `< π` (offset `2π/V > 2`); radial ends have `V = Im ℓ`." `conj:arcs`(b) should be restated with spiral ends. Both are author's decisions,
  not made here.

**Owed.**
1. A human reading of Theorem S, together with §10 and Thm 9.1 Steps 3–7.
2. The compendium and REGISTER restatements, by the author.
3. A numerical construction of the glued chart at one window map (optional).

## 22. Beyond K = 3: real-rooted `P′`, every `K` (2026-12-06, added)

**Family.** `f = P(e^z)` with `P(0) = 0` and `P′(u) = Π_{i<K}(1 + u/ρ_i)`, all `ρ_i > 0`. By §13's Riemann–Hurwitz argument these maps are in the class for every `K`;
`K = 3` with `c₂² ≥ 3c₃` is the case `ρ_{1,2} = (1 ± √(1−s))/(sc₂)`.

**What generalises verbatim (HAND).**
- **Lemma M1.** `h′ = Σ_i Im(d(1/(K−1) + m_i))`, with weights `1/(K−1)`.
- **Lemma M2.** Each term is positive iff the angle subtended at `u_t` by `[−ρ_i, −ρ_i/K]` is `< β`.
- **Lemma M3.** In the right half-plane that angle is `≤ α_K = π/2 − 2 arctan(1/√K)`, attained at `|u| = ρ_i/√K`. So `α_3 = π/6`.
- **Theorem M.** Given H1 and `y < π`, the monotonicity of `arg f′` holds for `0 < x* ≤ Re q + θ cot α_K`, where `cot α_K = 2√K/(K−1)`.
- **Theorem AS3** (unimodality) and **Lemma A1/A2** (first crossing for AS2, with `α_K` in place of `π/6`) carry over unchanged.
- **Theorem S** (spiral ends) does not depend on `K`.
- What is `K`-specific: H1, `y < π`, and the location bounds (Lemmas R, L).

**H1, the band step, simplified and extended (HAND).** The continuity proof of §15 only needs one fact: no fixed point of any map in the family has
`Im z = π/2` exactly. Lemma B's band `[π/2, 2π/3]` is more than needed. At `Im z = π/2`, with `u = ir`,
`q = ∫₀^r i P′(iy) dy`. Write `e_k` for the elementary symmetric functions of the `1/ρ_i`.
- **`K ≤ 3`.** `Im P′(iy) > 0` and `Re P′(iy) ≤ 1`. So `Re q < 0`, hence `r < 1`, and then `Im q ≤ r < π/2`. Contradiction. This is a two-line replacement for Lemma B.
- **`K = 4`.** `Im q = r − e₂r³/3` and `Re q = −e₁r²/2 + e₃r⁴/4`.
  1. If `Im q = π/2`, put `s² = 1 − π/(2r) ∈ (0,1)`. Then `e₂r² = 3s²` (and `r > π/2`).
  2. By Maclaurin, `e₁ ≥ √(3e₂)` and `e₃ ≤ (e₂/3)^{3/2}`.
  3. So `Re q ≤ sr(s²/4 − 3/2) < 0`, hence `r < 1`. Contradiction.

  So H1 holds for every `K = 4` real-rooted map, given the compactness step. Lemma R has to be redone for `K = 4`: a lower bound on `|P(u)/u|` on the first quadrant (owed).
- **`K ≥ 5`: the band step fails** (`plan/band_general_check.py`: 151 464 roots, `K ≤ 15`). Fixed points with `Im z = π/2` do occur. But at those configurations the
  Denjoy–Wolff point has `Im q ≤ 0.62·π/2` (checked `K = 5–13`), so those fixed points lie outside `B₀`. A general-`K` H1 must use membership in `B₀`, not a band.
  Lemma A3 (`Im g(w) ≤ arg w`) gives H1 at once when `Re q ≥ 0`: there `θ = Im g(q) ≤ arg q ≤ π/2`. The case `Re q < 0` is open.

**Numerics** (`plan/kgen_check.py`; 48 random maps, `K ∈ {4, 5, 6, 8}`, `log₁₀ρ_i` uniform in `[−3, 3]`):
- H1 holds in 48/48 (`θ ∈ [0.73, 1.31]`), and `y < π` in 48/48 (max 3.110).
- The straight segment with `x* ∈ {0.05, 0.3}|q|` passes the line criterion, AS1–AS3 and max `H < π` in 48/48. The grid test (`f(C) ∩ C = ∅`, `C ⊂ B₀`) passes in 48/48.
- `x* = |q|` fails in 3/48 (`K = 8`), the large-`x*` effect of §13.
- **The hand route shrinks with `K`.** Theorem M's range `x* ≤ Re q + θ cot α_K` is non-empty in only 15/48: for larger `K`, `Re q` is more negative and `cot α_K` smaller.
- **`y > π` becomes common at large `K`.** With clustered roots, `y/π = 1.009, 1.031, 1.047` at `K = 9, 11, 13`. So spiral ends (§§20–21) are needed routinely there,
  not in a thin window.

**Where Problem 1 stands for the general class.** Numerically, the arc "segment from a small `x*`, with a spiral end where `y ≥ π`" works for every map tried.
The hand proofs cover:
- H1 for `K ≤ 4` (plus Lemma R at `K = 4`, owed);
- the region `Re q > −θ cot α_K` given `y < π`.

The missing pieces, in order of leverage:
1. **A scale-separated proof of monotonicity (Lemma M) for `Re q ≪ 0`.** Along the segment `|u_t|` runs through the scales `ρ_i` one at a time, and at the scale `ρ_i` the terms
   `m_j` with `ρ_j ≪ |u|` are ≈ 1 and help. Making this quantitative would replace (M★), the CAP and the asymptotics at once, for every `K`.
2. **H1 for `K ≥ 5`** from membership in `B₀`.
3. **The first-crossing input `arg M < β` for `Re q ≪ 0`**, the same scale-separation as item 1.

## 23. Corner arcs: AS1 and AS3 for every `K`, with no condition on where `q` is (2026-12-07, added)

**Why.** §22 left Lemma M open for `Re q ≪ 0`. The straight segment's `h′` changes sign by an amount that depends on where `q` sits relative to the `ρ_i`, so a
proof must use the fixed-point equation. The fix is to change the arc so that the two motions, turning in `arg` and passing through the scales `|u| ~ ρ_i`,
happen on different legs.

**The arc.** For `Re q < 0`: Γ = `[x*, x* + iε] ∪ [x* + iε, Re q + iε] ∪ [Re q + iε, q]`, with `0 < x* < f(Re q)` and `ε` small.

**What is now proved for every `K` (real-rooted `P′`), given H1 and `y < π` (HAND).**
- **Horizontal leg.** `Im f′(x + iε) = ε f″(x) + O(ε³) > 0` and `Im f(x + iε) = ε f′(x) + O(ε³) > 0`, uniformly on the compact leg, because `f′, f″ > 0` on ℝ. So AS1 and AS3 hold.
- **Vertical leg.** Here `d = i`, so `d/dy arg f′ = Re M(u) = 1 + Σ Re(u/(u + ρ_i)) > 0` whenever `Re u ≥ 0`, which is H1. So `arg f′` increases from `O(ε)` to `y < π`,
  and AS1 holds. No hypothesis on `Re q` or on the `ρ_i` is needed: this replaces Theorem M's range `x* ≤ Re q + θ cot α_K`.
- **AS3 on the vertical leg.** It follows from the unimodality argument of §18, with `arg d = π/2`.
- **`f(Γ)` lies to the right.** On the vertical leg, `d/dy Re f = −Im f′ < 0`, so `Re f > Re q` there. On the horizontal and short legs, `Re f ≈ f(x) ≥ f(Re q) > x*`.
  So `f(Γ) ⊂ H₁ := {Re z > Re q, Im z > ε} ∪ {Re z > x*}`.

**Numerics** (`plan/corner_arc_check.py`, `.out`; 32 maps with `Re q < 0`: the K = 3 family with `c₂` up to `10⁵` and `s` down to `10⁻³`, and random `K = 4–8`):
- **Separation.** With `x* = f(Re q)/2` and `x* = f(Re q)/5` the corner arc is separated in all 32 maps: J is simple, `f(C) ∩ C = ∅`, `C ⊂ B₀`. `x* = 0.8 f(Re q)` fails twice.
- **Pointwise AS2 fails on every map** (max `Θ(g(w))` between 3.1 and 4.1), because `g` sends the leg over `x < 0` close to `∂B₀`. It is not what separates; Lemma G′'s
  route does not apply to corner arcs.
- **The vertical-ray cross-cut nearly works.** With `H₀ = {Re z < Re q} ∪ {Re q ≤ Re z < x*, 0 < Im z < ε}`, `gΓ ⊂ H₀` and `fΓ ⊂ H₁` hold in 27 of 32 maps. In the other 5,
  `Re g` exceeds `Re q` on the vertical leg by up to `4.3·10⁻³`, while the arc is still separated.

**Open: a separation lemma for corner arcs.** What is needed is a cross-cut from `q` to `∞` (or to `∂ℍ`) that has `gΓ` on one side and `fΓ` on the other. `fΓ` is to
the right of `Re z = Re q` (proved). The vertical ray is the natural choice and fails by a hair in 5/32. A ray bent slightly to the right, or the curve
`{w : Re g(w) = Re q}` itself, is the candidate. The needed inequality is then of the form `|U(w)| < |U(q)|` on the legs, with `U = e^g`.

If that lemma holds, the corner arc gives a separated fundamental arc for every real-rooted `P′` with H1 and `y < π`. Combined with spiral ends (§§20–21) when
`y ≥ π`, that is Problem 1 for this whole family, by hand, with H1 for `K ≥ 5` the remaining gap.

## 24. Corner arcs with a Koenigs end: the arc for the real-rooted family (2026-12-07, added)

**Diagnosis of §23's cross-cut failures** (`plan/tilted_corner_check.py`).
- **Where they occur.** The 5 failing maps are exactly those with `y` closest to π (`3.007 ≤ y ≤ 3.114`). The offending points are `g` of the *lower* vertical leg, landing
  within ≈ 0.05 of `q`, at most `4·10⁻³` to the right of the line.
- **Why.** Near `q`, in Koenigs coordinates, Γ arrives from below, `fΓ` at angle `y − π/2`, and `gΓ` at `3π/2 − y`. The gap between them around the upward direction is
  only `2(π − y)`.
- **Tilting does not help.** Tilting the top leg (any `λ`) leaves the same 5 maps failing.
- **The true cause.** The vertical leg is straight in `z` but not in `χ`: its `χ`-argument drifts by ≈ 0.1 along the leg. That is comparable to `2π − 2y`, so the images
  `χ(gΓ) = χ(Γ)/μ` and `χ(fΓ) = μχ(Γ)` cannot be split by a straight cross-cut. Relative `χ`-arguments of `gΓ` reach 3.087 < π.

**The arc.** For `Re q < 0`:
- **Legs.** Go up `ε` at `x*` (with `0 < x* ≤ f(Re q)/2`), left at height `ε` to `Re q`, and up to `z₁ = Re q + i a θ` (here `a = 0.6`).
- **The end.** From `z₁`, follow the **Koenigs end** `Ψ(exp(log χ(z₁) + sδ))`, `δ = ℓ(k + i)`. This is a straight ray in `log χ`, and `k` sets its width:
  - `V = y` (radial in `log χ`) when `y < π` with room;
  - `V < π`, by spiralling, when `y` is close to or above π (§§20–21).
- **Re q ≥ 0.** Use the vertical segment instead.

**Numerics** (`plan/corner_spiral_check.py`). On the 6 maps with `y ≥ 2.95` (`K = 6, 8`), with `V ∈ {y, 0.9π, 0.75π}`, all 18 cases pass:
- J is simple;
- there is no f-hit on the global grid or on a local polar grid around `q` (0.9–1.2·10⁶ points);
- `C ⊂ B₀`.

Together with §23 (32/32 maps), every real-rooted map tried, `K ≤ 8`, has a separated corner arc with a Koenigs end.

**Proof status for this arc (every `K`, real-rooted `P′`).**
- **HAND.** AS1 and AS3 on all legs (§23). `f(Γ)` lies right of `Re z = Re q` or of `x*` (§23). Near `q`, on the Koenigs end, separation and KT1 hold by Theorem S's band
  argument in `log χ`: there the curves are exact rays, and the condition is `V < π`. (The end is a ray in `log χ` from `z₁`, so Theorem S applies on the whole end, as far as
  `χ` is injective there.)
- **Open, Lemma D (drift).** The `g`- and `f`-images of the *legs* that land in the Koenigs region of `q` must fall in the correct bands. In `log χ` this is a bound on the
  drift of `arg χ` along the legs relative to the end's direction, with room `π − V` on each side. The spiral choice `V ≤ 0.9π` gives a margin of at least `0.1π` whatever
  `y` is. That is why the Koenigs end cures the `y ≈ π` cases.
- **Open, the middle zone.** Outside the Koenigs region, a cross-cut statement for the legs. The data suggest the vertical ray works there: all §23 failures were inside the
  Koenigs region.
- **Open, still.** H1 for `K ≥ 5` (§22) and the `K = 4` compactness lemma.

**Where Problem 1 stands for real-rooted `P′`.** The arc is now canonical in shape: legs that stay low until `|u|` reaches `|u_q|`, then a Koenigs ray. Everything is proved
by hand except three items: one drift inequality (Lemma D), the middle-zone cross-cut, and H1 for `K ≥ 5`. The numerics support all three. Beyond real-rooted `P′`, the
class has maps whose critical points are not all real, and there the inverse branch must be checked separately (§13's Riemann–Hurwitz argument needs real roots).

## 25. H1 for every `K`: the band lemma on the axis segment (2026-12-07, added)

Setting of §22: `P(0) = 0`, `P′(u) = Π_j(1 + u/ρ_j)`, `ρ_j > 0`. Write `γ(t) = P(it)` for `t ≥ 0`, `R(t) = |P′(it)| = Π√(1 + t²/ρ_j²)` and
`Φ(t) = Σ arctan(t/ρ_j)`. Then `γ′(t) = R e^{i(π/2 + Φ)}`: `γ` starts at 0 heading straight up, and its tangent angle `ψ = π/2 + Φ` increases. So `γ` is convex
and turns left. Its radius of curvature `ρ_c = R/Φ′` is increasing, because `R` increases and `Φ′ = Σ (1/ρ_j)/(1 + t²/ρ_j²)` decreases. Let `y*` be the first zero of
`Im γ` on `(0, ∞)`.

**Lemma B′ (HAND, every `K`).** If `0 < r ≤ y*` and `Im P(ir) = π/2`, then `Re P(ir) < ln r`. Hence no fixed point `z` of `f = P(e^z)` has `Im z = π/2` and
`e^z ∈ i(0, y*)`.

*Proof.*
1. **The first root comes before `Φ = π/2`.** Let `t₀` be the point where `Φ(t₀) = π/2` (if any). By `dIm γ = sin ψ · ρ_c dψ` and the monotonicity of `ρ_c`:
   - the first ascent satisfies `Im γ(t₀) ≤ ρ_c(t₀)∫_{π/2}^{π} sin ψ dψ = ρ_c(t₀)`;
   - the following descent (over `ψ ∈ [π, 2π]`) is at least `2ρ_c(t₀)`.

   So `Im γ` reaches 0 before it can rise again. Equivalently, while `γ` stays in ℍ, it gains height only while `Φ ≤ π/2`. Hence the first root `r ≤ y*` of
   `Im γ = π/2` has `Φ ≤ π/2` on `[0, r]`.
2. **The height bound.** On that range `R cos Φ = cos(Σ φ_j)/Π cos φ_j ≤ 1`, by induction from `cos(a + b) ≤ cos a cos b` for `a, b ≥ 0`, `a + b ≤ π/2`. So
   `π/2 = Im γ(r) = ∫₀^r R cos Φ ≤ r`, hence `r > 1` and `ln r > 0`.
3. **Conclusion.** `Re γ(r) = −∫₀^r R sin Φ ≤ 0 < ln r`. ∎

(This replaces Lemma B of §15 and the `K ≤ 4` argument of §22: no Maclaurin inequalities or class bounds are needed. NUM: 25 478 roots on the segment, `K ≤ 20`,
normalised margin ≤ −0.31, and case (b) never occurs, as the proof says. `plan/band_first_root_check.py`.)

**Lemma T (NUM; proof owed).** `U₀ ∩ iℝ₊ = i(0, y*)`: the imaginary axis does not re-enter `U₀` after `y*`.
- `plan/axis_U0_check.py`: flood fill on a log-polar grid. Off the negative axis, 0 of 932 configurations re-enter. The unrestricted fill shows grid merges at
  clustered critical points.
- `plan/axis_U0_exact.py`: exact membership by continuing the `U₀`-branch. 0 of 72 points from the flagged clustered cases (`K ≤ 15`) lie in `U₀`.
- Proof idea. Along the axis, `arg γ` increases, since `γ` is a convex spiral from 0: it passes π at `y*`, and any later positive stretch has `arg ∈ (2π, 3π)`. Inside
  `U₀` the continuous `arg P` lies in `(0, π)`. Comparing the two paths gives a winding condition around zeros of `P`, which has to be ruled out.

**Theorem H1 for every `K` (HAND modulo Lemma T and compactness).** For every real-rooted `P′`, the Denjoy–Wolff point `q` exists and `0 < Im q < π/2`.

*Proof.* As in §15: continuity in the parameters from `e^z`. Openness holds by Schwarz–Pick and Rouché. For closedness: if `Im q` reached π/2, then `u_q = e^q ∈ U₀ ∩ iℝ₊`, which
is `i(0, y*)` by Lemma T, and Lemma B′ excludes it. Owed: a priori bounds keeping `q` in a compact set of ℍ along convergent parameter sequences. These are §15's
Lemma R/L for `K = 3`; for general `K` the upper bound on `|u_q|` needs a lower bound on `|P(u)|` on the first quadrant that is uniform near degenerations (`ρ_j → ∞`). ∎

**Effect on Problem 1 (real-rooted `P′`).** H1 no longer depends on `K`. Lemma T is the remaining topological input, supported by exact numerics.
What remains open for the corner-arc route (§24):
1. Lemma T;
2. the compactness bounds;
3. Lemma D (the drift of `arg χ` along the legs);
4. the middle-zone cross-cut.

## 26. Lemma T proved; H1 for every `K` modulo compactness (2026-12-07, added)

Setting and notation of §25. Here `U : ℍ → U₀` is the inverse of `P|_{U₀}`; by (D3) it extends continuously to `(0, ∞)`, with `U(x)` the positive root of
`P(u) = x`.

**Lemma P (polar angle; HAND).** For `t > 0`, `D(t) := Im(γ′(t)·conj γ(t)) > 0`. Hence `γ(t) ≠ 0`, and `arg γ(t)` is continuous and strictly increasing, from `π/2` at `t = 0⁺`.

*Proof.* Write `γ′ = R e^{iψ}` with `ψ = π/2 + Φ`. Then `D(t) = ∫₀^t R(t)R(s) sin(ψ(t) − ψ(s)) ds`.
- **Change of variable.** Put `φ = ψ(s)`. Then `R(s) ds = ρ_c dφ`, where `ρ_c = R/Φ′` is the radius of curvature, strictly increasing in `s` (§25). So
  `D(t) = R(t)∫₀^{Φ(t)} w(x) sin x dx`, with `w(x) = ρ_c(ψ(t) − x)` positive and strictly decreasing.
- **Alternating pieces.** Split `[0, Φ(t)]` at multiples of π. The pieces `I_k = ∫_{kπ}^{(k+1)π} w sin` alternate in sign, start positive, and satisfy `|I_{k+1}| < |I_k|`
  because `w` decreases. A final partial piece is bounded the same way.
- **Conclusion.** So the integral is `> 0`. ∎

**Lemma T (HAND, every `K`).** `U₀ ∩ iℝ₊ = i(0, y*)`.

*Proof.*
1. **The first stretch.** On `(0, y*)`, `Im γ > 0`, and `it ∈ U₀` for small `t`, since `P(u) ≈ u` near 0. The set `{t : it ∈ U₀} ∩ (0, y*)` is open; it is also closed,
   because `it ∈ U₀ ⟺ U(γ(t)) = it` and both sides are continuous. So it is all of `(0, y*)`.
2. **Later stretches start on the positive axis.** Let `(a, b)` be a later maximal interval with `Im γ > 0` (`a ≥ y*`). By Lemma P, `arg γ` increases, so on `(a, b)` it lies
   in `(2πm, 2πm + π)` for some `m ≥ 1`, and `arg γ(a) = 2πm`. That is, `γ(a) = x_a > 0`.
3. **Each later stretch is all in or all out.** By the same open-and-closed argument, either every `t ∈ (a, b)` has `it ∈ U₀`, or none does.
4. **"All in" is impossible.** Then `U(γ(t)) = it → ia` as `t → a⁺`. But `γ(t) → x_a` from inside ℍ, so `U(γ(t)) → U(x_a) > 0` by (D3). Since `ia` is not real, this is
   impossible.
5. **The endpoint and the negative stretches.** At `t = y*`, `γ(y*)` is real and negative (`arg = π`), so `iy* ∉ U₀`. On stretches with `Im γ ≤ 0`, `it ∉ U₀`, because
   `P(U₀) = ℍ`. ∎

NUM check (`plan/polar_angle_check.py`): `min sin(ψ − arg γ) = 5·10⁻⁴ > 0` over 5700 configurations (`K ≤ 20`), attained near `t = 0`; and 12 000 of 12 000 later
positive stretches start on the positive real axis. The earlier numerics (`axis_U0_exact.py`, 0/72) agree.

**Theorem H1 (every `K`, real-rooted `P′`; HAND modulo compactness).** The Denjoy–Wolff point exists and `0 < Im q < π/2`. This is Lemma B′ (§25) and Lemma T,
combined in the §15 continuity argument. The one owed input is the a priori bounds keeping `q` in a compact set of ℍ along convergent parameter sequences. Those
need upper and lower bounds on `|u_q|`, uniform near degenerations `ρ_j → ∞`. Lemmas R and L give them for `K = 3`.

**Remark: the convex-spiral picture.** `γ = P(iℝ₊)` is an expanding convex spiral about 0. Its polar angle increases (Lemma P) and its radius of curvature
increases. Lemma B′ (one ascent before the first descent) and Lemma T (`U₀` meets the axis once) are two consequences of that picture. The same picture may
help with Lemma D, the drift of `arg χ` along the corner legs.

**Open for real-rooted `P′`** (corner arc with a Koenigs end, §24):
1. compactness for H1;
2. Lemma D;
3. the middle-zone cross-cut.

## 27. Koenigs arcs: separation without legs, and Lemma D made unnecessary (2026-12-08, added)

**Key fact (classical).** The Koenigs function `χ = lim μⁿ(gⁿ − q)` of the inverse branch is **univalent on all of ℍ**. Each `μⁿ(gⁿ − q)` is univalent on ℍ (`g` is
univalent), and a non-constant locally uniform limit of univalent maps is univalent (Hurwitz). So `ζ = log χ`, taken mod `2πi`, is a global coordinate on
`ℍ ∖ {q}`. In it, `g` is the translation by `−ℓ` on ℍ, and `f` is the translation by `+ℓ` on `B₀`. The inverse `Ψ = χ⁻¹`, defined on `χ(ℍ)`, is the restriction of the
entire Poincaré function `Ψ(t) = lim fⁿ(q + t/μⁿ)`.

**Koenigs arcs.** Fix a direction `δ = ℓ(k + i)` with `Re δ < 0` and end width `V = |ℓ|²/(y − k Re ℓ) < π` (§20), and an offset `Y₀ ∈ [0, 2π)`. Let `c` be the line in `ζ`
of direction `δ` through `log r₀ + iY₀`. Trace `Γ = Ψ(exp(c))` from `q` outward, until it first meets ℝ at a point `x*`. Write `κ = ζ([g x*, x*])` for a continuous
branch along the segment, anchored at `x*` to the branch of `c`.

**Theorem K (HAND).** Suppose:
- (L) `x* > 0`;
- (B) `Γ ⊂ B₀`; it suffices that `Im f > 0` along `Γ ∖ {x*}` (AS3 ⇒ AS4, §16);
- (S) `κ` lies in the closed strip `S₁` between `c − ℓ` and `c`.

Then Γ is a separated fundamental arc with end width `V`. So `f` has a Kneser chart (Thm 10.1, class version, with Theorem S at the end) when `ℓ` is admissible.

*Proof.*
1. **Branches.** `C` is simply connected and misses `q`, so a branch of `ζ` is continuous on `C̄ ∖ {q}`. By injectivity of `χ` on ℍ, it is injective on `C`.
2. **The strip.** Along `∂C` it follows `κ`, then `c`, then a translate of `c − ℓ`. By (S), `κ` ends on the lower edge of `S₁`, and `S₁` has vertical width `V < 2π`, so that
   translate is `c − ℓ` itself. Hence `ζ(C) ⊂ S₁`, the region between `c − ℓ`, `c` and `κ`.
3. **The image.** By (B) and §16, `C ⊂ B₀`. There `χ∘f = μχ`, so `ζ(f(C)) = ζ(C) + ℓ ⊂ S₂`, the strip between `c` and `c + ℓ`.
4. **No overlap.** `S₁ ∪ S₂` is a strip of vertical width `2V < 2π`, so `S₁` and `S₂ + 2πim` are disjoint for every `m`. Since `χ` is injective on ℍ and `f(C) ⊂ ℍ`, we get
   `f(C) ∩ C = ∅`. Also `Γ ∩ gΓ = {q}`, because `c` and `c − ℓ` are distinct parallel lines modulo `2πi`. ∎

So a separated fundamental arc follows from three explicit, checkable conditions on a single ray in Koenigs coordinates. There are no legs, no AS2, and no
drift estimate: **Lemma D (§24) and the middle-zone cross-cut (§§23–24) are no longer needed** on this route.

**Numerics** (`plan/koenigs_arc_check.py`, `.out`; 20 maps with `Re q < 0`: the K = 3 family including the `y > π` window map `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`, and
random `K = 4–8` including the six with `y ≥ 3.0`; `V = y`, or `0.9π` if `y ≥ 0.97π`; 16 offsets `Y₀` each):
- (L) holds for 7–10 of the 16 offsets; (L), (B) and (S) together hold for 1–5 offsets, and for at least one offset in **every** map.
- **Every** offset satisfying (L, B, S) gives a separated arc (grid test: J simple, no f-hits). There are **no contradictions** to Theorem K.
- Separation holds for more offsets (4–7) than (L, B, S) certify. The conditions are sufficient, not necessary.
- The failures are informative. Rays that land far out (`x*` ≫ 1) fail (B): the Koenigs ray stays in ℍ but leaves `B₀`, and then the grid shows overlap. So (B) is a
  genuine condition.

**Where Problem 1 stands for real-rooted `P′`** (every `K`).
- **Uniqueness.** It needs only a fundamental arc, which every separated Koenigs arc is.
- **Existence.** It is reduced, by hand, to the **Koenigs-ray conjecture**: some Koenigs ray with `V < π` satisfies (L), (B) and (S). This holds numerically in every map
  tried.
- **H1.** It is proved for every `K` modulo compactness (§26).
- **Proof idea for the Koenigs-ray conjecture.** Vary the offset `Y₀`. The landing point `x*(Y₀)` moves continuously along ℝ and passes from negative to positive values,
  so (L) holds on an arc of offsets. (B) and (S) hold for the offsets whose landing point is moderate. A continuity argument in `Y₀`, using the convex-spiral picture of
  `χ(iℝ₊)`, is the next thing to try.

**Addendum (2026-12-08): which rays work.** In all 20 maps, the offsets satisfying (L, B, S) are the rays that land **just to the right of 0**. As `Y₀` increases,
the landing point `x*(Y₀)` crosses from negative values through 0 to very large ones (up to `7·10⁵`). The good offsets are the first one or two past the
crossing, with `x* ∈ [10⁻³, 2]`; far landings always fail (B). This sharpens the conjecture:

**Koenigs-ray conjecture (sharp form).** For `V < π` fixed, let `Y₀⁰` be the offset at which the landing point passes through 0. Then for `Y₀` slightly beyond `Y₀⁰` the
ray satisfies (L), (B) and (S).

**Proof strategy.**
- At `Y₀⁰` the ray lands at `a = 0`, the critical value `inf f`. Its `g`-image starts at `g(0⁺) = −∞`.
- (B) should then follow from the ray staying close to the boundary ray of `χ(B₀)` that ends at `χ(0)`.
- (S) should follow from the behaviour of `κ` as `x* → 0⁺`.

This is the next item to work out.

**Correction (2026-12-14).** Condition (S) never holds literally, and the "(S) holds" counts above are sampling artefacts. Theorem K is replaced by
Theorem K′ of §28, which needs no condition on `κ`. The separation grid tests above stand.

## 28. Koenigs rays revisited: (S) is not needed, and the conjecture is one landing statement (2026-12-14, added)

**Setting.** `f ∈ 𝒟` with (D4), `a = inf f`, `P = {fⁿ(a) : n ≥ 0}`, `μ = f′(q) = e^ℓ`, `ℓ = ρ + iy`.
- `χ` is the Koenigs function of `g`, univalent on ℍ (§27), and `Ω = χ(ℍ) ⊃ D(0, r₀)`.
- `Λ = exp⁻¹(Ω ∖ {0})` is simply connected (it is the universal cover of `Ω ∖ {0}`), `2πi`-periodic, and contains a left half-plane.
- `Λ − ℓ = ζ(B₀) ⊂ Λ`.
- Real *fingers*: `F₀ = (−∞, a)` and `F_n = (f^{n−1}(a), f^n(a))` for `n ≥ 1`.
- For a width `0 < V < π` (direction `δ = ℓ(k + i)` of §27), `L_Y` is the line of that direction at sheared height (*offset*) `Y`. Then
  `L_Y + ℓ = L_{Y+V}` and `L_Y + 2πi = L_{Y+2π}`.
- `E(Y) ∈ ∂Λ` is the first point where `L_Y`, traced outward from `Re ζ = −∞`, leaves Λ, and `X(Y)` is the real point with `ζ(X(Y)) = E(Y)`.
  This is the landing point of §27.

### 28.1 The flaw in (S)

`[g x*, x*]` is a fundamental interval. For `x* ∈ F_n` (`n ≥ 1`) it contains exactly one point of `P`, namely `p = f^{n−1}(a)`. At points of `P`, `χ → ∞`:
there `∂Λ` has a thin channel running to `Re ζ = +∞`, asymptotically in direction `ℓ`. So `κ = ζ([g x*, x*])` is unbounded. The direction `δ` is never
parallel to `ℓ`, so `κ` lies in no strip of direction `δ`, and **(S) never holds**.

- **Evidence (exp, mpmath, `μ = L`).** `ζ(±e^{−e^k})` = `1.74 − 2.30i` (`k = 4.6`), `2.13 − 2.10i` (`k = 9.2`), `2.41 − 1.25i` (`k = 115`),
  `2.51 − 0.99i` (`k = 2302`): both sides of 0 merge, and each extra tower level adds about `ℓ`.
- **K = 3, s = ½, c₂ = 30.** The same growth from `x = 10⁻¹` to `10⁻⁸`. The helper `zeta_of` saturates below that, because of its `10⁻⁷` offset.
- **Rigorous part.** `Re ζ ≥ nρ + log r₀` on `F_n`, since `|χ| ≥ r₀` on `∂Ω`. So `ζ` is unbounded along ℝ. The blow-up at each `p ∈ P` is NUM.
- **Why §27 missed it.** `koenigs_arc_check.py` sampled `κ` at 118 points and never entered the channel.

### 28.2 The landing map (HAND)

**Lemma M (monotone).** On Λ, `Y ↦ E(Y)` is non-decreasing in the prime-end order of `∂Λ`, and `E(Y + 2π) = E(Y) + 2πi`. So
`X : ℝ/2πℤ → ℝ̂` is monotone of degree one: it increases, and passes through `∞` once per turn.

*Proof.* The initial segments of distinct lines are disjoint paths in the simply connected Λ, all starting in the left half-plane. Their endpoints on `∂Λ`
come in the order of the offsets. For the orientation: ℝ is traversed upwards in `ζ`, because ℍ lies to the left of increasing ℝ and `χ` preserves
orientation. ∎

**Jumps.** `X` skips a boundary arc exactly where a line touches `∂Λ` from inside, at a point `A`, and continues to its exit `B`.
- The segment `[A, B]` of that line is a *lid*: a crosscut of Λ that cuts off a *pocket*. The pocket's boundary arc is the skipped part of `∂Λ`.
- `X` jumps over every point of `P ∪ {∞}`, where the channels are.

**Lemma T (transfer).** If `X(Y) > a`, then `X(Y − V) = g(X(Y))`.

*Proof.* The initial segment of `L_Y` lies in Λ and ends at `ζ(X(Y))`. Translated by `−ℓ`, it lies in `Λ − ℓ ⊂ Λ`, on `L_{Y−V}`, and ends at
`ζ(X(Y)) − ℓ = ζ(g X(Y))`. That point is in `∂Λ` because `g X(Y)` is real. ∎

**Corollary B.** (B) holds at `Y` (i.e. `Γ_Y ⊂ B₀`) if and only if `X(Y + V) > a`, and then `X(Y + V) = f(X(Y))`.
- (⇒) `fΓ_Y ⊂ ℍ` is the initial segment of `L_{Y+V}` up to `ζ(f x*) ∈ ∂Λ`.
- (⇐) By Lemma T at `Y + V`, the initial segment of `L_Y` lies in `Λ − ℓ = ζ(B₀)`. ∎

Hence **(L) and (B) at `Y₀` together are equivalent to `X(Y₀ + V) ∈ (f(a), ∞)`.**

### 28.3 Theorem K′ (HAND)

**Theorem K′.** Let `f ∈ 𝒟` with (D4) and `0 < V < π`. Suppose the Koenigs ray at offset `Y₀` satisfies
- (L) `x* = X(Y₀) > a`,
- (B) `X(Y₀ + V) > a`,
- and crosses ℝ transversally at `x*`.

Then Γ is a separated fundamental arc with end width `V`. No condition on `κ` is needed.

*Proof.*
1. **Setup.** `Γ ∩ gΓ = {q}`, because `c` and `c − ℓ` are distinct parallel lines modulo `2πi`. `C ⊂ B₀` by (B), as in §16. By Lemma T,
   `X(Y₀ − V) = g x*`. By Lemma M, the offsets `[Y₀ − V, Y₀]` land monotonically on the boundary arc over `[g x*, x*]`; this arc does not pass `∞`,
   because `g x* < x*`. Transversality at `x*`, and hence at `g x*`, rules out jumps at the two end offsets.
2. **Lids.** Each jump of `X` at an offset `Y_j ∈ (Y₀ − V, Y₀)` has a lid on `L_{Y_j}` and a pocket. Its preimage `C_j ⊂ C` is bounded by
   `χ⁻¹(lid)` and the skipped real interval `I_j ⊂ (g x*, x*)`; the channel at `p` lies in one of these.
   - The core `C₀ = C ∖ ∪ C̄_j` has `ζ`-boundary made of `c`, `c − ℓ`, visible landing points and lids, all on lines with offsets in `[Y₀ − V, Y₀]`.
   - So `ζ(C₀)` and the lids lie in the open strip `S₁` of offsets `(Y₀ − V, Y₀)`.
3. **Core.** `ζ(f C₀) = ζ(C₀) + ℓ` lies in the strip `S₂` of offsets `(Y₀, Y₀ + V)`. For every `m`, `S₁` and `S₂ + 2πim` are disjoint, since `V ≤ π`.
   `χ` is injective on ℍ, so `C₀ ∩ f(C₀) = ∅`.
4. **Pockets against `f(C)`.** `f(C)` is open and connected, with `∂f(C) = Γ ∪ fΓ ∪ [x*, f x*]`; its closure meets ℝ only in `[x*, f x*]`.
   - Suppose `C_j ∩ f(C) ≠ ∅`. Then either `C_j ⊂ f(C)`, which is impossible because `C̄_j ⊃ I_j ⊂ (g x*, x*)`, or `fΓ` meets `C_j`.
   - In `ζ`, `fΓ` is the initial segment of `L_{Y₀+V}`. It lies in Λ and starts in the left half-plane.
   - It never crosses `lid + 2πim`, which lies on `L_{Y_j}`, because `Y_j ≢ Y₀ + V` (mod 2π) when `V < π`. So it never enters the pocket.
5. **`f(C_j)` against `C`.** The same argument applies.
   - The closure of `f(C_j)` contains `f(I_j) ⊂ (x*, f x*)`, which lies outside `C̄`.
   - `f(C_j)` is cut off in `Λ ⊂ Λ + ℓ` by `lid + ℓ`, which lies on `L_{Y_j + V}`.
   - The lines `c` and `c − ℓ` are not that line, since `Y_j + V ∈ (Y₀, Y₀ + V)`, and `V < π` rules out a coincidence mod 2π.
6. **Conclusion.** `C ∩ f(C) = ∅`. The closures are handled as in §27, using `V < π`. ∎

The §27 conclusions carry over unchanged:
- uniqueness from the fundamental arc;
- existence through Thm 10.1 (class version) and Theorem S, when `ℓ` is admissible.

### 28.4 The arcs of the landing map (HAND)

Let `O_n = {Y : X(Y) ∈ F_n}` and let `W_n` be its length.
- **Consecutive arcs.** By Lemma M, `O₀, O₁, O₂, …` are consecutive arcs, in that order.
- **Shift.** By Lemma T, `O_n − V ⊂ O_{n−1}` for `n ≥ 1`.
- **Inequalities.** Containment of consecutive arcs gives `W_n ≤ V ≤ W_{n−1}` whenever `O_n ≠ ∅`.

Hence, with `N = max{n : O_n ≠ ∅}`:
`W₁ = … = W_{N−1} = V`, `W_N ≤ V`, and `W₀ ≥ V`.

### 28.5 The conjecture reduced (HAND)

The good offsets of Theorem K′ are exactly `O_{≥2} − V`: the offsets whose rays land on visible points of `(a, g(X_max))`, where `X_max` is the
largest finite landing value. So:

**Koenigs-ray conjecture for width `V` ⟺ (R_V): `O₂ ≠ ∅`.** That is, some Koenigs ray of width `V` lands on ℝ beyond `f(a)`. Equivalently, some ray
that lands in `F₁ = (a, f(a))` stays in `B₀`.

**Sufficient condition (the sharp form of §27).** Suppose the rays just past the jump over `a` satisfy (B). Then the lid at that jump, translated by
`ℓ`, is the lid at the jump over `f(a)`, and the rays just past `Y_a + V` land in `F₂`.

This explains the addendum to §27:
- The good rays come first after the jump over `a`.
- Far landings fail (B): they lie within `V` of the jump over `∞`.
- "Just right of 0" holds only when the jump over `a` skips little. At `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`, `V = 0.3π`, the jump skips all of `(0, 3.13)`, and the
  rays past it are not in `B₀`.

### 28.6 Numerics

Sources: `koenigs_landing_check.py` (`.out`) and `koenigs_zoom_check.py` (`.out`).
- **Maps.** Five maps: K = 3 with `(s, c₂) = (½, 30), (1, 10³), (3·10⁻⁵, 5.6·10⁸)`, and random K = 4 and K = 6.
- **Widths.** `V = y` or `0.9π`. On the first map also `V/π = 0.03, 0.1, 0.3, 0.6, 0.95`; on the third, `V/π = 0.1, 0.3`.
- **Resolution.** 360 offsets per run, each traced three times (at `Y − V`, `Y`, `Y + V`), with a trace cap of `10¹⁶`.

Results:
- **(M)** One descent per turn, in every run.
- **(T)** Holds to `≤ 7·10⁻³` relative accuracy, and to `≤ 7·10⁻⁵` on the moderate maps, except the one offset on the third map at `V = 0.3π`
  (see below).
- **Corollary B** 0 mismatches, except one offset on the third map at `V = 0.3π` (see below).
- **28.4** `W₁ = V` to within two grid steps whenever `O₂` is resolved (it is, with `W₂ > 0`, in all five maps at the §27 width), and `W₀ ≥ V`
  throughout.
- **(R_V)** Holds for the `V` of §27 in all five maps. In the zoom, the first map's rays at `Y_a + 10⁻¹⁴ … 10⁻²` land at `x* = 6·10⁻¹¹ … 4·10⁻⁷`,
  stay in `B₀`, and their partners land just above `f(0) = 181`. The remaining "good versus `X(Y + V) > f(0)`" mismatches come from landings above the
  trace cap, or within rounding of `f(0)`.
- **Good range on the first map.** `x* ∈ [0.34, 6.5]` at `V = 0.3π`; `[1.7·10⁻², 2.05]` at `0.6π`; `[2·10⁻⁶, 0.41]` at `0.87π`;
  `[7.8·10⁻⁵, 9.4·10⁻²]` at `0.95π`.
- **Inconclusive.** The third map at `V ≤ 0.3π`. No good offset is resolved there; any partner landing would lie beyond `f(3.13) ≈ 4·10¹⁶`, outside
  double precision. One offset there violates Lemma T numerically. That is a tracing error, since Lemma T has a three-line proof. (R_V) is not
  claimed there.

### 28.7 Where Problem 1 stands

- **Class level.** §§28.2–28.5 use only `f ∈ 𝒟` with (D4): `χ` univalent on ℍ, Λ simply connected, and `g : (a, ∞) → ℝ` a bijection. So for every such `f`
  with admissible `ℓ`, **existence and uniqueness reduce (HAND) to (R_V) for one `V ∈ (0, π)`**.
- **Certifiable.** K′'s hypotheses concern two rays (offsets `Y₀` and `Y₀ + V`) and their landings. This suits certified computation, for the
  three-exponential parameter boxes and for any single map.
- **Open: a proof of (R_V).** The combinatorics of 28.4 allow `O₂ = ∅` (then `W₀ + W₁ = 2π` and `W₁ ≤ V`), so a proof needs geometric input.
  The sufficient condition of 28.5 (the ray at the jump over `a` avoids `Σ = g(F₀)`) holds on every moderate map, but fails at the extreme map for small `V`.
- **Still owed from §26.** H1 compactness for every K, and Lemma R for `K = 4`.
- **Superseded.** Theorem K of §27, and the `(S)` column of `koenigs_arc_check.py`, are replaced by K′.

## 29. (R_V) as a statement about one curve (2026-12-14, added)

### 29.1 Setting

Notation of §28.
- **Coordinates.** Write `ζ = αℓ + β·2πi`, with `α, β` real. Then `β = Im(ζ/ℓ)/Im τ`, and β is f-invariant (`β∘f = β` on `B₀`).
  In Kneser's coordinate `u = ζ/ℓ`, β is the normalised height `Im u/Im τ`.
- **Offset.** The offset of a point is `off_V = Vα + 2πβ`.
- **Along a line.** On every line of width `V`, `dβ/dα = −V/2π`, so β strictly decreases outward.
- **Boundary.** `∂Λ = ∪_{n ≥ 0, j ∈ ℤ} (κ₀ + nℓ + 2πij)`, with `κ₀ = ζ(F₀) = ζ(Σ) + ℓ`. In these coordinates, finger `(n, j)` is `κ₀` shifted by
  `(α, β) ↦ (α + n, β + j)`.

### 29.2 Lemma E (exact envelope criterion; HAND)

For `θ ∈ ℝ` put `b(θ) = max{β(ζ) + j : ζ ∈ κ₀, off_V(ζ) + 2πj = θ}`. This is the highest point of the finger-0 family (all `2πi`-copies of `κ₀`) on the line at
offset `θ`; the maximum is attained.

**Lemma E.**
- (i) The line at offset `h` leaves Λ at the highest finger point on it. Its landing index is `argmax_{n ≥ 0} b(h − nV)`.
- (ii) `(R_V)` holds if and only if there is a `θ` with `b(θ) > b(θ + V)` and `b(θ) > b(θ + 2V)`.
- (iii) In that case, let `Z ∈ κ₀` be the point attaining `b(θ)`, at real `x_Z ∈ F₀`. The ray through `Z + ℓ` is good: it lands at `x* = f(x_Z)`, and its
  partner lands at `f²(x_Z)`.

*Proof.*
- (i) The initial segment of the line lies in Λ. The boundary points on the line are finger points, and β decreases outward, so the first one met is the
  highest. Finger `n` is the finger-0 family shifted by `nℓ`, which shifts offsets by `nV` and leaves β unchanged.
- (ii) (⇐) Put `h = θ + 2V`. Then finger 2 beats fingers 0 and 1, so the landing index is at least 2.
  (⇒) Suppose the landing at `h` has index `n ≥ 2`. Let `m ≥ 2` be the least index attaining `max_k b(h − kV)`. Then `θ = h − mV` works.
- (iii) The line through `Z + 2ℓ` has offset `θ + 2V`, and by (ii) it leaves Λ there, with index 2. Then use Lemma T and Corollary B of §28. ∎

So, for a given `V`, Problem 1 (existence and uniqueness, given admissible `ℓ`) is equivalent to an inequality about the single curve `κ₀ = log χ(F₀)`: its
`β`-envelope `b` must drop below some value at both `θ + V` and `θ + 2V`. Note that `b(θ + 2π) = b(θ) + 1`.

### 29.3 Corollary (the β-maximum; HAND)

Let `Z_M = ζ(x_M)` be a point of `κ₀` where β is largest (`β_M`), at offset `s_M`, and let `m₀ = min off_V` over `κ₀`.
- **(C_V)** If `s_M − m₀ < 2π − 2V`, then `θ = s_M` satisfies Lemma E. The good ray lands at `x* = f(x_M)`.
  - Copy 0 is lower at `s_M + kV`, since the maximum is unique.
  - Copies `j ≥ 1` do not reach those offsets.
  - Copies `j ≤ −1` have `β ≤ β_M − 1`.
- **(C′_V)** More generally it suffices that `E(s_M + kV − 2π) < β_M − 1` for `k = 1, 2`, where `E` is the upper β-envelope of `κ₀` alone.
- **Small V.** If `osc_{F₀} β < 1`, then `(C_V)` holds for every sufficiently small `V`, because `α` is bounded below on `κ₀`.

### 29.4 Numerics

Sources: `koenigs_beta_check.py` (`.out`), `koenigs_envelope_check.py` (`.out`). `κ₀` is sampled at 700 points, `x ∈ [−10⁶, −10⁻⁵]`.

**The β-maximum test.**

| map | `osc β` | `(C_V)` | the predicted ray |
|---|---|---|---|
| `s = ½, c₂ = 30` | `0.955` | holds for `V ≤ 0.3π` | good in every case (below) |
| random K = 4 | `0.965` | holds for every `V` tested | good in every case (below) |
| `c₂ = 10³` | `1.07` | fails for every `V` | not good |
| random K = 6 | `1.10` | fails for every `V` | not good |

Where (C_V) holds, the traced ray through `ζ(f(x_M))` lands at `f(x_M)` to 3–4 digits, satisfies `Γ ⊂ B₀`, and its partner lands at
`f²(x_M) > f(0)`. Where it fails, (R_V) still holds (§28) through other rays.

**Lemma E from samples.** Where the sampled criterion fires, the predicted ray is good in 4 of 5 cases. The fifth (K = 6, `V = 0.6π`, traced landing
`−2.08`) fails because the sample truncates the arms of `κ₀`: offsets reached only by far arm points read as `b = −∞`. For the same reason the sampled
criterion cannot see the good rays at `V ≈ y`.
- Mechanism seen in the `c₂ = 10³` map at `V = 0.93π`: the good `Z` sits near the bottom of the body of `κ₀` (offset `m₀ + 0.11`). Then `θ + V` and
  `θ + 2V` fall in the offset gap where only the far arms are present, and these have low β.

**Withdrawn.** On the extreme map `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`, `zeta_of` (`koenigs_arc_check.py`) alternates between two branches for
`x ∈ [−5.4·10³, −3·10³]`. The first inverse step is correct there (checked), so the slip comes later in the iteration. Its `κ₀`-based numbers (β-spread,
`u*`, envelope) are withdrawn. The traced rays, which use forward iteration only, are unaffected. The other four maps sample cleanly (no alternating jumps;
`max |Δζ| ≤ 0.13`).

### 29.5 What a proof of (R_V) now needs

By Lemma E, a statement about the shape of `κ₀ = log χ(Σ) + ℓ`, the image in Koenigs coordinates of the upper edge of `B₀`.
- **Easy case.** `osc β < 1` on `F₀` gives (R_V) at every small `V` (Corollary). It holds in 2 of the 4 reliable maps.
- **General case.** The data point to two inputs:
  - (a) the arms of `κ₀` descend monotonically to `β_∞` (NUM for exp: towers to `e^{−e^{2302}}`, §28.1);
  - (b) an offset gap longer than `V` in which only arms occur, placed so that `θ + V` and `θ + 2V` both fall in it.

  Neither is proved.

**Tools owed.**
- A reliable sampler of `κ₀`: fix the branch slip in `zeta_of`, and reach the far arms, for example in mpmath, or via `κ₀ = ζ(Σ) + ℓ` evaluated on interior
  points of `Σ`.
- With it, Lemma E can be checked, and its hypothesis certified, map by map.

## 30. Which width V: small V fails, V near π works (2026-12-14, added)

### 30.1 Small V (HAND)

Coordinates of §29. Let `A_j` be the leftmost `α` at which `κ₀` reaches height `β_M − j`, with `A_j = ∞` if it never does.

**Proposition.** If `A_j > α_M + 2` for every `j ≥ 1`, then `(R_V)` holds for every sufficiently small `V > 0`, with good ray `x* = f(x_M)`.

*Proof.* Apply Lemma E at `θ = off_V(Z_M)`. On the lines through `Z_M + kℓ` (`k = 1, 2`), β rises backwards with slope `V/2π`.
- Copy 0 stays below `β_M` there.
- Copy `j` would need a point at height `β_M − j + O(V)` with `α ≤ α_M + 2`. This is excluded for small `V`.
∎

The condition is sharp as `V → 0`. There the landing index at height `h` is the minimiser of `n + α*(h − nV/2π)`, where `α*` is the front (leftmost point) of
the finger-0 family at height `h`. An index `≥ 2` needs a drop of `α*` larger than 2 at some height. The `(C_V)` case (`β`-spread below 1) is
`A₁ = ∞`.

**Measured.** `A₁ − α_M = 1.448` (`c₂ = 10³`) and `1.419` (random K = 6), both below 2. The landing scan (`koenigs_smallV_check.out`) confirms the failure:
for `c₂ = 10³`, `(R_V)` fails at `V = 0.05π` and `0.1π` (`W₂ = 0`, no good ray), and holds at `0.3π`, `0.6π` and `0.93π`.
**So `(R_V)` is not true for every `V`.** The Koenigs-ray conjecture must read "for some `V ∈ (0, π)`", and small `V` is not a general route.

### 30.2 V near π (NUM, then a reduction)

`koenigs_nearpi_check.out`: `(R_V)` holds at `V = 0.97π` and `0.99π` in all five maps, the extreme one included. The measures follow
`W₀ ≈ W₁ ≈ V` and `W₂ ≈ 2π − 2V`: the good arc has width about `2(π − V)`, so it shrinks but persists.

**At `V = π` exactly (HAND).** `W₂ = 0`.
- Lines are invariant under `σ = 2ℓ − 2πi`, which maps finger `(n, j)` to `(n + 2, j − 1)` further along the same line.
- So a first hit at index `n ≥ 2` would have an earlier `σ⁻¹`-image at index `n − 2 ≥ 0`. Hence landing indices are `0` and `1` only.
- This matches `V < π` being needed.

**Reduction (HAND).** `O₀ ∩ {(B)} = O₁ − V` (Lemma T and Corollary B), so `|O₀ ∩ {(B)}| = W₁`. Hence the following are equivalent:
- `W₀ = V`;
- (N_V): every ray of width `V` that lands on `(−∞, a)` stays in `B₀`, i.e. never crosses `Σ = g(F₀)` first.

If (N_V) holds, then `W₀ = W₁ = V` and `W_{≥2} = 2π − 2V > 0`, which is `(R_V)`.
In the envelope form (Lemma E), (N_V) reads: whenever `b(θ) ≥ b(θ − nV)` for all `n ≥ 1`, also `b(θ) > b(θ + V)`. The term `b(θ + V)` is the ghost family
`κ₀ − ℓ`.

**Target.** (N_V) for `V` close to `π`: near `V = π`, a ray that lands on the negative axis never leaves `B₀` through its upper edge. It holds in all five maps at
`0.97π` and `0.99π` (`W₀ − V` within one grid step). It fails at small `V`, for example `c₂ = 10³` at `V = 0.1π`, where `W₀ = 5.97`.

**Proof idea, not yet carried out.** At `V = π` each line is `σ`-invariant, so its hits come in `σ`-orbits of fixed parity of `n`. (N_π) says that the earliest
representative with `n ≥ −1` is never odd while the earliest with `n ≥ 0` is even. A perturbation from `V = π` would then need (N_π) together with
semicontinuity of `W₀` in `V`.

## 31. The tip criterion (2026-12-14, added)

### 31.1 Proposition T

Notation of §29. For `0 < V < π`, let `Z_T = ζ(x_T)` be the point of `κ₀` where `off_V` is smallest: the *tip*, at offset `m₀`, assumed unique. Write
`β_T = β(Z_T)` and `β_M = max_{κ₀} β`.

**Proposition T (HAND).** Suppose
- (T₀) `β_T > β_M − 1`;
- (T₁) every point of `κ₀` at offset `m₀ + V` has `β < β_T`;
- (T₂) every point of `κ₀` at offset `m₀ + 2V` has `β < β_T`.

Then `(R_V)` holds, and the Koenigs ray through `ζ(f(x_T))` is good: it lands at `x* = f(x_T)`.

*Proof.* Lemma E at `θ = m₀`. Recall `b(θ) = max{β(ζ) + j : off_V(ζ) + 2πj = θ}`.
1. **`b(m₀) = β_T`, attained only at `Z_T`.**
   - `j ≥ 1` would need offset `< m₀`: impossible.
   - `j ≤ −1` gives at most `β_M − 1 < β_T`, by (T₀).
   - `j = 0`: only `Z_T` sits at offset `m₀`.
2. **`b(m₀ + V) < β_T`.**
   - `j ≥ 1` would need offset `m₀ + V − 2πj < m₀`: impossible.
   - `j = 0` is (T₁).
   - `j ≤ −1` is bounded as in step 1.
3. **`b(m₀ + 2V) < β_T`.**
   - `j = 1` would need offset `m₀ + 2V − 2π`, which is `< m₀` **exactly because `V < π`**. This is the only place `V < π` enters.
   - `j ≥ 2` is impossible as before.
   - `j = 0` is (T₂).
   - `j ≤ −1` is bounded as in step 1.

So `b(m₀) > b(m₀ + V)` and `b(m₀) > b(m₀ + 2V)`, and Lemma E(iii) gives the good ray. ∎

**Why `V` near `π`.** At `V = π` the line through `Z_T + 2ℓ` passes through `Z_T + 2πi`: the next sheet's tip, which comes earlier on the line. For any `V < π` it
misses it. At small `V`, (T₁) fails near the tip itself. The line is tangent to `κ₀` at `Z_T`, so on one side the curve rises in β and reaches offset `m₀ + V`
above `β_T`. That is the failure seen in §30.1.

### 31.2 Numerics

Source: `koenigs_tip_check.py` (`.out`). `κ₀` is sampled at `x ∈ [−10⁸, −10⁻⁸]` (1299 points); the four reliable maps sample cleanly.

| map | tip `x_T` (at `V = π`) | `β_T` | `β_M` | (T₀) | (T₁), (T₂) |
|---|---|---|---|---|---|
| `s = ½, c₂ = 30` | `−8.15` | `−0.830` | `−0.317` | holds | hold vacuously |
| `c₂ = 10³` | `−28.3` | `−0.919` | `−0.229` | holds | hold vacuously |
| random K = 6 | `−43.9` | `−0.968` | `−0.223` | holds | hold vacuously |
| random K = 4 | `−1.29` | `0.148` | `0.178` | holds | hold (β at those offsets ≤ `−0.048`, `−0.405`) |

"Vacuously": the sampled `κ₀` has no point at offset `m₀ + π` or `m₀ + 2π`, because its `off_π`-range is shorter than `π`.

**Traced rays.** At `V = 0.95π`, `0.97π` and `0.99π`, the ray through `ζ(f(x_T(V)))` is good in all four maps: `Γ ⊂ B₀`, and the partner lands beyond
`f(0)` (at `181`, `3.34·10⁵`, `1.35`, `9.6·10⁵` respectively). The landing matches `f(x_T)` up to the sampling of `x_T`.

**Where the tip sits.** On the `x → −∞` arm of `κ₀`, beyond the β-maximum, where the arm's slope is `dβ/dα = −V/2π`. It moves outward as `V` decreases
(`c₂ = 10³`: `x_T = −33`, `−49`, `−82` at `V/π = 0.99`, `0.97`, `0.95`). So `x* = f(x_T)` is tiny, which explains "good rays land just right of 0".

### 31.3 What is left for Problem 1 by hand

`(R_V)` for one `V` close to `π` follows from (T). In terms of the curve, at `V = π`, with `λ = α + 2β`:

- **(W)** The part of `κ₀` at or above the tip's height, `{β ≥ β_T}`, lies in the slanted strip `λ ∈ [λ_T, λ_T + 1)`.
  - In Kneser's coordinate `u = ζ/ℓ`, `λ` is the real-linear functional with `λ(1) = 1` and `λ(τ) = 2`. The strip is parallel to `2 − τ`.
  - (W) gives (T₁) and (T₂) at `V = π`, and by continuity for `V` just below `π`.
- **(T₀)** The tip lies less than one unit of β below the top.
- **Tail.** Beyond the tip, the `x → −∞` arm keeps descending in β. This is the arm-descent property (a) of §29.5. It makes the far tail harmless.

All three are statements about `χ` on `(−∞, a)` (equivalently on `Σ`), and none is proved. They hold in the four reliable maps. Until a better sampler
exists, the extreme map has no reliable `κ₀` data (§29.4); the rays traced there near `π` are good (§30.2).

**Correction (2026-12-14, §32).** Two statements in 31.3 are false as worded:
- (W) fails globally, because far copies of the body on the arms have `β ≥ β_T` at large `λ`.
- The "Tail" (arm descent) fails, because the far arms shadow translates `κ₀ + nℓ`.

Only offsets in `[m₀ + V, m₀ + 2π)` matter, and (T)_π is not universal: it fails on the extreme map. See §32.

## 32. The shape of κ₀: arms, pairing, and the limit V → π (2026-12-14, added)

Notation of §§28–31; `f = P(eᶻ)` as in the K-family, so `a = 0`.
- `E_V(φ) = max{β(ζ) : ζ ∈ κ₀, off_V(ζ) = φ}` is the upper envelope of copy 0 alone.
- `β* = sup_{κ₀} β`. The sup is over the whole curve, not only the body.
- `m₀ = min off_V`, attained at the tip `Z_T`.

### 32.1 A reliable sampler

`plan/kappa0_sampler.py`; mpmath, 34 digits.
- **Method.** `κ₀(x) = ℓ + ζ(g x)` for `x = −e^p`. `g` is evaluated by continuing the root of `P(U) = w` along the arc `|w|e^{iφ}`, `φ: 0 → arg w`. The closed upper half-plane holds no critical value of `P`, so the continuation is unambiguous.
- **Extremes.** For `|log|w|| > 25`, Newton on `log P(e^v) = log w`. This reaches `|p| ≤ 1.6·10¹⁵`.
- **Near `q`.** Newton for `f(z) = w`, then `ζ = nℓ + log(h + a₂h²)` at `|h| < 10⁻¹⁴`.
- **Sampling.** Adaptive in `p`, with steps `|Δα| + |Δβ| ≤ 0.04`; β is lifted continuously.

**Validation.**
- `g` agrees with the path-continued `FamP.g` to `≤ 2·10⁻¹⁵` at 40 random points per map.
- `κ₀` agrees with `zeta_of` to `≤ 3·10⁻⁵` where `zeta_of` is sound.
- `zeta_of` has two faults:
  - its fixed `10⁻⁷` offset is wrong for `|x| ≲ 10⁻⁴`;
  - on the extreme map at `x = −4·10³` it is off by `0.96` (the §29.4 slip, now confirmed).
- **Root selection must be by continuation.** The rule "smallest argument" picks a root of another component near the critical values: the random K = 4 map at `x = −0.5` gave `4.88 + 2.95i` instead of `−0.684 + πi`.

Six maps: `exp`, the three K = 3 maps, random K = 4 and random K = 6. Run: `kappa0_shape_run.py`, data in `kappa0_shape.npz`.

### 32.2 The arms (HAND)

**Lemma A1 (ends).** `α → +∞` at both ends of `κ₀`.

*Proof.*
1. Let `N = Ψ(D(0, r₀))`. Outside `N`, `|χ| ≥ r₀`, so `|χ(w)| ≥ r₀|μ|^{n(w) − 1}`, where `n(w)` is the entrance time of `w` into `N` under `g`.
2. For `|w|` large, `|g(w)| ≥ (1/K) log|w| − C`, because `P(U) ~ cU^K`. So `n(w) → ∞` as `|w| → ∞` in ℍ.
3. Both ends of `Σ = g(F₀)` go to `∞`. The left end is `−S + iπ` as `x → 0⁻`, since `U = e^{gx}` is the real root in `(−r_min, 0)`. The right end is `≈ (1/K) log(S/c) + iπ/K` as `x = −S → −∞`. ∎

**Lemma A2 (pairing: the channel at `a` closes).** As `S → ∞`,

  `κ₀(P(−e^{−S})) = κ₀(−S) + ℓ + O(1/S)`.

The far left arm (`x → 0⁻`) is the right arm (`x → −∞`) translated by `ℓ`, with the parameter changed from `S` to `log S`.

*Proof.*
1. **Reduction.** Put `x = P(−e^{−S}) = f(−S + iπ)`. Then `g x = −S + iπ ∈ Σ`, so `κ₀(x) = 2ℓ + ζ(v)` with `v = g(−S + iπ)`. Also `κ₀(−S) = ℓ + ζ(u)` with `u = g(−S) ∈ Σ`. So the defect is `ζ(v) − ζ(u)`.
2. **The two points are hyperbolically close.** `P(e^v) − P(e^u) = iπ`. Both points lie near `Im = π/K`, with `|e^u| ~ (S/c)^{1/K}`. So `|v − u| ≈ π/(KS)`, and the hyperbolic distance in ℍ is `d_ℍ(u, v) ≈ 1/S`.
3. **Lipschitz bound.** `ζ` is a conformal map of the universal cover of `ℍ ∖ {q}` onto the simply connected Λ. Koebe gives `|ζ′| ≤ 4 dist(ζ, ∂Λ) λ_{ℍ∖q}`, and `λ_{ℍ∖q} ≤ C λ_ℍ` away from `q`.
4. **Distance to the boundary.** `dist(ζ(u), ∂Λ) ≤ |ℓ|`, because `ζ(u) + ℓ = κ₀(−S) ∈ ∂Λ`.
5. **Conclusion.** Grönwall along the geodesic from `u` to `v` gives `|ζ(v) − ζ(u)| ≤ 4C|ℓ|/S · (1 + o(1))`. ∎

Equivalently, the cross-cut `ζ({a + e^{−S}e^{iφ}})` of the channel at `a` has length `O(1/S)`. "Both sides of 0 merge" (§28.1) is now proved.

**Numerics** (`d = κ₀(−e^{−S}) − κ₀(−S) − ℓ`):

| map | `S = 20` | `S = 100` | `S = 10⁴` | `S = 10⁸` |
|---|---|---|---|---|
| exp | `3.6·10⁻²` | `4.5·10⁻³` | `2.1·10⁻⁵` | `1.1·10⁻⁹` |
| `s = ½` | `7.5·10⁻²` | `9.7·10⁻³` | `3.3·10⁻⁵` | `1.0·10⁻⁹` |
| `c₂ = 10³` | `1.0·10⁻¹` | `1.1·10⁻²` | `6.3·10⁻⁵` | `2.0·10⁻⁹` |
| extreme | `1.3·10⁻¹` | `1.3·10⁻²` | `4.9·10⁻⁵` | `3.1·10⁻⁹` |
| K = 4 | `4.5·10⁻²` | `2.7·10⁻³` | `9.3·10⁻⁶` | `4.5·10⁻¹⁰` |
| K = 6 | `9.6·10⁻²` | `1.1·10⁻²` | `5.8·10⁻⁵` | `2.2·10⁻⁹` |

- In β the defect is negative in 41 of 42 entries (the exception is K = 4 at `S = 20`). The left arm lies just below the translated right arm.
- This is the bank order of the channel at `a`, which is HAND by orientation:
  - fingers are U-shaped curves opening east, with the right arm (`x → −∞`) as the lower branch and Λ outside;
  - `κ₀`'s `a⁻` arm is the lower bank of the channel at `a`;
  - `κ₁`'s `a⁺` arm, which is `κ₀`'s right arm `+ ℓ`, is the upper bank.

**Lemma A3 (far arms shadow translates; HAND, qualitative).** For `x = −S → −∞`,
- `κ₀(x) = 2ℓ + ζ(s + iε)`, with `s = Re g(g x) → +∞` and `ε ≈ π/(K f′(s)) → 0`;
- `ζ` is continuous up to `(a, ∞) ∖ P`;
- so, away from `P`, `κ₀(x) = κ₀(g^m s) + (m + 2)ℓ + o(1)` with `s ∈ F_m`.

Hence, as `s` sweeps `F_m` (`m ≥ 1` eventually), the right arm traverses a near-copy of `κ₀ + (m + 2)ℓ`. Between copies it passes through the channel at `f^m(a)`. Consequences:
- **Arm descent (§29.5(a), §31.3 Tail) is false.** The far arms come back near `β*` once per level.
- **The copies are harmless at small offsets.** *(False as stated: the copy carries a winding, see §34.1.)* They lie at offsets `≥ m₀ + 3V − o(1)`. For `V > 2π/3` they affect Lemma E only through `j ≤ −1`, i.e. through (T₀) with `β*` the sup over the whole curve.

### 32.3 The tip criterion is not universal

Tip conditions on the full curve (margins `β_T − max β` at `m₀ + V`; positive = holds):

| map | `(T₁)` margin at `V/π = 0.95, 0.99, 1` | `(T₀)` at `V = π` |
|---|---|---|
| exp | `+0.185, +0.180, +0.179` | `+0.966` |
| `s = ½` | `+0.135, +0.157, +0.163` | `+0.480` |
| `c₂ = 10³` | `+0.056, +0.087, +0.097` | `+0.312` |
| **extreme** (`ℓ = 3.073 + 3.148i`) | **`−0.822, −0.435, −0.349`** | `+0.172` |
| K = 4 | `+0.196, +0.198, +0.197` | `+0.970` |
| K = 6 | `+0.034, +0.068, +0.078` | `+0.257` |

(T₂) holds in every case.

**Why (T₁) fails on the extreme map.** Its tip lies far out on the right arm (`x_T = −e^{5.64}`). The curve from the β-maximum to the tip runs almost along the tangent line: `off_π − m₀ ≤ 0.002` already at `x = −e⁵`. The left arm stretch `x ∈ [−e^{−5}, −e^{−20}]` hovers at offset `m₀ + π ± 0.015`, with `β = 0.16 … 0.31 > β_T = −0.072`. By Lemma A2, that stretch is a lowered `ℓ`-translate of the body.

**Lemma E on the full curve** (exact; `θ`-grid `2π/1500`). The good set of `θ − m₀`:

| map | `0.9π` | `0.97π` | `0.99π` | `0.995π` | `0.998π` | `0.999π` |
|---|---|---|---|---|---|---|
| exp | `[0, 0.624]` | `[0, 0.184]` | `[0, 0.059]` | `[0, 0.029]` | `[0, 0.013]` | `[0, 0.004]` |
| `s = ½` | `[0, 0.624]` | `[0, 0.188]` | `[0, 0.059]` | `[0, 0.029]` | `[0, 0.008]` | `[0, 0.004]` |
| `c₂ = 10³` | `[0.075, 0.624]` | `[0, 0.188]` | `[0, 0.059]` | `[0, 0.029]` | `[0, 0.013]` | `[0, 0.004]` |
| **extreme** | `[0.331, 0.628]` | `[0.075, 0.188]` | `[0.034, 0.059]` | `[0.025, 0.029]` | **none** | **none** |
| K = 4 | `[0, 0.628]` | `[0, 0.184]` | `[0, 0.063]` | `[0, 0.029]` | `[0, 0.013]` | `[0, 0.004]` |
| K = 6 | `[0.121, 0.624]` | `[0, 0.188]` | `[0, 0.059]` | `[0, 0.029]` | `[0, 0.008]` | `[0, 0.004]` |

- **Upper end.** It is `2π − 2V` in every case (`0.628, 0.188, 0.063, 0.031, 0.013, 0.006`): the `j = 1` copy of the tip enters at `θ + 2V − 2π = m₀`. So `W₂ = 2π − 2V − δ_V`, and the measured `δ_V` is 0 unless (T₁) fails at that `V`.
- **Traced rays, extreme map** (`koenigs_landing_check.landing`, 331 offsets around the predicted ray, forward iteration only, independent of the sampler):
  - good rays at `[0.075, 0.188]` (`0.97π`), `[0.032, 0.062]` (`0.99π`) and `[0.023, 0.031]` (`0.995π`);
  - **none** at `0.998π` or `0.999π`.

  This matches Lemma E to the grid. The landings are `x* ≈ f(x_T) ~ 10⁻²⁰⁰ … 10⁻¹⁵⁷`.
- **Caveat.** For `V ≤ 0.85π` and the K = 3 maps, the sample covers offsets only up to `m₀ + 2 … 4.8`. There the windows that end at the coverage limit are truncation artefacts (§29.4). Example: `c₂ = 10³` at `0.05π` and `0.1π` reads "holds", while traced rays show that it fails (§30.1).

### 32.4 Proposition L: the limit `V → π` (HAND)

Assume general position at `V = π`:
- (G1) the tip is unique, and `κ₀` is not tangent to the line `off_π = m₀ + π` at its top point `Z*` there;
- (G2) apart from the tip, every upward jump of `E_π` on `(m₀, m₀ + 2π]` is `< 1`, and `osc E_π < 2` on `[m₀, m₀ + 4π]`.

Write (T)_π for (T₀), (T₁) and (T₂) at `V = π`, with strict inequalities and `β*` in (T₀).

**Proposition L.**
- (a) If (T)_π holds, then `(R_V)` holds for every `V ∈ (π − ε₀, π)`.
- (b) If `β(Z*) > max(β_T, β* − 1)` (strict failure of (T₁) at `π`), then `(R_V)` fails for every `V ∈ (π − ε₀, π)`.

*Proof.*
1. **(a).** `m₀(V)` and the tip move continuously (G1), and `off_V → ∞` on both arms (Lemma A1, with β bounded on compacts). The `κ₀`-points at offsets `m₀(V) + V` and `m₀(V) + 2V` converge to those at `m₀ + π` and `m₀ + 2π`. So (T₀), (T₁) and (T₂) hold at `V` near `π`, and Proposition T applies.
2. **(b), the window.** Let `ε = π − V`. For `θ ∈ [m₀, m₀ + 2ε)`, `b(θ) ≤ max(sup{β : off_V ≤ m₀ + 2ε}, β* − 1) → max(β_T, β* − 1)` as `ε → 0`, while `b(θ + V) ≥ β(Z*) − o(1)` by (G1). So Lemma E fails.
3. **(b), outside the window.** For `θ ∈ [m₀ + 2ε, m₀ + 2π)`, `b(θ + 2V) ≥ E(θ − 2ε) + 1`, from the `j = 1` copy at offset `θ − 2ε ≥ m₀`. Since `b(θ) = max_{j ≤ 0}(E(θ + 2π|j|) − |j|)`, Lemma E would need an upward jump `> 1` of `E` within `2ε`, or a rise `> 2` over `2π`. (G2) excludes both. ∎

So the near-`π` route works **exactly** when (T)_π holds:
- it holds in five of the six maps (exp included);
- it fails on the extreme map. There, traced rays find good rays at `V/π = 0.9, 0.97, 0.99, 0.995` (§28.6 and 32.3) and none at `0.998` or `0.999`. The good widths reach up to between `0.995π` and `0.998π`; the lower end is unresolved (§28.6: `V ≤ 0.3π` inconclusive).

The "V close to π" target of §§30–31 is therefore withdrawn as a class statement. The conjecture stays "for some `V ∈ (0, π)`".

### 32.5 Where the shape question stands

- **HAND.**
  - Lemma A1 (ends), Lemma A2 (pairing; the channel at `a` closes like `O(1/S)`), Lemma A3 (far copies, qualitative), Proposition L.
  - The reduction of Lemma E on the window to copy 0: for `θ ∈ [m₀, m₀ + 2π − 2V)`, `(R_V)` at `θ` ⟺ `E(θ) > max(E(θ + V), E(θ + 2V))`, and `E(θ) > b`'s `j ≤ −1` terms (`≤ β* − 1`).
- **Mechanism, as the data show it.**
  - The competitor at offset `θ + V` is the left arm, which by A2 is the right part of `κ₀` translated by `ℓ` and lowered.
  - So `E(θ) > E(θ + V)` is decided at bounded `|log|x||` when the top point at offset `θ` is the body, and by the `O(1/S)` defect when it lies far out on the right arm.
  - The extreme map is the second case at the tip, and the first case just above it. That gives `δ_V > 0`.
- **Open.**
  - A hand proof that some `θ ∈ [m₀, m₀ + 2π − 2V)` has its top point on the body, above the lowered translate. Equivalently `W₂ > 0` for one `V`.
  - The class-level obstruction is a pair of competing curves (body versus `ℓ`-translated arm), not one curve. A quantitative A2 (the sign and size of `dβ`) is the next ingredient.
  - Per map, Lemma E on the sampler output is a finite check. It needs an enclosure of the far arms (A3) for offsets in `[m₀ + 2, m₀ + 2π]` on the K = 3 maps.

## 33. Scans over the K-family (2026-12-14): (T)_π against y, then Lemma E below π

Both scans are numerical (NUM). Nothing in this section is a proof.

### 33.1 (T)_π is not implied by `y < π`

`tpi_scan.py` (output in `tpi_scan.out` / `.npy`; summary from `tpi_scan_analyse.py`) covers 723 maps `f = P(eᶻ)`:
- 400 K = 3 maps with `s ∈ [10⁻⁵, 1]`, `c₂ ∈ [1, 10¹⁰]`;
- 120 maps from the §17 window, `s ∈ [10⁻⁶, 10^{−3.5}]`, `c₂ ∈ [10⁷, 10¹¹]`;
- 200 random maps with K = 4…8;
- the three reference maps of §32.

The sampler settings are `tol 0.04`, `r ∈ [−45, 45]`, with a band of 0.03 against missed tangencies.

| `y/π` | maps | (T)_π holds |
|---|---|---|
| `< 0.8` | 104 | 104 |
| `0.8–0.9` | 152 | 152 |
| `0.9–0.95` | 136 | 104 |
| `0.95–0.98` | 201 | 24 |
| `0.98–1` | 94 | 0 |
| `≥ 1` | 30 | 0 |

- Every failure is a failure of (T₁). (T₀) never fails. (T₂) is mostly untested, because the arms seldom reach `m₀ + 2π`.
- 40 maps from the window have `y < π` (`y/π` from 0.938 to 0.998) and fail (T)_π. So the claim "(T)_π ⇒ ∃!, hence Problem 1 whenever `y < π`" is **false as a reduction**.
- **The tip decides, not `y`.** (T)_π holds iff the tip lies at `x_T > −e^{p*}` with `p* ≈ 3.95`, i.e. `|x_T| ≲ 52`. The rule is the same in every family K = 3…8. It misclassifies 4 maps, all at the sampler's resolution in `p` (0.087). A split on `y` misclassifies 51. This is the mechanism of §32.3 (the tip far out on the right arm), now across the class. The reason for a universal `p*` is unknown.

### 33.2 (R_V) for some `V < π` on every map where (T)_π fails

`lemmaE_fine.py` (output in `lemmaE_fine.out` / `.npy`; summary from `lemmaE_fine_analyse.py`) checks the 332 failures plus the 3 reference maps.

Sampling:
- the §32 sampler, with `tol 0.03` and `r ∈ [−55, 55]`;
- the arms are extended by single evaluations at `p = ±10^k`, `k ≤ 4000`, refined adaptively in `log k`;
- Lemma E is tested on `θ ∈ [m₀, m₀ + 2π)` with 2000 points, at `V/π ∈ {0.5, 0.7, 0.8, 0.9, 0.95, 0.97, 0.99, 0.995}`.

There are three readings:
- **plain.** Sampled crossings only; this is the §32 method. It reproduces the traced rays on the extreme map: `[0.330, 0.628]` at 0.9π, `[0.075, 0.188]` at 0.97π, `[0.035, 0.060]` at 0.99π, `[0.025, 0.028]` at 0.995π.
- **model.** `b(θ)` is a lower bound from crossings. `b(θ+V)` and `b(θ+2V)` are upper bounds that also count sample points within 0.03 of the level.
  - Beyond the arms' reach (`cover`), copy `j = 0` is taken at the arm's tail β, plus 0.02.
  - Levels with `j ≤ −1` are taken at `bM + j`.
  - This relies on Lemma A3: the copies `κ₀ + (m+2)ℓ` lie at offsets `≥ m₀ + 3V > m₀ + 2π` once `V > 2π/3`. So the model reading is used only for `V ≥ 0.7π`.
- **strict.** The bound `bM + j` is used at every level beyond `cover`. Offsets grow only like `log log log |x|`, so `cover` stays at about `m₀ + 4…6 < m₀ + 2π` even at `|p| = 10⁴⁰⁰⁰`. Strict therefore holds on 1 map out of 335 and says nothing.

Results:

| `V/π` | 0.7 | 0.8 | 0.9 | 0.95 | 0.97 | 0.99 | 0.995 |
|---|---|---|---|---|---|---|---|
| model holds | 330 | **335** | **335** | **335** | 333 | 230 | 2 |
| plain holds | 335 | 335 | 335 | 335 | 335 | 325 | 291 |

- **Every map has (R_V) at `V = 0.8π`, `0.9π` and `0.95π` under the model reading.**
- At `0.9π` the windows have width ≥ 0.144 in `θ − m₀` (median 0.23). That is 50 times the grid step and about 5 times the band.
- Near π the windows shrink as §32.4 predicts. The upper end of the range of good `V` lies between `0.97π` and `0.995π`.
- The maps where (T)_π holds have (R_V) near π by Proposition L(a). So **all 723 maps of the scan have (R_V) for some `V < π`**, and `V = 0.9π` works for each of the 335 maps tested here.

Caveats:
- 29 maps have unresolved spikes on the far arms. These are sharp excursions at `|p| ≈ 10^{230…240}` on s = ½, consistent with an A3 channel passage, and refinement in `log k` cannot resolve them to `10⁻⁷`. Their windows at 0.9π (0.13–0.6) are as wide as the others, but crossings inside the spikes are not seen.
- The model reading assumes the unsampled arm, between `cover` and the first copy, keeps its tail β. That is A3 read quantitatively, which is not proved.
- **Superseded (§34.1).** A3's "copies at `≥ m₀ + 3V`" is wrong: the far arm carries the copy `κ₀ + 3ℓ − 2πi` at offsets `≥ m₀ + 3V − 2π`. So the model counts above count as the plain reading only, until the certificate of §34.6 is run.

### 33.3 Consequences

- Route 1 has to be stated with (R_V), not (T)_π: "Problem 1 holds for every map with (R_V) for some `V < π`", which is Theorem K′ plus Lemma E as they stand. The scan supports the Koenigs-ray conjecture across the K-family. On these maps it does **not** support any condition stated in terms of `y` or of the tip alone.
- A uniform `V` looks plausible. `V = 0.9π` works for all 335 maps tested here. Whether it also works for the 390 maps where (T)_π holds was not tested at `0.9π`; Proposition L gives those only `V` near π.
- What would make 33.2 a proof for a given map: an enclosure of the far arms (A3, quantitative) over offsets `[cover, m₀ + 2π]`, the same item as in §32.5.

## 34. A3 made quantitative: an enclosure of the far arms (2026-12-14, added)

Goal: replace the assumption in §33.2 ("beyond the sampled reach the arm keeps its tail β") by a theorem. The theorem should say where every unsampled point of `κ₀` lies, with an explicit error.

**Class.** `f = P(eᶻ)` with `P(u) = ∫₀ᵘ ∏(1 + τ/r_i) dτ`, `r_i > 0`, and `a = inf f = P(0) = 0`. As in §28: `F₀ = (−∞, a)`, `F_m = (f^{m−1}(a), f^m(a))`, `P = {fⁿ(a)}`, `κ₀ = ζ(F₀)`.

Notation:
- `C₀ = {P(−r_i)} ∩ F₀` is the set of critical values on `F₀`; it is finite and may be empty (it is empty for `exp`).
- For `t ∈ F₀ ∖ C₀`, the *Koebe radius* is `r₀(t) = min{a − t, dist(t, C₀), |t − q|}`.
- `σ₁ = Σ 1/r_i` and `ν₀ = log(3/2)/σ₁`, with `ν₀ = ∞` for `exp`.
- `ε(ρ) = 4|ℓ| ρ/(1 − ρ)²` for `0 ≤ ρ < 1`.
- Statements about `ζ` hold modulo `2πiℤ`. This is harmless: `b(θ)` of Lemma E runs over all `2πi`-copies, so winding never matters.

### 34.1 Correction to Lemma A3 of §32.2

A3 said that the far right arm shadows `κ₀ + (m + 2)ℓ` with `m ≥ 1` eventually, so that the copies lie at offsets `≥ m₀ + 3V`. Both parts are wrong as stated.

- **The index.** `s = Re g(g x)` may lie in `F₀`. For example, on the extreme map at `p = 10⁶`, `g(g x) = −5.36 + 1.1·10⁻⁶ i`. So the copy `κ₀ + 2ℓ` (`m = 0`) occurs, partly.
- **The winding.** On the lifted curve the copy is `κ₀ + (m + 2)ℓ − 2πi w` with `w ≥ 0`. Measured from the lifted samples at the sampler's end (`p = 1.59·10¹⁵`):

| map | `m` at the end | `Δα` | `Δβ` | copy |
|---|---|---|---|---|
| exp | 4 | 5.996 | −0.998 | `κ₀ + 6ℓ − 2πi` |
| extreme | 1 | 3.001 | −1.001 | `κ₀ + 3ℓ − 2πi` |
| `s = ½` | 1 | 3.008 | −1.002 | `κ₀ + 3ℓ − 2πi` |

  The pointwise defect `|κ₀(x) − κ₀(t) − (m + 2)ℓ|` (mod `2πi`) is `3·10⁻⁷` at `p = 10⁶` and `2·10⁻¹⁶` at `p = 10¹⁵`.
- **Consequence.** The copy `(3, −1)` sits at offsets `≥ m₀ + 3V − 2π`. At `V = 0.9π` that is `m₀ + 2.2`, inside the Lemma E range `[m₀, m₀ + 2π)`.
  - The claim "the copies are harmless at small offsets" (§32.2) is therefore false.
  - The premise of the §33.2 *model* reading fails with it. That reading took the tail β for copy `j = 0` beyond `cover`, but there the curve carries the copy's body, with `β` up to `β* − 1`.
  - On the extreme map this happens to be harmless: the tail bound is `−0.223` and `β* − 1 = −0.244`. In general it is unjustified.
  - **§33.2's "model" counts are hereby downgraded to the plain reading** until the certificate of 34.6 is run.

### 34.2 Three Koebe lemmas (HAND)

Koebe's theorems for a univalent map `φ` on a disk `D(z₀, r)` are used in this form:
- (1/4) `φ(D) ⊃ D(φ(z₀), r|φ′(z₀)|/4)`;
- (growth) `|φ(z) − φ(z₀)| ≤ r|φ′(z₀)| ρ/(1 − ρ)²` for `|z − z₀| = ρr`.

**Lemma Q (boundary Koebe on `F₀`).** Let `t ∈ F₀ ∖ C₀`, `w ∈ ℍ`, and `|w − t| ≤ ρ r₀(t)` with `ρ < 1`. Then `|ζ(w) − κ₀(t)| ≤ ε(ρ)`.

*Proof.*
1. **`g` continues across `F₀`.** Let `D = D(t, r₀(t))`. Then `D ⊂ ℂ ∖ [a, ∞)` and `D` contains no critical value of `f`. So the branch `g` (from `D ∩ ℍ`) continues to a univalent map `g̃` on `D`, an inverse branch of `f`.
2. **`g̃(D)` stays in ℍ.** Write `g̃ = log U`, where `P(U(w)) = w`. For `w ∉ [0, ∞)`, `U(w) ∉ [0, ∞)`, because `P` maps `[0, ∞)` onto `[0, ∞)`. So the branch of `log` with `Im ∈ (0, 2π)` is continuous along the continuation. Hence `g̃(D) ⊂ {0 < Im z < 2π} ⊂ ℍ`.
3. **`g̃(D)` misses `q`.** `g̃(w) = q` would force `w = f(q) = q ∉ D`.
4. **The map `ζ̂ = ζ∘g̃ + ℓ`.** `g̃(D)` is a simply connected subset of `ℍ ∖ {q}`, so `ζ` has a univalent branch on it. Hence `ζ̂` is univalent on `D`, with `ζ̂(D) ⊂ Λ + ℓ`.
5. **Values of `ζ̂`.** On `D ∩ ℍ`, `ζ̂(w) = ζ(g w) + ℓ = ζ(w)`. At the real point, `ζ̂(t) = κ₀(t)`.
6. **Distance to the boundary.** `κ₀(t) ∈ ∂Λ`, so `κ₀(t) + ℓ ∈ ∂(Λ + ℓ)`. Hence `dist(κ₀(t), ∂(Λ + ℓ)) ≤ |ℓ|`.
7. **Conclusion.** Koebe 1/4 gives `r₀(t)|ζ̂′(t)| ≤ 4|ℓ|`. The growth theorem then gives the claim. ∎

**Lemma Q′ (at a critical value).** Let `c ∈ C₀`, `ϱ_c² = min{a − c, dist(c, C₀ ∖ {c}), |c − q|}`, and `Φ(τ) = ζ̂(c + τ²)`, which is univalent on `|τ| < ϱ_c`.
- `τ ↦ g̃(c + τ²)` unfolds the square-root branch point. It is univalent on the τ-disk, with values in `{0 < Im < 2π} ∖ {q}` as in step 2.
- So for `t ∈ F₀`, `w ∈ ℍ` near `c`, with the matching square roots `τ_t`, `τ_w`:
  `|ζ(w) − κ₀(t)| ≤ ε(|τ_w − τ_t| / (ϱ_c − |τ_t|))`, with `|τ_w − τ_t| ≤ min(|w − t|^{1/2}, |w − t|/|τ_t|)`.
- Off `C₀`, Lemma Q applies with `r₀(t) ≥ dist(t, C₀)`. Together these bound the error near a corner by `≤ ε(2|w − t|^{1/2}/ϱ_c)`.

**Lemma G (`g` near `(a, ∞)`).** `g` is univalent on `ℂ ∖ (−∞, a]`: it is the inverse of `f` on `B₀ ∪ ℝ ∪ B̄₀`, by reflection. So for `s > a` and `|w − s| ≤ ρ(s − a)`:
`|g(w) − g(s)| ≤ g′(s)|w − s|/(1 − ρ)²`.

**Lemma N (`g` near `a`).** For `w ∈ ℍ` with `|w − a| < ν₀/2`: `Re g(w) ≤ log(2|w − a|)` and `0 < Im g(w) ≤ π`.

*Proof.*
1. On `|U| ≤ ν₀`: `|P′(U) − 1| ≤ e^{|U|σ₁} − 1 ≤ 1/2`. So `P` is univalent there (Noshiro–Warschawski), `|P(U)| ≥ |U|/2`, and `P(D(0, ν₀)) ⊃ D(0, ν₀/2)`.
2. The preimage of `ℍ ∩ D(0, ν₀/2)` in `D(0, ν₀)` is connected and abuts `(0, ν₀)`, so it is the `U₀`-branch. Hence `|U| ≤ 2|w − a|`.
3. `Im g ≤ arg w ≤ π` is §16 Lemma A3. Its maximum-principle proof needs only `U₀ ⊂ ℍ_u`, which holds for the class: `U₀` is connected, contains no real point, and abuts `(0, ∞)`. ∎

**Corollary A2-Q (quantitative pairing).** For `S` with `e^{−S} < min r_i` and `r₀(−S) > π`:
`|κ₀(P(−e^{−S})) − κ₀(−S) − ℓ| ≤ ε(π/r₀(−S))`, and `r₀(−S) = S − O(1)`.

*Proof.* `g(P(−e^{−S})) = −S + iπ ∈ Σ`, because `U = −e^{−S}` is the `U₀`-root. So the left side is `|ζ(−S + iπ) − κ₀(−S)|`. Apply Lemma Q with `|w − t| = π`. ∎

- The constant is `4π|ℓ|`. On the extreme map at `S = 100` the bound is `0.59` against an observed `0.013`; at `S = 10⁴` it is `5.5·10⁻³` against `4.9·10⁻⁵`. It is valid but pessimistic by a factor of 50–100.
- This replaces the hyperbolic-metric proof of §32.2 A2 by one with explicit constants.

### 34.3 The shadow chain (HAND)

**Proposition S.** Let `u ∈ ℍ` with `R = Re u > a` and `e₀ = Im u ≤ π`.
- Let `s₀ = R` and `s_{k+1} = g(s_k)`. Since `f(x) > x` on ℝ, there is a unique `m ≥ 1` with `s_0, …, s_{m−1} > a` and `t = s_m ∈ F₀`. Then `R ∈ F_m`.
- Put `e_{k+1} = g′(s_k) e_k (1 − e_k/(s_k − a))⁻²`, as long as `e_k < s_k − a`. Then `|g^k(u) − s_k| ≤ e_k` for `k ≤ m`, by induction on Lemma G.

There are three ways to locate `ζ(u)`:
- **(chain)** If `t ∉ C₀` and `ρ = e_m/r₀(t) < 1`, then `ζ(u) ∈ κ₀(t) + mℓ + D(0, ε(ρ))`. This is Lemma Q at `w = g^m(u)`, using `ζ(u) = ζ(g^m u) + mℓ`.
- **(end of a copy)** Suppose `δ := (a − t) + e_m < ν₀/2`. Let `w′ = g^{m+1}(u)` and `t′ = Re w′`. By Lemma N, `t′ ≤ log 2δ` and `|w′ − t′| ≤ π`. If `r₀(t′) > π`, then
  `ζ(u) ∈ κ₀(t′) + (m + 1)ℓ + D(0, ε(π/r₀(t′)))`, with `t′ ≤ log 2δ`.
- **(start of a copy)** Suppose `δ := (s_{m−1} − a) + e_{m−1} < ν₀/2`. Then the same statement holds with `g^m(u)`, index `m`, and `t′ ≤ log 2δ`.

In words, `ζ(u)` is close to a point of the copy `κ₀ + mℓ`. In the passage regimes that point lies far out on the copy's right arm (`t′ ≪ 0`). The passage between two copies is the channel cross-cut of A2-Q, and its length is `O(1/|log δ|)`.

**Real-variable facts used below (HAND).**
- **(F1) `f′ ≥ f` on ℝ.** `f′(y) = U P′(U) ≥ P(U)` with `U = e^y`, because `P′` is non-decreasing on `[0, ∞)`.
- **(F2) `f` is increasing and convex.** Hence every `f^k` is increasing and convex, and `(f^k)′` is increasing.
- **(F3)** `(g^m)′(R) = 1/(f^m)′(t)`, and `(f^m)′(t) ≥ f′(t) · f′(f^{m−1}t) ≥ f′(t) R` for `m ≥ 2`, using (F1) at `f^{m−1}t = g(R)`. For `m = 1`, `(f)′(t) ≥ R` directly.
- **(F4)** Hence `e_m ≤ π e^{3Σ_k ρ_k}/(f′(t) R)`, where `ρ_k = e_k/(s_k − a)` and `(1 − ρ)⁻² ≤ e^{3ρ}` for `ρ ≤ 1/3`.
- **(F5) Monotonicity inside a copy.** On `F_m`, `t(R) = g^m(R)` increases with `R`. So `(g^m)′(R)` decreases, and every `ρ_k` decreases because `s_k − a` increases. The chain bound is therefore largest at the start of the copy, apart from the factor `1/r₀(t)`.

### 34.4 Theorem A3-Q (uniform enclosure of a far half-strip; HAND)

Let `R₁ > a`, with `R₁ ∈ F_{m₁}`, and let `t₁ = g^{m₁}(R₁)`. Put `H(R₁) = {u ∈ ℍ : Re u ≥ R₁, Im u ≤ π}`. Then every `u ∈ H(R₁)` satisfies

  `ζ(u) ∈ (κ₀([t₁, a)) + m₁ℓ) ∪ ⋃_{n > m₁} (κ₀ + nℓ)` + `2πiℤ` + `D(0, η)`,

with `η = max(η_A, η_B, η_C)`. The three terms are:
- **(A) chain on the rest of the first copy.** `η_A = ε(ρ_A)` with `ρ_A = π e^{3Σρ_k(R₁)} / (f′(t₁) R₁ · δ_A)`. Here `δ_A > 0` is free, and `t ∈ [t₁, a − δ_A]` is kept at distance `≥ δ_A` from `C₀`.
- **(B) every passage after `R₁`.** `η_B = ε(π/(log(1/(2δ_B)) − c₀))`, where `δ_B = δ_A + π/(f′(a − δ_A) · f^{m₁}(a − δ_A))` and `c₀` absorbs `max|C₀|` and `|q|`.
  - The first passage is at the next point of `P` after `R₁`, namely `f^{m₁}(a)`, and it dominates: later ones are sharper, since `log f^{n}(a)` grows tower-fast.
  - To leading order, `η_B ≈ 8π|ℓ|/log f^{m₁}(a)` when `δ_A` is chosen `≈ (f^{m₁}(a))^{−1/2}`.
- **(C) corners.** `η_C = ε(2 e_max^{1/2}/min ϱ_c)`, from Lemma Q′, where `e_max` is the largest chain error in a `C₀`-neighbourhood.

*Proof.* Fix `u ∈ H(R₁)` with `R = Re u ∈ F_m`, `m ≥ m₁`.
1. **The first copy (`m = m₁`).** `t(R) ≥ t₁` by (F5).
   - For `t ≤ a − δ_A` away from `C₀`: (chain) applies, and `ρ ≤ ρ_A` by (F4) and (F5).
   - Near `C₀`: Lemma Q′ applies.
   - For `t > a − δ_A`: (end of a copy) applies. `e_m ≤ π/(f′(t) R)` by (F4), with `t ≥ a − δ_A` and `R = f^{m₁}(t) ≥ f^{m₁}(a − δ_A)`. So `δ ≤ δ_B`, and the point lies near `κ₀(t′) + (m₁ + 1)ℓ`, a point of the next copy.
2. **Later copies (`m > m₁`).** `R ≥ f^{m−1}(a) ≥ f^{m₁}(a)`. Split at `t_c` with `f′(t_c) = R^{−1/2}`.
   - For `t ≥ t_c`: chain, with `ρ ≤ π R^{−1/2}/r₀(t)`.
   - For `t < t_c`: (start of a copy), with `δ ≤ f(t) + e ≤ f′(t) + π/R ≤ 2R^{−1/2}` by (F1).
   - Both bounds are `≤ η_B`, since `R ≥ f^{m₁}(a)`.
3. **The disk around the passage.** In every passage the comparison point `κ₀(t′)` lies on the copy, so the enclosure is again a disk around a copy point. ∎

**Corollary (both far arms).** Let the sample cover `x = −e^p` for `|p| ≤ p₁`. Then:
- **Right arm.** For `p > p₁`, `κ₀(x) = ℓ + ζ(u)` with `u = g(x) ∈ H(R_r)`, where `R_r = log P⁻¹(e^{p₁})`. The bound uses `S ≤ |P(U)| ≤ P(|U|)`, valid because `P` has positive coefficients, together with `Im g ≤ π`.
  The unsampled right arm therefore lies within `η` of the copies `n ≥ m₁ + 1`, the first one restricted to `t ≥ t₁`.
- **Left arm.** For `p < −p₁`, A2-Q gives `κ₀(x) = κ₀(−S′) + ℓ ± ε(π/r₀(−S′))`, with `S′ = −log|U₁| ≥ |p| − log 2` by Lemma N. So the unsampled left arm is the right arm beyond `p ≈ log p₁`, translated by `ℓ`:
  - the stretch `[log p₁ − 1, p₁]` of the right arm is sampled, and its translate is finger family `n = 1` restricted to that stretch;
  - beyond `p₁` the right arm is enclosed as above, so its translate lies in the copies `n ≥ m₁ + 2`.

**Size of η at the sampler's end** (`p₁ = 1.59·10¹⁵`; estimates from the quantities in 34.1, to be certified in 34.6):
- **exp.** `m₁ = 5` and the next point of `P` is `e^{3.8·10⁶}`, so `η_B ≈ 8π·1.37/3.8·10⁶ ≈ 9·10⁻⁶`. `η_A ≈ 10⁻¹⁵`.
- **extreme.** `m₁ = 2` and the next point of `P` is `f²(a)`, with `log ≈ 9·10¹²`, so `η_B ≈ 10⁻¹¹`. `η_A ≈ 10⁻¹⁶`. This matches the measured `2·10⁻¹⁶` at the end.
- **General map.** `η_B` is small exactly when the next point of `P` after `R₁` is not close to `R₁` on a logarithmic scale. If it is close, push `p₁` through that passage, as the extension to `|p| = 10⁴⁰⁰⁰` does. After that the next point of `P` is at least `e^{R₁}`.

### 34.5 What this replaces, and what it does not

- **Replaced.** The tail-β assumption of §33.2. No assumption about the unsampled arms remains: they are enclosed, to within `η`, by translated copies of `κ₀`. Only the first copy is partial (`t ≥ t₁`), and the left arm is the `ℓ`-translate of the right arm.
- **Consequence for Lemma E.** `b` satisfies the closed inequality

  `b(L) ≤ max{ b_S(L), b_{RA[log p₁−1, p₁]}(L − V), b_{κ₀[t ≥ t₁]}(L − (m₁+1)V), sup_{n ≥ m₁+2} b(L − nV) } + (band η)`,

  where `b_S` is `b` of the sampled curve and `b_X` is `b` of the part `X`.
  - Its least solution `B̄` is a computable upper bound for `b`.
  - The recursion terminates: `b(L − 2π) = b(L) − 1`, and each step shifts by `nV ≥ 2V`, so `β` drops by about `nV/2π` per step.
- **Not replaced.**
  - The sampled part is still evaluated in floating point (34 digits). It is not interval arithmetic.
  - Crossings of the sampled curve are found up to the sampler's step, with the 0.03 band. A rigorous version needs a Lipschitz bound for `κ₀` in `p` on the sampled range, which Lemma Q also provides (`|ζ′| ≤ 4|ℓ|/r`).
- **The `n = 1` term is the A2 competitor of §32.** If `B0(θ)` is attained on the far right arm (`p ≥ log p₁`), the certificate needs the bank-order sign `dβ < 0`, which is open as a quantitative statement. On every window found so far, `B0` is attained on the body.

### 34.6 Next step

1. Implement `B̄`: value iteration on a θ-grid, with the copy structure read off the sample: `m₁` and `t₁` from the right arm's end, and `p₁`.
2. Re-run Lemma E with `B0` taken from sampled crossings and `B1`, `B2` taken from `B̄`.
3. Do this first on the three reference maps, to settle whether the §33.2 counts survive under a proved enclosure.
