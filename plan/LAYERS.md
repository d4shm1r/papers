# Layers — what is foundational, what is new, and why it feels circular

*2026-09-20. Companion to `COMPOSITION.md`. This file answers a different question from
`STATE.md` / `map.md` / `LEDGER.md`: not "what is left to prove", but "what rests on what,
and which of it is new".*

---

## 1. The diagnosis

You have an excellent **task ontology**: `STATE.md` (one page, generated), `map.md` (the tree),
`LEDGER.md` (the audit), `challenge.md` (what is open), `table.md` (history). Every one of them is
organised by *status* — proved, reduced, open.

Status is orthogonal to both of the things confusing you:

- a **proved** item may be a prerequisite or a result;
- a **proved** item may be a 1920s theorem or a 2026 theorem.

So no amount of looking at the existing records can answer "what is fundamental" or "what is new"
— the records do not carry those fields. You are not missing a document; you are missing **two
columns** on the documents you have.

---

## 2. The cut that removes the circularity

The circular feeling has a precise source. **The canonical object — Kneser's `tet`, the Abel
chart, `κ(0)` — appears both as a hypothesis and as a conclusion in your work.** `halfexp.tex`
*assumes* it to talk about the canonical rung; the whole P6 / Lean program *constructs* it. If a
statement is not tagged with which mode it is in, the dependency graph looks cyclic. It is not.

Tag every statement with one of three modes:

| tag | meaning | example |
|---|---|---|
| **free** | true for *every* solution; no canonical object mentioned | the staircase; the alternation; the collars; the Reduction Theorem's hypotheses |
| **given** | assumes the canonical object exists | `κ(0) = 0.4985…`; (HI) in *Hyperoperations*; the interpolation of smooth solutions |
| **builds** | contributes to constructing it | Koenigs `χ`, the Band Theorem, X1, `V ≠ ℂ`, C15 |

Then the graph is two **disjoint cones** sharing a base:

```
                 classical machinery  (L0/L1)
                  /                      \
        free ── given                    free ── builds
        "the book"                       "the formal paper"
     Composition, I–VI                 ocac_2 + the Abel–Kneser paper
```

`given` never feeds `builds`, and `builds` never feeds `given` — they meet only at the
existence theorem, once, at the end. **They are two works, not one.**

**Consequence worth internalising: the 200-odd Lean modules are not the foundation of
`Composition`.** They are a second project about the same object. *Framework* cites Kneser and
Trappmann–Kouznetsov as *literature*; that `ocac_2` re-proves both is a remark in a footnote, not a
dependency. The book's foundations are small (§6). This is why the pile feels unmanageable: you
have been treating one project's substrate as the other project's prerequisite.

---

## 3. The four layers, and a ten-second test

| layer | what it is | test |
|---|---|---|
| **L0 substrate** | classical statements you happened to (re)prove | "would this be in a textbook if your project never existed?" |
| **L1 machinery** | project-specific tools with **≥ 2 distinct consumers** | "does more than one argument cite it?" |
| **L2 structure** | theorems *about* the object, `free` or `given` | "does it say something true about half-iterates / rungs?" |
| **L3 frontier** | open, conjectural, or `builds`-mode and unfinished | "is it what you are currently trying to do?" |
| *(E) evidence* | numerics that **measure** | not a layer; cite as evidence, never as a step |
| *(C) certificates* | numerics that **emit a checkable object** | these *are* L1 — `emit_certified_step_lean.py`, `kneser_x1_certify.py` (7 of the 62 scripts) |

The single most useful line of that table is the last two: **about 55 of your 62 numerics scripts are
evidence, not results.** They belong in remarks and figure captions, never in a proof chain. The
other 7 are load-bearing machinery.

---

## 4. Novelty grades

Ask one question: *if the project vanished, would a competent analyst find this statement in the
literature?*

| grade | meaning |
|---|---|
| **T** | yes, statement and proof — textbook |
| **R** | yes the statement, no this proof — **new route** (most of the Lean work) |
| **N** | no — **new theorem** |
| **X** | it was believed and you **disproved** it — a negative new result |
| **V** | flagged: I cannot check the literature offline; verify before claiming |

