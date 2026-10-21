# R2a audit: what must be proved for "the rank-5 selection bit is real"

*2026-10-04. Register: **R2**, feeding R1. Prior record read first: `GLUING.md` Steps 2–6 and "What would
count as progress"; `SELECTION.md` §§3–4c; *Uniqueness* §8 (Lemma 8.1, Thm 8.2, Thm 8.3/Cor 8.4,
Prop 8.5, Prop 8.6). Nothing here is new mathematics. It is a dependency graph, written to fix the order of work.*

## 0. The milestone

> **M.** At the first type-F promotion (promoting `tet`), the two selection rules each produce a
> pentation, and the two pentations are different.

Explicitly:
- **M1.** The (α) branch exists: `pent_L`, regular iteration at `q₄`.
- **M2.** The (β) branch exists: `pent_K`, Kneser-type at `P`.
- **M3.** The (β) branch is a *selection*: unique in a stated class.
- **M4.** `pent_K ≠ pent_L(· + c)` for every `c`.

## 1. The items, their inputs, their status

| item | statement | inputs | status |
|---|---|---|---|
| **M1** | `pent_L = Ψ_{q₄}(λ^{w+m*})` is a real-analytic increasing superfunction of `tet` onto `(q₄, ∞)` | (a) `q₄` is a real fixed point with `λ = tet′(q₄) > 1`; (b) Koenigs/Poincaré theory (classical) | (b) classical. (a) **computed only** (`λ = 6.46067`). Needs certified values of Kneser's `tet`; not qualitative, because a Szekeres dressing of `tet` can be tuned to make `λ = 1`. Margins are generous: `λ = tet′(q₄+1)·e^{−q₄}`, so it suffices to show `tet′ > 0.16` on `[−0.86, −0.84]` (true value ≈ 1.0) plus a bracket `q₄ ∈ [−1.86, −1.84]` |
| **M2** | there is `F`, holomorphic on `Ω = ℂ ∖ ({b₁ − s} ∪ {b̄₁ − s})_{s≥0}`, with the five conditions below | the existence argument | **open.** Route (a), Kneser welding on a Riemann surface, is **closed** (*Uniqueness* Prop 8.5: the Poincaré superfunction at `P` never leaves the basin). Route (b): computer-assisted Newton–Kantorovich on the Cauchy formulation around the numerical solution (`pent_kneser.py`). Route (c): a Paulsen–Cowgill-type existence argument native to the Cauchy formulation, unchecked |
| **M3** | uniqueness of `pent_K` relative to its domain `G = pent_K(V)` (TK form) | existence (M2); univalence of `pent_K` on a width-1 strip | **proved given M2** (*Uniqueness* Thm 8.2). Univalence is **numerical** (Darboux–Picard, `pent_univalent.py`) |
| **M4** | the two pentations differ | M1, M2 and four more inputs, listed below | **proved conditionally** (*Uniqueness* Prop 8.6). The inputs are numerical |

The five conditions in M2 (GLUING progress item 2) are:
1. `F(z+1) = tet(F(z))`;
2. `F` is real and increasing on `ℝ` onto `(q₄, ∞)`;
3. `F(0) = 1`;
4. `F → P` as `Im z → +∞`, uniformly on vertical strips;
5. `F(b₁ + 1) = L`.

The inputs to M4 (Prop 8.6) are:
- the location of `z₀ = b₁ + 1` with `F(z₀) = L`;
- regularity of `F` along `γ + 1`;
- regularity of `pent_L` along `γ + m*` up to `b₁ + m*`;
- the asymptotics `tet(w) − L ∼ c_L L^w` at `+i∞`.

The last is listed as "part of (H)" in the paper, but it is the tail lemma (*Abel* Lemma 4.4) applied to Kneser's `tet`. **Check whether it follows from Kneser/TK without (H).** If it does, Prop 8.6 drops (H).

## 2. What is *not* on the path to M

- **U7 and the monodromy check at `[b_{F₁}]`** (GLUING Step 6) concern **absolute uniqueness of `pent_K`
  in the class `𝒦`** (the far-right gap). M needs only M3, which is relative to a domain and already
  proved given M2. U7 does not help existence either. It is a statement about the singular values of
  members of `𝒦`, and existence of a member is what M2 asks.
- **A certified interval for `|c₁|`.** That is an *alternative* proof of M4, not an extra step. It needs
  certified `pent_K` and certified `A_L` on a whole period, which is strictly more than Prop 8.6 needs:
  one point `z₀`, one compact set for `pent_L`. Keep `|c₁| = 9.44·10⁻⁶` as the quantitative statement,
  and prove distinctness through Prop 8.6.

## 3. The critical path

Every remaining input reduces to two certified computations.

```
C0  certified complex tet (Kneser) on a strip near ℝ, and its derivative
      ├── M1(a): λ = tet′(q₄) > 1  (crude enclosure suffices)
      ├── M4: regularity of pent_L on γ + m*  (pent_L = Ψ_{q₄}(λ^·), built from tet near q₄)
      └── input to C1
C1  certified pent_K: Newton–Kantorovich on the rank-5 Cauchy formulation, with tet supplied by C0
      ├── M2: existence, with the five conditions verified on the certified solution
      ├── M3: univalence on the width-1 strip (Darboux–Picard on certified boundary values)
      └── M4: z₀ with pent_K(z₀) = L, and regularity along γ + 1
```

- **C0 is the shared bottleneck.** It does not exist: all certified tooling is for `exp` and `L` (Arb
  via python-flint is installed in `~/book/numerics/.venv`). The Lean development proves existence of
  Kneser's `tet` through a Riemann map and gives no enclosures.
- **The natural route for C0 is the same as for C1, one rank down.** Run Newton–Kantorovich on the rank-4
  Cauchy formulation (`kneser_value_at_zero.py`), then identify the certified solution with Kneser's by
  TK uniqueness (*Uniqueness* Thm 8.2's rank-4 original).
- **So the honest first task is C0 at rank 4.** It is also the cheaper half: the map is `exp`, which is
  entire, and the end value `L` is already enclosed in Arb.

## 4. Corrections to the external plan of 2026-10-04

1. "Certify `tet′(q₄) > 1`" is not cheap. It is the first deliverable of C0, not a standalone check.
2. U7 and monodromy were placed before existence. They belong to absolute uniqueness, which is off the
   path to M (§2).
3. "Certify `|c₁|`" was placed after existence as an extra step. It is an alternative to Prop 8.6 and the
   more expensive one (§2).
4. The m* correction was already done on 2026-09-29. Only `SELECTION.md`'s flag was stale, now marked
   resolved.

## 5. Order of work

1. **C0 design.** Write down the rank-4 Cauchy formulation as a fixed-point problem in a weighted space
   on the strip. Then fix the Newton–Kantorovich constants that need bounds:
   - the residual of the floating-point solution;
   - the inverse of the linearisation;
   - a Lipschitz bound on the second derivative.

   Decide the target accuracy: about 5% suffices for M1, and M4's regularity check needs more.
2. **C0 implementation in Arb.** First output: `λ = tet′(q₄)` in an interval. Then `pent_L` on the compact
   set of Prop 8.6.
3. **Check whether `tet − L ∼ c_L L^w` follows from Kneser/TK without (H)** (§1, M4). This is reading, cheap.
4. **C1** with C0 as input. Output M2, M3 and M4.
5. Only then the items off the path: U7, monodromy, a certified `|c₁|`, the (α∧β) loophole outside the TK
   class, rank 6 on the actual rank-5 branches, and R3/R1.
