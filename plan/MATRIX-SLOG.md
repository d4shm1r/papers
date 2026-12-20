# The matrix slog converges to Kneser's: reduction to one a priori bound (2026-11-22)

**The question.** Write `a_N(x) = Σ_{k=1}^{N} s_k^{(N)} x^k`, defined by
`Σ_{k=1}^{N} s_k (kⁿ/n! − [k = n]) = [n = 0]` for `n = 0, …, N−1`.
This is the Walker–Robbins "intuitive" slog: `a_N = slog_N + 1`. Does `a_N` converge, and to Kneser's `a = slog + 1`?

**Scripts.** `plan/matrix_slog.py` (python-flint/Arb) and `plan/kneser_series.py`. The reference is the glued chart.

**Status.**
- Theorems A and B: HAND, unread. They rest on book Ch. 6 (Lean).
- Conjecture B (the bound) and Conjecture C (the law): NUM.
- Literature: not checked (novelty rule).

Notation: `κ = Re(2πi/L) − 1 = 2π Im L/|L|² − 1 = 3.44695`, `β = 2πi/L`. `α`, `U`, `D` are as in book Ch. 6.
`U = {|z| < |L|} ∖ (−|L|, ½Re L]` is Kneser's region, and `D` the upper half-disc.

## Theorem A (selection by coefficient growth; HAND)

Let `b(x) = Σ_{k≥1} b_k x^k` with real `b_k` and `|b_k| ≤ C k^c |L|^{−k}` for some `c < κ`. Suppose `b(eˣ) = b(x) + 1` near 0. Then
`b = α − α(1) + 1` on `U`. That is, `b` is Kneser's `slog + 1`; in particular, Kneser's slog extends holomorphically to `|x| < |L|`.
The threshold is sharp: `a + ε Re(e^{2πia})` has coefficients of order `k^κ|L|^{−k}`.

*Proof.*
1. **The Abel relation holds on `U`.** `b` is holomorphic on `Δ = {|x| < |L|}`. The set `W = Δ ∩ {Re x < Re L} = {x ∈ Δ : eˣ ∈ Δ}` is convex
   and contains 0, and `b(eˣ) − b(x) − 1` is holomorphic on `W` and vanishes near 0, hence on all of `W`. If `z, e^z ∈ U`, then `z ∈ W`.
2. **The transition.** The construction of `exists_tkTransition` (`OCAC/TKGlue.lean`) uses, of the second function, only holomorphy on `U` and
   the Abel relation. The first chart `α` supplies injectivity, covering and orbit-closedness (Prop. kneser-orbit-closed). It gives
   `Q` entire with `Q(w + 1) = Q(w) + 1` and `b = Q∘α` on `U`. Put `p = Q − id`, entire and 1-periodic.
   - `α` maps `(½Re L, |L|)` onto an interval of length > 1, and both `α` and `b` are real there. So `p` is real on `ℝ`, and
     `p(w̄) = conj p(w)`.
3. **Every high point has a representative in a sector at `L`.** Let `y = Im L = arg L` and `Σ_ρ = {L + re^{iφ} : 0 < r < ρ, |φ − arg(−L)| ≤ y/2 + δ}`.
   Since `y/2 + δ < π/2`, `Σ_ρ ⊂ D ∩ U` is non-tangential to the circle `|z| = |L|` for small `ρ`:
   `|L| − |z| ≥ c₁|z − L|`.
   - Let `Im w ≥ M`. By covering and end-properness, `w = α(z₀) + k` with `z₀ ∈ D` near `L`.
   - Under `log`, `arg(z − L)` decreases by `y + o(1)` per step, and `α` decreases by 1 per step (the Abel relation in `U` near `L`).
   - Sectors of width `y + 2δ > y` meet every such orbit. So some `log^j z₀` lies in `Σ_ρ`, within `⌈2π/y⌉ + 1` steps.
   - Hence `w ≡ α(z) (mod ℤ)` for some `z ∈ Σ_ρ`.
4. **Estimates on `Σ_ρ`.**
   - **(i) Growth of `b`.** `|b(z)| ≤ C Σ k^c (|z|/|L|)^k ≤ C′(1 − |z|/|L|)^{−c−1} ≤ C″|z − L|^{−c−1}`.
   - **(ii) Growth of `α`.** `α − log χ/L` is bounded near `L` in `D` (book Thm unique-on-region (c)), so `|α(z)| = O(log(1/|z − L|))`.
   - **(iii) Height.** `Im α(z) = (Re L · arg χ − Im L · log|χ|)/|L|² + O(1)`, where `arg χ` is bounded on the simply connected `Σ_ρ`.
     So `|z − L| = exp(−(|L|²/Im L)(Im α(z) + O(1)))`.
   - Since `p` is periodic, for `w = α(z) + k` with `z ∈ Σ_ρ`:
     `|p(w)| = |b(z) − α(z)| ≤ C e^{2πγ Im w}`, where `γ = (c + 1)/(κ + 1) < 1`.
5. **Fourier.** `p(w) = Σ_m p_m e^{2πimw}`, with `|p_m| ≤ sup_{Im w = t}|p| · e^{2πmt} ≤ C e^{2π(γ + m)t}`.
   - For `m ≤ −1`, `γ + m < 0`; letting `t → ∞` gives `p_m = 0`.
   - Reality gives `p_{−m} = conj p_m`, so `p_m = 0` for every `m ≠ 0`.
   - So `b = α + p₀`, and `b(1) = b(e⁰) = b(0) + 1 = 1` fixes `p₀`. ∎

## Theorem B (reduction; HAND)

Suppose **(B)**: `sup_N max_{1≤k≤N} |s_k^{(N)}| k^{−c} |L|^k < ∞` for some `c < κ`. Then `s_k^{(N)} → s_k` for every `k`, and `a_N → a`
(Kneser) locally uniformly on `|x| < |L|`.

*Proof.*
- **A limit exists along subsequences.** By (B) and a diagonal argument, every subsequence has a further subsequence along which `s_k^{(N)} → b_k`
  for every `k`, with `|b_k| ≤ C k^c|L|^{−k}`.
- **The limit solves the full system.** In row `n`, `|s_k^{(N)} kⁿ/n!| ≤ C k^{c+n}|L|^{−k}/n!`, which is summable in `k`. By dominated convergence,
  `Σ_{k≥1} b_k kⁿ/n! − b_n = [n = 0]` for every `n`. These are the Taylor coefficients at 0 of `b(eˣ) − b(x) − 1`, which is convergent
  for `Re x < Re L`. So `b` satisfies the Abel equation near 0.
- **The limit is Kneser's.** By Theorem A, `b = a`. Every subsequence thus has a further subsequence with limit `a`, so the whole sequence
  converges, coefficientwise.
- **Uniform convergence.** Bound (B) dominates the tails, which gives local uniform convergence. ∎

So **convergence of the matrix slog to Kneser's is equivalent in substance to the a priori bound (B)**, with any `c < 3.447`.

## Conjecture B (NUM: holds with `c = 0`)

`max_{k≤N} |s_k^{(N)}||L|^k = 1.2590` for `N = 60, 120, 240, 360`. It is attained at `k = 1`, where it equals `|s₁||L|`, and
`|s₁| = 0.91594606` is Kneser's.
- Over `k > N/2` the maximum is 0.030, 0.014, 0.004, 0.002: the top coefficients are damped far below Kneser's.
- The weighted error `max_k |s_k^{(N)} − s_k||L|^k` is 4.4·10⁻², 2.3·10⁻², 1.0·10⁻², 4.0·10⁻³.
- So (B) holds with large margin: `c = 0` against the threshold 3.447.

## Conjecture C (the error law; NUM)

`a_N(x) = a(x) + Re(c_N(e^{2πi a(x)} − 1)) + o(N^{−κ})`, with `c_N = C · N^{1−β̄}(1 + o(1))` and `C = −0.1368 + 0.0352i`.

| check | measured | predicted |
|---|---|---|
| residual of the one-mode fit on `[0, 1]` (N ≥ 120) | 4.5·10⁻¹⁴, the chart's noise; the `m = 2` mode is at noise | |
| amplitude exponent | −3.4466 | −κ = −3.4470 |
| phase drift per `log N` | −1.033 | `Im β` = 1.058 |
| `c_N/N^{1−β̄}` | steady to 10⁻³ over N = 120–480 | |

**Reading.** The truncation is exact up to one direction, the slowest non-Kneser Abel solution `a + ε cos(2π(a − φ))`, whose
coefficients grow like `k^κ|L|^{−k}`. The degree-`N` constraint pays for it with amplitude `N^{−κ}`. The same exponent `κ` is the
threshold in Theorem A: the method selects Kneser's slog by the mechanism of TK uniqueness (b).

## What a proof of (B) needs

- **Structure, not a crude bound.** The systems are exponentially ill-conditioned: Arb needs about `3N` bits. So (B) cannot come from a
  bound on `‖M_N⁻¹‖`. It must use the structure of the residual, `M_N(P_N s) − e₀ = −P_N T Q_N s`, which lies close to `M_N P_N u` for the mode `u`.
- **Route 1 (perturbative).** Prove Conjecture C with an error term. Write `s^{(N)} = P_N s + ε_N P_N u + r_N`. Then show that the restriction of `M_N` to the
  complement of `P_N u` is polynomially stable in the weight `|L|^k`.
- **Route 2 (function-theoretic).** (B) says that `|a_N(x)| ≤ C(1 − |x|/|L|)^{−c−1}` uniformly in `N`. One could look for a maximum-principle or
  harmonic-measure argument on the Hermite-type conditions. These say that the `N`-jet of `a_N` at 1 equals the `N`-jet of `a_N∘log + 1`:
  a two-point Hermite interpolation of the Abel equation.
- **Route 3 (model).** Test both routes first on a map with an explicit Abel function: the Möbius rotation `(x + t)/(1 − tx)`, with
  `A = arctan/θ` and modes `((1+ix)/(1−ix))^{π/θ}`. For `θ = π/K` the modes are rational, and the predicted law is `N^{1−K}`.

## 2026-11-23: the Möbius model, and the sharp form of the missing lemma

**The model** (`plan/matrix_mobius.py`). `f(x) = (x + t)/(1 − tx)`, `t = tan θ`, `A = arctan(x)/θ`, and modes `e^{2πimA} = ((1+ix)/(1−ix))^{mπ/θ}`.
It reproduces every exp finding, with `κ = π/θ − 1`:

| `K = π/θ` | κ | rate (`N = 240→320`) | one-mode residual | `sup_k \|s_k^{(N)}\|` |
|---|---|---|---|---|
| 5 | 4 | 4.007 | 1·10⁻¹⁶ | `1/θ` (at `k = 1`) |
| 6 | 5 | 5.009 | 2·10⁻¹⁶ | `1/θ` |
| 7.5 | 6.5 | 6.53 | double-precision floor | `1/θ` |

So the law `rate = Re(exponent of the slowest mode) − 1`, the one-mode error, and (B) with `c = 0` are universal, not special to exp.
- Constants: `C₅ = 0.2684`, `C₆ = 0.6165`. At `K = 5` there is a `1/N` correction with period 8 in `N`. No closed form found.
- Odd coefficients satisfy `|s_k^{(N)}| ≤ (1.01)|s_k|`. The top ~10% are ≈ 0, and the middle range oscillates (no scaling profile).

**Exact algebraic form.** In the Cayley variable `w = (1+ix)/(1−ix)`, `f` is the rotation `w ↦ ωw` (`ω = e^{2iθ}`), and `a_N = P(w)/(w+1)^N`
with `deg P ≤ N` and `P(1) = 0`. The conditions are the single polynomial identity

  `P(ωw)(w+1)^N − P(w)(ωw+1)^N − (w+1)^N(ωw+1)^N = (w−1)^N S(w)`, with `deg S ≤ N`.

- Symbolic solutions for `N ≤ 4` have palindromic denominators in `ω` of degree `N(N−1)`. No closed form.
- For `θ = π/K`, `G(u) = a_N(tan θu)` is `K`-periodic. So `D = G(·+1) − G − 1` satisfies `Σ_{j<K} D(u + j) ≡ −K`: the error cannot vanish
  globally, and the method places it away from `u = 0`.

**Route 1 is dead.** With rows weighted by `ρⁿ`, `ρ = tan(π/4 − θ)` (the Taylor radius of the residual), the singular values spread
geometrically (10⁻²⁷ to 10⁻²² at `N = 40`). There is no single small direction, so no operator-norm stability bound exists. (B) has to be
proved function-theoretically.

**The sharp form of the missing lemma.** For exp (`N = 60–360`), `max_{|x|=|L|} |a_N| ` is attained at `L` or `L̄` and equals
`(log N)/|L| + δ_N`, with `δ_N` = 0.33, 0.21, 0.15, 0.10, 0.03. That is Kneser's singularity `log(x − L)/L`, cut off at distance `1/N`. So the
natural statement is:

> **(B\*)** `|a_N(x)| ≤ C (1 + log(1/(1 − |x|/|L|)))` for `|x| < |L|`, uniformly in `N`.

(B\*) implies (B) for every `c > 0`, by Cauchy on `|x| = |L|(1 − 1/k)`. With Theorems A and B, (B\*) implies convergence to Kneser's slog.
(B\*) says the truncated polynomials are dominated, uniformly, by the growth of the limit they select.

**Next.** Prove (B\*) for the Möbius rotation. There `a_N = P/(w+1)^N` is explicit rational data on the sphere, and (B\*) is a bound on the
right half-plane `Re w > 0` (the image of `|x| < 1`). By the maximum principle it reduces to the imaginary axis.

## 2026-11-23 (cont.): dead ends, the critical circle for Möbius, literature

- **The orbit-averaging identity** `a_N = m_N − (K−1)/2 − (1/K)Σ(K−1−i) d_N∘fⁱ` (exact, since `f^K = id`) is useless. `d_N = a_N∘f − a_N − 1` is small only where `x` and `f(x)` both lie in the unit disc, and off the disc `a_N` grows like `|y|^N` (`d_N(0.5) = −11`, `d_N(1) ≈ 10⁴⁹` at `N = 80`). So `d_N` is not a rational approximation of the step `−K·1_{x > cot θ}`.
- **The Möbius critical circle.** `max_{|x|=1}|a_N|` is attained near `x = −i` and equals `log N/(2θ) + 0.54, 0.44, 0.32` (`N = 80, 160, 320`). This is the same `log N` cut-off law as for exp, so (B\*) is the right target in both cases.
- **The literature** (LITERATURE-2026-10 §14): the only proved case is Trappmann's `bx`, `0 < b < 1`, by triangularisation. That works because `Poly_N` is invariant under affine maps; for Möbius and exp it is not. Convergence for exp is open; the results here are provisionally NEW.
- **Where the proof must come from.** (B\*) is a uniform bound for the two-point Hermite–Padé-type system
  `P(ωw)(w+1)^N − P(w)(ωw+1)^N − (w+1)^N(ωw+1)^N = (w−1)^N S(w)`.
  Such asymptotics are classically obtained by Riemann–Hilbert steepest descent, which is a project, not a lemma. A cheaper first step: an integral (contour) representation of `P`, if one exists, would give saddle-point asymptotics and with them (B\*) and Conjecture C.

## 2026-11-23 (cont. 2): two decisive experiments and the attack plan for (B\*)

**E1. No spectral gap in any matched norm** (Möbius, `K = 5`). Trial weight `r^k` (`r` = 0.8, 0.9, 0.97 < 1, the singular radius); row weight `ρⁿ`
with `ρ = f⁻¹(r)`, so that `T : X_r → Y_ρ` is bounded.
- The singular values fall off geometrically, a factor of 15–25 per index, with no gap after the first. Example: `N = 50`, `r = 0.9`:
  4.4·10⁻⁴¹, 8.7·10⁻⁴⁰, 1.5·10⁻³⁸, …
- `σ_min ~ ρ^N` lies far below the consistency error `~ r^N`.
- **So every stability or Galerkin argument in analytic norms is dead.** The method converges only through cancellation tied to its
  right-hand side, and a proof must capture that structure.

**E2. No exact Trappmann structure at `L`.** Trappmann's solution for `bx` is `Σ_k C(N,k)(−1)^{k+1}(1 − y^k)/(1 − b^k)`, with `y` the normalised
distance to the fixed point: a binomial transform of an `N`-independent sequence.
- For exp, `[y^j]a_N / C(N,j)` with `y = 1 − x/L` drifts with `N` (`j = 2`: 0.126, 0.099, 0.075 for `N` = 40, 80, 160).
- So there is no exact closed form of that type, though an asymptotic Nörlund–Rice structure is still plausible: a pole at `s = 1 − β̄`
  would give `c_N ~ N^{1−β̄}`.

**The Laplace / Padé-type form (exact, exp-specific).** Multiply row `n` by `n! z^{−n−1}` and sum: the truncated system is equivalent to

  `R_N(z) := Σ_{k=1}^{N} s_k/(z − k) = 1/z + Σ_{m=1}^{N−1} m! s_m z^{−m−1} + O(z^{−N−1})`  as `z → ∞`.

This is a rational function with **fixed poles at the integers 1..N**, whose residues are the unknowns, matching a series built from the same unknowns.
It is the Laplace transform of `a(eˣ) = a(x) + 1`, since `L[e^{kx}] = 1/(z − k)`.
- The infinite version: `R_∞(z) = −∫₀¹ y^{−z−1} a(y) dy` (for `Re z < 1`, continued).
- The denominator `Q_N = Π(z − k)` is fixed, with `Q_N′(k) = ±(k−1)!(N−k)!` (binomial weights). So Hermite's remainder formula and
  Nörlund–Rice integrals are the natural tools.

**Attack plan.**
- **L0 (cheap, parallel).** Read forum threads 358, 1203 and 1292 (novelty; any structure found there). Tabulate the increments
  `a_{N+1} − a_N` and the (B\*) constant.
