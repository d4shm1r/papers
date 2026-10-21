# Gluing: the Mather invariant as a model for *Hyperoperations* Problem 7.2

*Research note, 2026-09-26. Not written against any paper yet; the aim is to decide whether this is
the right frame for the "gluing data" section the external review suggested.*

## The problem, as *Hyperoperations* states it

*Hyperoperations* Problem 7.2 (selection at the even ranks): *which superfunction of `tet` is pentation?* The ranks
with a real fixed point `q_n` admit regular iteration there (P2); the ranks without one need a
Kneser-type construction in ℂ (P1). Do the two selections agree along the ladder?

*Uniqueness* Prop 3.1 sharpens why this is hard: no principle covers two consecutive promotions. P1
works at odd ranks, P2 at even ones.

## The model: diffeomorphisms of an interval with two fixed ends

Let `f` be a smooth diffeomorphism of `[0,1]` whose only fixed points are `0` and `1`.

- **Szekeres (1958), Kopell (1970).** Near each end there is a unique `C¹` vector field whose time-1
  map is `f` — the Szekeres vector field of that end. It is `C^∞` on the open interval. Kopell's
  lemma gives the uniqueness: a `C²` diffeomorphism of `[0,1)` commuting with `f` and having an
  interior fixed point is the identity. (Both extend to `C^{1+bv}`; Navas.)
- **The two flows usually disagree.** Write `A_0`, `A_1` for the Abel coordinates of the two Szekeres
  flows. Both satisfy `A ∘ f = A + 1` on `(0,1)`, so `M = A_1 ∘ A_0^{-1}` commutes with `s ↦ s+1`:
  it is (the lift of) a circle diffeomorphism.
- **The Mather invariant** (Mather, 1973) is `M` up to translations. It is trivial — a rotation —
  exactly when the two flows coincide, i.e. when `f` embeds in a `C¹` flow on the closed interval.
  Generically it is not trivial. Recent work: Eynard-Bontemps–Navas on Mather invariant, distortion
  and conjugates (arXiv:1912.09305), and the follow-ups arXiv:2405.11366, 2507.13770.

So the template is: **two locally canonical selections, one at each end; an invariant in the group of
circle diffeomorphisms measuring their mismatch; embeddability ⟺ the invariant is trivial.**

## The dictionary

| interval model | the ladder at an even rank `n` (say `tet`, `n = 4`) |
|---|---|
| `f` on `(0,1)` | `H_n` on its chart domain `(q_n, ∞)`, where `H_n > id` |
| fixed end `0`, Szekeres flow | fixed end `q_n`, repelling, multiplier `H_n'(q_n) > 1` (`6.4607…` for `tet`): Koenigs regular iteration, unique among flows smooth at `q_n` — this is P2 |
| fixed end `1`, second Szekeres flow | the end `+∞`, **no fixed point**: the second canonical flow must come from somewhere else — complex fixed points of `H_n` (a Kneser-type chart), or regularity at `+∞` (a Hardy-field-type condition) |
| Abel coordinates `A_0`, `A_1` | two Abel functions of `H_n` on `(q_n, ∞)`, i.e. two candidates for `H_{n+1}^{-1}` |
| Mather invariant `M = A_1 ∘ A_0^{-1}` | `M_n` with `M_n(s+1) = M_n(s) + 1`: the discrepancy between the regular pentation and a Kneser-type one |
| trivial ⟺ `C¹` flow on `[0,1]` | trivial ⟺ the P2 and P1-type selections at rank `n+1` coincide |

**Reformulation.** Problem 7.2 becomes: *define the right-end chart; then compute the rank-`n` Mather
invariant `M_n` and decide whether it is a translation.* The seed freedom of *Hyperoperations* Thm 4.2 is exactly
the group `M_n` lives in, so the invariant is not an extra structure — it is the seed of one
selection written in the chart of the other.

## Where the analogy holds, and where it does not

- **Holds at the left end.** `q_n` is hyperbolic, so the relevant uniqueness is Koenigs/Kuczma rather
  than Szekeres/Kopell, and it is in better shape: regular iteration at a repelling fixed point is
  unique among flows differentiable at it (under mild smoothness).
- **Fails at the right end, and this is the research question.** In the interval model both ends are
  fixed points and both selections are local and classical. Here the right end is `+∞` with no fixed
  point, so there is no local model to be canonical *about*. Two candidates:
  1. *Kneser-type:* use complex fixed points of `H_n`, as Kneser does for `exp`. Whether `tet` has
     suitable ones, and whether Paulsen–Cowgill-type uniqueness transfers, is open.
  2. *Asymptotic:* select by regularity at `+∞`. For the half-exponential problem the relevant
     positive result is Boshernitzan (1986): transexponential solutions whose germs lie in a Hardy
     field exist. **Not transseries:** exponentiality is additive under composition, so no transseries
     is a half-exponential, and Edgar's fractional iterates (Trans. AMS 365, 2013) are for
     exponentiality 0 only.
- **Odd ranks have no fixed end at all.** A type-I rung, like `exp`, has no real fixed point, so there
  is no left-end selection and no Mather-type comparison — only the complex route. The invariant
  exists at even ranks only, which is the alternation again.

## Progress, 2026-09-26

### Step 1: the right-end chart — two definitions, one uniqueness lemma

**(a) Hardy chart.** Call an Abel function `A` of `H_n` on `(q_n, ∞)` *Hardy-regular* if its germ at
`+∞` lies in a Hardy field containing a fixed reference germ (say that of `H_n`).

*Lemma (uniqueness).* Two Abel functions of `H_n` whose germs lie in a common Hardy field differ by a
constant. *Proof.* Any two satisfy `B − A = p ∘ A` with `p` 1-periodic. In a Hardy field `B − A` is
eventually monotone, and `A → ∞`, so `p` is monotone on a half-line and periodic, hence constant. ∎

This is the right-end analogue of Kopell's uniqueness. For canonicity independent of the choice of
Hardy field, ask for `A` in Boshernitzan's `E(H)`, the intersection of all maximal Hardy fields
containing `H`. **Existence is open**; Boshernitzan (1986) proves existence for related transexponential
equations, not for this one.

