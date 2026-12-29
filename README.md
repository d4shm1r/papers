# Fractional iteration and hyperoperations

Research papers on fractional iteration of the exponential function and of related maps, the Abel and Julia
equations, Kneser's tetration, and the hyperoperation hierarchy of real rank. One folder per paper; every paper
builds from LaTeX with `./build.sh <name>`.

## Where things stand (21 December 2026)

- **Central result.** For $e^x$, and for $b^x$ at every base $b > e^{1/e}$, Kneser's fractional iteration exists,
  is unique, and is the only rule of its kind. Two of its three clauses are machine-checked in Lean in separate
  projects that are not part of this repository; the third is a hand proof that still needs an independent
  reader. Report: [`selection/selection.pdf`](selection/selection.pdf).
- **Open problems.** Ten, listed in [`remaining/remaining.pdf`](remaining/remaining.pdf); a status board with the
  phase of each problem and what was tried is [`remaining/overview.html`](remaining/overview.html). Each problem is
  explained in plain terms in [`openproblems/openproblems.pdf`](openproblems/openproblems.pdf).
- **Recent papers.**
  - [`intuitive/`](intuitive/intuitive.pdf): the matrix ("intuitive") super-logarithm converges to Kneser's,
    by E. Unal's method (preprint, doi:10.5281/zenodo.25332789) run at weight 0.
  - [`consequences/`](consequences/consequences.pdf): what follows if every open problem is resolved.
  - [`quasi/`](quasi/quasi.pdf): quasi-fractional iteration and the embedding defect, a measure of how far a map
    is from being the time-one map of a flow.
  - [`hexp/`](hexp/hexp.pdf): a reference document on the half-exponential, with certified values.
- **Background and the formal proof.**
  - [`kneser/`](kneser/kneser.pdf): the Abel–Kneser construction, a Lean proof of Kneser's theorem (snapshot of
    22 October 2026; the Lean code is not public).
  - [`lineage/`](lineage/lineage.pdf): who led to whom, the chain of ideas behind the programme.
  - [`contributions/`](contributions/contributions.pdf): who built what, the prior work by layer and how the series
    uses it (sheet of 20 October 2026).

## How to read the claims

Every paper marks the status of each statement. The tags mean:
**Lean** machine-checked (in projects not included here); **certified** interval arithmetic; **hand** a written
proof that nobody else has read; **numerical** evidence only; **open** no proof. Hand proofs have not been
refereed. Please treat them as preprints and report errors through the issue tracker.

The work was carried out with AI assistance (Claude, by Anthropic); commits made with it carry a
`Co-Authored-By` line. Every paper ends with an "Author and AI use" statement saying what the AI did; the text
is kept once, in [`aiuse.tex`](aiuse.tex).

## Building

Requires a TeX distribution with `pdflatex` and `bibtex`. `./build.sh` builds every paper in the collection,
`./build.sh <name>` one of them. Numerical scripts are in each paper's `code/` folder (Python 3 with
`mpmath`; some use `numpy` or `python-flint`). Paths such as `~/book/...` in the notes refer to a companion
monograph and Lean projects that are not public.

## Licence

