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