*Against the prior record (checked 2026-09-26).* This is an end-based normalisation, and the record
has two relevant entries.
- `~/book/record/OPEN_PROBLEMS.md`, P6, *twelfth statement surgery* (2026-08-03): the whole end ladder
  `P6End`/`P6EndAnalytic`/`P6EndHolomorphic`/`P6Common` is uninhabited, because each concludes
  *unrestricted* uniqueness of the real-analytic monotone half-iterate, which Szekeres (1961) refutes
  with `B* = B + g ∘ B`, `g` real-analytic and 1-periodic. **The Hardy lemma does not fall to this:**
  its conclusion is uniqueness only among Abel functions sharing a Hardy field, and Szekeres's `B*` is
  excluded precisely because `B* − B = g ∘ B` oscillates. It is a restricted-class statement of the
  kind the surgery says the end ladder failed to be, but it is still *real* and *end-based*, not the
  complex normalisation (TK Criterion 1) the record adopted in its place.
- `~/book/record/PROPOSALS.md` §(iii): Hardy fields are "relevant to what 'canonical' *ought to mean*,
  not to constructing the chart. Will not close `S1`." The lemma is consistent with that verdict: it
  is a uniqueness criterion, and it constructs nothing.

So (a) stands as a *meaning-of-canonical* criterion with existence open, and nothing below should use
it as a construction route. The live constructive route is (b).

*Note (2026-10-04, `LITERATURE-2026-10.md` §2).* At rank 3 (exp), existence is known (Boshernitzan 1986;
Padgett 2022), but every Szekeres dressing is Hardy too, so the Hardy and `E(H)` criteria select nothing there.
The analogue at this rank (tet) is conjectural. Also, "not transseries" (above) is true but hyperseries do
contain a unique formal half-exponential (Bagayoko 2025); it does not pick out a germ.

**(b) Kneser-type chart.** Build `pent_K`, a real superfunction of `tet` with `pent_K(z) → p` as
`Im z → +∞`, as Kneser builds `tet` from `L`. Numerics (`~/book/numerics/tet_fixed_points.py`):

| | value |
|---|---|
| real fixed point `q_4` | `−1.850354529027`, multiplier `λ = 6.4606712925` (repelling) |
| complex fixed point `p` | `0.7648667181 + 1.5298974234 i` — the only one in the scanned rectangle `Re ∈ [−1.95, 1.9]`, `Im ∈ [0.05, 6]` |
| multiplier `μ = tet′(p)` | `−0.0157 + 0.6724 i`, `|μ| = 0.6726` (attracting) |

`log μ ≈ −0.397 + 1.594 i` has positive imaginary part, so `p + c μ^z → p` as `Im z → +∞`: the same
asymptotic shape as Kneser's `tet ≈ L + c e^{Lz}`. The Kneser-type route is well-posed; **existence of
`pent_K` is not proved or computed yet.**

### Step 3 (conditional): the rank-4 Mather invariant is not a translation

> **Withdrawn 2026-09-26 — the hypothesis is false; see Step 3′ below.** `pent_K` is *not*
> holomorphic on the closed upper half-plane: it has logarithmic singularities at `b_1 − n`,
> `b_1 = −1.934916 + 1.516142 i`, so it cannot be continued to `{Re z < −R, Im z ≥ 0}` as one
> function, and the continuation used below does not exist. Kept for the record.

*Proposition.* Suppose `pent_K` exists: real, increasing on `ℝ` with range `(q_4, ∞)`, holomorphic on
a domain containing the closed upper half-plane, and `pent_K(x_0 + iy) → p` as `y → +∞` for some
`x_0` far to the left. Then `M_4 = A_K ∘ A_L^{−1}` is not a translation; that is, the regular and the
Kneser-type pentation are different functions, whatever the shift.

*Proof.* The regular pentation is `pent_L(z) = Ψ(λ^z)`, `Ψ` the Poincaré function of `tet` at `q_4`,
holomorphic on a disc `|w| < r`. On `{Re z < −R}` with `λ^{−R} < r` the function `Ψ(λ^{z})` is
holomorphic and periodic with period `T = 2πi / ln λ ≈ 3.368 i`. If `M_4` were a translation,
`pent_K(z) = Ψ(λ^{z−c})` on the real ray `x < −R`, hence by the identity theorem on the connected set
`{Re z < −R, Im z ≥ 0}`. Then `pent_K` is `T`-periodic there, so
`pent_K(x_0 + iy) = pent_K(x_0 + i(y + k·3.368))` for all `k`, and the limit `p` forces `pent_K ≡ p`
on the line, hence everywhere — contradicting `pent_K` increasing on `ℝ`. ∎

### Step 3′: the singularities of `pent_K`, and a proof that uses them

*The singularity* (`~/book/numerics/pent_sing.py`). `L = e^L` is the asymptotic value of `tet` at
`i∞`, so `slog` has a logarithmic singularity at `L`: `slog(v) ≈ (log(v − L) − log c)/L`. Continuing
`pent_K` from `ℝ`:

| | value |
|---|---|
| `z_0` with `pent_K(z_0) = L` | `−0.934916 + 1.516142 i` (via `pent_K(z_0 + 1) = tet(L)`, then `slog` continued from `ℝ` lands on `L` itself) |
| `b_1 = z_0 − 1` | `−1.934916 + 1.516142 i`: `pent_K(b_1) = slog(L)` |
| approach from below, per decade of `d` in `pent_K(b_1 − i d)` | `−0.388034 + 1.630359 i`; predicted `−log 10 / L = −0.387701 + 1.629664 i` |
| monodromy of `pent_K` around `b_1` | `4.44695072 + 1.05793999 i` = `2πi/L` to all 8 digits printed |

So `pent_K` has logarithmic branch points at `b_n = z_0 − n`, `n ≥ 1`, and at their conjugates. **The
exact analogue of Kneser's `tet`**, which is singular at `−2, −3, …` because `tet(−1) = 0` and `log`
is singular at `0`. Here the singular value `L` of `slog` is not real, so the singularities leave the
axis: `pent_K` is holomorphic on a neighbourhood of `ℝ`, but not on the upper half-plane. The natural
domain is `Ω = ℂ ∖ ({b_1 − s : s ≥ 0} ∪ {b̄_1 − s : s ≥ 0})`.

