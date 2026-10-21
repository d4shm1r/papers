# Composition — a proposal

*2026-09-20. A plan, not a paper. It answers three questions: how many documents are
needed, whether they are one title, and where the base variable `a` enters.*

---

## 0. The work in one page

> **Framework**
> *Fractional powers under composition*

Addition, multiplication, exponentiation, tetration: each is the superfunction of the one before,
and each is built by iterating the one before. **Iterating a map and promoting an operation to the
next rank are the same question asked at two levels — what is a fractional power under
composition?** This book asks it once and answers it as far as it can honestly be answered: almost
completely at the level of *structure*, not at all at the level of *selection*, and it says exactly
where and why the two part company.

The object is a single function of three real variables,

        H(z, a, b) = the rank-z operation of base a, applied to b,

fixed by `H(z,a,b+1) = H(z−1,a,H(z,a,b))` and the classical anchors. Its three directions are not
independent: the recursion makes `b ↦ H(z+1,a,b)` an orbit of `H(z,a,·)`, so **the argument axis at
one rank is the fractional-iterate axis at the rank below**. What is left is two interpolation problems
— argument (≡ the flow one floor down) and rank — over the `(z,a)` half-plane, the base being a
parameter rather than an interpolation problem (*Framework* Prop 5.1) — and one machine, the chart equation `Φ∘f = g∘Φ`, which at every level reduces the problem
to two questions: existence of the chart (always, with a seed's worth of freedom) and selection of it
(never, without an external analytic principle).

**What is settled.** Everything that holds for *every* solution rather than a distinguished one.
Continuous half-iterates of `exp` are classified by a seed on one interval and are all translations
by `½` in an Abel coordinate, with two-sided collars, sharp growth, and exact propagation laws for
the logarithmic derivative and the Schwarzian. The rank ladder carries a staircase whose depth *is*
the rank, a pivot through which every rung passes, a strict alternation (a rung has a real fixed
point exactly at even ranks), and end brackets that place every domain endpoint and asymptote inside
an interval of length one, receding half a unit per rank. The base `e` is not a convenience but a
threshold: the ladder's normalisation (N2) holds at rank 3 precisely for `a ≥ e`, and below `η = e^{1/e}`
the alternation breaks. *(Corrected 2026-09-21: that the ladder theorems hold for all `a ≥ e` is Part
IV's main theorem, not yet proved; the cascade between `η` and `e` is conjectural beyond one
seed-free fixed point for `a < 1.5596…`. `e` is a normalisation threshold, `η` the only bifurcation
value.)* *(Superseded 2026-09-26: *Bases* Thm 2.5 proves every continuous integer ladder of base `a`
alternates, with the brackets, **iff `a ≥ 2`**, and without (N2). `e` governs (N2) and the rank order
only.)*

**What is obstructed, and proved to be.** No real solution of `f∘f = exp` is holomorphic on a
connected domain containing `ℝ` and the fixed point `L`. The geometry of the rank ladder — domain
endpoints, asymptotes, fixed points — cannot depend continuously on the rank, in any family
whatever. The successor `x↦x+1` is the unique injective fixed point of the rank step, so no rank
semiflow reaches rank `0`; the derivative there is the indefinite-sum operator, whose multipliers
`λ/(λ−1)` fill the plane, so the formal theory fails for the same reason the topological one does.

**What is open, and named.** Selection. Whether the canonical half-iterate is holomorphic anywhere;
whether the canonical ladder extends to non-integer rank; which principle selects the rungs at the
even ranks, where the classical uniqueness theorem's hypothesis fails; and the value of a single
number, the half-rank operation at `2`, bracketed but unknown to a single digit. An atlas of some
fifteen refuted routes records what selection is *not*.

**What it is not.** It is not a construction of Kneser's function: that is a separate, machine-checked
development (`ocac_2`, ~300 Lean modules) which proves the existence of the Abel chart with no hypothesis
left (2026-10-02) and, from it, Kneser's theorem on `ℝ` (2026-10-03), and which this book cites the way it cites Kneser (1950) — as literature. It is not a
numerical study: the numbers here are evidence, never steps, and the one canonical constant it quotes,
`κ(0) = 0.4985632879…`, is explicitly uncertified.

### The six parts

*(Decision 2026-09-21: **five parts.** Part V, *Table*, is dissolved — every section of its outline was
already covered by *Framework* §§5, 7.2, *Hyperoperations* §§2–3, 5 and *Uniqueness* §4, except the `(z,a)` picture,
which moves to *Bases* §5. *Uniqueness* is renumbered Part V. The tables below keep the original numbering
as a record.)*

| | part | what it does | status |
|---|---|---|---|
| I | **Coordinates** | the chart equation and its three models — Abel, Koenigs, Écalle — plus the seed/selection frame, stated once for everything downstream; ten classical facts and no more | to write, ~20pp |
| II | **Half-exp** | the fractional-iterate axis: all real solutions of `f∘f=exp`, in order of increasing hypothesis, ending at a certified non-existence in `ℂ` | **exists, 28pp** |
| III | **Hyperoperations** | the rank axis: the ladder `e+x, ex, eˣ, tet, pent, …`, its exact invariants, and three obstruction theorems | **exists, 19pp** |
| IV | **Bases** | the parameter axis: `η` the bifurcation value, `e` the normalisation threshold, the alternation theorem (`a ≥ 2`, proved), the (conjectural) cascade on `(η, 2)`, the parabolic base, the `(z,a)` checkerboard | to write, ~25pp |
| V | **Table** | the surface `H(z,a,b)` itself: the identification `(★)`, domains, and the obstruction atlas across all axes | to write, ~15pp |
| VI | **Uniqueness** | which principle applies where, why none is global, the refuted routes, the conjectural unified statement | to write, ~20pp |

About **130 pages**, of which **47 exist**. *(2026-09-23: 93 pp now written — Construction 29,
Rank 21, Abel 7, Selection 8, Composition 15, Transport 13; the last two are frame and research
paper, not parts. A level-2 axis — the diagonal of a ladder — was added to Hyperoperations §6 and Linearisation §9
on 2026-09-23.)* On the ordering of §8 the remaining exposition is roughly
two months of writing; Part VI and the formal level-1 research (§6) are open-ended and should not be
scheduled.

### The honest ledger

- proved, and true for every solution: the whole of II §§1–4, III §§1–4, IV as outlined;
- proved, given the canonical object: II §§5–8 (one hypothesis, currently owed by the other cone);
- measured but uncertified: every decimal in the work, `κ(0)` included;
- conjectural and named: five conjectures and eleven problems across II, III and VI;
- refuted, and recorded as such: about fifteen routes.

Nothing in the book waits on the Lean development. *(Corrected 2026-10-02/03: this paragraph used to say
that when the development closes, one hypothesis in Part II becomes a theorem. It closed, and it does
not: it gives Kneser's chart near the fixed point, its uniqueness on that region and a local
half-iterate — not the invariant domain of holomorphy that hypothesis (H) asks for, register C3.)*

---

## 1. The unification: fractional powers under composition

One operation — composition. One question — **what is a fractional power of it?** The whole
project is that question asked at two levels.

| level | the thing composed | a fractional power of it is | your documents |
|---|---|---|---|
| **0** | a map `f` | `f^{∘t}` — a **fractional iterate** | `halfexp.tex`, P5, `ocac_2` |
| **1** | the operator `𝒮` that sends a map to its superfunction | `𝒮_t` — a **fractional rank** | `hyperoperation.tex` |

One machine serves both levels: the **chart equation**

        Φ ∘ f  =  g ∘ Φ ,        g the simplest possible model,

with three models sufficing *for the real increasing rungs of this programme* — `g = T : x ↦ x+1`
(Abel), `g = λ·` (Koenigs, at a hyperbolic fixed point), `g = T` at infinity (Écalle–Fatou, at a
parabolic one). *(Not true of iteration theory in general: Böttcher, several petals and singular
values lie outside; see *Framework* §3.)* Once the chart exists, fractional
powers are free: `f^{∘t} = Φ^{-1} ∘ T_t ∘ Φ`. So at **every** level and in every category the
subject has exactly two questions:

- **(E) existence of Φ** — always yes, with a seed's worth of freedom (one function per
  fundamental interval);