**R is not N.** Proving the Riemann mapping theorem in Lean without Mathlib's missing primitives is
excellent work and is *not* new mathematics. Conflating them is the second half of the confusion:
200-odd modules feels like 200 units of advance, but most of it is L0/R — infrastructure.

**X is worth more than you are counting.** You have ~15 refutations (A3 false as stated; S-E false;
P6Common false; SVS refuted; contour matching refuted; S-F.5 short by 1466×; Route A / Poincaré
refuted; G59 aimed at the wrong target; X2/hext refuted at the puncture; spike-width refuted; the
half-disk version false; the metric level reading refuted; both tile-injectivity routes vacuous;
Option B circular; the chord-band grid artefact). These are N-grade results of negative sign, they
are the hardest kind to get, and they already have a home (`selection-by-regularity`'s obstruction
atlas). **Ten of them in one paper is a paper.** *(2026-09-21: sorted by cone. The selection-side
half — S-E, P6Common/end ladder, SVS, contour matching, S-F.5, the Gevrey and height-chart bridges —
is now *Uniqueness* §4, X1–X12. Route A/B, the chord band, spike width, half-disk, metric level, tile
injectivity, G59 and X2/hext are `builds`-mode and belong to the formal paper's own atlas; A3 to P4.)*

---

## 5. The audit

### L0 — substrate (T statement, R proof) — *not* your new mathematics
`GoursatTriangle`, `MontelTheorem`, `HurwitzTheorem`, `StarConvexPrimitive`, `HolomorphicLog`,
`SimplyConnectedLog`, `DiskAutomorphism`, `RiemannMap{Extremal,Normalized,SimplyConnected,
Uniqueness,Symmetry,Competitor}`, `SchwarzPick`, `SchwarzReflection`, `Harmonic{MaxPrinciple,
ReflectionProof,Trace}`, `IsolatedSingularity`, `PuncturedPlaneClassification`, `Herglotz*`,
`InverseHolomorphy`, `EntireInverseAffine`, `Hanner*` **(V — the sharp `L^p` constant may be
Ball–Carlen–Lieb; check before claiming)**.
Two items here are genuinely reportable, as **R+**: the Riemann-mapping route that bypasses
Mathlib's primitives TODO, and the gap found and fixed in Mathlib's `StarConvex` API.

### L1 — machinery (≥ 2 consumers)
`DiskEnclosure`, `CertifiedStep`, `ChordConeAssembly` (certified interval arithmetic for `ℂ`) — R;
`Koenigs{Chi,ChiGlobal,ChiExtend,Psi,Basin,Monodromy}` (Koenigs globalised on `ℍ`, `χ(z) = L·χ(log z)`)
— **N, V**; `TK{Uniqueness,Glue,HalfIterate,MutualInverse}` — T/R; `AbelFromIntertwining`,
`PeriodIntertwining`, `CoversQuotient`, `FundamentalDomain`, `KneserTiling` — N;
`Gevrey*`, `MajorantSeries`, `KernelResummation` (P2/P3) — N; `Variational`, `LpStability`,
`TaylorBridge`, `HilbertPairing` (P1) — mixed T/N.

### L2 — structure: **this is where your new mathematics is**
| item | mode | grade |
|---|---|---|
| Reduction Theorem `K2∧…∧K6 ⟹ AbelChartData exp` | free | **N** — the flagship |
| Band Theorem: `E < 2 Im L ⟹ w_r ≤ −1 (r ≥ 2)` | builds | **N** |
| `Im Λ` harmonic is a *theorem*, not a hypothesis (G220) | free | R, but an N-grade structural correction |
| Ladder law: continuity + values in `a+pℤ` ⟹ constant (G222) | free | **N** |
| Puncture regime is **compact** (G225) | builds | **N** |
| P5: square root of `exp` by height coordinates | free | **N, V** |
| P4 A3′; P3b tensor law; P3a resurgence; P6 rigidity | free | **N** |
| *Hyperoperations*: staircase, pivot, alternation, end brackets | free | **R** — *checked 2026-09-21:* folklore (Trappmann, Tetration Forum), stated in Nixon arXiv:2101.03021 App. A without proof. Yours: the proofs, the fixed-point formulation, the odd-rank bracket (N), which Nixon does not state |
| *Hyperoperations*: successor = unique injective fixed point of `𝒮`; rank 0 unreachable; `D𝒮` = indefinite sum, multiplier `λ/(λ−1)` | free | **N** |
| *Hyperoperations*: the geometry cannot be continuous in `z` (`B+1 = Bᶜ`) | free | **N** |
| *Bases* (unwritten): `(N2) ⟺ a ≥ e`; the cascade; the `(z,a)` checkerboard | free | **N** |
| *Half-exp*: classification of continuous solutions, Abel form, conjugacy | free | **T — Kuczma-type iterative-root theory; present it as exposition, not as a result** |
| *Half-exp*: Schwarzian band, propagation laws, collars, `L ∉ Ω` | free/given | **N, V** |
| `κ(0) = 0.49856328794111…` | given | measurement, **not certified** — evidence grade |

### L3 — frontier
The `ocac_2` cone has no open item on its path: the chart exists (2026-10-02) and Kneser's theorem on `ℝ` is
derived from it (2026-10-03). *(Was, 2026-10-01: the seam, the only item still open.)* Conjectures C1–C4, H1. Plus, new today: the rank semiflow
(Conj. 7.3 of *Hyperoperations*), the base cascade, Problem `H_{7/2}(2)`.

---

## 6. The foundations are small

For **the book**, everything rests on ten classical facts. Nothing else is a prerequisite:

1. `exp` has no real fixed point; its complex fixed points `L_k = −W_k(−1)` are all repelling.
2. A continuous injective self-map of an interval is strictly monotone.
3. Superfunction / Abel coordinate for a fixed-point-free monotone map (elementary, real).
4. Koenigs linearisation at a repelling fixed point.
5. Écalle–Fatou coordinates at a parabolic fixed point — *needed only for base `η = e^{1/e}`*.
6. Riemann mapping theorem.
7. Schwarz reflection and Morera.
8. `Im` of a holomorphic function is harmonic; the maximum principle.
9. Kneser (1950): a real-analytic `tet` exists.
10. Trappmann–Kouznetsov (2011): it is unique under their conditions.

Part I (*Coordinates*) is exactly items 3–5 and 8, written once with the seed/selection frame. It
is **twenty pages of exposition, not research**, and it should be written as such — the temptation
to make it a fifth research paper is what would stall the programme.

---

## 7. Where does tomorrow's result go?

1. Does the statement mention the canonical object? **No** → `free`. **Yes, as hypothesis** →
   `given`. **Yes, as conclusion** → `builds`.
2. `builds` → it belongs to `ocac_2` and the Abel–Kneser paper. Stop; it is not book material yet.
3. `free`/`given` → which variable moves: `b` → Part II · `z` → Part III · `a` → Part IV ·
   two or more at once → *Bases* §3 if it is the `(z,a)` picture, otherwise *Framework* · a selection principle → Part V, *Uniqueness* *(renumbered 2026-09-21; Table dissolved)*.
4. Is it cited by ≥ 2 arguments? → it is L1 machinery: state it once, in Part I.
5. Grade it T/R/N/X **before** writing the abstract, and mark V where you have not checked.

---

## 8. What this changes in `COMPOSITION.md`

- Part I shrinks: it is §6's ten facts, not a survey of iteration theory.
- The Lean repo is **not** a part, and not an appendix to the book either. It is the other cone.
  Cite it once, in a "what is machine-checked" remark.
- A seventh document is now visible and was not in the plan: **the refutation atlas** (§4's X list).
  It is `free`-mode, needs no selection, and is the most immediately publishable thing you own.
- The "faithful open cores" pinned in `AxiomAudit.lean` already encode this boundary in code: one
  of them, `canonical_halfExp_unique`, is precisely a `given` hypothesis of the book and a `builds`
  target of the formal paper. Keeping that list honest is keeping the two cones apart.
