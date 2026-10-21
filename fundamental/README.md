# Fundamental — what everything rests on, and what is built on it

*2026-09-26. A map of the collection by dependency: what is foundational, what is constructed by
applying it, and what is still open. It refines `plan/LAYERS.md` (layers L0–L3, modes
`free`/`given`/`builds`) into a reading order; where the two differ, `LAYERS.md` is the audit and
this file is the orientation. The Abel device itself is stated in `ABEL.md`.*

## The short answer

**Abel is the structural origin, but not the complete foundation.**

Every construction in the collection is the chart equation `Φ ∘ f = Φ + 1` applied to something:
to `exp` (the half-iterate), to each rung of the ladder (the next rung), to a family of bases, to the
superfunction operator itself. In that sense Abel is where everything starts.

What Abel does *not* supply is a canonical choice. The equation gives many solutions and never
selects one. So the foundation has three parts: **the Abel device, a classical toolkit, and one
selected object**. Everything else is built from them.

## The pattern: four stages, repeated at every level

Every question in the programme is one of four, asked of some object:

```
    existence  ──▶  non-uniqueness  ──▶  selection  ──▶  coherence
    (cheap)         (a torsor)           (external)       (the open core)
```

1. **Existence** — a solution exists. Always cheap: choose a seed, propagate it.
2. **Non-uniqueness** — the solutions form a torsor: one solution plus a periodic reparametrisation.
3. **Uniqueness** — an extra condition forces the periodic part to be constant. It is never
   supplied by the equation.
4. **Coherence** — selections made independently, at different ranks or bases, fit together.

At the single-map level, stages 1–2 are Abel's theorems and stage 3 is classical for the maps in
this programme. The programme's new mathematics is stages 2–4 at the levels *above* a single map.

## Where the freedom lives

Abel's central fact is that the freedom is exactly one periodic function. The same freedom
reappears at every level of the programme, in the same group:
`𝒢 = {increasing homeomorphisms of ℝ commuting with u ↦ u + 1}`.

| level | object | the freedom | where proved |
|---|---|---|---|
| one map `f` | Abel chart `Φ` | `Φ ↦ (id + p)∘Φ`, `p` 1-periodic: a torsor under `𝒢` | *Abel* Thm 2.4 |
| one map, as a flow | fractional iterates `f_t` | changed by `p` unless `p` is constant | *Abel* §2 (rotations of the orbit circle) |
| the half-iterate of `exp` | `g ∘ g = exp` | one seed, **once**: the equation propagates it over the whole line | *Half-exp* |
| one rung | `H_z` given `H_{z−1}` | one seed `h_z : [−1,0] → [0,1]` | *Hyperoperations*, seed theorem (§4) |
| the whole ladder | `(H_z)_{z>2}` | a family on the strip `(2,3]` × one seed **per rank** | *Hyperoperations* §4, "the freedom of the ladder" |
| the ladder, infinitesimally | `ker D𝒮_F` | exactly the 1-periodic functions of the chart | *Linearisation* Thm (C3) |
| the rank variable | `z ↦ H_z` | 1-periodic reparametrisations in `z` — what a uniqueness clause must kill | *Uniqueness* Conj 7.1 |
| two selections of one rung | the transition `M_n = Φ_R ∘ Φ_L⁻¹` | an element of `𝒢`; trivial iff a translation | `plan/GLUING.md` |

This is the deepest point of the architecture. **Abel theory identifies exactly where the freedom
lives, and every later theory asks what removes it, and whether the removals stay compatible from
one map or rank to the next.** The table also shows why the rank problem is strictly harder than the
half-iterate: there the freedom is one seed, once; on the ladder it is one seed per rank, and fixing
the integer ranks, even canonically, leaves every rank in between free.

## Dependency — not a single chain