- **(S) selection of Φ** — the only hard part, and it always needs an *external* principle
  (complex analyticity, Kneser/TK), never the equation itself.

That is the grand unification, and it costs no new mathematics: it is a relabelling of what you
already proved. Its value is that it makes the grid below exhaustive, and the grid is the map you
were missing.

### The grid

Three categories × two levels. Every asset you own lands in exactly one cell.

| | **formal** (series, Gevrey, resurgence) | **topological** (continuous, seeds) | **analytic** (holomorphic, selected) |
|---|---|---|---|
| **level 0** — maps | P2 Gevrey engine, P3a resurgence, P3b tensor law, majorants | `halfexp.tex` §§2–3; classification by seeds | `halfexp.tex` §§4–6; P5; **the whole `ocac_2` cone**; Kneser/TK |
| **level 1** — operators | begun (*Linearisation* §9) | `hyperoperation.tex` | Conj. 7.1–7.3 of *Hyperoperations* (open) |
| **level 2** — ladders | *Linearisation* Prop A.1 | *Hyperoperations* Props 6.8–6.9 | not begun *(added 2026-09-23)* |

Two readings. First, the **base** `a` is not a fourth axis: it selects *which model* `g` is —
for `a > η` no real fixed point (real model: translation; complex fixed points repelling, which is
Kneser's route), parabolic at `a = η`, a real attracting–repelling pair below — so Part IV is the parameter of the
chart equation, not a new theory. Second, there is **one empty cell**, and it is reachable with
machinery you already built (§6).

### The identification that collapses the axes

The recursion says `b ↦ H^a_{z+1}(b)` is an orbit of `H^a_z` through 1:

        H^a_{z+1}(b)  =  [H^a_z]^{∘b}(1)                                    (★)

**The argument axis at rank z+1 is the fractional-iterate axis at rank z.** So `halfexp.tex`
is not a separate subject: it is the `b`-axis at rank 4, since `tet(b) = exp^{∘b}(1)` and
`κ(0) = tet(−1/2)`. There is one surface `H(z,a,b)`, and (★) says two of its three directions are
the same direction one rank apart.

**Recommendation: one title, `Composition`, six parts.** The title is literal, not poetic: the
subject is fractional powers under composition. Each part is separately postable in the current
house style. Two of the six exist.

## 2. Why not six independent papers

Three of the strongest results are *cross-axis* and cannot live in a single-axis paper:

- the alternation theorem (rank axis) is governed by a *base* threshold (§4 below);
- (★) means the half-iterate paper's selection problem **is** the rank paper's seed freedom, read
  one rank down — two documents currently prove sibling theorems in different notation;
- the selection principles (Kneser/TK, regular iteration, Écalle at the parabolic base) are chosen
  by *where you are on the base axis*, not by which axis you are moving along.

Six papers would each need to restate the shared frame (Abel coordinate, superfunction, seed,
selection) and would still leave those three results homeless. One title with numbered parts costs
one foundations part (Part I) and buys a single set of conventions, one bibliography, one status
table, and the freedom to state a theorem in the part where it is true rather than where it fits.

---

## 3. The dependency stack

```
        Part I  Coordinates ......... Abel / Koenigs / Écalle; superfunction; seed; selection
              |                       (the "base mechanism": what every part conjugates by)
              |
      +-------+---------+-----------------+
      |                 |                 |
   Part II          Part IV           (Lean: RiemannMap, holomorphic log/sqrt,
  Construction        Base             Montel, Hurwitz, Goursat — already proved
   (b-axis,        (a-axis)            in ~/ocac_2, cited by II and VI)
    base e)             |
      |                 |
   Part III  Rank ......+                Part III assumes Part II's conclusion as (HI)
   (z-axis, base e)     |
      |                 |
      +-------+---------+
              |
          Part V  Table ............ H(z,a,b): the whole surface, the (z,a) checkerboard
              |
          Part VI Selection ........ one principle or none; the numerics protocol
```

This is the `free`/`given` cone only; the `builds` cone (`ocac_2` and the Abel–Kneser paper) hangs
off the same classical base and never feeds into it — see `LAYERS.md` §2, which is the reason the
graph looked cyclic.

Nothing above Part I is circular: II owes I the Abel coordinate, III owes II exactly one
statement (the canonical rank-3→4 step), IV owes I the Koenigs/Écalle dichotomy, V owes III and IV
their type theorems, VI owes everything.

---

## 4. The base axis — why it is the most interesting unwritten part

Checked numerically on 2026-09-20; these are the headline results Part IV would prove.

**The pivot generalises.** `H^a_z(1) = a` for every rank `z ≥ 2`: all rungs of a base cross at
`(1, a)`. The staircase `H^a_z(-k) = -(k-1)` is *base-free* — it is the same for every `a`.

**Base 2 has a second pivot.** `2[n]2 = 4` for every `n`, so at base 2 all rungs cross at `(1,2)`
**and** `(2,4)`. For any other base the second column is not constant: `H^a_z(2) = H^a_{z-1}(a)`,
a value at a non-integer point, which moves with the rank.

**Base e is the normalisation threshold of the rank ladder — not a convenience.** *(Wording
corrected 2026-09-21: "critical" is reserved for `η`; what follows proves the threshold at rank 3
only.)* The regularity condition
(N2) of *Hyperoperations* (`H_z(x) ≥ x+1` on `[0,1]`, which propagates to `[0,∞)` and rules out stray fixed
points at every rank) reads at rank 3 as `a^x ≥ x+1` on `[0,1]`, and

        a^x ≥ x+1 on [0,1]   ⟺   ln a ≥ 1   ⟺   a ≥ e .

Base 2 fails it (`2^{1/2} = 1.414 < 1.5`). **`e` is exactly the smallest base at which the ladder
dominates the successor on the fundamental interval**, which is the real reason *Hyperoperations* is clean at
base e and why `π` gives nothing new (`π > e`: same regime, same theorems, different constants).

**Below e, a cascade.** Rungs acquire extra fixed-point pairs, rank by rank, as the base drops:

| base | what breaks | rigorous? |
|---|---|---|
| `a ≥ e = 2.71828…` | nothing; *Hyperoperations* applies verbatim | yes |
| `a < e` | (N2) fails at rank 3; the rank order is open on `[2, e)` | yes, sharp |
| `a < 2` | some continuous `tet_a` has a fixed-point pair in `(1,2)`; alternation holds for *every* ladder iff `a ≥ 2` (*Bases* Thm 2.5) | yes |
| `a ≤ b* = 1.6350785…` (root of `a^{a^a} = 3`) | *every* continuous `tet_a` has a fixed point in `(1,3]`; above it *some* ladder alternates at every rank (*Bases* Thm 3.2) | yes, sharp |
| `a < 1.5596104…` (root of `a^a = 2`) | `tet_a(2) = a^a < 2`: tetration gains a fixed point in `(1,2)` | yes, seed-free |
| `a < η = e^{1/e} = 1.4446678…` | `a^x` itself gains two fixed points; the alternation **breaks** (it does not flip — verified at `a = √2`, where ranks 3 *and* 4 both have fixed points, so `B+1 = Bᶜ` fails) | yes |
| `a = η` | the fixed point is parabolic (multiplier 1): Koenigs fails, Écalle needed | yes |
| `a = 1` | total degeneracy: `H^1_z ≡ 1` for `z ≥ 3` | trivial |
| `e^{-e} ≤ a < 1` | rungs *decrease*; the whole increasing-rung frame of *Hyperoperations* is void | yes |
| `a < e^{-e} = 0.0659880…` | the tower has no limit; 2-cycle | classical |

**Conjecture (the cascade).** There are critical bases `a_3 = η < a_4 ≤ 1.5596… < a_5 < …`
increasing to `e`, where `a_n` is the base at which rank `n` acquires a fixed-point pair by
tangency, and `(N2)` at `a ≥ e` is the statement that the cascade has completed. *(Refuted as stated
2026-09-26: by *Bases* Thm 2.5, odd-rank critical bases and every tangency right of the staircase lie
below `2`; the cascade lives on `(η, 2)`. And `a_4 ≤ 1.5596…` is false: by *Bases* Thm 3.2 the fixed
point is forced up to `b* = 1.6350…`, so `a_4 ≥ b*`.)*

**The `(z,a)` checkerboard.** Type I (no fixed point) and type F (a fixed point) alternate in `z`
(*Hyperoperations*, Thm. 3.5) and flip across `a = η`. Plotting type over the `(z,a)` half-plane is the single
picture the whole programme is about, and it is cheap to produce.

---

## 5. The six parts

| # | Title | Object / moving variable | Status | Est. |
|---|---|---|---|---|
| I | **Coordinates** | none — the machinery: Abel, Koenigs, Écalle, superfunction, seed, selection, stated once and abstractly | to write; mostly assembly + the abstract seed theorem that II and III each instantiate | ~20pp |
| II | **Half-exp** | `b` at rank 4, base e (`f∘f = exp`) | **exists**, 28pp; one open problem (holomorphy of the canonical rung) | — |
| III | **Hyperoperations** | `z`, base e | **exists**, 19pp; seven open rows | — |
| IV | **Bases** | `a` | to write; §4 above is its spine; highest new-mathematics content | ~25pp |
| V | **Table** | the surface `H(z,a,b)` itself: (★), domains, the `(z,a)` checkerboard, the obstruction atlas | to write | ~15pp |
| VI | **Uniqueness** | which of TK / regular / Écalle applies where, why none is global; the **refutation atlas** (~15 `X` results) as its spine; the conjectural unified principle; the numerics protocol | to write; the atlas part can be written now (§8, move 3) | ~20pp |

Beside the parts, and not one of them, sits the programme's first research paper:
`linearisation.tex` (**Linearisation**, 8pp), the tangent theory of the rank parameter — the rank tangent
ladder, its weighted space, the kernel/selection correspondence, the spectral separation and the
transition law. It draws on Parts II and III and belongs logically between Parts III and V.

A seventh, **Formalization** — what is machine-checked in `~/ocac_2` and what each residual rests
on — is a different genre (it tracks Lean, not mathematics) and should stay a technical note
attached to the whole, not a part.

**Answer to "how many": six.** Five if Part V is folded into Part VI; seven only if Part IV splits,
which it may: the region `a < 1` (decreasing rungs, complex dynamics, Shell–Thron) is a different
subject from the cascade on `(η, e)`, and if it grows past ten pages it should become
**IVb. Small bases**.

---

## 6. The empty cell: a formal theory of rank

The grid has one hole — **level 1, formal** — and it is the single best place to add new
mathematics, because the tools for it are already built and idle.

At level 0 the formal theory is classical and you have re-done it: the Abel function of a map has a
divergent expansion, Gevrey classes control it, resurgence organises it (P2, P3a, P3b — all
closed). At level 1 nothing exists, and the linearisation is already in hand: by *Hyperoperations* §6,
`D𝒮` at the successor is the indefinite-sum operator, with exponential modes `λ^x` carrying the
multiplier

        m(λ) = λ/(λ−1),        an involution, neutral exactly on Re λ = ½.

**Target 0 is done (2026-09-20).** The linearisation is explicit at *every* rung, not just at the
successor. For `S = 𝒮[F]` and a perturbation `V` of `F`, the tangent `W = D𝒮_F[V]` satisfies

        W(x+1) = V(S(x)) + F'(S(x))·W(x),        W = 0 on the seed interval,

and, since `S'(x+1) = F'(S(x))S'(x)`, the coefficient telescopes: with `w := W/S'`,

        w(x+1) − w(x) = V(S(x)) / S'(x+1).

So `D𝒮` is the indefinite sum conjugated by multiplication by `S'` — at the successor `S' ≡ 1` and
this is the earlier formula. Two consequences. The tangent field obeys a *linear* ladder
`V_{z+1} = D𝒮_{H_z}[V_z]` whose solution is an orbit sum, and since orbits grow like towers the sums
converge very fast for bounded `V`: on a regular rank interval the tangent field is analytically
well-behaved. But `W` is pinned only by its value on the seed interval, so **the linear problem
carries exactly the same one-function-per-rank freedom as the nonlinear one** — linearising computes,
it does not select. (Checked numerically against a finite difference for `F = exp`.)

**⚠ Novelty caveat on Target 0 (2026-09-20).** Perturbing `Φ∘F = Φ+1` gives
`χ − χ∘F = Φ'∘F · V`, a **cohomological equation**, and the transport formula is its telescoped
solution. In the form

        Σ_{j≥0} V(F^{∘j}(y)) / (F^{∘(j+1)})'(y)

it is the classical variational formula for a linearising coordinate, known in one-dimensional
dynamics. **The formula is derived, not new.** What is new is the rank reading (`V_{z+1} =
D𝒮_{H_z}[V_z]`), the tower-speed convergence, and the kernel statement below. Claim those.

**The invariant form.** With densities `v := V/F'` and `w := W/S'`, and `Φ = S⁻¹`,

        Δw = (v · Φ') ∘ S ,      term_j = (V/F')(S(x+j)) / S'(x+j) ,

so the natural hypothesis for convergence is a bound on `V/F'`, not on `V`. Under
`‖V/F'‖_∞ ≤ C` on the orbit, the orbit sum is dominated by `C·Σ 1/S'(x+j)`, which for these
hierarchies is tower-fast: `D𝒮` is then **bounded and strongly contracting** in the weighted norm
`‖V/F'‖_∞`. No contradiction with the `λ/(λ−1)` multipliers: those modes are not in that space —
the spectral obstruction is formal/germ-level, the contraction is in the weighted space.

**The kernel is the seed freedom.** Homogeneous solutions of the transport equation are the
`F`-invariant functions, i.e. the **1-periodic functions of the chart**. So "linearisation
propagates selection but does not create it" is not a separate theorem: it is the statement that
`ker Δ` in chart coordinates is the 1-periodic functions, the infinitesimal image of the seed.

**A concrete prediction for the transition.** If the transition rank `t₀` is a tangency (saddle-node)
as Remark 5.2 argues, the backward orbit traverses a bottleneck in `≈ π/√(a(z−t₀))` steps, each step
one unit of argument, so

        d_z  ~  −π / √( a (z − t₀) )        as z ↓ t₀ .

A square-root law for the moving domain, falsifiable numerically on any model family. This is the
first candidate result for the boundary-layer section, and it is sharper than asking for a scale
`ℓ(z)` without a mechanism.

**Measured, 2026-09-20** (`scratchpad` scripts, to be folded into the paper's numerics section):

| claim | result |
|---|---|
| `K_F = sup_x Σ_j 1/S'(x+j)` for `F = exp` | **2.3922** — so the weighted statement is *boundedness*, with tower-fast tail decay; contraction is asymptotic along the orbit, not global. Claim accordingly. |
| symmetric-difference verification of `W` | slope **2.00** at `x = 1.6` and `x = 2.3`. ⚠ test points must involve ≥ 2 compositions: at `x ∈ (0,1]` the perturbation `(1+ε)exp` is *linear* in `ε` and the check is vacuously exact. |
| saddle-node law, at the one explicit tangency (`a^x` at `a = η`, `x* = e`) | `α = e·η^{e−1} = 5.114709`, `β = (ln η)²η^e/2 = 0.183940`, predicted `N√ε → π/√(αβ) = 3.238931`; measured **3.23540** at `ε = 10⁻⁸` (ratio 0.99891, converging). **The constant is right, not just the exponent.** |

So C5 should be stated with its constant, `d_z ~ −π/√(αβ(z−t₀))`, as a proposition *under a stated
transversal-tangency normal form*, with the base-axis instance above as the verified case of the
mechanism.

**Target 0b done (2026-09-20): the tower is over one operator.** Differentiating the ladder twice
gives the *same* linear recursion with a new forcing term:

        Z(x+1) = F'(S(x))Z(x) + [ U(S(x)) + 2V'(S(x))W(x) + F''(S(x))W(x)² ]

hence `A_{z+1} = D𝒮[A_z] + D²𝒮[V_z,V_z]`, and inductively every `∂_z^k H_z` solves that recursion
with forcing polynomial in the lower orders. So a higher-order rank calculus is a tower over one
operator, not a sequence of new ones. **But the forcing contains `V′`, so `X_F` does not close at
second order**: the calculus layer needs a weighted `C¹` scale, which is now a stated problem.
(Verified against a second difference; in `linearisation.tex` §11.)

Three further targets, in order of cost:

1. **The spectrum is everything.** *(Done 2026-09-21 as* Transport *Prop 9.3: the resonances are exactly the line `λ + μ = 2`, the quadratic coefficient `q/(λμ−1)` is non-zero on its whole real part, so no formal linearisation exists at σ — at order 2, for real modes. Also: `m < 0` on all of `(0,1)`, so Props 9.1–9.2 hold for a continuum of modes.)* `m` is a Möbius involution onto `ℂ ∖ {1}`, so the multipliers of
   `D𝒮` fill the plane: resonances `m(λ₁)···m(λ_k) = m(λ)` are unavoidable, and **no formal
   linearisation of `𝒮` at the successor exists**. *(2026-09-21: keep this separate from square
   roots. Formally, real square roots of `D𝒮_σ` do exist — the −1 eigenspace `{2^{−x}p}` is
   infinite-dimensional — but none is linear over the 1-periodic functions, i.e. the seed
   directions: *Linearisation* Prop 9.2, Culver's criterion over that ring.)* This is a sketch, it is cheap, and it would be
   the formal shadow of *Hyperoperations*'s Theorem 6.5 (rank 0 unreachable) — two proofs of the same
   obstruction, one topological and one formal, which is exactly the kind of agreement that makes a
   frame trustworthy.
2. **A formal rank series away from the successor.** Ask for `H_z` as an asymptotic series in
   `z − n` around an integer rank, with coefficients determined by the recursion. Does it have a
   Gevrey order? Your P2 majorant machinery answers this question and nothing else currently uses it.
3. **Resurgence at the parabolic base.** At `a = η = e^{1/e}` the fixed point is parabolic, which is
   the native habitat of resurgence — the one place in the whole project where P3a's engine applies
   *as designed* rather than by analogy. This links Part IV to a closed problem and is the cleanest
   justification for having built P3a at all.

4. **Is the ladder a hyperbolic orbit of `𝒮`? (added 2026-09-21)** The model is renormalization in
   one-dimensional dynamics: `Rg = a⁻¹·g∘g(a·)` acts on unimodal maps and has a **hyperbolic** fixed
   point, which is where Feigenbaum universality comes from (global hyperbolicity: de Faria–de Melo–
   Pinto). `𝒮` is the same kind of object, an operator on a space of maps, and at the successor it is
   maximally non-hyperbolic (multipliers `λ/(λ−1)` fill the plane). The question is whether the ladder
   `(H_n)` is a hyperbolic *orbit*: whether the rank tangent cocycle `V_{n+1} = D𝒮_{H_n}[V_n]`
   (*Linearisation* Thm 8.1) has an exponential dichotomy in the weighted spaces `X_{H_n}`. If it
   contracted, high ranks would forget the low rungs — a universality statement for hyperoperations.

   **First result, 2026-09-21: for a seed-fixed `𝒮` the answer is no, by one line.** Take x in
   the seed interval, where `W = 0` (*Linearisation* Thm 5.1). Then `W(x+1) = V(S(x))`, so on the first
   interval after the seed `D𝒮` is composition with the seed, and in densities
   `w(x) = v(h(x−1)) / h′(x−1)` on `[0,1]`. With *Hyperoperations*'s unit-slope linear seed this is `w = v`
   exactly: the density on `[0,1]` is **copied unchanged from rank to rank**, forever. With other
   seeds the block is a weighted composition operator whose norm is controlled by `h′` alone; by the
   pivot (`H_z(0) = 1`, `H_z(1) = e` at every rank) the seed slopes cannot drift exponentially,
   though they are not otherwise controlled. So the cocycle has a neutral direction, and the recursion alone cannot make the
   ladder hyperbolic. (Consistent with the measured `K_F = 2.39 > 1`: contraction lives only in the
   orbit tail.)

   **What this reframes.** Renormalization is a *function* on map space; `𝒮` is a correspondence
   made into a function by a selection. Any hyperbolicity must therefore come from the derivative of
   the **selection** — `D𝒮 = (seed-fixed transport) + (transport of the seed variation)` — so the
   target becomes: *is there a selection whose derivative damps the neutral block?* A selection that
   contracted the ladder would give universality at high rank, which is a checkable property, so
   this is a new *selection criterion* for Part VI. It sits naturally beside Prop 7.2 and Prop 4.3 of
   *Framework*: canonicity does not propagate, symmetry does not climb, and now **the recursion's
   own linearisation is neutral on the fundamental interval**.

   Next steps, in order: (a) state the neutral-block lemma in *Linearisation* (§6, after Thm 6.1, since
   it explains why `K_F` bounds but does not contract); (b) measure the cocycle numerically for the
   linear-seed ladder `H_3 → H_4 → H_5` with a perturbation supported away from `[0,1]` — does the
   tail part contract? — using `hyperops/code/hyperops.py`; (c) only then ask about seed-varying
   selections. **V:** no literature connecting superfunction/promotion operators to renormalization
   was found (search 2026-09-21); treat as unchecked, not as absent.

**V-flag** (per `LAYERS.md` §4): I have not checked the literature for a formal theory of
fractional rank. Verify before claiming novelty; the tetration community has attempted continuous
rank, and attempts should be found before results are announced. **First finds (search
2026-09-21), to read and compare against *Hyperoperations* §§5–7 and *Linearisation*:** Crespo et al., "Fractional
Mathematical Operators and Their Computational Approximation", *Math. Probl. Eng.* 2016, 4356371
(a continuous spectrum of operations between addition and multiplication); the Tetration Forum /
"Home of Tetration" hyper-operator archive (Robbins), which notes that interpolating rank at fixed
base reduces to interpolating tetration — a relative of *Framework* Prop 5.1 that must be credited.
**Comparison done 2026-09-21** (step 2 of the overview). Read: Nixon arXiv:2101.03021 (full text),
Nixon arXiv:2106.03935 (abstract), the Trappmann–Robbins Tetration FAQ (2008), Robbins' hyper-operator
page. Crespo 2016 and the Citizendium pentation page returned 403 — **still unread**. Outcome:
*Hyperoperations*'s staircase, parity alternation and even-rank bracket are **folklore** (Trappmann, via Nixon
App. A, stated without proof) → regraded R. The odd-rank bracket, *Hyperoperations* §§5–6 (no continuous geometry,
the rank operator, rank 0 unreachable) and *Linearisation* were not found anywhere → stay N, still V.
Robbins' remark is about exp/log-conjugation ladders (Bennett 1915, Trappmann's commutative ones),
where continuous rank is free given a flow of `exp`; it is a *contrast* with *Hyperoperations* Thm 6.5, not a
prior version of *Framework* Prop 5.1 (which is classical, Kuczma). Credits are now in *Hyperoperations* §1
and *Framework* §11 (§10 since 2026-10-16 is the transport calculus).

