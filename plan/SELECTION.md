# Choosing between criteria — which property of Kneser's tetration is the definition?

*Created 2026-09-29. Register: **R2** (agreement), with R1 (coherence) as the test. Prior record read
first: *Uniqueness* §§2–3, 8 and atlas; `plan/GLUING.md` Steps 1–6; Framework Prop `conj`.*

## 0. The question, and what it is not

Every criterion that selects removes the one free periodic function (*Abel* Thm 3.1). At rank 4 all
known holomorphic criteria give Kneser's `tet`; at rank 5 two give different pentations (*Uniqueness*
§8, `|c_1| = 9.44·10⁻⁶`). No theorem can declare a criterion "correct". What can be closed:
(i) a classification of the natural criteria, (ii) a reason why they agree at rank 4 and split at
rank 5, (iii) a test (existence, coherence up the ladder) that one of them fails. If none fails, the
answer is two canonical hierarchies linked by the transition maps `M_n`.

External proposal reviewed 2026-09-29 (generic "criterion-selection research programme"). Kept: the
three-way split existence / uniqueness / naturality; the criterion lattice; rank coherence as the
discriminator. Corrected: the freedom is `F ∘ (id + p)` (`A ↦ A + p∘A`), not `F + p`. Dropped:
analyticity and monotonicity as lattice rows (atlas X2, *Half-exp* `rem:selection`); an extremal
functional `J[p]` (the solution set is a torsor, `p = 0` has no meaning without a reference solution,
and the programme's one variational principle already overrules chart choice, atlas X7).

## 1. How each criterion kills the periodic part (lattice, reduced)

Write `p(A) = Σ aₙ e^{2πinA}`. A criterion selects iff it forces `aₙ = 0` for `n ≠ 0`. Two mechanisms:

| mechanism | criteria | why the mode `e^{2πinA}` dies |
|---|---|---|
| **ends**: boundedness at `Im A → ±∞`, then Liouville | P1 (TK at `L`; `thm:tkP` at `P`), P3 (Fatou) | the mode grows like `e^{2π|n| |Im A|}` at one end |
| **monodromy**: single-valuedness at the fixed point | P2 (Koenigs at real `q`) | near `q` the mode is `χ^{2πin/log λ}`, branched unless `n = 0` |
| none (real-variable conditions) | Szekeres total monotonicity, height chart | act on neither; hence three different half-iterates (X5) |

*Real ends below η (R8), 2026-10-20.* A candidate third mechanism, "continue ⋄ in the base around η" (Li 2026,
Thm F), does not give a real rule: its boundary value `K^W_b` is not real on ℝ (`Im K^W_{√2}(1/2) = −1.189·10⁻⁴⁸`).
It measures the obstruction instead. See `~/book/record/REAL-ENDS-SELECTION.md`.

## 2. Naturality as equivariance (sketch, not checked)

*Claim.* On a class closed under real-analytic conjugacy and containing a map without fixed points,
no selection of half-iterates is equivariant under real-analytic conjugacy. *Sketch:* conjugate to
`T₁`; every `id + g` (`g` 1-periodic) commutes with `T₁`, so the selected half-iterate of `T₁` would
commute with all of them; the centraliser of that group is the integer translations, none a
half-iterate of `T₁`. So an equivariant criterion must use data on which that stabiliser is broken —
complex fixed-point structure. This excludes Szekeres and the height chart on principle; it does not
separate P1 from P2. Relation to Framework Prop `conj` (equivariance for one step): to be written.

*Restricted equivariance (2026-09-30, open).* The claim rules out equivariance under the whole
real-analytic conjugacy group. The live question is equivariance under the **stabiliser of the data a
principle uses**: for P1, conjugacies `C` holomorphic near `ℝ ∪ {L, L̄}`, real on `ℝ`, with
`C(L) = L′` a fixed pair of `C⁻¹∘F∘C`; for P2, conjugacies fixing the real fixed point `q`. Write
`𝔏_P(F)` for the chart a principle selects and `𝔊(Ψ) = Ψ⁻¹∘(w ↦ w + 1)∘Ψ`. Then `𝔊∘𝔏_P = id` always,
while `𝔏_P∘𝔊` is the identity only on `P`-selected charts (the torsor `Ψ + p∘Ψ`, *Abel* Thm 2.4). So
applying `𝔏_(α)` to `𝔊` of the (β)-chart measures the rank-5 disagreement directly: the transition
`𝔏_(α)(𝔊(Ψ_β)) ∘ Ψ_β⁻¹ = id + θ` with `θ` 1-periodic, and `θ ≢ 0` iff (α) and (β) differ — the same object as GLUING's `M_4⁻¹ = A_L∘pent_K = id + θ`.
Question: is P1 equivariant under its stabiliser and P2 under its own, and does any conjugacy in the
intersection of the two stabilisers intertwine them? A "no" would be a structural reason for the
rank-5 split, where the numerics (`|c₁| = 9.44·10⁻⁶`) give only the fact.

*The integral form (classical, not yet in a paper).* If `F` is the time-1 map of a flow of a vector
field `V`, the Abel chart is `Ψ(z) = ∫^z dζ/V(ζ)`, i.e. `Ψ′ = 1/V`, and `V = 1/Ψ′` is Julia's iterative
logarithm of `F`. So Abelization is integration of `1/V`, fractional iteration is flowing along `V`, and
the torsor ambiguity `Ψ + p∘Ψ` is the ambiguity in `V` (`V ↦ V/(1 + p′∘Ψ)`). Candidate home: a remark
beside *Abel*'s semiflow theorem (§ on semiflows through `f`).

## 3. Why rank 4 has one answer and rank 5 two

Kneser's `tet` has two characterisations:

- **(α) construction:** the fixed point to which the *inverse* map pulls the real line, regular
  iteration there, welded to be real. Rank 4: `log`-iterates of reals → `L` (GLUING Step 5).
- **(β) ends:** a real superfunction tending to a fixed point as `Im z → +∞` (TK, Paulsen–Cowgill).

At rank 4 both give `L`, and realness removes the unwelded regular superfunction at `L`. At rank 5:

- **(α) → `q₄`, i.e. P2.** `tet > id` on `(q₄, ∞)` and `q₄` is the only real fixed point (computed), so
  `slog`-iterates of every real `x > q₄` decrease to `q₄`. Not previously in the record.
- **(β) → `P`, i.e. P1 at `P`.**

*Kneser's construction at `q₄` returns `pent_L` (sketch).* The regular superfunctions at `q₄` are
`F_k(w) = Ψ(e^{(log λ + 2πik)w})`. For `k = 0` this is `pent_L`, real and `T`-periodic,
`T = 2πi/ln λ ≈ 3.368 i` (already GLUING Step 3). For `k ≠ 0`,
`F_k(w) = pent_L(w (log λ + 2πik)/log λ)`: a complex-linear reparametrisation. `F_1` decays at
`+i∞`, but its real-value set is a family of parallel lines, so the region above one of them is a strip,
not a cusp, and the welding is linear and returns `pent_L`. So at rank 5 (α) and (β) cannot both hold
for anything Kneser's construction produces.

**Open sub-question (α∧β).** Is there a real superfunction of `tet` that tends to `q₄` as
`Im z → ±∞` (branches `k = ±1`)? It would satisfy both characterisations and be the direct analogue
of Kneser's. Not produced by Kneser's construction (above); no obstruction known.

## 4. Step 1 — the menu of fixed points (done 2026-09-29)

`~/book/numerics/tet_fixed_points_wide.py` (seeded Newton) and `tet_fixed_points_count.py` plus a
dense-sampling recount (argument principle; stable at 4 000 / 16 000 initial samples per edge,
phase tolerance 0.2 / 0.05). Principal branch, upper half-plane, floating point.

| region | fixed points |
|---|---|
| `Re ∈ [−6, 2.5]`, `Im ∈ [0.02, 10]` | **1**: `P = 0.7648667181 + 1.5298974234 i`, multiplier `|μ| = 0.6726`, attracting |
| `Re ∈ [2.5, 2.9]`, `Im ∈ [0.02, 3]` | 0 |
| `Re ∈ [2.9, 3.0]` | 1: `2.9493898 + 0.6464926 i`, `|tet′| = 41.4` |
| `Re ∈ [3.0, 3.2]` | 1: `3.1378447 + 0.4678330 i`, `|tet′| = 127.3` |
| `Re ∈ [3.2, 3.5]` | **16** (Newton found one: `3.2247298 + 0.3929457 i`, `|tet′| = 237.5`) |
| `Re ∈ [2.5, 3.5]`, `Im ∈ [3, 10]` | 0 |
| further right (Newton only) | `3.7954 + 0.6773 i`, `3.9875 + 0.6882 i`, `4.1505 + 0.4831 i`, all repelling (`|tet′|` 77–241) |

Reading: `P` is the only attracting fixed point and `q₄` the only real one; the others are strongly
repelling complex pairs `Q_j`, accumulating rapidly to the right (count grows fast with `Re`;
presumably infinitely many). Each `Q_j` is formally a P1-type end (a branch of `log tet′(Q_j)` with
positive imaginary part always exists), but neither characterisation reaches it: (α) points to `q₄`,
and Kneser's welding at `Q_j` needs the reals in the `slog`-basin of `Q_j`, where they are not. So the
menu for a *constructible* principle stays `{q₄, P}`; for a uniqueness-only (TK relative to a domain)
principle it is infinite. The old scan's "only one in the rectangle" is confirmed in its rectangle.
Not checked: `Im > 10`, `Re < −6` (asymptotically `tet → L` there, so `tet(z) − z ≈ L − z ≠ 0`).

## 4a. Rank 6: rule (α) on the regular pentation (done 2026-09-29)

`~/book/numerics/pent_L_fixed_points.py`, `pent_L_inverse_orbit.py`. `pent_L(w) = Ψ(λ^{w+m*})`, `Ψ` to
cubic order at `q₄` (`a₂ = −0.62632419`, `a₃ = 0.48276584`), then `tet`-iterates.

- `m* = A_L(1) = 2.24817449…` (stable to `3·10⁻⁸` under the truncation `|s| < 10⁻⁵` vs `10⁻⁷`;
  `pent_L(0) = 1`, `pent_L(1) = e` to 10 digits). ~~_Uniqueness_ §8 prints `2.248184`~~ — **resolved 2026-09-29**: the paper prints `2.2481745…`
  (uniqueness.tex:595, correction note at :624; `2.248184` was the mean of `θ`, GLUING:162). Flag found stale 2026-10-04.
- Fixed points of `pent_L`, `Im ∈ [0, 8]` (one period is `T = 3.3677 i`; Newton from grid minima, not
  an argument-principle count):

  | fixed point | `pent_L′` | `|·|` | type |
  |---|---|---|---|
  | `z₆ = −2.2597543758 + 1.3844243843 i` | `1.7752 + 2.9458 i` | 3.439 | repelling, `arg ∈ (0, π)` |
  | `w₆ = 1.0577779223 + 1.5456109581 i` | `−0.0160 + 0.2255 i` | 0.226 | **attracting** (the analogue of `P`) |
  | `0.6277060002 + 1.6736295581 i` | `3.9056 + 11.3182 i` | 11.97 | repelling |
  | `1.6562095859 + 3.8423061439 i` | `−7.2190 + 4.6377 i` | 8.580 | repelling |

- **Where `pent_L⁻¹` pulls the reals.** On `Im w = T/2`, `λ^{w+m*} < 0`, so `pent_L` is real and `< q₄`
  there: `pent_L⁻¹` of a real below `q₄` lies on that line (the analogue of `Log(−x) = log x + iπ`).
  The orbit `1 → 0 → −1 → −2 → …` (real while `> q₄`), then from `x₀ = −1.9` and `x₀ = −2.0` (exact
  first steps on the line), the continued inverse orbit converges to **`z₆`**. (`x₀ = −5` crosses
  `tet`'s cut at `−2`; discarded.)

**Reading.** At the step promoting `pent_L` (type I, no real fixed point), the (α)-point is a
*repelling* complex pair with `Im log pent_L′(z₆) > 0` — exactly Kneser's regime at `L` for `exp`. So
the tail `z₆ + c·e^{ℓz}` decays at `+i∞` on the principal branch, the regular superfunction at `z₆`
has no basin obstruction (Prop `basin` needs an attracting point), and (α) and (β) point to the same
fixed point. The disagreement of rank 5 is **not** repeated at the type-I step 5 → 6. Evidence only; for
`pent_K` (the P1 choice at rank 5) the same computation is not done.

## 4b. The register, reformulated through (α)/(β)

Kneser = (α∧β): the fixed point the inverse map pulls ℝ to, *and* a convergent end there. Evidence so
far: at type-I steps (promote `exp`, promote `pent_L`) the (α)-point is a repelling pair in Kneser's
regime, so (α∧β) is available; at the type-F step (promote `tet`) the (α)-point is the real `q₄`, whose
principal branch has no convergent end, and (α∧β) is exactly the open sub-question of §3.

| id | reformulation | status after 2026-09-29 |
|---|---|---|
| **R2** | *Does (α∧β) exist at the type-F step, i.e. a real pentation → `q₄` at `±i∞` (branch `k = ±1`)?* Yes → one natural hierarchy. No → drop (β) (get P2 = `pent_L`) or drop (α) (get P1 at `P`); the choice is one bit per type-F step. Necessary condition (argument principle for `G = χ_{q₄}∘F` on a period rectangle, sketch): the bottom (ℝ, `G > 0`) winds 0, the top winds `k = 1`, the sides cancel (`G(z+1) = λG(z)`, `λ > 0`), so #zeros − #poles = −1: `F` must hit a *singular value* of `Ψ_{q₄}` (where `χ_{q₄} → ∞` or branches — presumably the post-singular set `{tetⁿ(L), tetⁿ(L̄)}`) at a non-real point of each period strip. This is the singularity structure `pent_K` already has (it hits `L` at `z₀`). *Corrected same day: an earlier draft said F must hit the backward orbit of q₄ (a zero); the sign was wrong.* | **reduced** to (α∧β); numerics running (`pent_q4_ends.py`) |
| **R1** | Coherence splits by step type. (R1-I) at every type-I step, the (α)-point is a repelling pair with `Im log(mult) > 0`, and Kneser's construction + TK uniqueness hold there. (R1-F) at every type-F step, the R2 bit. | **reduced**; (R1-I) checked at rank 4 (classical) and rank 6 (`pent_L`, computed) |
| **R3** | Hyperbolicity `H_n′(q_n) > 1` is needed **only** by rule (α) at type-F steps (Koenigs). Rules that drop (α) do not need it. | rescoped |
| **R8** | Below `η`, `E_a` on `[p, q]` has two real hyperbolic ends; the two regular iterations are the two Szekeres flows, and their mismatch is the Mather invariant of `E_a` on `[p,q]` (trivial iff `E_a` embeds in an analytic flow on the closed interval). (α) picks `q` (inverse orbits of `(p,q)` go to `q`); the forward rule picks `p`. Same one-bit shape as R2, with both ends real. | reformulated (classical invariant); literature pass owed |
| **B2** | "choose the family `F_{n,a}`": rule (α) is a principled choice — Koenigs at `q_n` at type-F steps, Kneser at the (α)-pair at type-I steps. | a candidate definition; the choice is still the user's |
| R4–R7, R9–R12, C1–C3, B1, B3, W1 | unchanged by this lens | — |

## 4c. (α∧β) is impossible in the TK class (2026-09-29)

**Written up 2026-09-29 as *Uniqueness* Thm `thm:disc` (8.3) + Cor `cor:realend`**, in the general form: strip-injectivity forces the end exponent into the disc `|ℓ − πi| ≤ π` (⇔ `Re(2πi/ℓ) ≥ 1`); the real-point case is the corollary. At the known ends: `L` 1.832, `P` 1.598, rank-6 (α)-point `z₆` 2.448 (inside); `q₄` ≥ 3.654 (outside). Original sketch kept below.

**Proposition (no TK end at a real fixed point).** Let `f` be
holomorphic near a real fixed point `q` with multiplier `λ > 0`, `λ ≠ 1`, and let `F` be holomorphic on
a vertical half-strip `V = {x₀ ≤ Re w ≤ x₀ + 1, Im w > Y₀}`, with `F(w+1) = f(F(w))` on it and
`F(w) → q` uniformly as `Im w → +∞`, `F` not constant. Then `F` is not injective on `V`.

*Proof.* `E = χ_q ∘ F` (Koenigs, a local biholomorphism) satisfies `E(w+1) = λE(w)`, so
`E λ^{−w}` is 1-periodic, → 0 at `+i∞`, hence `= Σ_{n≥k} a_n e^{2πinw}` with `a_k ≠ 0`, `k ≥ 1`. So
`E(w) = a_k e^{ℓ_k w}(1 + o(1))`, `ℓ_k = ln λ + 2πik`, uniformly in `V` as `Im w → ∞`. Put
`δ = 2πi/ℓ_k`; `Re δ = 4π²k/((ln λ)² + 4π²k²) ∈ (0, 1)`. `e^{ℓ_k ζ}` takes the same value at `ζ₀` and
`ζ₀ + δ`, both in the open strip for suitable `ζ₀`; the rescalings `E(ζ + iY)/(a_k e^{iℓ_k Y})` → `e^{ℓ_k ζ}`
locally uniformly, so by Hurwitz `E`, hence `F`, takes some value twice in `V` for `Y` large. ∎

Numbers: `Re δ = 0.919` (`k = 1`), `0.489` (`k = 2`), … at `q₄`; for comparison `Re(2πi/ℓ) = 4.447` at
`L` (this is `2πi/L`, the monodromy of `pent_K`) and `3.712` at `P`, so the argument does not touch
those ends. The mechanism: at a non-real end one period of `F` covers a *sector* around the fixed
point; at a real end with positive multiplier every decaying branch must turn a *full* `2π` (`k ≥ 1`),
and the strip overlaps itself.

**Consequences.**
- Thm `tkP`'s hypothesis (T2) — `A` injective with `A(G)` ⊇ a width-1 strip, i.e. `F` injective on it
  — fails for every candidate ending at `q₄`. **(α∧β) is empty in the TK class.** A `q₄`-ended real
  pentation could exist only without strip-injectivity, and then the TK uniqueness proof is unavailable.
- It applies at *every* type-F step: there the (α)-point is always the largest real fixed point `q_n`
  (`H_n > id` on `(q_n, ∞)`, so inverse orbits of reals decrease to `q_n`), and its multiplier is real
  `≥ 1`. So at type-F steps, **(α) and TK-(β) are incompatible**, not just at rank 5. It also shows
  `pent_L` (P2) is outside the TK class, independently: it is `T`-periodic, `T = 3.368 i`.
- What remains of the "one bit" is existence on each side: (α) needs `λ > 1` (R3; computed at rank 5);
  TK-(β) needs a Kneser-type existence at a non-real fixed point (open at rank 5, `pent_K` numerical).
  "Neither" is not excluded until both are proved; at rank 5 the (α) side holds up to certifying
  `λ = 6.4607 > 1`.

**Property matrix at rank 5** (✓ proved or classical, (✓) computed, ✗ proved, (✗) computed):

| property | `pent_L` (P2) | `pent_K` (P1 at `P`) | `q₄`-ended TK candidate |
|---|---|---|---|
| real, increasing, `F(0) = 1` | ✓ | (✓) | — |
| (α): end at the fixed point `slog` pulls ℝ to | ✓ | ✗ (`P` ≠ `q₄`) | ✓ |
| (β): limit at `±i∞` | ✗ (`T`-periodic) | (✓) | ✓ |
| injective on a width-1 strip (TK (T2)) | ✗ (period `T`) | (✓) (Darboux–Picard) | ✗ (§4c) |
| TK uniqueness relative to a domain | n/a | ✓ given existence (`thm:tkP`) | n/a |

The first row where the two actual pentations part is (α) vs (β); the third column is empty.

**External proposal reviewed 2026-09-29 (second).** Kept: nonconstant + admissibility belong in the
statement (our first solve converged to `F ≡ q₄`); the decision tree `𝒦(q₄) = ∅ / 1 / finite / ∞`
— now answered `∅` in the TK class; the "neither" branch kept above; seeding the solver from the end
expansion. Already in the record: the linear modes `e^{(ln λ + 2πik)z}` are Lemma `asympP`'s form and
give no local obstruction by themselves — the obstruction is injectivity, which the proposal did not
test; the Q_j are already excluded by (α) as defined (the real inverse orbit); R3 as a hypothesis of
the (α) construction (§4b). Not adopted: collapsing the register to four problems (it drops C1–C3,
R5–R12, T1–T6, B1–B3); "(α) for `pent_K` = ✓?" in its matrix (wrong: `P` is not the (α)-point).
Literature claims in it (ResearchGate, Tetration Forum) not checked.

## 5. Next steps

1. ~~Menu of fixed points~~ (done, §4).
2. Write §3's sketch as a proposition (the `F_k` identity is exact; the welding step needs care).
3. (α∧β): look for an obstruction, or attempt the Cauchy scheme with the end condition `→ q₄` at
   `±i∞`, branch `k = ±1`. A cheap numerical first try; failure is informative either way.
4. Run both rules to rank 6 (R1): α alternates Koenigs (even) and Kneser welding (odd), needs R3;
   β needs a Kneser-type existence at every even rank (open already at 5).
5. §2: write the no-go properly and set it against Framework Prop `conj`.