Papers, notes, figures and data: [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Source code: MIT. Details in [`LICENSE`](LICENSE).

---

## Series details (as of 21 October 2026)


*The Abel equation, iterative roots, and the hyperoperation hierarchy of real rank.* One series, one
folder per paper, every folder the same shape. Renamed on 2026-09-28 from the working title
*Composition* into the field's own vocabulary; the old→new map is at the end of this file.

## The collection

| folder | title (short name) | part | what it does | status |
|---|---|---|---|---|
| `framework/` | **Fractional Iteration and the Hyperoperation Hierarchy: a framework** (*Framework*) | — | the frame: the theory at a glance and main results; promotion = Abel linearisation; two interpolation problems; threshold separation; the three layers and the impossibility map; the assumption protocol; the theorem catalogue; §10 the transport calculus (merged from *Speculative* 2026-10-16); App. B the speculative layer | **29 pp** |
| `abel/` | **The Orbit Space of a Map** (*Abel*) | I | the object paper (rebuilt 2026-09-29): the orbit space `Ω_f` and its ends; Abel functions as uniformisations — a torsor under the universal cover of `Homeo₊(ℝ/ℤ)`; charts = uniformisations = superfunctions = semiflows = invariant measures; no equivariant real selection; local models (Koenigs torus, Fatou cylinders), the tail lemma and the winding of a Koenigs logarithm along an orbit (Prop 4.5, 2026-10-01); rigidity at two hyperbolic ends (TK, any map); a real circle in a complex orbit surface — basin obstruction, disc condition `|ℓ − πi| ≤ π`; the transition map; tangent structure. No applications | **12 pp** |
| `halfexp/` | **Iterative Square Roots of the Exponential Function** (*Half-exp*) | II | the argument axis, short form (8 pp, 2026-10-03): §1 states the canonical half-iterate — what it is and what it does; §2 every continuous solution (seed, Abel coordinate); §3 smoothness; §4 the canonical one from Kneser's chart on one window; §5 shape and open problems; §6 the complex plane: no invariant domain (Thm 6.2), the domain of holomorphy along vertical lines (Thm `thm:domain`, accepted 2026-10-16), the winding as a visit count. The 32-pp version with every detail is `halfexp/archive/halfexp-full-2026-10-03.{tex,pdf}` | **10 pp** |
| `hyperops/` | **Hyperoperations of Real Rank** (*Hyperoperations*) | III | the rank axis: the ladder `e+x, ex, eˣ, tet, pent, …`, its invariants, three obstruction theorems, and the diagonal of a ladder | **22 pp** |
| `bases/` | **Fixed Points of Continuous Hyperoperation Hierarchies of Base a** (*Bases*) | IV | the parameter axis: the alternation theorem (every ladder alternates iff `a ≥ 2`, no normalisation); the window (some ladder alternates iff `a > b* = 1.6350…`), with the `(z,a)` figure; the rank order (possible on `(1,∞)` iff `a ≥ 2`, decided at `x = 2` by the pivot); propagation and the cascade for every family (`η < b* ≤ a₄ ≤ a₅ ≤ ⋯ ≤ 2`); below `η` every rung of type F and bounded; the limit of the fixed points and the count inside the bracket are set by the seeds; the parabolic base; no monotone rungs below 1 | **12 pp** |
| `uniqueness/` | **Uniqueness Criteria for Superfunctions** (*Uniqueness*) | V | the three principles and where they apply; regular iteration at tet's fixed point; the refutation atlas; non-propagation by category; the damping criterion; a rank-analytic conjecture; the first promotion with two principles (TK's criterion at tet's attracting pair, why Kneser's construction does not climb, regular vs Kneser-type pentation differ; strip injectivity confines the end exponent to a disc, so no TK criterion sits at a real fixed point and the rank-5 split is forced); open problems | **13 pp** |
| `linearisation/` | **The Derivative of the Superfunction Operator** (*Linearisation*) | — | research paper: the rank tangent `∂_z H_z`, its ladder, its weighted space, its kernel, the transition law | **13 pp** |
| `speculative/` | ~~Flats, Sharps and the Vacuum~~ (*Speculative*) | merged | **merged into *Framework* 2026-10-16**: the proved algebra is *Framework* §10 (the transport calculus: 𝔇 demotion, 𝔏 lift space, 𝔓 selected promotion, 𝔑 rank operator); conjectures, measured transitions and provocations are *Framework* Appendix B (status-marked); the musical vocabulary was dropped. Last standalone version in `speculative/archive/` | — |

All seven are written. *Bases*'s unwritten sections (thresholds exposition, cascade, parabolic base, level step, small bases) moved on 2026-09-26 to `plan/BASE.md`. A fifth part, *Table*, was dissolved on 2026-09-21: its content lives in *Framework* §§5, 7.2, *Hyperoperations* §§2–3, 5, *Uniqueness* §4, and *Bases* §3.

## Every folder has the same shape

```
<name>/
    <name>.tex      the source; begins \documentclass + \input{../preamble}
    <name>.pdf      the built paper
    figures/        generated figures used by this paper (empty if none)
    code/           the scripts that generate them (empty if none)
```

and the collection shares exactly three files:

```
preamble.tex        one preamble for every paper
constants.tex       every quoted constant once (value, status, source); input by the preamble and by ~/book/monograph
refs.bib            one bibliography; papers close with \bibliography{../refs}
build.sh            the driver
fundamental/        README.md  what is foundational, what is built on it, what is open
                    ABEL.md    the Abel map: the origin of the structure, stated without proofs
plan/               PLAN.md    the programme: unification, the parts, sequencing, open targets
                    LAYERS.md  the audit: what is foundational, what is new, what is refuted
                    BASE.md    Bases's unwritten sections, as outlines
                    REGISTER.md  every open problem once, with prior routes and the other cone; start here
                    GLUING.md  research note: the Mather invariant as a model for Hyperoperations Problem 7.2
```

## Building

```bash
./build.sh              # every paper that has a source, with page counts
./build.sh rank         # just that one
./build.sh rank --keep  # leave .aux/.log for debugging
```

pdflatex twice, bibtex in between when the paper has a bibliography, aux files removed afterwards.

## How the pieces fit

The subject is one question — what is a fractional power under composition? — asked at two levels:
of a **map** (`f^{∘t}`, fractional iteration) and of the **operator** that promotes a map to its
superfunction (`𝒮_t`, fractional rank). One device serves both, the chart equation
`Φ∘f = g∘Φ`, and one identity collapses them: **`Φ_z = H_{z+1}⁻¹`** — a hyperoperation is an Abel
coordinate for the operation below it. So *Abel* and *Hyperoperations* are two readings of one arrow, and
*Half-exp* is the argument axis at rank 4.