```
                      ┌─────────────────── FUNDAMENTAL ───────────────────┐
                      │ A. Abel device    B. classical     C. the selected │
                      │  chart equation      toolkit          object       │
                      │  seed, torsor        Riemann map      Kneser tet   │
                      │  chart=superfn=flow  reflection       TK unique-   │
                      │  Koenigs, Fatou      max principle,   ness         │
                      │  (model changes)     Liouville                     │
                      │                      continuation,                 │
                      │                      singularities                 │
                      └───────┬─────────────────┬─────────────────┬───────┘
                              │ A + B only      │                 │ A + B + C
                    ┌─────────▼────────┐        │       ┌─────────▼──────────┐
                    │ free results     │        │       │ given results      │
                    │ true of EVERY    │        │       │ about the selected │
                    │ solution         │        │       │ object             │
                    │ alternation,     │        │       │ κ(0) = tet(−1/2),  │
                    │ init.-fn theorem,│        │       │ (HI) in Hyperops,  │
                    │ alternation thm, │        │       │ selection at the   │
                    │ obstruction thms │        │       │ even ranks (P2)    │
                    └─────────┬────────┘        │       └─────────┬──────────┘
                              └─────────────────┼─────────────────┘
                                        ┌───────▼────────┐
                                        │ OPEN: coherence │
                                        └────────────────┘
```

The two branches share a base and do not feed each other (`LAYERS.md` §2). Most of the
collection's theorems are on the left: they never mention Kneser, and they would survive unchanged
if a different selection were preferred.

A third cone, `builds` — constructing C from A and B — is the machine-checked development
`~/ocac_2`. It is a separate project and not a dependency of anything here.

## 1. Fundamental

The Abel device is classical (grade **T**); since 2026-09-29 Part I also holds the new general results about the
single-map object (the disc theorem, the basin obstruction, no equivariant real selection). It is written once, in `abel/` and `ABEL.md`, and cited
everywhere else.

### A. The Abel device — `abel/abel.tex`, `ABEL.md`

| fact | where |
|---|---|
| chart equation `Φ∘f = Φ + 1`; needs `f` fixed-point-free | *Abel* §1 |
| existence from a seed on one fundamental interval | *Abel* Thm 2.2 |
| range `(c, ∞)`; covers `ℝ` iff `f` onto; so `slog` is bounded below | *Abel* Prop 2.5 (for `exp`: `exp(ℝ) ≠ ℝ`) |
| classification: a torsor under `𝒢`, the universal cover of `Homeo₊(ℝ/ℤ)` | *Abel* Thm 2.4 |
| chart ↔ uniformisation ↔ superfunction ↔ semiflow ↔ invariant measure | *Abel* Thm 2.6 |
| the same device with other models at fixed points: Koenigs (dilation), Fatou (translation at ∞) | *Abel* §4 |
| what a selection principle is; which regularity classes can select; no equivariant real selection | *Abel* Def 2.7, §3 |

Koenigs and Fatou belong here, not in B: they are the equation `Φ ∘ f = g ∘ Φ` with a different model
map `g`, and they are what the selection principles P2 and P3 use.

### B. The classical toolkit — not consequences of the Abel equation

| fact | used in |
|---|---|
| `exp` has no real fixed point; `L_k = −W_k(−1)`, all repelling | Construction, Rank |
| continuous injective on an interval ⇒ strictly monotone | Construction, Rank |
| Riemann mapping theorem | Construction (complex) |
| Schwarz reflection, Morera | Construction (complex) |
| `Im` of holomorphic is harmonic; maximum principle; Liouville | Construction (complex), Selection, every uniqueness proof |
| analytic continuation and singularity structure | Selection; `plan/GLUING.md` Step 3′ (the singularities of `pent_K`) |

### C. The selected object — not derivable from A or B

| fact | used in |
|---|---|
| Kneser (1950): a real-analytic `tet` exists | `given` mode of Construction, Rank |
| Trappmann–Kouznetsov (2011): it is unique under their conditions | Rank, Selection |

Abel says there are many superfunctions of `exp`; C says which one. The logic is

```
    Abel equation  ──▶  many solutions  ──(external selection)──▶  one canonical solution
```

and that step is not a consequence of anything in A.

The ten facts of the 2026-09-21 *Abel* §8 (dropped from the rebuilt Part I; archived) sort as: A = facts 3–5 and 8, as *Abel* counts them; B = 1, 2, 6, 7, and 8
again; C = 9, 10. Nothing else is a prerequisite for the collection (`LAYERS.md` §6).

## 2. Constructed — what the collection builds on the foundation

Each part applies the Abel device along one axis. The *stage* column says which of the four stages
the part mainly advances.