*Proposition 3′ (conditional).* Suppose `pent_K` exists as a real, increasing superfunction of `tet`
on `ℝ`, whose continuation along the vertical path `γ` from `Re b_1` up to `b_1` takes the value `L`
at `b_1 + 1` (so blows up at `b_1`, as above). Suppose `pent_L` is regular along `γ + m*` and at
`w_b = b_1 + m*`, where `m* = A_L(1) = 2.2481745…` (corrected 2026-09-29: `2.248184` was the mean of `θ`, not `θ(0)`). Then `M_4` is not a translation.

*Proof.* If it were, `A_L ∘ pent_K = id + m*` on `ℝ` (the constant is fixed by `pent_K(0) = 1`), so
`pent_K = pent_L(· + m*)` on `ℝ`. Analytic continuation along a path is unique, so the two agree
along `γ`; the right side stays bounded as `z → b_1` along `γ`, the left side does not. ∎

The numerical inputs for `pent_L` (same script): along the vertical path and on circles of radius
`0.05`, `0.1` about `w_b = 0.313268 + 1.516142 i` (true `b_1 + m*` = `0.313259 + 1.516142 i`, inside every circle), `pent_L` is single-valued and bounded (`≤ 3.3`),
the Cauchy mean over each circle reproduces the centre value to `7.5·10⁻¹¹`, and no chain argument
crosses `tet`'s cut, so principal evaluation is the continuation. `pent_L(w_b) = −1.454009 + 2.429606 i`.

What the proof now uses: **existence of `pent_K`**, the location of *one* point `z_0`, and regularity
of `pent_L` on one compact set. It does not use `pent_K → p` at `i∞` at all, nor any half-plane. The
last two inputs are finite computations and certifiable in principle (they need certified complex
`tet`, which is the `builds` cone). Conditional on existence, the answer stands: **the two
principled selections at rank 5 disagree**, and `M_4` is genuine gluing data. Grade V.

*Review of an external restatement (2026-09-28).* A proposed "clean proof" of the non-gluing theorem
is Proposition 3′ restated with Lemmas A (log singularity of `pent_K` at `b_1`), B (regularity of
`pent_L` at `w_b`), C (identity theorem): **correct in substance, not new.** Errors in it: `L` is the
asymptotic value of `tet` at `i∞` and a *branch point* of `slog` (not "the asymptotic value of `slog`");
`pent_K(b_1) = slog(L)` is the singular point (not "an Abel-preimage of `L`"); `A_L ∘ pent_K` is the
gluing map `M_4⁻¹`, not an Abel coordinate; Lemma B is floating-point evidence (grade V), and certifying
it needs certified complex `tet`, which does not exist yet. Two inputs it and the first version of
Prop. 3′ left implicit are now explicit in *Uniqueness* `prop:differ`: regularity of `pent_K` along
`γ + 1` up to `z_0`, and the asymptotics `tet(w) − L ∼ c L^w` at `i∞` (part of (H)), which is what makes
*every* branch of `slog` blow up at `L`. Orientation: `M_4 = A_K ∘ A_L⁻¹` (the convention of
`fundamental/README.md`), and `θ = A_L ∘ pent_K − id` is the periodic part of `M_4⁻¹`.

### Step 2 (numerical): `M_4` measured

`pent_K` computed by the Cauchy scheme one rank up (`~/book/numerics/pent_kneser.py`), compared with
the Koenigs chart `A_L` of `tet` at `q_4` (`~/book/numerics/mather_m4.py`; `A_L` by real `slog`
iteration to `x − q_4 < 10⁻²`, then a degree-12 Schröder series from `tet`'s Taylor coefficients at
`q_4` — no `λⁿ(gⁿ − q_4)` limit). The diagnostic is the 1-periodic function

        θ(s) = A_L(pent_K(s)) − s,        θ ≡ const  ⟺  M_4 is a translation,

sampled at 64 points of one period and Fourier-analysed. Normalisation `pent_K(0) = 1`.

| | value |
|---|---|
| mean of `θ` | `2.248184043286` (the shift; not invariant) |
| `c_1` | `(−4.761988 − 8.148328 i)·10⁻⁶`, `|c_1| = 9.437785·10⁻⁶` |
| `|c_2|` | `3.4417·10⁻¹⁰` |
| `|c_k|`, `k ≥ 3` | `≲ 10⁻¹³` (noise floor) |
| peak-to-peak of `θ` | `3.775·10⁻⁵` |

*Stability.* `|c_1|` agrees to 7 digits and `|c_2|` to 4 across four solves (default; tails
`Y0 = 12, M = 22`; panel width `1/8`; Gauss order 20). `pent_K` validation per run: FE off the node
lines `≤ 1.4·10⁻¹³`, `|pent_K(s_0 + 18i) − p| = 1.5·10⁻¹²`, `Im pent_K = 0` on `ℝ` (structural).
`A_L`: Schröder residual `≤ 2·10⁻¹²`, independent of the cutoff `10⁻³ … 3·10⁻²`. The signal is eight
orders above every error.