Every question in the collection is one of four stages, asked at some level (a map, a rung, the
ladder, a rank family, a base): **existence → non-uniqueness → selection → coherence**. Existence is
always cheap, the non-uniqueness is always one periodic reparametrisation, the equation never
selects, and the open core is whether selections made at different ranks fit together.
`fundamental/README.md` has the table of where that freedom lives at each level, and the status grid.

Read in this order: `fundamental/` (the foundation and the map) → `framework` (the frame) →
`halfexp` → `hyperops` → `linearisation`.
Open work is tracked in `plan/PLAN.md` §8 and, for *Bases*, `plan/BASE.md`.

## Conventions

- **Modes.** Every statement is `free` (true of every solution), `given` (assumes the canonical
  object) or `builds` (contributes to constructing it). This collection is the `free`/`given` cone.
  The machine-checked development at `~/ocac_2` is the `builds` cone: internal, unpublished and
  unaudited, cited for information and never as authority, and never a
  dependency. It closed on 2026-10-02 (`abelChartData_exp`: the chart exists, no hypothesis left) and on
  2026-10-03 derived Kneser's theorem on `ℝ` from it (`exists_kneser_tet`, `exists_kneser_halfExp`). What
  that changes here is nothing a theorem depends on: Kneser's theorem stays a citation. It does not
  prove hypothesis (H) of *Half-exp*, which asks for an invariant domain of holomorphy (register C3).
  **Accepted 2026-10-08** (*Half-exp* Thm 6.2; *Framework*, *Hyperoperations*, *Speculative* updated): no real solution satisfies (H) — `exp(Ω) ⊆ Ω` and `J(exp) = ℂ` force `Ω = ℂ`, and no
  entire `f` has `f∘f = exp`. See `plan/REGISTER.md`, log of 2026-10-08.
- **Cells.** Each statement sits in one cell of (level 0 = maps, level 1 = operators) ×
  (formal, topological, analytic). `plan/LAYERS.md` has the audit.
- **Numbers.** Decimals are evidence, never steps. Nothing here is certified; `κ(0) =
  0.4985632879…` is quoted as uncertified throughout.
- **Novelty.** T (textbook) / R (new route) / N (new theorem) / X (refutation), with V flagging
  what has not been checked against the literature.
  **In the PDFs** (styles in `preamble.tex`): a solid green box tagged NEW is an N result; a dashed
  green box tagged NEW PROOF OR ROLE is R; a dashed grey box is a statement not yet graded; no box
  is standard. Tags append "lit. unchecked" for V. Each paper has the legend under its abstract, and
  *Framework* App. A colours every grade in the collection.

## Where the rest went

`~/book` remains the workspace: the research record, the numerics, the strategy tree, the
Abel–Kneser formalisation paper, and the superseded drafts in
`book/sources/composition/archive/`. Only finished papers live here.

## Renaming (2026-09-28)

| old folder / short name | new folder / short name | new title |
|---|---|---|
| `composition/` *Composition* | `framework/` *Framework* | Fractional Iteration and the Hyperoperation Hierarchy: a framework |
| `abel/` *Abel* | `abel/` *Abel* | The Abel Equation for Real Maps without Fixed Points (retitled *The Orbit Space of a Map* in the 2026-09-29 rebuild) |
| `construction/` *Construction* | `halfexp/` *Half-exp* | Iterative Square Roots of the Exponential Function |
| `rank/` *Rank* | `hyperops/` *Hyperoperations* | Hyperoperations of Real Rank |
| `base/` *Base* | `bases/` *Bases* | Fixed Points of Continuous Hyperoperation Hierarchies of Base a |
| `selection/` *Selection* | `uniqueness/` *Uniqueness* | Uniqueness Criteria for Superfunctions |
| `transport/` *Transport* | `linearisation/` *Linearisation* | The Derivative of the Superfunction Operator |

BibTeX keys follow the new folder names (`compositionfm` → `framework`, `construction` → `halfexp`,
`rank` → `hyperops`, `base` → `bases`, `selection` → `uniqueness`, `transport` → `linearisation`).
In-house terms and their standard equivalents are tabulated in *Framework*, Remark `rem:terminology`
(chart equation = Abel equation, promotion = superfunction operator, rung/ladder = hyperoperation of
rank n / hierarchy, selection principle = uniqueness criterion). The record in `~/book` (LEDGER,
FINDINGS, registry) is an append-only log and keeps the old names. Migration script:
`plan/rename_2026-09-28.py`; backup `~/papers-backup-2026-09-28.tar.gz`.