| part | axis | the Abel element it applies | what it adds | stage | mode | grade |
|---|---|---|---|---|---|---|
| **Framework** | the frame | chart = inverse superfunction, one level up | the organising identity `Φ_z = H_{z+1}⁻¹`; promotion = Abel linearisation; the three layers; the impossibility map; the theorem catalogue | all | free | frame |
| **Half-exp** (II) | argument `b` | fractional iteration of `f = exp` | every real solution of `f∘f = exp`, in order of increasing hypothesis; Schwarzian band, propagation laws, collars | 1–2, then 3 under hypotheses | free / given | classification T; the rest N (V) |
| **Hyperoperations** (III) | rank `z` | superfunction of each rung; the torsor at every rank | the ladder; staircase, pivot, alternation; seed theorem and the freedom of the ladder; three obstruction theorems | 1–2 | free | N, some R |
| **Bases** (IV) | base `a` | the same as `a` varies; Fatou at `a = η` | the alternation theorem (every hierarchy alternates ⟺ `a ≥ 2`); the window (some ladder alternates ⟺ `a > b* = 1.6350…`) | 1–2 | free | N |
| **Uniqueness** (V) | selection | *Abel* Def 2.7: selection = forcing `p` constant | P1/P2/P3 partition the promotions by rung type; the refutation atlas X1–X12; damping criterion; rank-analytic conjecture | 3–4 | free / given | N, X |
| **Linearisation** | rank, infinitesimally | the torsor, linearised: the kernel of `D𝒮` | the rank tangent ladder; weighted space; kernel = seed freedom (*linearisation propagates selection, it does not create it*); spectral obstruction at the successor; transition law | 2, 4 | free, conditional on hypothesis (F) | N |

## 3. Status by level and stage

What is proved at each level. ✓ proved · ◐ partial or conditional · ○ open · — not applicable.

| level | existence | non-uniqueness | selection | coherence |
|---|---|---|---|---|
| one map `f > id` | ✓ *Abel* 2.2 | ✓ *Abel* 2.4 | ✓ for the programme's maps: Koenigs, Fatou, Kneser + TK | — |
| half-iterate of `exp` | ✓ | ✓ *Half-exp* | ◐ `given`: via `tet` | — |
| one promotion `H_z ↦ H_{z+1}` | ✓ seed theorem | ✓ seed theorem | ◐ P2 at even ranks, e.g. `tet → pent` (`q₄` hyperbolic, measured); P1-type for `pent`: uniqueness relative to a domain proved (GLUING Thm 4.1, univalence numerical), existence open (*Hyperoperations* Conj 7.1) | ◐ *Hyperoperations* Problem 7.2: `M₄` not a translation, numerically (`plan/GLUING.md`); proof conditional on `pent_K` existing |
| integer ladder | ✓ | ✓ one seed per rank | ○ a coherent class (*Hyperoperations* Conj 7.1) | ○ |
| continuous rank `z` | ◐ *Hyperoperations* Thm "exist" (pending): exists in abundance, jointly continuous off the transition ranks | ✓ the geometry cannot be continuous in `z` (*Hyperoperations* Thm 5.1) | ○ *Uniqueness* Conj 7.1 (rank-analytic) | ○ transitions (*Hyperoperations* Problem, continuity across the transitions) |
| base `a` | ✓ *Bases* | ✓ *Bases* | ◐ two regular iterations below `η` (*Uniqueness* open problem 4) | ○ |

Read by column: the unresolved questions are no longer about existence. They are about selection
above one map, and above all about coherence.

## 4. Open — the frontier

Not yet results. Tracked in `plan/PLAN.md` §8, `plan/BASE.md`, `plan/GLUING.md`, and the open-problem
lists of *Hyperoperations* §7 and *Uniqueness* §8.

- **Coherence across ranks** (*Hyperoperations* Problem 7.2). `plan/GLUING.md` measures the rank-4 Mather
  invariant: regular and Kneser-type pentation differ, `|c₁| = 9.44·10⁻⁶` (numerical). A proof that
  they differ exists *conditional on* the Kneser-type pentation existing (Step 3′); that existence is
  open, and Kneser's argument does not transfer (the fixed point `p` of `tet` is attracting).
- **Selection above one map**: a coherent class (*Hyperoperations* Conj 7.1), the rank semiflow (*Hyperoperations*
  Conj 7.3, *Uniqueness* Conj 7.1), the half-rank value `H_{7/2}(2)`.
- **Parameter-dependent selection**: the transitions in `z`; the two regular iterations below `η`.
- **Bases**: the cascade, parabolic base, level step, small bases (`plan/BASE.md`).
- **The `builds` cone**: constructing `tet` itself (`~/ocac_2`). Not a dependency of anything above;
  see §5.