---

## 7. Notation to fix now (before Part IV is written)

- `H^a_z(b)` throughout; `H_z(b) := H^e_z(b)` only inside Parts II–III, with a one-line note.
- `E_z := H^e_z` for the base-e ladder; avoid `Π` for base π (clashes with products) — if a second
  named ladder is wanted, use `P_z := H^π_z` and say once that it is not qualitatively new.
- Critical bases get names and keep them: `η := e^{1/e}`, `ϑ := e^{-e}`, `a_n` for the cascade.
- Keep the two existing files' local names (`d_z`, `p_z`, `q_z`, `K_z`, type I / type F); Part IV
  writes them `d_z(a)` etc., which is how the checkerboard is stated.

---

## 8. What to do, in order

Ordered by leverage per hour, not by logical order. Nothing here requires a decision before it
starts, and each step leaves a finished artefact.

| # | move | effort | why now |
|---|---|---|---|
| 1 | **Fix the frame.** §1's grid + the three tags of `LAYERS.md` §2 (`free` / `given` / `builds`) go into a one-page front-matter note that every document points at. | a day | It is the whole "grand unification", and it costs no mathematics. Everything after is cheaper for having it. |
| 2 | **Retro-fit Parts II and III.** One paragraph each: which cell of the grid, which mode, and (★). No rewriting. | an hour each | Makes two existing papers into two parts of one work. |
| 3 | **Refutation atlas.** *(Done 2026-09-21 as *Uniqueness* §4: 12 entries X1–X12. The ~15 of `LAYERS.md` §4 split by cone — about half are `builds`-mode and go to the formal paper's atlas.)* The ~15 `X` results of `LAYERS.md` §4, written as one note: what was believed, what killed it, what survived. | days | `free`-mode, depends on nothing hard, and is the most immediately publishable thing you own. Later it becomes the spine of Part VI. |
| 4 | **Part IV — Base.** §4 is its outline; the ladder theorem *(done 2026-09-26 as* Base *§2: every continuous ladder alternates iff `a ≥ 2`, no (N2))*, the cascade, the `(z,a)` checkerboard *(regimes done 2026-09-26 as* Base *Thm 3.2: some ladder alternates iff `a > b* = 1.6350…`; figure drawn, `bases/code/checkerboard.py`)*. | 1–2 weeks | The only part whose main theorems are already in reach, and the part that makes this more than two papers. |
| 5 | ~~**Part V — Table.**~~ *(Dissolved 2026-09-21; see §0.)* (★), the grid, domains, the obstruction atlas across axes. Mostly assembly. | a week | Short, and it is where the unification stops being a claim and becomes a theorem. |
| 6 | **Part I — Coordinates.** *(Done 2026-09-21 as* Abel*, 7 pp, all T-grade exposition. New in passing: Prop 2.3 — a chart covers ℝ iff `f` is onto — gives atlas X1 in one line.)* The ten facts of `LAYERS.md` §6 and the chart equation, written once. | ~2 weeks | Third, not first: write it to needs that IV and V revealed. Writing foundations first invites inventing machinery nothing uses. |
| 7 | **The empty cell (§6).** Target 1 is a sketch and cheap; targets 2–3 are real research. | open-ended | This is where new mathematics enters, and it re-employs P2/P3, which are otherwise finished and idle. |
| 8 | **Part VI — Selection** *(now Part V; written 2026-09-21, 8 pp. New: Prop 3.1 — P1/P2/P3 partition the promotions by type; `q₄ = −1.8503545`, `tet′(q₄) = 6.4607` (computed, Kneser tet via `~/book/numerics`), so P2 selects pentation; Prop 5.1 non-propagation by class; damping criterion; Conj 7.1 rank-analytic selection.)* Last: it will change shape as IV, V and 7 land. | — | The frontier. |

The `ocac_2` cone runs on its own clock. As of 2026-10-03 it has closed its goal (existence of the chart, no
hypothesis), proved the chart unique on its region, and continued it along `ℝ` to Kneser's theorem: `tet` on
`(−2, ∞)` and the canonical half-iterate on `ℝ`, both real-analytic. It is not a dependency of anything above (`LAYERS.md` §2), and
its closing did not turn hypothesis (H) into a theorem (register C3 stays open).

### Why this is "easy and consistent"

The whole bookkeeping is **two tags per statement** and nothing more:

        cell = (level 0 | level 1) × (formal | topological | analytic)
        mode = free | given | builds

Every theorem you write gets three letters. A statement whose cell and mode you cannot name is a
statement you do not yet understand — that is the entire discipline, and it replaces the four
overlapping record files for expository purposes (they stay, for the other cone).

---

## 9. Decisions that are yours

- **Six parts under one title, or three standalone papers** (half-iterate / rank / base) with the
  unification left implicit? The recommendation above is six parts; the cost is that no single
  document is postable as "the result".
- **Does Part IV carry complex bases** (Shell–Thron region) or is that deferred to VI?
- ~~**Is `Composition` the title**~~ — **decided 2026-09-28**: the series is *Fractional Iteration and Hyperoperations*, parts renamed into standard vocabulary (README §Renaming).
  `Composition` fits all three axes (iterate, promote, seed) and is in the one-word house style.
