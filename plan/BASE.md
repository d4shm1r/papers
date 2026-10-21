# Base — the unwritten sections

> **2026-09-30.** Written into *Bases*: §1 as §2 "The base as a parameter" (Prop `lambert`, Table, Rem `imL`:
> `Im L_a = 1` at `1.48970` and at `e^{π/2}` exactly, max `1.60456` at `1.80518`), and §7 as §7 "The base under
> the level step" (Props `step3`, `step4`, both proved; FINDINGS §3's question answered: unrelated to `2↑^m 2 = 4`).
> Still unwritten: §5 (non-integer ranks — not a theorem, by this file's own note) and the family-specific
> cascade values (open problem (1)).
>
> **2026-09-29.** Written into *Bases* §§4–5: the rank order (was "Open" below; Thm 4.3), the cascade's shape
> for every family (§4 here; Thm 5.5), the regime at and below `η` with the parabolic base (§6 here; Thm 5.2,
> Prop 5.4), and small bases as a remark (§8 here; Rem 5.7); also Thm 5.3 (limit of the fixed points) and Prop 5.6
> (fixed points inside the bracket). Still unwritten: §§1–2 (exposition), §5 (non-integer
> ranks), §7 (the level step), and the family-specific cascade values.

*Moved out of `bases/bases.tex` on 2026-09-26.* The paper now carries only what is proved: the ladder
theorem (§2: every continuous integer ladder alternates iff `a ≥ 2`) and the window (§3: some ladder
alternates iff `a > b* = 1.6350…`), with the `(z,a)` figure. What follows is the rest of the old
outline, kept as outlines. None of it is written; each item says what it would have to establish.

The coincidence about `a = 2` that stood in the old §2 is not here: it is an observation, not an
outline, and it went back to where it came from, `~/book/lab/FINDINGS.md` §3.

---

## 1. The base as the parameter of the chart equation *(exposition)*

The base decides which model of `g` applies. Above `η`: no real fixed point, so the real model is the
translation, while the complex fixed points are repelling (Koenigs, Kneser's route). At `η`: a
parabolic real fixed point (Écalle–Fatou). Below `η`: a real attracting–repelling pair (Koenigs at
each).

*Inputs:* *Abel* §§5–6. *Framework* §6 already states which model applies for `E_a`, so this may not
need its own section at all.

## 2. Two thresholds *(exposition)*

`η = e^{1/e}` is a bifurcation value; `e` is the threshold of the normalisation (N2) at rank 3
(*Framework* Prop 6.1). They govern different things and must not be merged; only `η` is critical in
the dynamical sense. *Bases* now adds `2` (every ladder alternates) and `b*` (some ladder alternates),
and says in its introduction what `e` is and is not a threshold for.

## 4. The cascade *(conjecture; needs a definition first)*

Critical bases `η = a_3 < a_4 < a_5 < ⋯` at which rank `n` gains a fixed-point pair by tangency.
Needs a definition of the rung family `F_{n,a}` for which the claim is made — this is a decision, not
a computation.

What is already proved about it (*Bases* Remark 3.3): `a_4 ≥ b*`, not `≤ 1.5596…`; every odd-rank
critical base and every tangency right of the staircase is below `2`, so the cascade lives on
`(η, 2)`, not `(η, e)`. Open inside that: whether a pair can be born inside the even-rank bracket
`(d_n, −K_n)` above `2`.

## 5. The `(z,a)` checkerboard — the part not written

*Scope (2026-09-21).* This section was to absorb the one piece of the dissolved Part V (*Table*) not
already written elsewhere: the surface `H(z,a,b)` read over the `(z,a)` half-plane — where each rung
is defined, type I/F, the domain region `𝒟` and where it fails to be open. *Bases* §3 now does the
integer ranks. Non-integer ranks are set by the seed strip `(2,3]` and, by *Hyperoperations* §5, cannot vary
continuously in `z`, so a picture of them depicts a choice of seeds, not a theorem.

## 6. The parabolic base *(to write)*

`a = η`: the one explicit tangency of the subject, with its constants in closed form.

## 7. The base under the level step *(one remark, plus a measurement)*

The diagonal `𝒟[H](b) = H_b(b)` and the level step of *Hyperoperations* §6 leave the base untouched: they act
within one base, so the thresholds `η`, `b*`, `2` and `e` are inherited unchanged by every level. The
base is the one coordinate that no step of the programme iterates.

*The quantitative half (2026-09-23).* "Never iterated" is a structural statement and must not be read
as "negligible". In the fast-growing hierarchy the base does not appear at all — every `a ≥ 2` gives
the same growth class, so asymptotically it is the weakest of the four parameters. Yet at rank 3 the
base step beats the argument step over a measurable region: 18 of the 64 interior cells of the `0…9`
table, all on rows `a = 2, …, 5`, with boundary `b ≈ a ln a`; one rank up that region collapses to
`a = 2` alone (`~/book/lab/`, §4.2, `gen_tables.py`). So the base dominates the argument exactly over
the range anyone tabulates, and stops dominating one rank above it.

## 8. Small bases *(to write)*

`a < 1`: decreasing rungs, and the failure of the increasing-rung frame.

## Open, and belonging to *Bases* when proved

- The rank order (*Hyperoperations* Prop 3.3) on `[2, e)`, where the alternation holds for every ladder but
  (N2) fails at rank 3. Listed in *Bases* §4.