- **L1 (main; exp directly).** Padé-type asymptotics.
  1. Hermite remainder for `R_N` with denominator `Q_N`: express `s^{(N)}` through a contour integral of `Q_N(ζ)·Λ(ζ)`, which turns the system into a
     fixed-point equation in a function space.
  2. Rice / saddle-point asymptotics of `Q_N`: `log|Q_N(z)| ≈ N log N − N + …`, an explicit potential.
  3. Identify the leading term (Kneser's `a`) and the first correction (the pole at `1 − β̄` giving the mode). Bound the remainder ⇒ (B\*) and Conjecture C.
  - Kill criterion: no closed fixed-point equation within a few days of work.
- **L2 (fallback; Möbius first).** Riemann–Hilbert. For `θ = π/K` pass to `W = w^K`, the quotient by the rotation. The identity
  `P(ωw)(w+1)^N − P(w)(ωw+1)^N − (w+1)^N(ωw+1)^N = (w−1)^N S(w)` becomes a `K`-component multiple-orthogonality problem, handled by
  Deift–Zhou steepest descent. This is reliable but weeks of work, and it serves as the guide for exp.
- **L3 (cheap idea, low odds).** A bordering / telescoping bound: `s^{(N+1)} = s^{(N)} + λ_N v_N` (Schur complement). (B) follows if
  `Σ |λ_N|·‖v_N‖_w < ∞` in the weight `|L|^k k^{−c}`. Measure `λ_N` and `v_N` first; a proof still needs control of `M_N⁻¹` along one direction.

## Bordering (2026-11-23): the exact identity

Notation: `M_N` has rows `n = 0..N−1`, columns `k = 1..N`, entries `kⁿ/n! − [k = n]`. Then `M_N s^{(N)} = e₀` and `a_N = Σ s_k^{(N)} xᵏ`.
Assume `det M_N ≠ 0` and `det M_{N+1} ≠ 0` (the method is defined). The Abel defect is `Δq := q∘exp − q`; note `[xⁿ]Δq = Σ_k q_k kⁿ/n! − q_n`.

**Proposition (bordering identity).** Let `W_N` be the unique polynomial with
- `deg W_N = N+1`, monic, `W_N(0) = 0`;
- `ΔW_N = σ_N x^N + O(x^{N+1})`, i.e. its first `N` defect coefficients vanish.

Let `ρ_N := [x^N](Δa_N)`, so that `Δa_N − 1 = ρ_N x^N + O(x^{N+1})`. Then

  **`a_{N+1} = a_N − λ_N W_N`**, where **`λ_N = ρ_N/σ_N = −s_{N+1}^{(N+1)}`** and **`σ_N = det M_{N+1}/det M_N`**.

*Proof (by uniqueness).*
- `a_N − λ_N W_N` has degree `≤ N+1` and vanishes at 0.
- Its defect is `Δa_N − λ_N ΔW_N = 1 + ρ_N x^N − λ_N σ_N x^N + O(x^{N+1}) = 1 + O(x^{N+1})`.
- So it satisfies the `N+1` conditions defining `a_{N+1}`, which has a unique solution since `det M_{N+1} ≠ 0`.
- Comparing top coefficients gives `λ_N = −s_{N+1}^{(N+1)}`.

**Existence and uniqueness of `W_N`.** `W_N = x^{N+1} − V_N`, where `M_N v = c_N` and `(c_N)_n = (N+1)ⁿ/n! = [xⁿ] e^{(N+1)x}`.
The vanishing of the first `N` defect coefficients reads `M_N v = c_N`, uniquely solvable.

**`σ_N` as a Schur complement.** `σ_N = [x^N]ΔW_N = (N+1)^N/N! − r_N^T v`, with `(r_N)_k = k^N/N! − [k = N]`.
This is the complement of `M_N` in `M_{N+1} = [[M_N, c_N], [r_Nᵀ, (N+1)^N/N!]]`, hence equal to `det M_{N+1}/det M_N`.

**Block form (equivalent).**
- `s^{(N+1)}_{1..N} = s^{(N)} + λ_N v`
- `s^{(N+1)}_{N+1} = −λ_N`
- `λ_N = r_Nᵀ s^{(N)} / (d_N − r_Nᵀ v)`, with `d_N = (N+1)^N/N!`

**Telescoping.** `a₁ = a₂ = x` (`ρ₁ = 0`), so `a_N = x − Σ_{n=2}^{N−1} λ_n W_n`. If the series converges in the weight `|L|^k k^{−c}` with
`c < κ`, then Thm A identifies the limit: **Kneser's slog + 1 `= x − Σ_{n≥2} λ_n W_n`**.

**Meaning.**
- `W_N` is the degree-`(N+1)` approximate invariant: `ΔW_N = O(x^N)`.
- Numerically, on `[0, 1]` it is a trigonometric polynomial in `2πa`. Relative residual after `m ≤ 1, 2, 3` modes:
  4.9·10⁻⁴, 2.0·10⁻⁶, 2.2·10⁻⁸ at `N = 20`; 1.0·10⁻⁶, 1.1·10⁻¹¹, 1.3·10⁻¹³ at `N = 120`.
- So each step of the method adds a near-invariant `p_N(a)` with an intrinsically chosen amplitude `λ_N = ρ_N/σ_N`. This explains the
  one-mode error law, and the method is an instance of the "iterative Abel selection by invariant corrections" of `papers/telescoping.md` §7.

**Numerics** (`plan/matrix_bordering.py`, Arb).
- The identity holds to working precision, `N = 10..200`.
- `λ_N|L|^{N+1}`: 1.9·10⁻², 5.6·10⁻⁴, 1.2·10⁻⁵, 2.6·10⁻¹⁰, 1.3·10⁻²³ at `N = 10, 20, 40, 80, 200`, so the top coefficients are damped.
- `σ_N`: 81, 9.4·10⁶, 5.2·10¹³, 2.5·10³⁶ at `N = 10, 40, 80, 200`.
- Weighted increment `max_k |λ_N W_{N,k}||L|^k`: 0.11, 0.024, 0.027, 0.012, 2.0·10⁻³, 7.3·10⁻⁴, 4.8·10⁻⁴, 7.9·10⁻⁶ at
  `N = 10, 20, 40, 60, 80, 120, 160, 200`. That is roughly `N^{−5.0}` (irregular), attained at `k ≈ 0.6–0.9 N`.

**What L3 now needs.** `Σ_N |λ_N|·‖W_N‖_w < ∞` with `‖q‖_w = max_k |q_k||L|^k k^{−c}`, `c < κ`; numerically the terms are `~N^{−5}`. That is,
- **(i)** a bound on the amplitude `λ_N = ρ_N/σ_N` (`ρ_N` is the defect of `a_N`, `σ_N` the defect of the monic near-invariant), and
- **(ii)** a bound on the near-invariant `W_N` normalised by its size on the disc of radius `|L|`.

Both quantities are intrinsic, defined by single defect conditions at 0, which is the advantage over bounding `M_N⁻¹`. Item (ii) is a
statement about polynomials that are approximately invariant under exp, which near the window means approximately `p(a)`.

## Is there a recurrence or generating function for `W_N`? (2026-11-23: evidence says no)

All exact, over ℚ: the entries `kⁿ/n! − [k = n]` are rational, so `W_N`, `σ_N` and `det M_N` are exact rationals.

1. **No product formula.** `D_N = det[kⁿ − n![k = n]]` for `N = 1..14` is 1, 2, 13, 390, 2⁵·2207, 2⁵·3·996431, …, 2¹¹·3³·5·23·22895697863, …
   The large prime factors exclude a hypergeometric (product) closed form.
2. **No short operator recurrence.** `W_{N+1} ∉ span_ℚ{xᵃθᵇW_{N−j}}` (`θ = x∂`) whenever the test is meaningful, i.e. the candidates do not
   already span all of degree `≤ N+2`: `a, b ≤ 1, j ≤ 1` for `N = 12..21`; `a ≤ 1, b ≤ 2, j ≤ 2` for `N ≥ 17`.
3. **No holonomic recurrence.** Neither `D_N` nor `σ_N = D_{N+1}/(N!·D_N)` satisfies `Σ_{i≤r} p_i(N)u_{N+i} = 0` with `deg p_i ≤ d`, for
   `(r, d) ∈ {(2,2), (2,4), (3,3), (4,3), (3,5)}`. Each test has 34–36 exact equations against ≤ 24 unknowns, and the nullity is 0.

**Why, structurally.** `W_N` is a left-orthogonal ("biorthogonal") polynomial for the pairing
`⟨φ, q⟩ = (φ(θ)q)(1) − (φ(∂)q)(0)`: `⟨sⁿ, xᵏ⟩ = kⁿ − n![k = n]`, and `W_N ⟂ {deg φ < N}`.
Finite recurrences for biorthogonal polynomials come from displacement structure, `⟨sφ, q⟩ = ⟨φ, Tq⟩` for one operator `T`.
Here the two parts intertwine `s` with different operators: `θ` on the Vandermonde part and `∂` on the diagonal part. Exactly:

  `⟨φ, θq⟩ = ⟨sφ, q⟩ − (φ(∂)[(x−1)q′])(0)`.

The correction is a full-rank perturbation, so Lanczos-type recurrences do not close; their length grows with `N`. This is the
algebraic face of the earlier finding that exp is not affine (Trappmann's case closes because `Poly_N` is invariant).

**Consequence for (T).** No exact shortcut exists for exp in this form. A proof of `Σ_N |λ_N|·‖W_N‖_w < ∞` needs asymptotics, but only of
**intrinsic scalar data and one shape**: `σ_N = det M_{N+1}/det M_N`, `ρ_N`, and the normalised near-invariant `W_N/‖W_N‖`.
This is still smaller than a full Padé or Riemann–Hilbert theory.

## Shape convergence of `W_N` (2026-11-23; `plan/matrix_wshape.py`)

**The shape law (NUM).** `W_N = c₀,N + Re(C_N e^{2πia}) + Re(C₂,N e^{4πia})`, with `|C₂,N/C_N| ≈ N^{−3.4}` (7.6·10⁻⁵ at `N = 40`, 1.7·10⁻⁷ at `N = 240`).
- On `[0, 1]` the relative residual is 1.7·10⁻¹³ at `N = 240`.
- Continued to complex `z` with `e^{±2πia(z)}`, it matches `W_N(z)` with relative errors falling in `N` at every radius tested:

| `r` | `N = 40` | `N = 240` |
|---|---|---|
| 0.6 | 7·10⁻⁵ | 8·10⁻⁸ |
| 0.9 | 0.16 | 2·10⁻⁵ |
| 1.1 | 3·10² | 2·10⁻² |
| 1.25 | 4·10⁴ | 2·10⁻² |

So **`W_N/C_N → c̃₀ + Re(e^{i·arg C_N} e^{2πia})` on compacts of `|x| < |L|`**. The approximate invariant of degree `N+1` is, up to scale and
phase, the first mode of Kneser's `a`.

**The amplitude.** Let `c_N` be the mode amplitude of the error, `a_N − a = Re(c_N(e^{2πia} − 1)) + …`. Then
`c_{N+1} − c_N = −λ_N C_N` (checked to 10⁻²⁷, `N = 100..112`).
- The increments alternate in phase with the parity of `N`, with two interleaved, slowly rotating sequences.
- Their size is `|λ_N C_N| ≈ κ|c_N|/N ~ N^{−κ−1} = N^{−4.447}`.
- The earlier sampled fit "`N^{−6.1}`" was aliasing (even `N` only, in steps of 20).

**(T) splits into two statements**, both now concrete:

- **(S) Shape.** `‖W_N‖_w ≤ C N^p |C_N|` (measured `p ≈ 1.6`), and `W_N/C_N → c̃₀ + Re(e^{iφ_N} e^{2πia})` on compacts.
- **(Am) Amplitude.** `|λ_N C_N| ≤ C N^{−q}` (measured `q = κ + 1 = 4.447`).

(T) holds if `q − p > 1`; measured `q − p ≈ 2.85`, a margin of ≈ 1.85.

(Am) is the derivative of the error law, `c_N ~ C·N^{1−β̄}`. So the scalar problem is the asymptotics of the single complex
sequence `c_N`, equivalently of `λ_N = ρ_N/σ_N` along the mode. (S) is a statement that degree-`(N+1)` near-invariants of exp
converge to the first mode.

## Shape rigidity (2026-11-23): proof modulo one tightness bound

Notation: `κ = 2π Im L/|L|² − 1 = 3.44695`. Weighted norm `‖q‖_c := sup_k |q_k| |L|^k k^{−c}` for `q = Σ_{k≥1} q_k xᵏ`, and `Δq := q∘exp − q`.
`a` is Kneser's slog + 1, so `a(0) = 0` and `a(1) = 1`. On `[0, 1]`, `a` is an increasing bijection onto `[0, 1]`: **`[0, 1]` is exactly one period of `a`.**

**Mode functional.** `C(q) := 2∫₀¹ q(a⁻¹(u)) e^{−2πiu} du`, a continuous linear functional on `C([0, 1])`, with `C(Re(γ(e^{2πia} − 1))) = γ`.
Put `C_N := C(W_N)` and `c_N := C(a_N − a)`. The bordering identity and linearity give, **exactly**, `c_{N+1} − c_N = −λ_N C_N`.

### Lemma D (Kneser's slog is holomorphic on the disc; rigorous, given book Ch. 6)

Kneser's chart `α` on `U = {|z| < |L|} ∖ (−|L|, ½Re L]` extends holomorphically to the whole disc `Δ = {|z| < |L|}`.

*Proof.*
- Let `N_s = {z ∈ Δ : e^z ∈ U}`, an open set. It contains the slit, because `exp` maps `(−|L|, ½Re L]` into `(0.2529, 1.1724] ⊂ (½Re L, |L|) ⊂ U`.
- On `N_s` put `α̂ = α∘exp − 1`, which is holomorphic.
- On `N_s ∩ U`, `α̂ = α` by the Abel relation of the chart (Def. abel-chart-exp (i): `α(e^z) = α(z) + 1` whenever `z, e^z ∈ U`).
- `U ∪ N_s = Δ`, so `α` and `α̂` glue to a holomorphic function on `Δ`. ∎

So `a` is holomorphic on `Δ`, and its Taylor radius at 0 is exactly `|L|`. This was previously only numerical. It is also the
analyticity part of Thm A's conclusion, now without any hypothesis.

### Lemma R1 (limits of near-invariants; rigorous)

Let `q_j` be polynomials with `q_j(0) = 0`, `‖q_j‖_c ≤ 1`, and `Δq_j = O(x^{N_j})` with `N_j → ∞`. Then a subsequence converges
coefficientwise, and uniformly on every `|x| ≤ r < |L|`, to some `q` with `‖q‖_c ≤ 1` and `Δq ≡ 0` near 0.

*Proof.*
- **A limit exists.** The diagonal argument gives coefficientwise convergence. Uniform convergence on `|x| ≤ r` follows from the dominating series `Σ k^c (r/|L|)^k`.
- **The limit is invariant.** `[xⁿ]Δq_j = Σ_k q_{j,k} kⁿ/n! − q_{j,n}` vanishes for `n < N_j`. The terms are dominated by `k^{c+n}|L|^{−k}/n!`, which is summable, so `[xⁿ]Δq = 0` for every `n`.
- **This gives `Δq ≡ 0` near 0.** `Δq` is analytic near 0, since `Σ q_k e^{kx}` converges for `Re x < Re L`. ∎

### Lemma R2 (invariants of controlled growth; rigorous, given Ch. 6)

Let `q` be holomorphic on `Δ` with real Taylor coefficients, `q(0) = 0`, `‖q‖_c < ∞` with `c < 2κ + 1`, and `Δq ≡ 0` near 0.
Then `q = Re(γ(e^{2πia} − 1))` with `γ = C(q)`. If `c < κ`, then `q = 0`.

*Proof.* This is Thm A's argument applied to `b = α + q`.
1. **Invariance on `U`.** `Δq ≡ 0` on the convex set `Δ ∩ {Re x < Re L}`. So `b` is holomorphic on `U` and satisfies the Abel relation there.
2. **The transition.** The TKGlue transition gives `b = Q∘α` with `Q − id = p` entire and 1-periodic. Hence `q = p∘α` on `U`, and by Lemma D on all of `Δ`.
3. **Growth.** In the sector `Σ_ρ` at `L` (step 3 of Thm A), `|q(z)| ≤ C|z − L|^{−c−1}`. With `|z − L| = exp(−(|L|²/Im L)(Im w + O(1)))` this gives
   `|p(w)| ≤ C e^{2πγ′ Im w}`, where `γ′ = (c + 1)/(κ + 1) < 2`.
4. **Fourier.** `|p_m| ≤ C e^{2π(γ′ + m)t}` for every `t`, so `p_m = 0` for `m ≤ −2`. Reality (`p` is real on `ℝ`, since `α(U ∩ ℝ)` has length > 1) gives `p_{−m} = conj p_m`, so `p_m = 0` for `|m| ≥ 2`.
5. **Conclusion.** `p = p₀ + 2Re(p₁e^{2πiw})`, so `q = p₀ + Re(γ̃e^{2πia})`. Then `q(0) = 0` gives `q = Re(γ̃(e^{2πia} − 1))`, and `C(q) = γ̃`.
6. **The case `c < κ`.** Then `γ′ < 1`, which also kills `m = −1`. ∎

### Theorem S (shape rigidity, conditional only on tightness)

**(BW_c)** `sup_N ‖W_N‖_c / |C_N| < ∞` for some `c < 2κ + 1`.

*Statement.* Under (BW_c), `W_N = Re(C_N(e^{2πia} − 1)) + o(|C_N|)` uniformly on compacts of `|x| < |L|`.

*Proof.*
- Suppose not. Then there are a compact `K`, a number `ε > 0` and a subsequence along which `‖W_N/|C_N| − Re(e^{iφ_N}(e^{2πia} − 1))‖_K ≥ ε`, where `φ_N = arg C_N`.
- The normalised `q_N = W_N/|C_N|` satisfy `‖q_N‖_c ≤ B`. By R1, a further subsequence converges on compacts to a real invariant `q`, which by R2 lies in `V₁ = {Re(γ(e^{2πia} − 1))}`.
- `C` is continuous on `C([0, 1])`, and `[0, 1] ⊂ Δ`. So `C(q) = lim C(q_N) = lim e^{iφ_N} =: e^{iφ}`, and hence `q = Re(e^{iφ}(e^{2πia} − 1))`.
- This contradicts the choice of the subsequence. ∎

*Converse.* If (BW_c) fails for every `c < 2κ + 1`, then by R1 and R2, `W_N/‖W_N‖_c → 0` on compacts along a subsequence. So the
failure of tightness means exactly that **mass escapes to high frequencies**.

### Theorem R (convergence from tightness and a weak amplitude bound; rigorous)

Assume (BW_{c′}) for some `c′ ∈ [κ, 2κ + 1)`, and

**(Am′)** `Σ_N |c_{N+1} − c_N| · N^{c′−κ+ε} < ∞` for some `ε ∈ (0, κ)`.

Then (B) holds with `c = κ − ε`, so `a_N → a` (Thm B).

*Proof.*
- `‖W_N‖_{κ−ε} ≤ (N+1)^{c′−κ+ε} ‖W_N‖_{c′} ≤ B (N+1)^{c′−κ+ε} |C_N|`.
- `|λ_N C_N| = |c_{N+1} − c_N|`.
- By telescoping, `‖a_N‖_{κ−ε} ≤ ‖x‖_{κ−ε} + Σ_n |λ_n| ‖W_n‖_{κ−ε} ≤ C + B Σ_n |c_{n+1} − c_n| (n+1)^{c′−κ+ε} < ∞`, uniformly in `N`. ∎

**The margins (NUM).**
- **(BW_c)** for `c ∈ [κ, 7]`: `‖W_N‖_c/|C_N|` is 2.2–7.8 for `N = 40..240`, attained at `k = 1` or `2`. The shape law predicts `|L|·|w_1|/|C_N| ≤ 2π s₁ |L| = 7.91` there. For `c ≤ 2` the maximum moves to high `k` and grows slowly.
- **(Am′) with `c′ = κ`:** this needs `|c_{N+1} − c_N| = O(N^{−1−ε−δ})`. The measured decay is `N^{−κ−1} = N^{−4.447}`, a margin of about 3.4 in the exponent.

**Where things stand.** Shape rigidity is proved modulo (BW). (BW) is the statement that the near-invariants `W_N` do not leak
mass to high frequencies in the `k^{κ}`-weight: an a priori bound on one monic, intrinsically defined polynomial per `N`.
Convergence of the matrix slog follows from (BW) plus a weak summability of the mode increments.

## (BW) in the Möbius model (2026-11-23): no explicit profile; bound holds with the maximum at `k = 1`

Möbius `K = 5` (`κ = 4`, `2κ + 1 = 9`); the mode is `Re(C_N(w^K − 1))`, `w = (1+ix)/(1−ix)`, which is rational.
- **Coefficient ratio `w_{N,k}/mode_k`.** ≈ 1 for `k/N ≲ 0.3–0.4`. In the middle it oscillates with growing amplitude, up to ≈ 12 at
  `k/N ≈ 0.8` for `N = 240` (2.8 at `N = 60`, 7 at `N = 120`). It is ≈ 0 in the top 10–20%.
  There is no clean profile, so no explicit formula of the type "mode × damping".
- **(BW_c), `sup_k |w_k| k^{−c}/|C_N|` for `N = 40..320`:**
  - `c = 3`: 104 → 1323, at `k ≈ 0.83N`;
  - `c = κ = 4`: 3.15, 3.73, 4.11, 4.37, 4.65, 4.99, at `k ≈ 0.83N`. That is about `0.9 ln N`: the coefficient form of the `log N` critical-circle law;
  - `c = 5, 6, 8`: 2.97 → 2.08, **bounded, attained at `k = 1`**.
- So (BW_c) holds numerically for every `c ∈ [κ + 1, 2κ + 1)` in Möbius (for exp already from `c = κ`). Thm S applies with `c = κ + 1`;
  Thm R with `c′ = κ + 1` needs `Σ|c_{N+1} − c_N| N^{1+ε} < ∞`, against a measured `|c_{N+1} − c_N| ~ N^{−κ−1}` (margin about `κ − 1`).

**Assessment.** (BW) is an a priori estimate of the same nature as (B). The obstruction sits in the **bulge at `k ≈ 0.8N`**, the
boundary layer where the degree-`N` polynomial cuts off the mode's power singularity at the fixed points. Coefficients at `k ~ N`
are governed by the behaviour at distance `~1/N` from `L` (or `±i`). Neither an exact formula nor a soft argument reaches that zone:
it needs a local parametrix at the singular points. That is where Padé/Riemann–Hilbert methods re-enter, but now only **locally,
for one polynomial sequence**, with a weak target (any `c < 2κ + 1`).

**What is proved, collected** (all HAND, unread; given book Ch. 6):
- Thm A: selection by growth, `c < κ`.
- Thm B: (B) ⇒ convergence.
- The bordering identity and the telescoping series.
- Lemma D: Kneser's slog is holomorphic on `|x| < |L|`.
- R1 and R2: near-invariant limits lie in the first-mode space.
- Thm S: shape rigidity under (BW).
- Thm R: (BW) plus weak amplitude summability ⇒ convergence.

The single open input is (BW), verified numerically with wide margins for exp and for the Möbius model.

## Universality for `e^x + εe^{2x}` and the draft paper (2026-11-23)

`plan/matrix_feps.py` runs the matrix method for `f_ε`. It needs `f(0) = 1 + ε < |q_ε|`, i.e. `ε ≲ 0.24`. The reference is `a_{480}`.

| ε | κ_ε = Re(2πi/ℓ) − 1 | local rates (`N = 60..160`) | one-mode residual | (BW), max at `k ≤ 2` |
|---|---|---|---|---|
| 0.05 | 3.204 | 3.232, 3.230, 3.234, 3.260 | 2·10⁻⁷ | 0.5–3.1 |
| 0.1 | 3.002 | 3.11, 2.94, 3.07, 3.18 | 6·10⁻⁷ | 2.0–7.3 |
| 0.2 | 2.706 | 2.74, 2.69, 2.67, 2.78 | 1.4·10⁻⁶ | 0.7–6.7 |

The rate at `N = 240` is lifted by the reference error. So the exponent rule (`κ` = Re of the end exponent minus 1), the
one-mode error and (BW) all hold off the exp family as well.

**Draft paper:** `papers/intuitive/intuitive.tex` (6 pp; added to `build.sh`), "The intuitive slog and Kneser's slog: convergence of
the matrix method, reduced to one a priori bound". Contents: Lemma D, Thms A, B, S, R, the bordering proposition, the numerics,
and the open problem (BW). Citations to the monograph are by result name. The proofs are unread.
- **Exp (BW) at larger `N`** (reference `N = 560`). `N = 280, 320, 400`: `‖W_N‖_c/|C_N|` = 5.18, 2.87, 6.48 at `c = κ` (`k ≤ 2`), and the same order at
  `c = κ+1, 2κ`. The high-frequency part `max_{k>N/2}` at `c = κ` is 0.46, 0.39, 0.28, **decreasing**. So for exp there is no growing
  bulge at `c = κ`; the Möbius model has a slow `0.9 ln N` there.

## Outside reading of the draft (2026-11-23): (RG), the boundary layer, nonsingularity, an exact contour identity

An outside reading of `papers/intuitive` proposed reformulations and a route. Checked one by one:

1. **Log-composition form.** The system is `W_N(1+t) − W_N(log(1+t)) = O(t^N)`. CORRECT, but it is the defect condition
   `ΔW_N = O(x^N)` composed with the germ `x = log(1+t)`. The expansion point `t = 0` is not the fixed point of `g(t) = log(1+t) − 1`
   (`g(0) = −1`), so it gives no new local dynamics. Nothing gained.
2. **Resonances.** `(z−L)^{−s}` is invariant to leading order iff `L^{−s} = 1`, i.e. `s = mβ`. The exponents are
   `Re(mβ) − 1 = κ, 2κ+1`. CORRECT, and it is exactly the content of R2 / Thm S (window `c < 2κ+1`).
3. **Periodic form.** `F_N = W_N ∘ a^{-1}` has `F_N^{(j)}(1) = F_N^{(j)}(0)` for `j ≤ N−1`. CORRECT.
   - For `f = x+1` the near-invariants are `B_{N+1}(x) − B_{N+1}(0)` (Bernoulli). That is a good heuristic: the first harmonic
     dominates.
   - The `N`-fold integration by parts is correct but gives no bound.
   - **New, exact (from this):** see the contour identity below.
4. **(RG) ⇒ (BW).** `max_{|z|=r}|W_N| ≤ A|C_N|(1−r/R)^{−σ}` gives (BW) with `c = σ`, by Cauchy at `r = Rk/(k+1)`. CORRECT.
   - Conversely `(BW_c) ⇒ (RG_{c+1})`, so (RG) is (BW) up to one exponent.
   - **Adopted as the target form.**
   - NUM (`matrix_layer.py`): (RG) HOLDS already with `σ = κ+1` (δ = 0). The supremum is 3.67 → 5.23 for N = 60 → 320. It
     increases to the outer (mode) limit from below (≈ 5.05 at `1 − r/R = 1/8`, bounded as `r → R`).
5. **Boundary layer (LP)** with the sharp-truncation profile `Φ_β(ζ) = Γ(β)^{-1}∫₀¹e^{−tζ}t^{β−1}dt` at scale `1/N`: **FALSE (NUM).**
   - The ratio `W_N(L(1−ζ/N)) / (N^β C̄_N Φ_β(ζ))` depends on ζ. At ζ = 0 it decays as `48.3/N`.
   - `|W_N(L)| = (1.13…)|C_N|N^κ` (N = 50..400: 1.175, 1.148, 1.136, 1.129), one power below `N^{κ+1}`.
   - The real structure is the **coefficient profile**: `|w_k|k^{−κ}|L|^k/|C_N|` sits on the outer plateau ≈ 1.25 up to a
     *soft, sublinear* cutoff `K_N`, then falls far below it.
     - The half-plateau point: `K_N/N = 0.75, 0.52, 0.43` at N = 100, 200, 400.
     - The top coefficient lies `~e^{−0.14N}` below the plateau.
   - So the layer near `L` sits at distance `~1/K_N ≫ 1/N`, and its profile is NOT the truncation of `(1−z/L)^{−β}`.
   - (BW_κ) with B ≈ 8 throughout (the maximum is at `k ≤ 2`).
   - The danger the proof must exclude (mass escaping to the critical circle) is absent, and the opposite holds: the tail is
     *suppressed*.
6. **Hermite–Padé form** `(W(e^x) − W(x))/(e^x − x) = Σ_j p_j Σ_ℓ e^{(j−ℓ)x}x^ℓ`. CORRECT (geometric sum), a reformulation.
7. **Bookkeeping.**
   - Nonsingularity: `D_N = det[k^n − n![k=n]] ≠ 0` **certified exactly for every N ≤ 200** (python-flint `fmpz_mat`, 6 min).
     For the larger N used, an Arb solve certifies invertibility. It is a standing hypothesis beyond that.
   - Thm R's summability: with `σ = κ+1` (numerically enough), `Σ N^{−κ−1}·N^{1+ε}` converges because κ > 1. Still NUM.

### Exact contour identity (PROVED, given Kneser's `tet = a^{-1}` holomorphic on the closed strip `0 ≤ Re u ≤ 1`, → `L`, `L̄` at `±i∞`)

Let `F_N = W_N ∘ tet` and `D_N(u) = F_N(u+1) − F_N(u) = (ΔW_N)(tet u)`. Integrate `F_N e^{−2πimu}` around `[0,1] × [−T,0]` and use
periodicity of the exponential: the bottom side is `O(e^{−2πmT})`, and the vertical sides combine to give `D_N`. For `m ≥ 1`,

    F̂_N(m) = i ∫_0^∞ D_N(−is) e^{−2πms} ds,       so   C_N = 2i ∫_0^∞ (ΔW_N)(tet(−is)) e^{−2πs} ds,

and the Cauchy formula with the periodic kernel `π cot π(t−u)` gives, for `0 < Re u < 1`,

    W_N(tet u) = Re W_N(L) + (1/2i) ∫_{−i∞}^{i∞} D_N(v) cot π(v − u) dv .

So `W_N` on the fundamental region `tet(strip)` (a spiral band into `L` and `L̄`) is determined by its **defect on the curve
`Γ = tet(iℝ)`** from `L̄` through 0 to `L`. Off that band, `F_N(u+n) = F_N(u) + Σ_{j<n} D_N(u+j)`.
- Bernoulli check (`tet u = u`, `D = σu^N`): `F̂(m) = iσ(−i)^N N!/(2πm)^{N+1}`, which is correct.
- Meaning for (BW): `D_N = σ_N x^N + …` is tiny near 0 and vanishes at `L` (`ΔW_N(L) = 0`). The weight `e^{−2πs}` against
  `|tet(−is)|^N` puts the saddle at `s ≈ (ln N)/Im L`, i.e. at distance `~1/N` from `L̄`.
- So the amplitude, and through the kernel the singular growth, is decided by `D_N` in one region only: the end of `Γ` near
  the fixed points.
- This replaces "the polynomial near the critical circle" by "the defect on one curve". It is a candidate starting point for a
  proof of (RG), not yet one.

**Status of the route.** Target = (RG) with `σ < 2κ+1` (numerically `σ = κ+1` works). The sharp-truncation parametrix is
ruled out. The open question is the mechanism of the soft cutoff `K_N = o(N)`.

## The layer law (2026-11-23; `matrix_layer.py scaling|collapse`)

**Scale.** The layer at `L` sits where the one-mode error stops being small. With `c_N ≈ c_∞N^{1−β̄}` and the mode
`e^{−2πia} ≈ A(z−L)^{−β}`, the condition `c̄_N ξ^{−β} ≍ 1` gives the complex scale

    ξ_N = N^{1/β − 1},     |ξ_N| = N^{−(1 − Im L/2π)} = N^{−0.7872}.

**Fixed-point value (NUM, 3 digits).** `a_N(L) = (1/(2πi) − 1/L)·log N + const`.
- Measured slopes: −0.1643+0.5362i, −0.1680+0.5507i, −0.1683+0.5498i; predicted −0.1684+0.5486i.
- So `a_N(L) ≈ a(L + ξ_N)`: at the fixed point, the matrix slog equals Kneser's slog at the layer point.

**Exact (bordering):** `W_N(L)/C_N = (a_{N+1}(L) − a_N(L))/(c_{N+1} − c_N)`. Hence
`|W_N(L)| ≈ 1.126·|C_N|N^κ`; measured 1.175, 1.148, 1.136, 1.129.

**Telescoping (exact, any polynomial q):** `q(z) = q(L) + Σ_{j≥1} (Δq)(log^{∘j} z)` on the basin of L under the principal log.
- For `a_N` the summand is `Δa_N = 1 + R_N`. It is ≈ 1 off the layer and switches to 0 at L (`Δa_N(L) = 0`).
- That switch is what regularises the log singularity.

**Collapse.** Put `z = L − Lηξ_N`.
- The switch `S_N(η) = Δa_N(z)` converges to 4 digits by N = 200:
  - `S(0) = 0`, `S(½) = .5220+.0916i`, `S(1) = .7907+.0823i`, `S(2) = .9687+.0279i`, `S(4) = .9998+.0009i`;
  - `−log|1−S| ≈ 1.6η`, slightly superlinear.
- `G_N(η) = W_N(z)/(C̄_N N^{β−1})` converges more slowly (`G(0)`: .190+1.160i → .274+1.098i, N = 50 → 300).
  - It decays like the outer mode `η^{−(κ+1)}` for η ≫ 1.
  - It is capped for η ≲ 1.

**Consequences.**
1. (RG) with `σ = κ+1` is the statement "outer mode for `|z−L| ≫ |ξ_N|`, cap `≍ |C_N|N^κ` inside". The two regimes match at
   `|ξ_N|`. Inside the layer (δ ≤ |ξ_N|) the cap `|C|N^κ` lies below `|C|δ^{−κ−1} ≥ |C|N^{0.787(κ+1)} = |C|N^{3.50}`, so (RG)
   holds there with room.
2. The soft cutoff is `K_N ≍ 1/|ξ_N| = N^{0.787}`.
3. The whole layer is governed by one universal function, the switch `S(η)`. A proof of (RG) can therefore be organised as:
   - (O) the one-mode error law, uniform down to `|z−L| ≥ M|ξ_N|`;
   - (I) an inner bound `|S_N| ≤ B` on `|η| ≤ M`, which by telescoping caps `a_N` and, via bordering, `W_N`.
4. Open: identify `S(η)`, the scaling limit of the defect `1 + R_N` at `L`. It should be the solution of a parameter-free inner
   problem. It is the natural candidate for the "local parametrix" the paper asks for.

### The switch as a Laplace transform; the coefficient profile (2026-11-24; `matrix_layer.py coeff|big`)

**Laplace form.** In `z = L(1−ηξ_N)`, `(1−ηξ_N)^k ≈ e^{−kξ_Nη}`, so the inner limit is a Laplace transform of the scaled coefficients:

    a_N(z) ≈ Σ_k s_k L^k e^{−(kξ_N)η}.

- Write `s_k = 2Re(P_k L^{−k})` with `P_k` the slowly varying L-part, fitted locally, and put `h_N(k) = −L k P_k`.
- For Kneser's `a`, `h ≡ 1` up to `O(k^{−Re β})` (the log). The error mode adds `∝ c̄_N (kξ_N)^β`, which is O(1) at `k ~ |ξ_N|^{-1}`.
- So `S(η) = A(Lη) − A(η)`, with `A` the Laplace transform of the limiting profile `h(τ)`, `τ = k|ξ_N|` (rotated by `arg ξ_N`).

**NUM, `h_N(τ)` (N = 100, 200, 400):**

| τ | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 |
|---|---|---|---|---|---|---|
| 100 | .756+.185i | .954 | .865−.093i | .381−.447i | −.180+.257i | – |
| 200 | .970+.021i | .990 | .859−.065i | .362−.354i | −.135+.087i | – |
| 400 | .990+.006i | .991 | .848−.042i | .345−.277i | −.100+.015i | .0002 |

- It collapses in τ: the profile is 1 up to τ ≈ 1, falls through 0 near τ ≈ 1.6–2 with slight ringing, and is ≈ 0 by τ = 3.
- That is a compactly supported profile, so `1 − S` decays exponentially at a rate of about the edge: measured `−log|1−S| ≈ 1.6η`.
- The cutoff is a FIXED τ (≈ 1.6), so `K_N ≈ 1.6/|ξ_N| = 1.6·N^{0.787}`. The earlier "K_N/N = 0.75, 0.52, 0.43" is
  `1.6/(N|ξ_N|)` (N|ξ_N| = 2.67, 3.09, 3.58).

**N = 600** (`big`):
- `h(1) = .843−.028i`, `h(1.25) = .642−.122i`, `h(1.5) = .341−.234i`, `h(1.75) = .025−.207i`, `h(2) = −.077`, `h(2.5) = −.003`,
  `h(3) = −8e−5`, `h(3.5) = 4e−7`.
- So the edge is SMOOTH: midpoint `τ_c ≈ 1.37`, width ≈ 0.4, Gaussian-like tail (log|h| falls by 3.7, then 5.3, per half step).
- It converges slowly in N (τ = 1.5: .381, .362, .345, .341).
- `S_600 = S_300` to 5 digits (the Laplace transform smooths the profile).
- Slope of `a_N(L)` from 400 to 600: −.1686+.5494i (prediction −.1684+.5486i).

**Why `K_N ≪ N` (structural).** Row n of the system weights `s_k` by `k^n/n!`, which is negligible for `k ≈ K_N` once `n ≫ eK_N`. So:
- rows `n ≲ eK_N` determine the main coefficients (the profile `h`);
- rows `eK_N ≲ n < N` determine only a tail, `k ≳ n/e`, which is far below `|L|^{−k}/k`.

The system splits into a main block of size `≍ K_N` and a far block. Caution: the main block is NOT a matrix slog of size `≍K_N` (that one
would have its own layer at `K_N^{0.787}`). The feedback of the far rows through the tail is what fixes `τ_c`, and it is what an
inner-step proof must capture.

### Universality of the layer (2026-11-24; `matrix_layer_feps.py`)

For `f_ε = eˣ + εe^{2x}` (ε = .05, .1, .2; κ = 3.20, 3.00, 2.71), N = 100, 200, 400:

1. **Layer law: universal.** The slope of `a_N(q)` in log N is `1/(2πi) − 1/ℓ` to 2–3 digits.
   - ε = .05: −.1457+.5071i vs −.1452+.5099i;
   - ε = .1: −.1344+.4751i vs −.1338+.4777i;
   - ε = .2: −.1279+.4296i vs −.1261+.4307i.
2. **The profile `h(τ)` is (nearly) the same function for all four maps** in `τ = k|ξ_N|`. The edge midpoint is ≈ 1.37 and the
   zero crossing ≈ 1.75 in every case. The differences (≤ .05, e.g. h(1) = .848, .835, .826, .794) are of the order of the
   finite-N drift.
3. **The switch `S` is not the universal object.** `S(η) = A(λη) − A(η)` contains the multiplier `λ = e^ℓ`, so it shifts with
   the map (Im S(1) = .082, .095, .105, .117). The universal object is `h`, or equivalently the inner function `A`.

**Decision.** The inner problem is local and shared by the exponential-type class, so the model route is open. All of these maps
have integer-frequency columns: `f_ε^k = Σ_j C(k,j)ε^j e^{(k+j)x}`. So the exact Laplace/Padé form generalises:

    Σ_k s_k Σ_j C(k,j)ε^j/(z−k−j) − Σ_m m! s_m z^{−m−1} = 1/z + O(z^{−N−1}),

and the inner problem should live at `z ~ k ~ |ξ_N|^{−1}`, inside it.
- Next: derive the equation for `h` from this form at that scale.
- A useful control: the Möbius class (rational columns), where the coefficient picture is different (bulge at k ≈ 0.8N).

## The equation for h: WKB form and a Legendre eikonal (2026-11-24; `matrix_layer.py wkb`)

**Empirical form (NUM, N = 600).** Unwrapping `log h` along k shows that `−log h_N(k)/(kξ_N)^β` is constant over the window
τ ∈ [0.6, 2], at `≈ −0.0086 + 0.1221i`, while `log h` runs from −0.02 to −2.6−3.2i. Since `ξ_N^β = N^{1−β}`, this is a WKB form:

    s_k ≈ 2 Re[ −(e^{−kL}/(Lk)) · exp(−N φ(k/N)) ],      φ(x) = b x^β + …,     b_exp = −0.0086 + 0.1221i.

- The pure stretched exponential grows along the ray beyond the physical range (k > N), so it describes the window, not the
  whole profile.
- Check: the switch predicted from it, `S(η) = −(1/L)∫_0^{2.3} e^{−bt^β}(e^{−tLη} − e^{−tη})dt/t` (along the ray arg ξ_N),
  matches the measured S to about 1e-3:
  - S(½): .5214+.0910i vs .5221+.0920i;
  - S(1): .7896+.0823i vs .7907+.0828i;
  - S(1+i): 1.1382+.3265i vs 1.1419+.3267i.

**Derivation (formal).**
1. Put the ansatz into row n (`Σ_k s_k k^n/n! = s_n`, n ≥ 1). The L- and L̄-parts decouple.
2. With `k = Nx`, `n = Ny`, `n log k − log n! = N[y log(x/y) + y] + O(log N)`. A saddle point in x gives the **eikonal**

       max_x [ y log(x/y) + y − xL − φ(x) ] = −yL − φ(y).

3. Equivalently, with `ψ(x) = Lx + φ(x)` and the saddle relation `y = xψ'(x)`,

       ψ(xψ'(x)) = ψ(x) + xψ'(x)(log ψ'(x) − 1),

   or, with `g(X) = ψ(e^X)`: `g*(y) + g(log y) = y log y − y` (`*` the Legendre transform).
4. **φ ≡ 0 solves it exactly**, because `log L = L`. That is the infinite system, whose solution is Kneser's slog.
5. **Linearisation** (envelope theorem): `φ(Lx) = φ(x)`. So `φ = Σ_m b_m x^{mβ}`, since `L^β = 1`. This single relation yields:
   - the resonant exponent β;
   - the layer scale (`Nφ ≍ 1` ⇔ `k ≍ N^{1−1/β}`, i.e. `ξ_N = N^{1/β−1}`);
   - the error law `c_N ∝ b̄N^{1−β̄}`.
6. **Second order:** `φ = b x^β + (b²β²/(2(L−1))) x^{2β−1} + …`. Parameter-free given b, this predicts the drift of the
   effective b across the window. Imaginary part, measured vs predicted: .1285 vs .1300 (x = .5), .1556 vs .1603 (.75),
   .1801 vs .1777 (.83). The real parts are off by ≤ .012 (third order and the 1/N prefactor).

**What fixes b.**
- The eikonal leaves the periodic data `b_m` free. At first order they are the outer harmonic amplitudes, `b_m ∝ c_N^{(m)}ξ_N^{−mβ}`.
- The rows reach the coefficients through the saddle `x = y/L`, so the saddles only probe `x ≤ 1/|L| ≈ 0.73`.
- The coefficients in `(1/|L|, 1]`, and with them b, are set by the endpoint terms at `k = N` (the truncation).
- So b, equivalently `c_∞`, is a boundary-layer constant at the top. It is map-dependent:
  `b ≈ .122i` (exp), `.144i`, `.162i`, `.19i` (ε = .05, .1, .2), with small negative real parts.
- So the CLASS shares the form `exp(−b t^β)`, not a single function. That corrects the "same h" reading of entry (30): the
  near-coincidence in τ comes from larger b pairing with smaller β.

**For the proof.**
- The inner step is now concrete. Construct the WKB approximant `ŝ_k = 2Re[−e^{−kL}e^{−Nφ(k/N)}/(Lk)]`, with φ the solution of
  the eikonal (plus a top boundary layer). Show that its residual in the system is small. Then a stability estimate for the
  correction is needed.
- (BW) becomes a statement about the rate function: `Re φ(x) ≥ −O(1/N)` on (0, 1]. The data hold it (|h| ≤ 1, decay beyond the
  edge).
- Stability remains the hard part (no spectral gap). The perturbation is now relative to an explicit approximant, not to zero.

## b: value, meaning, and what the WKB form says about (B) (2026-11-24; `matrix_layer.py bconv`)

**Value (NUM).** `b_N` (second-order law at x = 0.3) for N = 100 … 600:
- Re b: −.0124, −.0140, −.0141, −.0113, −.0096, −.0081, with `Re b·√N ≈ −0.195` constant;
- Im b: .1295, .1254, .1227, .1225, .1223, .1220;
- so **`b_∞ ≈ 0.1208i`**: `Re b → 0`, and the limiting amplitude appears to be purely imaginary.

The constant of `a_N(L)` is `a_N(L) − (1/(2πi) − 1/L)log N → 0.4240+1.0441i`.

**Meaning.** First order of the WKB form = the error law.
- Matching the L-singular parts gives `c̄_∞ = 2bΓ(β)/(L·A_L)`, where `A_L = lim_{z→L}(1−z/L)^β e^{−2πia(z)} = −1.104−11.786i`
  (from the series of `e^{−2πia}`, Richardson at k ≤ 60).
- That predicts `c_∞ = −0.1354+0.0410i`; measured `−0.1368+0.0352i`.
- So **determining b is determining the error-law constant `c_∞`**. Both are fixed by the top boundary.

**What fixes b (formulated, not solved).**
- For row `n = yN`, the summand `s_k k^n/n!` is largest at the end `k = N`, by a factor `≈ e^{N(1 − …)}` relative to `s_n`.
- So the top coefficients must cancel these end terms. Their generating function `Q(q) = Σ_j s_{N−j} q^j` must be exponentially
  small on the arc `q = e^{−y}`, `y ∈ (y_0, 1)`.
- That is a weighted Chebyshev / equilibrium problem for a polynomial of degree ≈ N, small on an interval. Its solution sets
  `Re φ` near x = 1 (measured: the top coefficient ≈ `e^{−0.14N}` below the plateau) and, by matching into the eikonal, b.
- This is the potential-theoretic (Riemann–Hilbert) core of the problem. A closed form for |b| ≈ 0.1208 has not been identified.

**Consequence for the bounds (formal WKB prediction).**
- At first order `Re φ(x) = |b| x^{κ+1} cos(arg b + Im β·log x)`. That changes sign whenever `log x` moves by `π/Im β = 2.97`, so no
  `b ≠ 0` keeps `Re φ ≥ 0` on (0, 1].
- With `b ≈ 0.12i`, `Re φ < 0` on `x ∈ (0.0026, 0.051)`. The linear regime is exact there (`|φ| ≤ 10⁻⁶`).
- So `|h_k| = e^{−NRe φ}` reaches `exp(1.9·10⁻⁸·N)` at `k ≈ 0.04N`.
  - Invisible for N ≤ 10⁶: it is about 10⁻⁵ at N = 600, below the fit noise.
  - It grows without bound as N → ∞.
- Hence the uniform bounds **(B), (BW), (RG) are predicted false for N ≳ 5·10⁷**.
- In `k`: `|h_k| ≤ e^{δ₀k}` with `δ₀ = max|b|x^{κ}|sin| ≈ 4.8·10⁻⁷`, attained at x ≈ 0.039.
- Two further consequences:
  - Convergence on `|x| < |L|e^{−δ₀}` is unaffected.
  - On the annulus `|L|e^{−δ₀} < |x| < |L|` (relative width 5·10⁻⁷), `a_N` is predicted to diverge at rate `e^{O(10⁻⁸)N}`.
- Deeper negative windows (`x ≈ 0.04·e^{−5.94j}`) give even smaller rates.

**Restated reduction (Theorem B′, same proof).** Suppose:
- (B_δ): `|s_k^{(N)}| ≤ C_δ k^c|L|^{−k}e^{δk}` for some `δ < log|L|`, which dominates the rows;
- (B_pt): `limsup_N |s_k^{(N)}| k^{−c}|L|^k ≤ C` for each k, uniformly in k, which is what the selection by Theorem A needs.

Then `a_N → a` locally uniformly on `|x| < |L|e^{−δ}`.

The proof: a diagonal subsequence; the limit bound from (B_pt), then Theorem A; row-wise domination by
`C_δk^{c+n}(e^δ/|L|)^k/n!`. The WKB picture is consistent with (B_δ) for every `δ ≥ δ₀`, and with (B_pt), since
`h_k → 1` for fixed k. Theorems S and R should be restated the same way. The target for a proof is (B_δ) + (B_pt), not (B).

## The top boundary (2026-11-24; `matrix_top.py`): partly solved

**1. The bulk is universal; b scales out (solved, formal + NUM).**
- With `ψ = x(L + G(w))`, `w = b x^{β−1}`, the eikonal becomes an equation in w alone:

      V·(L + G(wV^{β−1})) = L + G(w) + V(log V − 1),     V = L + G + (β−1)wG',     G = w + g₂w² + …

- The linear coefficient at order m is `L^{1−m} − 1 ≠ 0`, so G is unique: `g₂ = −0.0308−6.960i`, `g₃ = −85.08+0.70i`, …
  (computed to m = 50).
- G has radius `|w*| ≈ 0.0324` (Domb–Sykes), with the singularity on the ray +i.
- With the measured b, `b_eff(x) = bG(w)/w` matches the data to ~10⁻³ for x ≲ 0.45, with no further parameter.
- So the whole bulk profile is **one universal function G and one number b**.

**2. b is NOT the singularity of G.** `w* ≈ 0.032i` while `b ≈ 0.121i`, although both lie on the ray +i. The real path
`w(x) = b x^{β−1}` spirals past `w*` (at x ≈ 0.68, 0.4 rad off its ray) and ends at `w = b`. (That conjecture is refuted.)

**3. Top layer (NUM).**
- Near k = N the coefficients are real and alternating, with **`s_{N−j} ≈ s_N(−λ)^j/j!`**, `λ = νN`.
  - `ν` = .621, .550, .535, .526 at N = 200 … 600, decreasing, limit ≈ 0.51–0.52.
    **Corrected 2026-12-20:** not a monotone sequence but samples of an oscillation in N; see "The top layer oscillates".
  - The top coefficient has `|s_N| ≈ |L|^{−N}e^{−0.2266N}/N`, stable to 3 digits from N = 200 on.
- The two complex branches (phase `±Im L` per step) give way to one real branch (phase π). A turning point lies near x ≈ 0.9.

**4. The top is a collective cancellation, not a local layer (NUM).**
- In row `n ≥ N/2` the partial sums over `k ∈ (0.73N, 0.9N]` and `(0.9N, N]` are each ≈ 10¹⁴⁸ (N = 600). They cancel to
  `|s_n| ≈ 10⁻⁴⁵ … 10⁻¹⁴²`, about 290 digits.
- The Poisson layer alone would leave `e^{0.26N}`.
- So the coefficients on the saddle-free region `x ∈ (1/|L|, 1]` must make the moments `Σ_k s_k (k/N)^n`, `n ∈ [y_a N, N)`,
  cancel collectively. That is a weighted Chebyshev / equilibrium problem on that interval, and its solution fixes `ν`, `|s_N|`,
  and through the matching at `x = 1/|L|`, b.

**Status.**
- Solved: the bulk (G universal; one free constant b).
- Measured: the top (Poisson layer, `ν ≈ 0.52`, `|s_N|` rate 0.2266).
- Formulated, not solved: the equilibrium problem fixing b. Its natural tool is the g-function of a Riemann–Hilbert analysis
  for the moment problem with nodes `k/N` on `(1/|L|, 1]`.
- The coefficients cached at 110 digits cannot resolve the row cancellations (≈ 290 digits needed). A numerical study of the
  top needs `str(400)`-digit caches.

## The top layer oscillates (2026-12-20; `matrix_dual.py`): NUM, with one exact step

**1. The factorisation (exact, elementary).** On the nodes `k = 1..N` write `s_k = q(k)·w_k` with the Lagrange weights
`w_k = (−1)^{N−k}/((k−1)!(N−k)!)`. This is the form used for polynomials orthogonal on discrete nodes. Near the top
`w_{N−j}/w_N ≈ (−N)^j/j!`. So the alternating Poisson law of item 3 above is the weight. What was measured as `ν` is the slow factor
`r(N) = q(N−1)/q(N)`.

**2. `r(N)` does not converge monotonically (NUM, exact rational solutions).** Examples: 0.604, 0.519, 0.549 at N = 200, 201, 202, and
0.862 at N = 232. Fitted on N = 110–160 only:

    r(N) ≈ ν + a·cot(π(cN + δ)),   ν = 0.523, a = −0.013, c = 0.4691, δ = 0.11.

- Held out (15 values, N = 171–302): median error 0.0043, against 0.0114 for a constant. It is poor close to the poles (N = 232, 245).
- It gives 0.547, 0.536, 0.526 at N = 300, 400, 600, against the recorded .550, .535, .526. N = 200 lies next to a pole.
- `c` agrees with an independent count: q gains 0.4698 sign changes per unit of N.

**3. Reading (not proved).** The *sign changes* of q on the nodes occur at about 0.57 per node up to x ≈ 0.9, which is
`1 − Im L/π`, as the bulk form `s_k ~ Re e^{−kL}` requires. Above that there are normally none. When `cN + δ` passes an integer, a new
one enters from the top. Then the leading amplitude passes through zero, and r(N) spikes. (Sign changes are not a count of zeros: see 4.)
- So `c` is the total phase of the oscillating region divided by π. It is one real equation between the bulk (G, b) and the
  turning point. It has not been computed from them.
- The "top rate 0.2266" oscillates too: 0.218–0.235 for N = 200–302.

**4. Does the theory of discrete orthogonal polynomials apply? No, not as it stands (2026-12-20).**
Read: Baik–Kriecherbauer–McLaughlin–Miller, arXiv:math/0310278, §1.1 (their standing assumptions). The factorisation in item 1 is their
formula (11).
- *Exact facts.* `R_N(z) = Σ s_k/(z − k) = q(z)/Π(z − k)`, so q is the numerator of the rational function already used in this file.
  Since `Σ s_k = 1` (row n = 0), **q is monic of degree exactly N − 1**, and the sum of its zeros is `N(N+1)/2 − s_1` (row n = 1).
- *Zeros* (`matrix_dual.py --zeros`, ball arithmetic). One real zero is certified beside the node k for all k = 2..N except k = 2, 4, 6,
  at N = 30, 60, 100, 160. First-order distance `|s_k/R_reg(k)|`: about 10⁻¹¹ at mid-range and 10⁻³⁷ at the top for N = 160. At N = 30, 60, 100 a
  root finder gives all N − 1 zeros real.
- *Their assumptions fail.*
  1. They need orthogonality to low powers against given positive weights. Here no row vanishes: `Σ s_k kⁿ = n!·s_n`, with the unknown on the right.
  2. They need degree ≈ cN with a fixed c < 1. Here it is N − 1, i.e. c → 1. At that degree every vector with sum 1 has the form `q·w`, so
     the form alone contains no information.
- **Corrects an earlier version of the same day**, which inferred 0.57 zeros per node and said the bound of one zero per node is not
  active. The opposite holds: nearly every gap is filled, and the information is in the exponentially small distances, which are the s_k again.
- *What the failure says.* The missing tool must handle a **self-referential** moment problem: the n-th moment is given by the n-th unknown.
  Items 1 and 2 above do not depend on this theory and stand.

## Convergence by Unal's method (2026-12-20): HAND, unread, conditional on his Proposition 6

Source: E. Unal, Zenodo 25332789 (`LITERATURE-2026-10.md` §20.1). He proves convergence for the truncated equation of `1/slog′` (weight 1). Below, the
same argument is run for the slog system itself (weight 0). **The method and the geometry are his; only the changes are ours.**
Notation is his: `E = exp`, charts `X` (inside) and `Y` (outside) of the unit circle, tips `u, ū`, `d(w) = |(w−u)(w−ū)|`, `𝕌 = X(𝔻) ∪ E(X(𝔻))`,
`K = σ + iτ = 2πi/(1 − L/2πi) = 0.5113 + 7.9491i`, `D = K − 2πi`, `α = 1 − Im L/2π`.

**Input used as a black box:** his Proposition 6 (existence and properties of `X, Y`). It does not mention the polynomials. Lean-checked here: **Lean built here 2026-12-20** (`~/lean-checks/finite-julia-tetration`, commit cb14abe, Lean 4.24.0, Mathlib f897ebc): all 362 modules built, no `sorry`; `#print axioms` gives only propext, Classical.choice, Quot.sound for `Preprint.geometry`, `julia_kneser_limits`, `finite_julia_tetration`, `finite_julia_angular_divergence` and six more; kernel replay: 5,237 declarations (4,407 theorems), project axioms none. Schanuel enters only as a hypothesis of the separate `Schanuel.*` lemmas. Logs in `logs/`.
The Lean form gives `ChartContact` (either `Y = X` or `Y = E∘X`) at each regular circle point; which arc carries which is fixed by `corner_minus` (`Y = X` at −1) and `corner_plus` (`Y = E∘X` at 1) in `Tip/EdgePeak.lean`, which is all step 3 needs.

**Claim T.** `M_N` is non-singular for every N, and `a_N → slog + 1` (Kneser) locally uniformly on a complex neighbourhood of `[0, 1]`. So `s_k^{(N)} → s_k` for each k.

**Claim D.** There is `s > 1` with `max_{|z|=|L|}|a_N| > s^N` for all large N. So **(B) and (B\*) are false**.

### Steps
0. **Non-singular.** `M_N = V − S`, `V = (kⁿ/n!)` with nodes 1..N. `det V = 1`, all minors of V are ≥ 0, and each selected entry of `−S` sits one row below
   its column index, so the signs cancel (his Lemma 3). Hence `det M_N ≥ 1`. (Exact for N ≤ 30: `weight0_multiplier_check.py`.)
1. **Weight.** Fix `0 < γ < 1/2` and `B_N = max_{|w|≤1} d(w)^γ max(|a_N(X)|, |a_N(E∘X)|)`. Suppose `B_N → ∞` along a subsequence. Put `f = a_N/B_N`. Then
   `f(Ez) − f(z) − 1/B_N = O(z^N)`: the inhomogeneous term tends to 0. (`slog` has only a logarithm at L, so any γ > 0 admits it. `1/B_N` is why no separate treatment is needed.)
2. **Interior limit is 0.** A limit f on 𝕌 is real with `f∘E = f` and `d^γ|f∘X|` bounded. At the tip `f(Z_*(v))` is D-periodic and `O(e^{−γ Re v})`. Since
   `Re(2πi/D) > 3 > γ`, it is bounded there. His maximum principle (Prop. 7, step 3) applies to `J = f∘X` itself, so f is constant, and `f(0) = 0`.
3. **Regular arcs.** With `c = (f(X) − f(EX) + 1/B)/w^N` and `h = f(Y)/w^N`, the limits satisfy `c = h` through one arc and `c = −h` through the other. So `h²` and `c²`
   glue to a function on the sphere, `O(|w−u|^{−2γ})`. As `2γ < 1` it is constant, and the two signs force 0.
   *(This is where `slog′` would fail: for a 1-form the same step leaves a two-dimensional space. Weight 0 is the right choice.)*
4. **Tip, `N·t` bounded.** The rescaled limit Q is entire, K-periodic, `O(e^{−γx})` on his two bands and bounded on the left. The multiplier `1/L` becomes 1.
   With `F = e^{εv}Q`, `0 < ε < γ`, the rectangle identity gives `0 = ∫ |F̂₀(k)|² e^{−B} 2m(k) dk`, where
   `m(k) = cos(πε)·cosh(εσ + k(τ−π)) − cosh(kπ)·cos(ε(τ−π) − kσ)`.
   - `m > 0` for all k once ε is small. Near `k = 0`: `m ≈ ½(ε² + k²)(|K − iπ|² − π²)`, and `|K − iπ|² − π² = 13.50 > 0`. Away from 0: let ε → 0 and use `τ − π > π`.
   - Numerically `m > 0` for every ε tested in `[0.01, 0.49]`. So `Q = 0`, a contradiction.
5. **Tip, `N·t → ∞`.** `Q(v + D) = Q(v)` on a strip higher than `Im D`. His Lemma 11 needs `e^{iγ|D|²/Im D} ≠ 1`; here `γ|D|²/Im D = 1.823γ < 1`. Then
   `V(v + 2πi) = −V(v)`, which needs `−e^{2πiγ} ≠ 1`, i.e. `γ ≠ 1/2`. Both hold, so the peak vanishes. Hence `sup_N B_N < ∞`.
6. **Convergence.** `(a_N)` is locally bounded on 𝕌. Two subsequential limits differ by an f as in step 2, so they agree, and the whole sequence converges to some
   `a_*` with `a_*(Ez) = a_*(z) + 1`.
7. **The limit is Kneser's.** Let `P = A′(1)/A′` (his limit, holomorphic on 𝕌). `J = a_*′·P` has weight 0 and is invariant and real. At the tip
   `a_*(Z_*(v)) − v/D` is D-periodic and bounded, so J is bounded. By step 2's maximum principle J is constant, and `∫₀¹a_*′ = 1` fixes it: `a_*′ = A′`. ∎ (T)
8. **Claim D.** If D fails, then along a subsequence `a_N` is subexponential on `|z| < |L|`. By step 5 and his curve argument (§10.1) it is also subexponential near L. The
   residual `r_N = a_N∘E − a_N − 1` is `O(z^N)` at 0, so three circles make it exponentially small near L. But **`r_N(L) = −1` exactly**. Contradiction. ∎ (D)
   (Shorter than his proof for `p_n`.)

### What this does to the rest of this file
- **The target changes.** (B), (B\*) are false, so Theorem B is a true implication with a false hypothesis. The 2026-11-24 WKB section predicted exactly
  this (growth about `e^{1.9·10⁻⁸N}`, invisible for N ≤ 10⁶). Two independent arguments agree.
- **(B_δ) + (B_pt) are no longer needed** for convergence. (BW) and (RG), predicted false by the WKB, are not settled by Claim D.
- **Still open:** the error law (Conjecture C) and any rate; the size of `s`; other bases and `eˣ + εe²ˣ` (his charts and constants are for base e).
- Unaffected: Theorem A, Lemma D, R1, R2, the bordering and contour identities.

### Before it is used
1. A person reads steps 1–8 against his §§5–10. The steps most worth attacking are 3, 4 and 7.
2. ~~His Proposition 6 is checked~~ done 2026-12-20: Lean built, axioms clean, kernel replay passed (see top of this section).
3. ~~Rewrite `intuitive.tex`~~ done 2026-12-20: `intuitive/intuitive.tex` (9 pp) now proves Thm `thm:main` (convergence) and `thm:div` (divergence, (B) false), with Lemma `lem:mult`, `det M_N ≥ 1`, Thm A, bordering, numerics, Conj C; Thms B/S/R and the (BW) material dropped; old version in `intuitive/archive/intuitive-2026-11-24.*`. Still owed: book `kneser-chart.tex` sec:kneser-matrix and `remaining.tex` P7 wording (after the human reading).