## 5. The `builds` cone — P6 is the four stages at rank 4

`~/ocac_2`'s one open problem, P6 (a concrete `AbelChartData exp`: Kneser's chart, holomorphic +
injective + Abel + covering), constructs tier C. The papers cite C as literature, so **nothing here
depends on P6**. **P6 closed on 2026-10-02**: `abelChartData_exp : Nonempty (AbelChartData Complex.exp)`, no
hypothesis, audit build passed (`~/book/record/STATE.md`, regenerated; LEDGER §48–55). On 2026-10-03 the chart was
continued along `ℝ` and Kneser's theorem derived: `tet` real-analytic and increasing on `(−2, ∞)`, and the canonical
half-iterate real-analytic on `ℝ` (`exists_kneser_tet`, `exists_kneser_halfExp`; LEDGER §60–63). It is internal and
not yet independently read, so the papers still cite Kneser 1950; this section records only how it lines up with
the architecture.

P6's obligations are the four stages, at the rung `exp → tet`. The same stages one rung up, for the
Kneser-type pentation, are `plan/GLUING.md` Steps 3′–4:

| stage | P6 — `exp`, fixed point `L` (`~/book/record`) | rank 5 — `tet`, fixed point `P` (`plan/GLUING.md`) |
|---|---|---|
| uniqueness | on the chart's own region, among orbit-closed charts (`abelChart_exp_unique`, TK Route B, 2026-10-02); the corner route `ker T = ℂ` is vacuous — no Abel chart contains `L` (`abel_corner_hypotheses_unsat`) | Theorem 4.1, relative to a domain (Liouville on the cylinder); the Koenigs route (Remark 4.2) is available but not stronger |
| injectivity | closed (2026-10-02; the seam is a theorem): on the upper set, across the seam (G185), and on an open neighbourhood of the lens by the open mapping theorem (`Q4FromSeam`) | numerical: Darboux–Picard on the closed width-1 strip and on an L-shaped domain |
| covering | the band K2 is **proved** with certified numerics (`problemK2_certified`); `V ≠ ℂ` is proved from the fibres (`Q2FromFibres`); Q1 at the puncture is **proved** (`problemQ1_certified`, 2026-10-01) | hypothesis T2 of Theorem 4.1 is `covers`; free once `pent_K` exists |
| existence | Riemann map (G126) proved; the seam (`SeamData ∧ SeamExtension`) **proved 2026-10-02** (`SeamAssembly`): the height vanishes on the real boundary — by a boundary limit of the quotient map off `z = 1`, by properness without a limit at `z = 1` — and harmonic reflection extends the chart | Kneser's welding route is **closed**: every continuation of the Poincaré superfunction at `P` stays in the basin of `P`, and the reals are not in it (GLUING Prop 5.1). Existence is a boundary-value problem at the basin boundary; the Cauchy scheme solves it numerically only |
| the puncture | `z = 1`: `log` is singular at `0` and `tet(−1) = 0`; the one regime the band cannot reach — Q1, closed 2026-10-01 by a visit count: the winding of a return is minus the number of orbit points in one region `W`, and every return touching the puncture passes through it (`Q1SlitBranch`) | `b₁ = z₀ − 1`: `slog` is singular at `L` and `pent_K(z₀) = L`; harmless for uniqueness (Lemma U3) |

At both ranks the pattern of §"The pattern" holds exactly: **uniqueness closes by a short argument
once a domain hypothesis is granted, and the debt is existence/covering.**

## 6. Where a new result goes

1. **Level and stage.** Which object is it about (map, rung, ladder, rank family, base), and which
   stage does it advance? That places it in §3's grid.
2. **Mode.** Uses only A and B → `free`. Assumes C → `given`. Constructs C → `builds`, and it belongs
   to `~/ocac_2`, not here.
3. **Home.** About one map and its orbit space, classical or new, with no hyperoperation, base or numerics → `abel/`
   (Part I is the object paper since 2026-09-29) and a line in `ABEL.md`.
   Otherwise, by the variable that moves: `b` → Construction · `z` → Rank · `a` → Base · a selection
   principle → Selection · two or more → Composition (`LAYERS.md` §7).
4. **Status.** Conjectural, conditional on an unproved existence, or measured only → `plan/` until
   proved.