*The decay is explained by `z_0`* (corrected 2026-09-26; a first reading here attributed it to the
regular pentation's half-period `π/ln λ = 1.684`, which predicts `2.54·10⁻⁵` and does not fit).
`θ = A_L ∘ pent_K − id` is 1-periodic and has a logarithmic singularity at height `Im z_0 = 1.516142`
(Step 3′). A logarithmic singularity at height `h` gives `|c_k| ∼ C e^{−2πkh}/k`, so
`|c_2|/|c_1| ≈ e^{−2πh}/2 = 3.6458·10⁻⁵`; measured `3.6467·10⁻⁵`. The Fourier data and the singularity
found by continuation are independent computations and agree to three digits.

**Conclusion (numerical, uncertified).** The rank-4 Mather invariant is not a translation, and it is
small: the regular pentation and the Kneser-type pentation differ, after the best shift, by an
oscillation of amplitude `≈ 9.4·10⁻⁶` in the chart. Small enough that plots cannot show it, which may
be why the two are sometimes treated as one.

### Remark: the Hardy/Kneser triangle collapses

By the Step 1 uniqueness lemma, two Abel functions of `tet` with germs in a common Hardy field differ
by a constant. Hence:
- `Φ_R^K ~ Φ_R^H` (Kneser-type vs Hardy chart) iff `pent_K⁻¹` has a Hardy germ at `+∞` (in `E(tet)`);
- **at most one of `A_L`, `pent_K⁻¹` is Hardy-regular**, since both being so would make `M_4` a
  translation, which Step 3 (conditionally) and Step 2 (numerically) exclude.

So the three-chart comparison reduces to one question: *which chart, if either, is Hardy at `+∞`?*
The guess is `pent_K⁻¹` (`A_L` is built locally at `q_4` and only transported to `+∞`); unproved.

### Step 4: uniqueness of `pent_K` — the engine, and the one gap

*Why uniqueness before existence.* For `exp`, selection is Kneser (existence) + Trappmann–Kouznetsov
(uniqueness). TK does not apply to `tet`: it needs a map with no real fixed point, and `tet` has
`q_4` (*Uniqueness* atlas X12). So uniqueness of a Kneser-type pentation is a new statement, and it
may be reachable before existence: it needs only the proof engine of every Abel selection —
*defect → domain → asymptotics → Liouville on the cylinder → normalisation*.

Notation: `P = 0.7648667 + 1.5298974 i` the attracting fixed point of `tet`, `μ = tet′(P)`,
`ℓ = log μ = −0.396634 + 1.594135 i` (principal), `χ_P` its Koenigs function, `q = e^{2πiz}`.

**The class `𝒦`.** `F` belongs to `𝒦` if, for some `b_F` with `Im b_F > 0`, `F` is holomorphic on
`Ω_F = ℂ ∖ ({b_F − s} ∪ {b̄_F − s})_{s ≥ 0}` with singularities only at `b_F − n`, `b̄_F − n`, and
- (K1) `F(z+1) = tet(F(z))`; `F` real, increasing on `ℝ` onto `(q_4, ∞)`; `F(0) = 1`;
- (K2) `F′ ≠ 0` on `Ω_F`;
- (K3) `F ≠ P, P̄` on `Ω_F`;
- (K4) `F(z) → P` as `Im z → +∞`, uniformly on vertical strips, and `χ_P(F(z)) μ^{−z} → c_F ≠ 0`.

*Target.* `𝒦` has at most one element.

**Lemma U1 (asymptotic form).** Under (K1) and `F → P` uniformly on a vertical strip, `F(z) = χ_P^{−1}(μ^z g(q))`
for `Im z ≥ Y`, with `g` holomorphic on a disc `|q| < ρ`.
*Proof.* `g(z) = χ_P(F(z)) μ^{−z}` is 1-periodic (`χ_P ∘ tet = μ χ_P`), so it is a function of `q`
on `0 < |q| < ρ`. `|χ_P(F)| ≤ r` there and `|μ^{−z}| = e^{0.3966 x + 1.5941 y}`, so on a period
`|g| ≤ C |q|^{−Im ℓ / 2π} = C |q|^{−0.2537}`. By Cauchy's estimates the Laurent coefficients of
index `≤ −1` vanish. ∎
So `F − P ∼ c_F μ^z` with `c_F = g(0)`. (K4) asks `c_F ≠ 0`: the leading index could otherwise be
`k ≥ 1`, i.e. `F − P ∼ c μ^z q^k = c e^{(ℓ + 2πik) z}`, another branch of `log μ` — the analogue of the
branch of `log L` that TK's conditions must also fix.

**Lemma U2 (the top of the cylinder is regular).** Let `F_1, F_2 ∈ 𝒦`, and let `δ` be any
continuation, into `{Im z ≥ Y}`, of a solution of `F_1(z) = F_2(z + δ(z))`. Then `δ` is holomorphic
in `q` at `q = 0`.
*Proof.* By U1 the equation is `Ψ(q, δ) := e^{ℓδ} g_2(q e^{2πiδ}) − g_1(q) = 0`. At `q = 0` its
roots are `δ_k = log(c_1/c_2)/ℓ + 2πik/ℓ`, and `∂_δ Ψ(0, δ_k) = ℓ c_1 ≠ 0`. By the implicit function
theorem each continues to a holomorphic `δ_k(q)` near `0`, and these are all the solutions there
(`χ_P` is injective near `P`). Whichever one the continuation reaches is holomorphic at `q = 0`. ∎

**Lemma U3 (the singular point of `F_1` is not a singular point of `δ`).** `δ` is 1-periodic, so it
lives on the cylinder, where `[b_{F_1}] = [z_0]` with `z_0 = b_{F_1} + 1`, and `F_1(z_0) = L` is
finite. Compute `δ` on a fundamental strip containing `z_0` (or `z_0 + 1`) and no `b_{F_1} − n`: there
`F_1` is finite, and `L` is a regular value of `F_2` by (K2). So `δ` has no singularity over `[b_{F_1}]`.
(By contrast `θ = A_L ∘ pent_K − id` *is* singular there — Step 2's `|c_2|/|c_1| = e^{−2π Im z_0}/2`.
The likely reason, not checked: `L` is an asymptotic value of the *regular* pentation — where its chain
meets the branch point `−2` of `tet`, two steps later it tends to `L` — so `A_L` is singular at `L`.)

**Lemma U4 (values a member never takes).** A member `F` never takes, on `Ω_F`, a value whose forward
`tet`-orbit reaches a branch point `−2, −3, …` of `tet`: if `tet^{∘m}(F(z)) = −k`, then
`F(z + m + 1)` is singular, so `z + m + 1 = b_F − n` and `z = b_F − n − m − 1` is singular too — a
contradiction. Nor, by (K3), `P` or `P̄`.

**What is left — the gap.** Continuing `δ = Φ_2 ∘ F_1 − id` from `ℝ` over the closed fundamental strip
(`Φ_2` a branch of `F_2^{−1}`) can fail only where `F_1` meets a *singular value* of `F_2`:
- critical values: none, by (K2);
- asymptotic values at `±i∞`: `P`, `P̄` — avoided by (K3);
- asymptotic values at the singular points `b_{F_2} − n`: `∞` and values of U4's type — avoided by U4;
- the asymptotic value `q_4` as `Re z → −∞` — `pent_K` avoids it (numerics below; for a general member
  it is one more condition);
- **asymptotic values of `F_2` along paths to `∞` with `Re z → +∞`** — not controlled.

If the last set is disjoint from `F_1` of the strip, `δ` continues to the whole cylinder, single-valued
(the closed half-cylinder is simply connected, a disc in `q`, and Lemma U2 closes it at `q = 0`;
conjugate symmetry does the lower half). Then `δ` is a holomorphic function on the Riemann sphere in
`q`, hence constant, and `F_1(0) = F_2(0) = 1` with `F_2` injective on `ℝ` makes it `0`. **So the
uniqueness of the Kneser-type pentation is reduced to one question about the far right:** *what are
the finite asymptotic values of a member of `𝒦` along paths with `Re z → +∞`?* Along such paths
`F = tet^{∘n}(…)`, so this is a question about the dynamics of `tet` — the analogue of what TK need
about `exp` and settle with the absence of a real fixed point. A Speiser-type hypothesis (finitely
many singular values: `P, P̄, q_4, ∞`) would close it and could be added to `𝒦`.

*Numerical membership of `pent_K`* (`~/book/numerics/pent_class.py`, argument principle on the solve
frame's strip `|Re| ≤ 1/2`, `|Im| ≤ Y`, `Y = 4, 8`): zeros of `F′`: 0 (K2); zeros of `F − P`,
`F − P̄`: 0 (K3); zeros of `F − q_4`: 0; `c = 1.90504 − 4.08638 i ≠ 0` on the principal branch (K4).
Above `Y = 8`, U1 gives the same. Critical points and `P`-values propagate along `z ↦ z ± 1` by the
functional equation (`tet′ ≠ 0` assumed), so the strip suffices.

Grade: U1–U4 are routine (T/R); the reduction as a whole is **N, V**. Nothing here uses the
existence of `pent_K` — the target is a uniqueness theorem for a class that the numerics say is
inhabited.

**Theorem 4.1 (uniqueness relative to a domain — the TK form, one rank up).** The gap above is a
question about `F_2` far from anything the comparison looks at. Trappmann–Kouznetsov's form of
uniqueness for `exp` (as recalled; re-read before citing) does not prove it either: it builds it into
the hypothesis, by fixing one domain `G` of the value plane on which *both* Abel functions must live.
Transposed:

> Let `G ⊂ ℂ` be a domain with `1 ∈ G`, and `A_1, A_2 : G → ℂ` holomorphic and injective with
> - (T1) `A_i(tet v) = A_i(v) + 1` whenever `v, tet v ∈ G`;
> - (T2) `A_i(G)` contains a closed vertical strip `V_i` of width 1 on which `F_i = A_i^{−1}` satisfies
>   `F_i(w + 1) = tet(F_i(w))` between the edges;
> - (T3) `F_i(w) → P` as `Im w → +∞` in `V_i`, and `A_i(v) = log χ_P(v)/ℓ + c_i + o(1)` as `v → P` in
>   `G`, for one branch of `log χ_P` on `G` near `P`; the conjugate statements at `P̄`;
> - (T4) `A_1(1) = A_2(1) = 0`.
>
> Then `A_1 = A_2`.

*Proof.* `δ = A_2 ∘ F_1 − id` is holomorphic on `V_1` (since `F_1(V_1) ⊂ G`), and 1-periodic across
its edges by (T1)–(T2): `δ(w + 1) = A_2(tet F_1(w)) − w − 1 = δ(w)`. So it extends to an entire
1-periodic function. As `Im w → +∞` in `V_1`, `v = F_1(w) → P` and by (T3)
`δ(w) = A_2(v) − A_1(v) → c_2 − c_1`; likewise at `−i∞`. So `δ` is bounded, hence constant by
Liouville, so `A_2 = A_1 + const` on `F_1(V_1)` and, `G` being connected, on `G`; (T4) makes the
constant `0`. ∎

The proof never uses the absence of a real fixed point: `G` simply avoids `q_4`. *Uniqueness* atlas
X12 says TK's theorem "needs the absence of a real fixed point"; that is about TK's own
formulation, and the domain-relative form above does not need it. Check X12's wording against the
TK paper before either is cited.

**`pent_K` satisfies the hypotheses** (`~/book/numerics/pent_univalent.py`). Take `V` the solve
frame's strip `|Re w| ≤ 1/2` (width exactly 1; it contains `0`, where `pent_K = 1`) and
`G = pent_K(V)` enlarged to an open neighbourhood.
- Injectivity on `V`: by Darboux–Picard on `[−½, ½] × [−Y, Y]`, `Y = 6, 8`, up to 14 000 boundary
  points, the boundary image is a simple closed curve with winding `+1`. Above `Y = 8`, in the
  log-Koenigs chart the map is `z ↦ ℓz + log c + O(e^{−2πy})`, injective on the half-strip (the
  differences `2πik/ℓ` have `|Re| ≥ 3.7 > 1`), and `χ_P^{−1}` is injective near `P`. Also
  `Im pent_K > 0` on the open upper half of `V`.
- (T1), (T2): the functional equation; (T3): Lemma U1 with `c = 1.905 − 4.086 i ≠ 0`; (T4): `pent_K(0) = 1`.

**So:** *on its own domain `G`, the Kneser-type pentation is the only Abel function of `tet` with the
`P, P̄` asymptotics* — a theorem modulo the existence of `pent_K` and the numerical univalence, which
is a finite computation and certifiable in principle. This is exactly the strength of TK's result for
`exp`. What Theorem 4.1 does not give is uniqueness against a member of `𝒦` whose Abel function is
not defined on all of `G`; that is the far-right gap above, and it remains open.

Grade: Theorem 4.1 is TK's argument transposed (**R**); its application to `tet` at `P`, a map with a
real fixed point, is **N, V**.

**Remark 4.2 (the Koenigs route — P6's uniqueness argument — works here, and gives less).** P6 closed
uniqueness for `exp` without Liouville: the difference `H` of two charts is invariant under the
dynamics near the fixed point, and orbits converge to it, so `H` is constant. At rank 5 that needs an
open `W ⊂ G` with `tet(W) ⊂ W` accumulating at `P`.
- *Not in Theorem 4.1's `G`.* In the Koenigs chart `λ = log χ_P / ℓ`, `tet` is `λ ↦ λ + 1`, and
  `G = pent_K(V)` near `P` is a half-strip of width 1, which contains no open `+1`-invariant set.
- *In an L-shaped domain it exists.* `D_0 = [−½, ½] × [−6, Y + h] ∪ [−½, ∞) × [Y, Y + h]`: the band is
  `+1`-invariant, and since the only collisions of `μ^w` are the shifts `kω`, `ω = 2πi/ℓ =
  3.7117 − 0.9235 i`, a band of height `h < 0.9235` is injective in the chart.
  `~/book/numerics/pent_koenigs_domain.py`: Darboux–Picard on the L-shape truncated at 3 and 4 columns,
  `(Y, h) = (6, 0.8), (5, 0.8)`: no self-intersections, winding `+1`; band orbits converge to `P` at ratio
  `0.67 = |μ|`. So `pent_K` is injective on `D_0`, and the argument runs: if `A_1, A_2` are holomorphic
  on `G = pent_K(D_0)`, Abel on `W = pent_K(band)`, `A_2 − A_1` has a limit at `P` along `W`, and
  `A_1(1) = A_2(1)`, then `A_1 = A_2`. No covering hypothesis, no condition at `P̄`, no injectivity of `A_2`.
- *But the hypothesis is the conclusion.* Write an Abel function as `λ + c + π(λ)`, `π` 1-periodic.
  Along the strip of Theorem 4.1, `P` is reached as `Im λ → ∞`, and "`A − λ` has a limit" only asks the
  Fourier modes of `π` to decay — a genuine asymptotic condition, which Liouville turns into a global
  statement. Along the band, `P` is reached as `Re λ → ∞` at *fixed* height, where `π` is periodic in
  `Re λ`; having a limit forces `π` constant on the band, i.e. it prescribes `A_2` on `W`, and the rest is
  the identity theorem.

So at rank 5 **Theorem 4.1 is the substantive form**. The Koenigs route is available but not stronger.
The reason is geometric: `tet`-orbits approach `P` along horizontal bands in the `λ`-chart, never up a
strip. (Whether P6's corner argument at `L` has the same feature — i.e. how much its continuity-at-`L`
hypothesis already prescribes — is a question for `~/book/record`, not checked here.)

### Step 5: the existence problem — why it is not a welding problem

*The naive formulation* (proposed 2026-09-26, recorded because it is the natural first guess). Take
`Ψ_P` the Poincaré function at `P` (`Ψ_P(μw) = tet(Ψ_P(w))`, `Ψ_P(0) = P`, `Ψ_P′(0) = 1`),
`F_P(w) = Ψ_P(μ^w)`, and `F̃_P` its continuation to a Riemann surface `𝓡_P`. Find a curve
`Γ = F̃_P^{−1}((q_4, ∞)) ⊂ 𝓡_P`, a domain `D` it bounds, and a conformal `φ : D → S` with
`φ ∘ τ = φ + 1`; then `F = F̃_P ∘ φ^{−1}` is Kneser's construction one rank up. Three things are wrong
with it, the third fatally.
1. *The target cannot be a width-1 strip:* `φ(D)` must be `+1`-invariant. In Kneser's construction
   the strip is the fundamental tile and the image is a half-plane (a punctured disc mod `1`).
2. *Even a half-plane is wrong for `pent_K`:* `F̃_P ∘ φ^{−1}` with `φ^{−1}` conformal from the
   upper half-plane into a domain where `F̃_P` is holomorphic is holomorphic on the whole
   half-plane, and `pent_K` is not (Step 3′: log branch points at `b_1 − n`, height `1.516`). They are
   logarithmic ends of `𝓡_P`, where the continuation meets `slog(L)`.
3. *`Γ` is empty.*

**Proposition 5.1 (the Poincaré superfunction never leaves the basin).** Let `B` be the basin of
`P` under `tet`. Every value of every analytic continuation of `F_P` lies in `B`. Hence
`F̃_P^{−1}((q_4, ∞)) = ∅` on every continuation surface.

*Proof.* Continue along a compact path `γ` from the half-plane `Π = {|μ^w| < r}`, where `F_P` is the
original function with values in a disc `U ∋ P` inside `B`. For `N` large, `γ + N ⊂ Π`, since
`Re(ℓ(w + N)) = Re(ℓw) − 0.397 N`. The identity `F(w + N) = tet^{∘N}(F(w))` holds at the start of
`γ` and is preserved by continuation, and along the convex `Π` the continuation of `F(· + N)` is the
original single-valued function. So `tet^{∘N}` maps every value along `γ` into `U`, and those values
are in `B`. Real `x > q_4` have `tet^{∘n}(x) → +∞`, so `(q_4, ∞) ∩ B = ∅`. ∎

This is the exact form of "Kneser's route does not transfer". At rank 4, `L` is *repelling* for
`exp`, which is entire, so `Ψ_L` is entire and takes real values; equivalently `log`-iterates of
reals converge to `L`, and the real line lies in `L`'s basin under `log`, so `α(ℝ)` is an honest curve
in the chart. At rank 5 the real line lies *outside* the basin of `P`, on its boundary side, and no
continuation of the regular superfunction at `P` ever reaches it.

*Where `pent_K` does have the Kneser form* (`~/book/numerics/pent_basin.py`). On
`U_K = {z : pent_K(z) ∈ B}`, `θ = log χ_P(pent_K)/ℓ − id` is 1-periodic and holomorphic, and
`pent_K = F̃_P(z + θ(z))`. It is regular over `[b_1] = [z_0]` too, since `pent_K(z_0) = L ∈ B`: the
log singularity is on the `F̃_P` side, and `z + θ(z)` passes over a log end of `𝓡_P`. Measured in the
solve frame's strip: every `z` with `Im z ≥ 0.3` has `tet`-orbit converging to `P` (27–46 steps; the
row `Im z = 1.516` included). For `Im z ≤ 0.2` many orbits leave the computable range, and for
`Im z ≤ 0.05` all do. That is undecided, not escape, since a complex orbit can return. So `U_K`
contains the half-cylinder above `≈ 0.3` and does not reach `ℝ`.

**The correct existence problem.** Find a 1-periodic `θ`, holomorphic on a neighbourhood of `i∞` in
the half-cylinder, such that `F = F̃_P(z + θ(z))`, continued downward by the functional equation,
extends holomorphically across `ℝ` with real values `> q_4`. The real line is reached at the
*boundary* of the basin, where `θ` is not defined. This is a boundary-value problem at `∂B` (a Julia-type
set of `tet`), not a welding along a curve inside a chart. The Cauchy scheme of Step 2 never meets
this: it poses the problem on the strip `|Re z| ≤ 1`, where `pent_K` is holomorphic across `ℝ`. So of
the three routes in progress item 2, **(a) — Kneser on a Riemann surface — is closed by Proposition
5.1**, and (c), an existence argument native to the Cauchy / Riemann–Hilbert formulation, is the one
left standing beside the computer-assisted (b).

Grade: Proposition 5.1 is elementary (**N, V**, probably folklore); its consequence for the
programme — that rank-5 existence cannot be a Kneser-type welding — is **N**.

> **In the papers since 2026-09-26:** Step 2's numbers, Step 3′, Step 4 (Lemma U1 → *Uniqueness* Lemma 8.1,
> Theorem 4.1 → Thm 8.2) and Step 5 (Prop 5.1 → Prop 8.5; Step 3′ → Prop 8.6 — renumbered 2026-09-29 when Thm 8.3 / Cor 8.4 of
> `plan/SELECTION.md` §4c were inserted) are *Uniqueness* §8; *Hyperoperations*
> Remark after Problem 7.2; *Abel* §5 (repelling vs attracting). This note stays the working record.

### Step 6 (2026-09-27): the far-right singular values are the post-singular set of `tet`

*Prior route checked first.* Paulsen–Cowgill's uniqueness for `sexp` (Adv. Comput. Math. 43 (2017);
read in Cowgill's thesis, `~/Downloads/PaulsenCowgill.pdf`, §4 Prop. 1) composes `κ_b^{−1} ∘ F` "for the
region where `Im F(z) > 0`": it takes the inverse to be single-valued on the whole upper half-plane of
*values*, and never meets the far right. (Its cusp step is heuristic, as `record/PROPOSALS.md` §(viii)
already notes.) The transposition to `tet` would need `tet(ℍ) ⊆ ℍ` — and then Schwarz–Pick would put
all of `ℍ` in the basin of `P`, closing the gap at once. **It is false.** Near the axis
`Im tet(x + iε) ≈ ε tet′(x)` grows without bound in `x`, so `Im tet` crosses `(π, 2π)` inside `ℍ`, and
one more step lands in the lower half-plane. Witness (floating point, `pent_domain.tet_g`, functional
equation checked to machine precision): `z = 2 + 0.07163 i`, `tet(z) = 14.638 + 3.148 i`,
`tet(z + 1) = −2.276·10⁶ − 1.530·10⁴ i`. `max_y Im tet(2 + iy) = 9.52` at `y = 0.366`.
This is the dynamical content of `pent_basin.py`'s finding that orbits with `y ≤ 0.2` leave the basin.

**Lemma U5 (localisation — routine).** For `F ∈ 𝒦` there are `X, Y` such that on
`{Re z ≥ X, Im z ≥ Y}` Lemma U1's form holds and `|F − P| ≤ C e^{−0.3966 x − 1.594 y}`. Hence a finite
asymptotic value `v ∉ {P, P̄}` along a path with `Re z → +∞` is attained along a path that eventually
stays in the half-strip `{Re z ≥ X, |Im z| < Y}`, where `F(n + w) = tet^{∘n}(F(w))` with `w` in a compact
rectangle.

**Lemma U6 (propagation — standard).** `S(g ∘ h) ⊆ S(g) ∪ g(S(h))` for singular sets of holomorphic
maps (critical and asymptotic values, closure taken). Applied to `F = tet^{∘n} ∘ F|_{strip}` on
`Re z > X + n`:

        S(F|_{Re z > X+n})  ⊆  ⋃_{k<n} tet^{∘k}(S(tet))  ∪  tet^{∘n}(S(F|_{X<Re z<X+1})) .

**What `S(tet)` is (measured, not proved).** `tet′ ≠ 0`; `tet → L, L̄` as `Im z → ±∞`; at the branch
points `−k` it tends to `∞`; along the cut `(−∞, −2]` from above, `tet(x + i0) = log(tet(x+1+i0))`
iterates the principal log from `ℍ` and tends to `L` again. So `S(tet) = {L, L̄, ∞}`, and the
post-singular set is `PS = {tet^{∘n}(L), tet^{∘n}(L̄) : n ≥ 0} ∪ {P, P̄}` (`L` is in the basin of `P`,
`pent_basin.py`).

**Conjecture U7 (the far-right values).** For every `F ∈ 𝒦`, the finite asymptotic values of `F`
along paths with `Re z → +∞` lie in `PS`. *Mechanism, as for `sexp`:* a path along which
`tet^{∘(n−1)}(F)` tends to `∞` in the direction where `tet → L` makes `F → L` one step later, so `L`,
and with it its whole forward orbit, **is** a far-right asymptotic value. For `sexp` the same mechanism
gives `{0, 1, e, e^e, …} = ` the orbit of `exp`'s asymptotic value `0`.

**Why TK/PC work for `exp` and not here — the sharp form of atlas X12.** For `exp` the post-singular set
is **real**, so the upper half-plane of values is free of it and the inverse continues there without
obstruction. For `tet` it lies **inside** `ℍ ∪ ℍ̄` and accumulates at the very fixed points `P, P̄`
the comparison runs to. What matters is not the real fixed point `q_4` but where `PS` sits.

**Where this leaves the gap.** Under U7, `δ = Φ_2 ∘ F_1 − id` continues over the closed fundamental strip
except where `F_1` takes values in `PS`. `F_1` takes them at least at `b_{F_1} + 1 + n`
(`F_1(b + 1 + n) = tet^{∘n}(L)`), which on the cylinder is the single class `[b_{F_1}]` that Lemma U3
treats, but U3 checks only critical values: an asymptotic value `L` of `F_2` is *also* taken regularly
by `F_2` (at `b_{F_2} + 1`), so the question is **monodromy**: which branch of `F_2^{−1}` the
continuation from `ℝ` reaches at `L`. Two sub-questions, both sharper than "what are the far-right
values": (i) prove U7, i.e. `S(tet) = {L, L̄, ∞}` and that `tet^{∘n}(S(F|_{strip}))` accumulates only in
`PS`; (ii) does `F_1` take `PS`-values anywhere else in the strip, and at `[b_{F_1}]` is the branch
reached the regular one? (ii) is a finite computation on `pent_K`.

Grade: the refutation and U5–U6 are T/R; U7 and the reading of X12 are **conjecture / N, V**.

### What would count as progress now

1. ~~**Compute `pent_K`**~~ *(done 2026-09-26, Step 2: `|c_1| = 9.44·10⁻⁶`, not a translation).*
   Remaining numerical work: the same at higher precision (mpmath) if the value is to be quoted to
   more than 7 digits.
2′. **Uniqueness of `pent_K`** (Step 4). *Domain-relative uniqueness (the TK form) is done*:
   Theorem 4.1, with `pent_K` satisfying its hypotheses numerically (univalent on a width-1 strip).
   Left: (a) certify that univalence; (b) absolute uniqueness in `𝒦`, which needs the finite
   asymptotic values of a member along paths with `Re z → +∞` — or a Speiser-type condition in `𝒦`;
   *(2026-09-27, Step 6: reduced to Conjecture U7 + a monodromy check at `[b_{F_1}]`; the PC/half-plane
   route is refuted by `tet(ℍ) ⊄ ℍ`.)* ~~(c) check *Uniqueness* X12's wording against TK~~ — *done 2026-09-26*: `refs.bib` had TK's title wrong ("…in Absence of a Real Fixed Point"); the paper is *Uniqueness of Holomorphic Abel Functions at a Complex Fixed Point Pair* (arXiv:1006.3981). X12, *Framework* Prop 7.2(iii) and *Hyperoperations* §7 corrected.
2. **Existence of `pent_K`** as a theorem — the analogue of Kneser's theorem one rank up. It turns
   Step 3′ into a theorem modulo two finite (certifiable) computations.
   *The target, with the right domain (2026-09-26).* There is `F`, holomorphic on
   `Ω = ℂ ∖ ({b_1 − s} ∪ {b̄_1 − s})_{s ≥ 0}`, with `F(z + 1) = tet(F(z))`, real and increasing on
   `ℝ` onto `(q_4, ∞)`, `F(0) = 1`, `F(z) → p` as `Im z → +∞` on vertical strips, and
   `F(b_1 + 1) = L`. Numerically `F = pent_K` satisfies all of it (Steps 2, 3′; `pent_domain.py`:
   the continuation to `x = −6` tends to `p` and matches `p + cμ^z` to `10⁻¹²` at `y = 12`). Stating
   it on the upper half-plane, as Step 3 did, is false.
   *Why Kneser's proof does not transfer* (reasoning only). Kneser's curve is `F_L^{−1}(ℝ)` for the
   regular superfunction `F_L(z) = Ψ_L(L^z)` at `L`. `L` is repelling for `exp`, which is entire,
   so `Ψ_L` is entire and the curve can be found anywhere. Here `p` is *attracting* for `tet`:
   `F_p(z) = Ψ_p(μ^z)` is single-valued only on the half-plane `|μ^z| < r`, whose image lies in the
   basin of `p` and misses `ℝ` (real points go to `+∞` under `tet`). Reaching the points where `F_p`
   is real needs continuation through `slog`, which is multivalued, and the branch points found in
   Step 3′ are exactly where that continuation branches.
   *Routes.* (a) ~~Kneser on a Riemann surface: the curve `F_p^{−1}((q_4, ∞))` on the surface of the
   `slog`-continuation of `F_p`, then Riemann mapping~~ — **closed by Proposition 5.1: that curve is
   empty on every continuation surface** (Step 5). (b)
   Computer-assisted: Newton–Kantorovich on the Cauchy formulation of Step 2 around the computed
   solution. Needs certified enclosures of complex `tet` (the `builds` cone; all current certified
   tooling in `~/book/numerics` is for `exp` and `L`), and there is no interval library installed
   beyond `mpmath.iv`. (c) Paulsen–Cowgill's existence argument for `tet`, if it is native to the
   Cauchy formulation; unchecked.
3. **Rank 6 onward.** Pentation is type I (no real fixed point), so the only principle there is
   complex; the comparison at rank 7 needs the fixed-point structure of `pent`, starting with its
   real fixed point `q_6`.

## Original plan (kept for the record)

1. A definition of the right-end chart at rank 4 that is canonical on its own terms (complex or
   asymptotic).
2. A numerical computation of `M_4` from Kouznetsov/Paulsen's `tet` — cheap once (1) is fixed — to
   see whether it is visibly a translation.
3. A proof, in either direction, that `M_4` is or is not a translation. The generic non-triviality of
   the classical Mather invariant is a reason to expect *not*, and a reason to state Conj 7.1
   rank-locally, with `M_n` as the gluing data, if so.

## Citations to confirm before any of this enters a paper

- Szekeres, *Regular iteration of real and complex functions*, Acta Math. 100 (1958) — in `refs.bib`.
- Kopell, *Commuting diffeomorphisms*, Proc. Sympos. Pure Math. 14 (1970).
- Mather, *Integrability in codimension 1*, Comment. Math. Helv. 48 (1973) — the usual source for the
  invariant; confirm.
- Navas, *Groups of Circle Diffeomorphisms* (2011) — textbook treatment of all three.
- Eynard-Bontemps–Navas, arXiv:1912.09305.
- Takens, *Singularities of vector fields*, Publ. IHÉS 43 (1973), and *Normal forms for certain
  singularities of vectorfields*, Ann. Inst. Fourier 23 (1973). The normal form is confirmed; the
  exact statement of the `C^∞` embedding result is not.
- Boshernitzan, *Hardy fields and existence of transexponential functions*, Aequationes Math. 30 (1986).
- Edgar, *Fractional iteration of series and transseries*, Trans. AMS 365 (2013).
