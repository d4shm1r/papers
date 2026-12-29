# Literature pass, 2026-10-04: selection at +∞

*Scope: arXiv June 2025 to October 2026, plus web and forum searches, read against `REGISTER.md`. Nothing found
closes a register problem. This note records one consequence for R2 (GLUING Step 1(a)) at rank 3, and
the references worth adding. Not checked against MathSciNet/zbMATH. Boshernitzan 1986 was not read in
full (GDZ would not serve the scan); his results are taken from Padgett 2022 and van der Hoeven's
ICM survey.*

## 1. The sources

| ref | what it gives | bears on |
|---|---|---|
| Boshernitzan, *Hardy fields and existence of transexponential functions*, Aequationes Math. 30 (1986) 258–280 | Kneser's `E` (`E(x+1) = e^{E(x)}`) generates a Hardy field ("solutions, including Kneser's", per Padgett) | R2 (a), rank 3 |
| Padgett, *Sublogarithmic-transexponential series*, arXiv:2211.06736 (2022) | Thm 1.2: germs at +∞ of `L_an(exp,log) ∪ {E^{(d)}, (E^{(d)})^{-1}}`-terms form a **Hardy field closed under composition**. The proof (§2: Lemmas 2.3–2.6, the sequence `E_d`) uses only the functional equation, real analyticity and `E' > 0`. Kneser's `E` enters as a choice ("infinitely many real-analytic solutions, but we will use Kneser's") | R2 (a), rank 3 |
| Fu, *Towards trans-exponential o-minimal expansion of ℝ*, arXiv:2604.03477 (v2 Aug 2026) | o-minimality of `ℝ_{an,exp,φ}`, with `φ` the inverse of an analytic Abel function of exp (Kneser, Satz 9), reduced to a "many regular values" assumption, which is a necessary condition. The argument is again generic in `φ` | R2 (a); C3 context |
| Bagayoko, *Ordered groups of formal series, and a conjugacy problem*, arXiv:2509.09186 (2025) | In finitely nested hyperseries, every `h > x` is conjugate to `x+1`. The centraliser of `x+1` is `x+ℝ` (Cor 4.26), so there is a canonical real iteration group `h^{[r]}` (Prop 4.27) and a **unique** formal half-iterate (Prop 4.28), for `exp` and for the formal iterator `E_ω` | GLUING:61–64 ("not transseries") — true for transseries, false for hyperseries |
| Hilberdink, *Complete monotonicity of solutions of the Abel equation F(eˣ)=F(x)+1*, Bull. Pol. Acad. Sci. Math. 71 (2023) 135–145 | **no** solution has `F'` completely monotone on any `(α, ∞)` | atlas: Szekeres-type monotonicity at +∞ is empty |
| Hilberdink, *What lies between polynomial and exponential growth?*, arXiv:2605.18107 (2026); *Classifying functions via growth rates of repeated iterations*, Fund. Math. 268 (2025) 23–51 | a tower of Abel functions `Ξ_n = Ξ_n∘Ξ_{n−1} + 1` (the rank ladder at +∞); §5 asks for a continuum `Ξ_α` with strictly ordered growth classes ("Continuum Hypothesis for classes", open) | R4 in growth form |

## 2. Consequence at rank 3: tameness at +∞ does not select

Let `E` be a strictly increasing real-analytic solution of `E(x+1) = e^{E(x)}`, and `A = E^{-1}`.
Its Szekeres dressings are `E_p = E ∘ (id − r)`, with `r` real-analytic, 1-periodic and `r' < 1`.
Equivalently `A_p = A + p∘A`. Each `E_p` satisfies the same hypotheses.

1. **Each solution is Hardy.** Padgett's proof applies verbatim to `E_p` (to be confirmed by a line-by-line
   read of §§3–5; §2 is generic). So `E_p`, `A_p` and the term-closure lie in a Hardy field `K_p`.
2. **No two share a Hardy field.** This is GLUING Step 1(a)'s lemma: `A_p − A = p∘A` is eventually monotone
   in a common Hardy field, so `p` is constant.
3. **Hence `E(ℝ)`, the intersection of all maximal Hardy fields, contains no solution.** If `A ∈ E(ℝ)`, take a
   maximal Hardy field `M ⊇ K_p` with `p` non-constant. Then `A, A_p ∈ M`, which contradicts 2.
4. **The formal route does not select either.** Padgett's series field treats `E` as a symbol, so every `K_p`
   embeds. Bagayoko's unique formal half-iterate is the image of *every* dressed half-iterate under its own
   embedding. Formal canonicity does not pull back to a germ.
5. **Monotonicity at +∞ is empty** (Hilberdink 2023).

So at rank 3, every selection criterion at +∞ is either non-selective (Hardy, `E(H)`, hyperserial,
presumably o-minimal) or empty (complete monotonicity). This sharpens `PROPOSALS.md` §(iii) ("relevant to
what canonical ought to mean"): at rank 3, a criterion on a single solution's behaviour at +∞
selects nothing. A criterion must be relative (a shared structure with a given germ) or complex (TK Criterion 1,
which the record adopted).

**At rank 4 (GLUING's actual setting, the Abel function of `tet` on `(q_4, ∞)`) this is a conjecture.**
It needs a Padgett-type Hardy theorem for superfunctions of `tet`, which is not in the literature. If
such a theorem is generic in the same way, Step 1(a) is non-selective at every rank. Existence at rank 4
stays open as GLUING says.

## 2b. Tests run 2026-10-04 (continued)

**(i) Rank 3, Padgett checked more closely.** The germ ordering (Thm 5.25) is syntactic. A term's germ is
zero iff `T_transexp` proves it (Lemma 5.24). The order then comes from "every positive element is a
square". `T_transexp` uses only:
- the functional equation for `x ≥ 0`;
- restricted-analytic data on `[0,1]`;
- derivative and inverse bookkeeping.

The analytic lemmas of §2 (2.3–2.8, Cor 2.9) follow from the functional equation, analyticity and
`E' > 0`. ~~Stronger corollary: every term has the same eventual sign for every solution.~~ **Withdrawn
2026-10-04.** Padgett's terms allow real parameters and restricted analytic functions, so a term such as
`E(c + 1/x) − v` reads off *local* values of `E` near `c`, and these differ between solutions. What is
true:
- (a) each solution generates its own Hardy field (the proof uses only the functional equation,
  analyticity and `E' > 0`);
- (b) Kneser's half-iterate and a dressed one occupy the same cut against every log-exp function,
  because Hardy's scale has no half-exponentials;
- (c) they cross each other infinitely often (`D` changes sign), so they are incomparable and cannot
  share a Hardy field.

The non-selectivity conclusion of §2 needs only (a) and the uniqueness lemma, and stands. Axiom (5)
needs `E^{(d)}` invertible from `x ≥ 1`, a normalisation on a bounded set that does not change germs.

**(ii) Rank 4, growth layer.** For `P(x+1) = E(P(x))` (`E = tet`), Padgett's Lemma 2.3 applies with
`g = log P'` and `h = log P = E(P(x−1)−1)`. We have `g(x+1) − g(x) = log E'(P(x)) < 3E(P(x)−1) = 3h(x+1)`
(by `E' < E³`) and `h(x+1) ≫ 2h(x)`. Hence **`P' < P⁹`**, the analogue of `E' < E³`. The dominance chain has
the same shape: `P'/P ≈ (log P)(log log P)···P(x−1)·(P'/P)(x−1)`, where the extra factors are rank-3 germs.
So nothing in the growth layer obstructs rank 4. The open part is rebuilding §§3–5 over Padgett's rank-3
field `M_R` with `E` in the role of exp. That is a construction, not a check.

**(iii) The Kneser–Szekeres transition, measured** (`~/book/numerics/kneser_szekeres_dressing.py`). Let
`D(x) = slog_K(ψ_S(x)) − slog_K(x) − 1/2`. It is 1-periodic in `θ = slog_K(x) mod 1`, and Finch gives 21
points to 20 digits. Results:

| quantity | value |
|---|---|
| mean of `D` | < 1e-11 |
| `|c_1|` | **7.95e-4** |
| `|c_2|` | 9.9e-7 |
| `|c_3|` | 2.2e-7 |
| `|c_4|`, `|c_5|` | ~1e-9 (table noise) |
| independent check `D(θ) + D(θ+1/2+D(θ)) = 0` (from `ψ_S∘ψ_S = exp`) | 4.5e-11 on the whole circle |
| `|c_2|` predicted from `c_1` (`π|c_1|²/2`) | 9.92e-7, equal to the measured value |

With `A_S = A_K + p∘A_K`, the odd part of `p` is fixed (`|p_1| ≈ 4.0e-4`). The even part is invisible to the
half-iterate, because ½-periodic dressings commute with it. This is the rank-3 counterpart of the rank-5
transition `M_4` (`|c_1| = 9.44e-6`, GLUING Step 2): one more measured case of "two selections, transition not
a translation". Together with (i), the two selections differ by an explicit analytic periodic function
of amplitude 8e-4, yet no comparison at +∞ can see it.

**(iv) Szekeres's own Abel function, the full dressing** (`~/book/numerics/szekeres_walker_dressing.py`).
`A_S = A∘h∘exp`, where `A` is the regular Abel function of `eʸ−1` and `h` is Walker's conjugacy; it matches
Finch's constants to 27 digits. Then `p = A_S − slog_K` on a full period, 1000 points:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| `|p_k|` | 3.97e-4 | 3.51e-6 | 9.95e-8 | 4.83e-9 | 3.16e-10 | 2.53e-11 | 2.34e-12 | 2.45e-13 |

Coefficients are clean to k = 11 (noise floor 4e-17). The odd part reproduces (iii) exactly. The even
harmonic `|p_2| = 3.5e-6` is new; the half-iterate cannot see it. This is the complete Kneser→Szekeres
transition: the rank-3 analogue of `M_4`.

**(v) Is Szekeres's half-iterate analytic? (Walker 1991, p. 1: open.)** Walker's approximants
`h_m = L^m∘E^m` have branch points where `E^m(z) ∈ {−1, e^{−1}−1, …}`. The nearest one to 0:

| m | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| distance | π | 1.944 | 1.152 | 0.456 | 0.0379 | 1.0e-8 |

These are confirmed for m ≤ 4 by the Taylor radii of `h_m` (3.23→π, 2.04, 1.21, 0.488). They match
`π/(2∏_{k=1}^{m−2} E^k(0))` (0.0381 and 1.0e-8 for m = 5, 6). So the approximants' singularities reach the real
axis super-exponentially, which is why `h` cannot be continued by this construction.

**This is not a proof that `h` is non-analytic.** Approximant singularities can disappear in the limit.
Also, `h`'s Taylor coefficients up to order 200 equal `h_4`'s to astronomical accuracy, so analyticity
can only fail at orders ≳ `E^4(0) ≈ 3.8e6`. A heuristic estimate of the remainder `h − h_4 ≈ e^{−E^4}·(…)` gives
`|a_n|^{1/n} ≈ ∏_{k<m} E^k(0)` near `n ≈ E^m(0)` (≈ 41, then 1.6e8). That would make `h`:
- not analytic;
- with `f^{(n)} ≈ n!(log n · log log n ⋯)^n`, a borderline quasi-analytic Denjoy–Carleman class, the setting
  of Écalle's quasi-analytic growth scale.

Conjecture only. The earlier "stretched-exponential" fit of the Fourier data was a pre-asymptotic transient
and is withdrawn. The papers claim only C^∞ for `ψ_S` (`uniqueness.tex` X5), which is correct.

## 3. Other items

- **Finch's δ conjectures** (arXiv:2506.07625 v6, Addendum III) follow from comparing the two
  normalisations. The EJ chart is `g = 1/(τσx^τ) + b ln x + (power series)` with `b = (τ+1)/2 + ρ/σ²`, and
  `x_n ~ (τσn)^{-1/τ}`. Together these give `δ = (b/τ) ln(1/(τσ))`. Checked against x(1−x²), sin, x(1−x)², x/(1+x)^p.
  Outside the series; a short note at most.
- **Finch arXiv:2510.25606** asks whether real half-iterates of `1+1/x`, `2+1/x`, cos exist. For a
  decreasing injective map they cannot (halfexp.tex:121 argument).
- **Finch arXiv:2509.24918**: `√2^x` on `(2,4)`, whose two Koenigs charts differ by ~1e-24, is a worked
  example of *Abel* §"Two ends and the transition map" (via Kouznetsov–Trappmann 2010, already in refs).
- **Checked and not useful:**
  - Nesargi–Roudenko 2509.24049
  - an anonymous ResearchGate paper on complex-base tetration (Tetration Forum tid=1817)
  - Eynard-Bontemps–Navas 2607.04001
  - parabolic implosion 2603.27686 and 2603.28577
  - Calero-Sanz–Prieto 2509.25972

## 3. Follow-up pass, 2026-10-16: the open nodes of the ⋄ theorem

*Scope: the open nodes of `~/book/strategy-tree2/diamond.svg` (U6, X6–X8, S2–S4, I3–I4), checked against the
series first and then the web. The arXiv search pages for "tetration", "Abel equation" with iteration, and
fractional iteration / iterative root / half-iterate were read for August–October 2026. The API was rate-limited.*

- **Nothing new closes a node.** No 2025–2026 paper proves TK uniqueness in superfunction form (U6), maps the
  singularities of the half-exponential (I3/I4), or treats the Mather invariant of a real-analytic interval map
  with two hyperbolic ends (S4/R8).
- **arXiv:2610.18667** (Wen Si, 13 Oct 2026), *Analytic centralisers of quadratic germs and the Brjuno dichotomy*.
  Irrationally indifferent germs only, so not one of our end types. It does classify the analytic iterative roots
  there. Recorded as checked.
- **Paulsen 2019** (`paulsen2019`, Adv. Comput. Math. 45, 243–267). It is in `refs.bib` but cited nowhere. It
  states that Kneser's `κ_b(z₀)` is real-analytic in `b` for `b > e^{1/e}`, extended from Paulsen–Cowgill
  2017, which gives existence for every such `b`. This bears on ⋄ node X7 (a stability route near `b = e`)
  and on *Bases* B2 (a family continuous in `a`). On paper, existence of a Kneser chart for `b^x` is
  literature. Still to check: whether that chart is orbit-closed and end-proper (the ⋄ conditions), and how the
  analyticity in `b` is proved.
- **Correction from the series itself:** ⋄ node S4 said "no selection known" at real hyperbolic ends. That is
  wrong. Regular (Koenigs) iteration at each real fixed point selects, by monodromy (`SELECTION.md` §1, P2).
  Below η there are two such selections, and they differ for every base measured (REGISTER change log
  2026-10-06). The open question is which one, as rule (α) picks `q` (R8). The map node was relabelled.
- **Parabolic base (S2):** only forum material, Tetration Forum tid 416 (2010) on perturbed Fatou coordinates
  holomorphic in `b`, plus Trappmann–Kouznetsov 2012 (`trappmannkouznetsov2012`, computation). No new theorem.

### 3a. Paulsen–Cowgill read for existence and analyticity in `b` (2026-10-16)

Source: Cowgill's thesis, `~/Downloads/PaulsenCowgill.pdf` (*Exploring Tetration in the Complex Plane*, 47 pp; the long
form of Paulsen–Cowgill 2017). The paper itself is paywalled, and the author's page no longer resolves.

- **Existence for every `b > e^{1/e}` (§3).** This is Kneser's method with `b` as a parameter: the Schröder function
  `σ_b` at `L_b`; the Abel function `ψ_b = ln σ_b / ln s`; the curve `T_b = ψ_b(ℝ)` extended by `−ℤ`; and `R_b`,
  "the simply connected open set above `T_b′`". Then the Riemann map `ρ_b : R_b → ℍ`, normalised to commute with
  `+1`, and `κ_b = ψ_b⁻¹ ∘ ρ_b⁻¹`. **Simple connectivity of `R_b` (`T_b′` a simple curve) is assumed**, shown only by a
  figure for `b = e`. This is exactly the content P6 certified for `exp` (K1 chord, K2 band). So the paper-level
  existence for `b^x` has the gap that ⋄ nodes X7/X8 face. It is not a shortcut.
- **Analyticity in `b` (Corollary 1, the source of Paulsen 2019's statement).** The argument is: "Because of
  uniqueness, each of the Fourier coefficients `d_i` … will be a holomorphic function of `b`". That is a
  non-sequitur. What is needed is holomorphic dependence of the Riemann map of the moving domain `R_b`, for
  example via a holomorphic motion of `T_b` (λ-lemma) and Ahlfors–Bers. That in turn needs `T_b` to stay simple
  for `b` in a complex neighbourhood, so it reduces to the same certificate content. **Asserted, not proved.**
- **The `c_k = 0` for `k < 0` step** ("fluid flow … approximate a linear flow") is heuristic but easy to repair:
  `Q(q) = e^{2πiρ_b(z)}` with `q = e^{2πiz}` is a bounded injective holomorphic map near `q = 0`, so `Q(q) = qh(q)`.
- **Uniqueness (Prop. 2, from the cusp limit)** is the heuristic already flagged (`GLUING.md` Step 6, book paper
  Rem. `rem:tk`, `TK-TET.md`). No change.

Consequence for the ⋄ map. X7 ("stability near `b = e`") is the right route, and the literature does not supply it.
The missing statement is an openness lemma: the set of `b` for which `T_b′` is simple and `R_b` is simply connected,
with uniform control at the spiral ends near `L_b`, is open. The K1/K2 slack at `b = e` (band slack 1.13, all
inequalities strict) is the evidence that `e` is an interior point.

## 4. Pass 2026-10-18: the 41 results marked "lit. unchecked", and new 2026 work

*Scope:*
- every `\begin{novel}[… lit. unchecked]` box in the seven papers (41 statements);
- web search on each topic;
- the arXiv API (keywords tetration, Abel equation, iterative root, half-iterate, fractional iteration,
  superfunction, hyperoperation, half-exponential, transexponential; newest first);
- GitHub.

*Not done:* MathSciNet/zbMATH; full reads of Baker 1955/1958 and Osserman 1957.

### 4.1 New 2026 work that the series must know about

**(a) Guanghao Li, *The separation between Kneser-type tetration and regular iteration for `1<b<e^{1/e}`
and the inverse horn map of `e^u−1`*.**
- Where: GitHub `vaca22/kneser`, `docs/paper-submission/main-full.tex`. Not on arXiv as of 2026-10-18.
  The repository was audited 2026-09-26.
- Claims, proved there:
  - For `1<b<η`, a Kneser-type solution is built by sewing the two regular charts.
  - `Kneser = Regular∘(id+P_b)`, with `c_n/Λ^n → B_n e^{2πina}` as `b→η⁻`. Here `B_n` are the Fourier
    coefficients of the inverse Écalle–Voronin horn map of `e^u−1`.
  - The sewn family is holomorphic in `b` near every real `b∈(1,η)`.
  - Kneser's solution for `b>η` **continues analytically in the base through the upper half-disc about η**,
    and its boundary values on `(1,η)` equal the sewn solution.
  - No meromorphic continuation through the cusp, after any finite ramification of the base parameter.
- Bears on:
  - *Abel* §"two ends and the transition map", where the transition is computed as a horn-map limit;
  - R8 and SELECTION §1 (the two regular selections below η, and which one);
  - ⋄ nodes S2 (parabolic base) and X7 (stability in `b`);
  - *Bases* B2;
  - LIT §3a: Paulsen–Cowgill's analyticity in `b` was "asserted, not proved". Li's continuation result is
    the kind of statement X7 needs.
- **Read in full and cite.** The repository README also says "Paulsen & Cowgill (2017) settled the
  conjecture [of TK]". Our record (§3a, GLUING Step 6) disagrees: that uniqueness argument is heuristic.

**(b) `Lightrunnerwastaken/tetration-graph`.**
- A "verifiable knowledge graph of tetration", in German and English.
- Public since **2026-10-11**; last commit 2026-10-15. Python/YAML, no Lean.
- Entries that touch the series:
  - `kn.beob.eta7_eta8` (NUM): the tangency bases of rank 7 and 8, `η₇ = 1.8397586607…`, `η₈ = 1.8681465773…`.
    The sequence is 1.44467, 1.63532, 1.73736, 1.79912, 1.83976, 1.86815, for a fixed continuation chain
    (Kneser-type / regular). It extends *Bases* Rem `rem:prior` (1.6353, 1.738, 1.799).
  - `kn.satz.schwellen_monoton` (graded "folklore"): (M1) is *Bases* Lemma `propagation` in essence. (M2) is
    *Bases* Thm `cascade`, but only under monotonicity in `b`, which *Bases* does not need.
  - `kn.satz.eta_auswahl` (proved, 12 Oct): the critical bases depend on the continuation, shown by a
    first-order θ-dressing computation. *Bases* (cascade and seeds theorems, written 2026-09-29, BASE.md) is
    stronger: for every family, with both ends `a_n = b*` and `a_n = 2` attained. *Bases* has priority on
    record.
  - Forum problem **TPID 10** ("η_r → 2") is cited there as open. *Bases* shows it is family-dependent.
    Add the TPID reference to *Bases*.
  - `kn.satz.halbe_exp_wachstum` ("classical": Hardy 1910, van der Hoeven 2006, Miltersen–Vinodchandran–
    Watanabe 1999) states only `limsup f/xⁿ = ∞` and `liminf f/e^{x^ε} = 0` for a general solution.
    *Half-exp* Thm `sharpgrowth` gives full limits for every continuous solution. Its proof was checked
    (one slip: the product should run over `i ≥ 1`, since `Exp⁰(a) = a < 0`).
  - `kn.satz.halbexp_singularitaet_L` (2026, "probably new"): Kneser's half-exp at `L` has singular exponents
    `1+nγ+j` and no logarithms, and `|a_k| ≲ 71.6 k^{−6.45}|L|^{−k}`. This is consistent with *Half-exp*
    Thm `the domain` (v) (radius exactly `|L|`): concurrent, independent work.
  - `kn.satz.kneser_e_zertifiziert` (computer-assisted, interval arithmetic): Kneser's sexp at base e to
    1e-168, and half-exp Taylor coefficients with a tail bound. Compare with P6 (Lean). Cite as an
    independent certification.
  - `br.satz.reelle_kennzeichnung`, `kn.satz.theta_mittelwerte` ("new, unchecked"): a real but **non-local**
    characterisation of Kneser, by infinitely many Fourier equations; no finite list of mean-value
    formulas suffices. This bears on the selection problem (REGISTER, real-line criteria). Read before
    claiming that real criteria cannot select.
  - `kn.beob.halbrang_*`, `kn.satz.halbrang_linear` / `_quadratisch`: a numerical half rank `H_{3.5}(2,x)`
    built *above* 2^x. Consistent with *Hyperoperations* Cor (a rank semiflow is possible only on ranks
    bounded away from 0) and with *Linearisation* Prop `embedding` (the obstruction sits at `𝔰`).
  - `kn.satz.kein_kneser_anziehend` ("folklore"): no real Kneser construction at an attracting complex
    fixed point. Compare *Abel* Prop `basin obstruction`.

**(c) Other.**
- `apcooley/kneser-iteration` (GitHub): a general Kneser iterator; states that `κ` has square-root branch
  points at every integer.
- `vibemathing/vibe-mathing-problem-public-template` (GitHub, tradecatlabs): a workflow template only, with no
  results posted.
- arXiv since 2026-10-04: nothing new on topic. Ripà 2602.00252 (frozen digits) is number theory; Wen Si
  2610.18667 and Finch were already checked.

### 4.2 Verdicts on the 41 statements

Grades: **K** = known in the literature (cite; downgrade the box); **S** = known in substance or folklore
(cite; the box may stay with a pointer); **C** = concurrent 2026 work (cite); **N** = no prior statement found
(change the tag to "lit. checked 2026-10-18").

| paper:line | statement | verdict | source |
|---|---|---|---|
| Ab 431 | no equivariant real selection | N | nearest: Zdun, Jarczyk–Łoskot–Zdun 1994, Matkowski 2008 (commuting iteration groups) |
| Ab 509 | tail at a hyperbolic end | S | Kneser 1950; Kouznetsov–Trappmann 2010 (regular superfunctions `L + κe^{Lz}`); the general lemma form not found |
| Ab 543 | winding of an orbit segment | N | — |
| Ab 591 | rigidity at two hyperbolic ends | S | a variant of Trappmann–Kouznetsov 2011 Thm 1 (initial *curve*, Im→±∞) and Paulsen–Cowgill 2017; the strip/two-end asymptotic form is not there |
| Ab 639 | basin obstruction | K | Milnor 2006 §8 (inverse Koenigs continued by pull-back; the orbit tends to `q`); tetration-graph folklore |
| Ab 662 | strip injectivity: `|ℓ−πi| ≤ π` | N | TK 2011 has only the principal branch and an arc argument (Lemma 4) |
| Ab 686 | no injective end at `λ>0` | N | forum remarks only |
| Ba 216, 245 | (G) for `a≥2`; fixed point of `tet_a`, `a<2` | N | — |
| Ba 269 | alternation iff `a≥2` | N | — |
| Ba 338 | the window `b*` | N/C | numerics: TK 2012, Cowgill 2017, forum tid 1177; the exact `b*` = tower threshold is ours |
| Ba 480 | the rungs at 2 | S | `H_r(2,2)=4`, `H_r(2,k)≥2k`: tetration-graph `basis2_hoehe3` (folklore) |
| Ba 491 | rank order on the base axis | N | — |
| Ba 553 | propagation | S | tetration-graph (M1), "folklore"; Euler/Eisenstein for towers |
| Ba 577, 599 | at and below the window; the limit depends on seeds | N/C | tetration-graph `eta_auswahl` (2026-10-12) is a weaker first-order version; *Bases* first (2026-09-29) |
| Ba 656 | the cascade is monotone, for every family | S/C | tetration-graph (M2) under monotonicity in `b`; TPID 10 |
| Ba 687 | fixed points inside the bracket | N | — |
| Fr 359 | fixed points bound Abel functions | S | Kuczma 1968 (Abel equation on fixed-point-free intervals); *Hyperoperations* Thm 3.4 |
| Fr 397 | equivariant for one step | N | — |
| Fr 721 | non-propagation | N | — |
| Fr 782 | selection invisible at +∞ | S | ingredients: Boshernitzan 1986, Padgett 2022, Hilberdink 2023 (LIT §2); the conclusion not found |
| HE 353 | growth, full limits | S | weaker limsup form classical (Hardy; MVW 1999); the full-limit form not found; proof checked, index slip |
| HE 382 | bands (Schwarzian) | N | — |
| HE 439 | no real solution satisfies (H) | S | the entire case is Thron, *Canad. J. Math.* (1956): no entire `f` with `f∘f = g` when `g` is entire, of finite order, not a polynomial, and takes some value finitely often (`e^z` omits 0); also Baker, Math. Ann. (1955; vol. 120 or 129, to confirm). HE's theorem (any invariant `Ω ⊇ ℝ`, via Misiurewicz) is stronger. Osserman PAMS 8 (1957, `e^z−1`): paywalled, not read |
| HE 492 | the domain; radius `|L|` | C | tetration-graph `halbexp_singularitaet_L` (2026), numerics-based |
| HE 575 | the winding is a visit count | N | — |
| Hy 596, 773 | no normalisation at e; `B+1 = ℝ∖B` | N | — |
| Hy 947 | injective `F(x+1)=F(F(x))` ⇒ `F = 𝔰` | K | one-line cancellation, olympiad folklore; downgrade to a remark |
| Hy 975, 995 | no rank semiflow through the successor | N | the problem is posed on the forum (tid 876, 796; Trappmann 2008 Σ^{∘t}); no obstruction found |
| Hy 1064, 1081 | level step: the only fixed point; no semiflow | N | — |
| Li 477, 543, 785 | embedding problem, resonance, level step at `𝔰` | N | tetration-graph half-rank jets are above 2^x, consistent |
| Un 125 | criteria partition the steps | N | series-internal |
| Un 172 | multiplier at `q_4` | S | a chain-rule computation; no literature needed |

Tally: 2 K, 11 S (some shared with C), 4 C, 24 N.

### 4.3 Paper changes (made as diffs 2026-10-18, LEDGER §93; awaiting the author)

1. *Bases*:
   - cite tetration-graph (η₇, η₈; M1/M2; `eta_auswahl`) and TPID 10 in Rem `rem:prior`;
   - say that the cascade theorem answers TPID 10 in family-dependent form.
2. *Half-exp*:
   - fix the product index in the proof of Thm `sharpgrowth`;
   - cite the classical limsup form;
   - cite Baker (after reading) for the entire case of Thm (H), and Osserman 1957;
   - note tetration-graph at `L` beside Thm `the domain` (v).
3. *Abel*:
   - cite Milnor §8 at Prop `basin obstruction` (grade K → remark);
   - cite TK 2011 / Paulsen–Cowgill at Thm `rigidity`;
   - read Li 2026 against §"two ends and the transition map".
4. *Hyperoperations*: Lemma 947 becomes a remark (folklore cancellation).
5. *Framework*:
   - cite Kuczma 1968 at Prop 359;
   - mention Li 2026 for X7 in App. B / Problem "extend".
6. The 24 N boxes: change the tag to "lit. checked 2026-10-18, none found".

### 4.4 Further reading, 2026-10-18 (Li's preprint; tetration-graph's characterisation)

**Li, `main-full.tex` (7028 lines; §§1, 6–7, the Paulsen remark, Prop `exterior-real-parameter`, open
problems).**
- **Main theorems** (for `1<b<η`, with `R_b` and `S_b` the regular solutions at the attracting `L` and the
  repelling `L₂`):
  - A, confluence: the transition `T_b = R_b⁻¹∘S_b` has `τ_n → B_n e^{2πina}` as `b→η⁻`. `B_n` are the
    inverse-horn-map coefficients of `e^u−1`, and `B₁ ≠ 0` is proved.
    **Consequence for R8:** `t₁ ≠ 0` for `b` near η, so the two regular selections below η *differ* there.
    This is a proof, near η, of what the REGISTER change log (2026-10-06) recorded as "differ for every base
    measured", and *Abel*'s transition map is its object.
  - B: the sewn solution `K^W_b`, unique in a class fixed by a seam-height condition.
  - D: first-order term in `p = |log λ| log λ₂`.
  - F: Kneser's real-normalised solution continues in `b` through the upper half-disc about η, with boundary
    values `K^W_b`.
- `K^W_b` is **not real** on ℝ: `Im K^W_{√2}(1/2) = −1.189·10⁻⁴⁸`, matching Paulsen 2019's 120-digit value.
  So the continuation of Kneser below η is complex; neither real regular solution is its boundary value.
- **Paulsen 2019, Prop. 2 (uniqueness from analyticity on `Re z > −2`, `F(0)=1` and the two vertical
  limits) is false as stated.** Counterexample: `F(z) = K(z+c)` with a non-real `c` such that `K(c) = 1` and
  `K(c−1) = 2πik`; this works for every real `b > η`. Paulsen–Cowgill 2017 is not hit, since it also assumes
  the cut plane and `F(z̄) = F(z)̄`. This bears on the series wherever "limits at ±i∞ + normalisation" are
  quoted as selecting: *Uniqueness*, *Abel* Thm `rigidity` (T3), and ⋄ (T4). Our (T3) is an asymptotic
  normalisation at each end, not only a limit, so it is not hit. Record it beside GLUING Step 6.
- **Prop `exterior-real-parameter`** (proof read; it looks sound):
  - For every real `b₀ > η`, Kneser's real-normalised solution extends jointly holomorphically in `(b, z)` to
    a disc × a neighbourhood of `[0,1]`, and so along all of `(η,∞)`.
  - Method: TK 2011 Lemma 4's chord-and-arc initial region varies holomorphically. Gluing by `E_b` and
    filling both ends with puncture coordinates from parameter-dependent Koenigs maps gives a proper
    holomorphic family of genus-0 surfaces. Fischer–Grauert local triviality and a three-point Möbius
    normalisation (both ends, `w=1`) then give the family. Identification with Kneser is via TK Thm 1/Thm 5.
  - **For ⋄ X7:** this proves existence and analytic dependence of the Kneser chart for `b^x`, `b > η`. It
    replaces Paulsen–Cowgill's unproved Cor 1 (LIT §3a) and avoids the simple-curve assumption on `T_b′`.
    It does **not** give the ⋄ conditions (orbit-closed, end-proper, (T3) on a strip); injectivity on an
    unbounded strip is not automatically open in `b`. X7 is helped, not closed.
- **Status.** Not on arXiv. The proofs were checked by "AI-assisted adversarial review" (Acknowledgements).
  The numerical sections are not certified; certification is open problem 3. Interval scripts exist for
  §7 (`certify_interior_*`, `certify_exterior_*`). "Code and data available on request."

**tetration-graph: the real characterisation of Kneser (`br.satz.reelle_kennzeichnung`).**
- `T = Kneser ⇔ θ_T` has no negative Fourier modes ⇔ the defect `E(T) = 2Σ_{m≥1} m|θ̂_T(−m)|² = 0`. This is
  a Douglas-energy-minus-area form, a Bohr–Mollerup-type extremal principle.
- It is Kneser's θ-structure written as a Hardy-space condition. The "⇐" direction cites Paulsen–Cowgill
  uniqueness, which our record holds heuristic (§3a), so "complete" there is conditional.
- Also: `br.satz.endlich_viele_reichen_nicht` (no finite list of real mean-value formulas selects Kneser)
  and `kn.satz.halbexp_beschraenkt` (Kneser's half-exp is the only one mapping a corridor `V₀` into
  `|z| < |L|`; Bôcher argument; it depends on a numerically checked shape of `slog(D)`).
- Consistent with LIT §2: a criterion that selects must be relative or complex. `E(T)` is complex
  information (Hardy space) read on ℝ, non-local. It is not a counterexample to §2, which concerned
  criteria on one solution's behaviour at +∞.
- Relevant to the series' θ-on-ℝ note (memory: "θ-on-ℝ … routes fail" for D.1 numerics): their θ is
  singular exactly at the integers, which explains that failure.

## 5. Pass 2026-10-20: Reshetnikov's conjecture and the uniqueness literature

- **Paulsen–Cowgill 2017** (uniqueness of Kneser's solution under their hypotheses) and **Trappmann–Kouznetsov**
  (arXiv 1006.3981) are already in the record: TK Criterion 1 is the Lean `TKUniqueness`; PC's hypothesis is
  `band-lemma.pdf` Thm 11.3 (`λJ_b` winds at most once). The outside note that "uniqueness is not entirely open" agrees
  with the record; the record's U-abs is uniqueness *across regions*, which neither paper states.
- **Reshetnikov 2016** (Tetration Forum tid 1102): for `1<b<η`, `F'` completely monotone on `(−2,∞)` + holomorphy on
  `Re z>−2` characterises one tetration. Thread: Levenstein's sketch that the Schröder solution is CM; Nixon reports an
  MO answer (`λ^x φ(x)` CM with `φ` 1-periodic forces `φ` constant). No complete proof. **Proved here:**
  `~/book/lab/reshetnikov.pdf`, LEDGER §111. Cite the thread when written up.
- The note's "parameter continuation conjecture" (existence, uniqueness, analytic dependence in `b`, monodromy) is
  already the record's B5 + Framework Conj. B.2 (holonomy) + `OPENNESS-E.md` + `REAL-ENDS-SELECTION.md` (monodromy).

## 6. Pass 2026-10-21: named open problems and conjectures that the record touches

*Scope:* the Tetration Forum open-problem survey (tid=162, all four pages, TPID 1–18 plus untagged posts), Wikipedia
*Tetration* "Open questions", Trappmann–Kouznetsov (UNIQUE SUPERLOGARITHM, the eretrandre PDF), Kouznetsov 2009
(abstract and forum draft), the FOM thread "Analyticity of half-exponentials" (2007, quoting Kuczma 1968), the forum
uniqueness-criterion thread tid=882, and Hilberdink 2605.18107. MathOverflow was not reached directly; the search
engine returned no MO pages.

**Answered or addressed by the record (each awaits an independent reading):**
- *TK's stated research goal* (TK p. 2): "put [the numerical methods] on a thorough theoretic base … and to verify
  the here given uniqueness criterion". The record has this in Lean: P6 `abelChartData_exp`, `abelChart_exp_unique`,
  `abelChart_exp_unique_of_log_asymptotics` (TK's (T3) form). Paulsen–Cowgill 2017 also claim it; the record (§3a,
  GLUING Step 6) reads their uniqueness argument as heuristic.
- *Kouznetsov 2009*: existence and uniqueness of tet (holomorphic off `(−∞,−2]`, → `L` at `i∞`) are inferred from
  numerics in the abstract. Existence is now machine-checked (P6, `exists_kneser_tet_complex`).
- *Kuczma 1968* (quoted on FOM 2007): Kneser's solution "is not single-valued and there is no uniqueness attached to
  it". The record answers this inside a defined class: `∃! 𝔄⋄[exp]` (Lean: `diamond_unique`, end forced
  `goodDiamond_exp_end_im_le_pi`; by hand: U-abs for all good charts, band-lemma Thm 10.3). It is not uniqueness among
  all real-analytic solutions; θ-dressings rule that out.
- *TPID 16* (tommy1729, 2014; not cited anywhere in the series yet): for a real entire `f` whose only primary
  fixpoints are `L ± Mi`, iterates `f^[t]`, `0<t<1`, are analytic on `Re z > 1 + L²` (where `L` is the real part of the fixpoint), real-analytic on `x > 0`, and have all derivatives `≥ 0`;
  "are there solutions?". For `f = exp`, `t = 1/2`: *Half-exp* Thm `thm:domain` (vi) (holomorphic on `Re z > Re L`
  ≈ 0.318, a larger half-plane than `Re z > 1.101`; Lean `exists_kneser_halfPlane`), and real-analytic on all of ℝ
  (G264–G267). Open: other `t`; the derivative-sign half, which contains C1 (convexity) and more.
- *Reshetnikov 2016* (tid 1102): `lab/reshetnikov.pdf` (§5). A web search on 2026-10-21 found no published proof.
- *TPID 10* (η-sequence → 2): already cited (`tpid`); *Bases* shows the limit depends on the family.

**Aligned but not settled by the record:**
- JmsNxn 2021 (tid 162, post #21): (A) is there a tet with the Paulsen–Cowgill conditions except `→ ∞` at `i∞` (the
  beta method)? (B) is it unique? The record's "the end is forced" (no good ⋄-chart of exp ends at `L_k`, `k ≥ 1`, Lean)
  excludes other fixed-point ends but says nothing about an end at ∞.
- mike3 2014 (tid 882): the derivative signs on `(−2,∞)` (tet^(2n) increasing, tet^(2n+1) convex) as a uniqueness
  criterion. Open; it is next to C1/C2 and tetration-graph's "no finite real list selects" (§4.1(b)).
- Hilberdink's "Continuum Hypothesis for classes" ↔ R4 (as on 2026-10-04).
- Kuczma/Walker: is Szekeres's regular half-iterate of `eˣ` analytic on `x > 0`? Still open; the record has only numerics.
- o-minimality of `ℝ_{an,exp,φ}` with `φ` = the inverse of a strictly increasing analytic Abel function of exp (Fu 2604.03477 v2, Fact 1.2 cites Kneser Satz 9, so Kneser's tet is the intended example). Fu reduces it to a locally finite (subanalytic) triangulation of one definable set R (Thm 2.8; the assumption is necessary for o-minimality). This is the transexponential problem: no o-minimal expansion of ℝ with a transexponential function is known. Fu uses no canonicity, and the record says selection is invisible at +∞. What could matter is the complex-domain and asymptotic control of `ψ`/`tet` near +∞. Not addressed.
- TPID 4 (no bounded entire solution of `f(z+1) = b^{f(z)}` for complex `b ∉ [0,∞)`), TPID 18 (Carleman tetration →
  Kneser). Not on the register.

**Paper actions (proposals):** cite TPID 16 in *Half-exp* next to `thm:domain`; cite TK's research goal and Kuczma's
sentence where the series states `∃! 𝔄⋄[exp]` (*Framework*); cite JmsNxn's question beside the end-forcing corollary.

## 7. Pass 2026-10-22: regrading the owned chapters (orbit-space, half-exp)

*Scope:* every NEW, NEW PROOF OR ROLE and GRADE PENDING box in the two chapters the book owns. Web search, arXiv
(the new 2509.24049, 2510.25606) and Cowgill's thesis (`~/Downloads/PaulsenCowgill.pdf`, §4) were re-read for
the end-exponent condition. Not done: MathSciNet or zbMATH; Kuczma 1968 and Kuczma–Choczewski–Ger 1990 were not
re-read (cited from standard knowledge of their C^r theory).

| statement (book label) | was | now | reason |
|---|---|---|---|
| `thm:real-data-cannot-select` | NEW | NEW · lit. checked | nearest is commuting iteration groups (Jarczyk–Łoskot–Zdun 1994); not found |
| `prop:orbit-winding` | NEW | NEW PROOF OR ROLE | elementary; the integer is implicit in Kneser 1950. Only the explicit form is new |
| `thm:end-exponent-disc` | NEW | NEW · lit. checked | TK 2010: principal branch only; Paulsen–Cowgill §4 (Props 1–2): no branch condition |
| `cor:no-real-end` | NEW | NEW · lit. checked | follows from the above |
| `thm:ck-half-exp`, `cor:smooth-half-exp` | GRADE PENDING | classical, no box | the C^k compatibility condition for initial functions (Kuczma 1968; Kuczma–Choczewski–Ger 1990, `kcg1990`) |
| `thm:sharp-growth` | NEW | NEW PROOF OR ROLE | super-polynomial / sub-e^{x^ε} growth is folklore (Hardy fields; Miltersen–Vinodchandran–Watanabe 1999) |
| `prop:bands` | NEW | NEW · lit. checked | — |
| `thm:no-invariant-domain` | NEW | NEW · lit. checked | the entire case is classical (Baker 1955, Thron 1956); the invariant-domain form was not found |
| `thm:half-exp-domain` | NEW | NEW · lit. checked; (v) concurrent | tetration-graph 2026 at L |
| `prop:visit-count` | NEW | NEW · lit. checked | — |

**To read:** Crone and Neuendorffer (1988), cited on Wikipedia as claiming that no half-exponential is both
analytic and real on ℝ. If that means analytic on ℂ, it is the entire case of `thm:no-invariant-domain`; if it
means real-analytic, it is false (Kneser). Read it before citing.

## 8. Pass 2026-10-23: the two results added to the book with grade pending

Searches: web (standard and extended), OEIS by value, Tetration Forum by keyword. No MathSciNet or zbMATH.

**Bases `prop:tower-thresholds`** (the thresholds `t_n`, `ⁿa = n`, rise to `t_3 = b*` and fall to `η`).
- `t_2 = 1.5596104694…` is OEIS A030798 (`x^x = 2`); `t_3 = b* = 1.6350784746…` is OEIS A305187 (`x^x^x = 3`).
  So the constants are known; the earlier record line "the exact `b*` = tower threshold is ours" (§4.2, Ba 338) is
  right only for its role (the window), not for the number.
- `t_4 = 1.62036995992…` is not in OEIS; no source states the sequence, its maximum at `n = 3`, or `t_n → η`.
- **Grade: NEW** (solid box), annotated "lit. checked 2026-10-23 (web, OEIS); `t_2`, `t_3` are known constants".
- Conjecture `conj:bottleneck` (`n²(t_n − η) → 2π²η/e`): the `1/√ε` passage time is the classical saddle-node
  bottleneck; no source found for the tower form. No box (a conjecture), mechanism stated as classical.

**Bases `prop:torus-at-eta`** (the orbit torus `C/(Z + τZ)` at `L_a` does not degenerate as `a ↓ η`).
- No source found for the family of orbit tori over the bases or its limit (searches on Kneser/Écalle/parabolic
  implosion in the exponential family: Urbański–Zinsmeister, Lavaurs, Shishikura's line; none states it).
- **But the limit is classical in substance**: with `μ± = 1 ± iy + cy²`, the holomorphic index theorem gives
  `−2c = ι`, the index of the parabolic point (Milnor, *Dynamics in One Complex Variable*, §12), so
  `Im τ → π(1 − ι)`, π times Écalle's résidu itératif. For `η^x` at `e`, `ι = 2/3` (formula and contour integral
  agree; the two perturbed indices at `a − η = 10⁻⁴` sum to `0.66666`), giving `π/3`.
- **Grade: NEW PROOF OR ROLE** (dashed box), annotated "the limit is the iterative residue". What is new is only
  the reading on the orbit torus (horizontal escape, no pinching, exchange monodromy).

**Incidental.** `github.com/vaca22/kneser` is the repository of Li 2026 (`li2026`, already cited): preprint
*Kneser's tetration continued around the cusp e^{1/e}: separation from regular iteration*, Arb certificates, and a
small Lean project on the two coordinates at the cusp. Nothing in it touches the book's grades.

## 9. Pass 2026-10-26: the counterexample results

Searches: web (extended), three queries; the Trappmann–Kouznetsov preprint read in full. No MathSciNet or zbMATH.

**Bases `thm:bottleneck`, `cor:bottleneck-error`** (`n − π√(2/(eε_n)) = 𝔄₋(n) + K + o(1)`; the `O(n⁻³)` of the old conjecture false).
- Power-tower sources (MathWorld; arXiv:1908.05559 on the infinite tower; arXiv:2207.00916) treat convergence at `e^{1/e}`,
  not the finite thresholds `ⁿa = n` or their rate.
- Saddle-node / near-parabolic passage: arXiv:0807.1546 (scaling of saddle-node passage), arXiv:2202.12372 (Fatou coordinates
  `w + b₁ log w + const + o(1)`), the Dulac-germ Fatou coordinate (arXiv:1710.01268). The `1/√ε` law and Fatou coordinates are
  classical; no source states a passage count with its constant term matched to Fatou coordinates for the tower.
- **Grade: NEW** (both), annotated "the passage time is classical".

**Selection-theorem `thm:base-axis-ends`, `prop:b-diamond`.** Elementary statements about the book's Definition (I); the
parametrisation `y cot y + iy` of the fixed points is classical. **Grade: NEW PROOF OR ROLE** (dashed): new is the reading and
the certified threshold.

**Parity `prop:disc-not-necessary`.** Its region is Trappmann–Kouznetsov's initial region: *Uniqueness of holomorphic
superlogarithms* (preprint, eretrandre.org/rb/files/Trappmann2009_82.pdf; new bib key `trappmann2009slog`, distinct from
`trappmann2009` = Aequationes 2011). There: Theorem 1 (uniqueness on a simple initial region, image with unbounded imaginary
part both ways), the region `G` bounded by the segment `[L̄, L]` and its image arc on `|z| = |L|`, and Corollary 1 for every
`b > e^{1/e}`, resting on the remark "the proof of Kneser similarly succeeds". TK impose no disc or strip condition. **Grade:
NEW PROOF OR ROLE**: new is only that this region answers DS (slanted image, collision distance `2π/Im ℓ`). **Consequence for
the record**: the S1 counterexample and sharpness (d), (f) are statements about the disc clause of Def (I) (decision D-END-3).

Sources: [MathWorld, Power Tower](https://mathworld.wolfram.com/PowerTower.html); [arXiv:1908.05559](https://arxiv.org/pdf/1908.05559);
[arXiv:0807.1546](https://arxiv.org/pdf/0807.1546); [arXiv:2202.12372](https://arxiv.org/pdf/2202.12372);
[arXiv:1710.01268](https://arxiv.org/pdf/1710.01268); [Trappmann–Kouznetsov preprint](http://eretrandre.org/rb/files/Trappmann2009_82.pdf);
[Paulsen, tetration2.pdf](http://myweb.astate.edu/wpaulsen/tetration2.pdf).

## 10. Pass 2026-10-30 (scout agent): since 2026-10-21

Full entries in `plan/SCOUTS-2026-10-30.md` §4. Nothing closes S1–S4, BR, D-END-3, B5.
- **Karlin–McGregor, Trans. AMS 132 (1968) 137–145**: an analytic map with an attracting and a repelling fixed point on an invariant
  segment embeds in a continuous group fixing both iff it is Möbius. Prior for R8's "the two regular iterations differ" (all 1 < b < η).
  **OVERLAPS**; original not yet read (AMS paywall), confirm the group's regularity hypotheses before citing. Secondary: arXiv:math/0511718.
- **tetration-graph** rounds 2026-10-18 and 2026-10-25 (unlogged so far; AI-agent, unchecked): Q\* reduction of mike3's criterion (tid 882),
  k-branch exclusion within Paulsen–Cowgill (BR context), natural boundary of θ for attracting-point superfunctions (R2), an unfinished
  Arb convexity certificate for the half-exp (**C1, watch for priority**). CITE.
- Justus, Zenodo 10.5281/zenodo.21363809: base-derivative of the Kneser family, conditional on Paulsen's base holomorphy. CITE.
- Empty: uniqueness without a strip, rigorous Kneser for all b > η, pentation, half-exp convexity, arXiv after 10-21. MathOverflow not reached.

## 11. Pass 2026-10-31: `newLiterature.md` (an outside AI overview of fields around the Abel set)

Checked against refs.bib, this log and the book chapters. Nothing closes a register problem; no grade changes. Sources not yet
opened: confirm venue and statements before citing.

- **Already in the record**: wiggles = centraliser of 𝔰 (transport, glance); cohomological equation (orbit-space
  `eq:cohomological`); flow/generator, C = ∫du/v (𝔉, 𝔊; Szekeres cited); simultaneous Abel equations
  (`jarczykloskotzdun1994`); two ends and their transition (Mather invariant, R8, Karlin–McGregor §10); Kuczma–Choczewski–Ger, Koenigs.
- **§8 "dense increments kill the wiggles"**: CLASSICAL (a continuous function with incommensurable periods is constant).
  It does not select: for a single f the extra map f^α presupposes a chart. The direction "can the centraliser choose the
  half-iterate" is answered no for the real-analytic centraliser by `thm:real-data-cannot-select` (§7, grade NEW, unchanged).
- **New to the record, for R8 (lit. pass owed)**: Kopell's lemma (C² centralisers on [0,1) lie in the Szekeres flow) and
  H. Eynard(-Bontemps) 2011, *On the centralizer of diffeomorphisms of the half-line* and *A connectedness result for commuting
  diffeomorphisms of the interval*. On a two-ended interval the C¹ centraliser is a flow iff the Mather invariant is trivial:
  the smooth-dynamics form of R8's "two regular iterations". Expected grade for R8's reformulation: OVERLAPS; check whether
  the analytic case below η is covered.
- **CITE (background)**: Zdun–Solarz, *Recent results on iteration theory: iteration groups and semigroups in the real case*,
  Aequationes Math. 2014 (sweep its bibliography); Zdun 1989, *On simultaneous Abel's equations*; Zdun–Zhang 2011, Koenigs embedding
  flow with global C¹ smoothness.
- **Not useful**: Biswas 2012 and Arosio–Bracci 2017 (simultaneous linearisation at a common fixed point, not our ends);
  Malyutin 2007 (group actions on ℝ and S¹), Forni (cohomological equations): too general.
- **Possible lead, unchecked**: the analytic centraliser of eᶻ in ℂ (classical permutable entire functions, Baker) as a
  selection device; checking it would start there.
- **Follow-up, same day (R8 lit. pass, partial).** Read the abstracts and recaps, not yet the originals: Kopell 1970 and Szekeres 1958
  (C¹ centraliser on [0,1) = the Szekeres flow; uniqueness of the generating field), Eynard-Bontemps–Navas arXiv:1912.09305
  (the Mather invariant is trivial iff the C¹ centraliser on [0,1] is ℝ). Eynard 2011 (CMH 86) is about higher regularity C^r, r ≥ 2,
  on the half-line, so not needed. Applied in the book as `prop:two-end-centraliser` (orbit-space §transition-map):
  C¹ centraliser of f on [p,q] = period group of Δ = A₊ − A₋; numerically |c₁| = 8.76e-11 (b = 1.3), 3.626e-25 (√2), 7.80e-65 (1.44);
  with Li's B₁ ≠ 0 and analyticity in b, c₁ ≠ 0 off a discrete set. Grade of (i): CLASSICAL (Kopell–Szekeres–Mather);
  of (ii)–(iii) for E_b: NEW · lit. check owed (it removes the "weak form" caveat of Karlin–McGregor away from a discrete set).
  Bib keys `kopell1970`, `eynardnavas2019mather`.
- **Link check of the revised `newLiterature.md` (R8 reading list), 2026-10-31.** All 8 links resolve once `utm_source` is stripped
  (ScienceDirect returns 403 to scripts; Crossref confirms the DOI). Citations checked on Crossref:
  - Szekeres 1958, Acta Math. 100, 203–258: OK (`szekeres1958`). Zdun–Solarz, Aequationes Math. 87 (2014), 201–245: OK.
  - Eynard, CMH 86 (2011), 415–435: OK; abstract cites Sergeraert (centraliser in C^r, r ≥ 2, can be cyclic). Sergeraert, Invent. Math. 39 (1977), 253–275: OK.
  - Eynard-Bontemps–Navas, JFA 281 (2021) 109149: OK. Their §2 (read) defines the Szekeres–Kopell fields X, Y and the Mather invariant
    for C^r, r ≥ 2, with no interior fixed point and **any** endpoints; trivial iff X = Y; C¹ centraliser on [0,1) = flow of X. So the
    document's warning that the invariant is "for parabolic endpoints" is wrong: the parabolic hypothesis belongs to their Theorem A only.
    Bib entry corrected (it wrongly said "trivial iff centraliser is ℝ" was stated there; that is a consequence, via Kopell).
  - Karlin–McGregor 1968: OK. Kopell: PSPM 14, 165–184, published **1970** (the document's 1968 is the conference year).
  - Krassowska–Zdun, JMAA 382 (2011), 204–213: OK, doi:10.1016/j.jmaa.2011.04.045. Cites Karlin–McGregor, Szekeres 1958, Lundberg 1964.
    **Nearest prior to `prop:two-end-centraliser`; abstract not reachable (paywall); must be read before grading (ii)–(iii) NEW.** Bib `krassowskazdun2011`.
  - Szekeres "1961", *Fractional iteration of exponentially growing functions*: venue is **J. Austral. Math. Soc. 2 (1962) 301–320**, not
    Proc. Roy. Soc. Edinburgh. Already in the record (`szekeres1962`, kneser-chart.tex: his solution is a second real-analytic half-exp).
    The document's claim to have "inspected the original" is therefore doubtful.
  - The mathnet link is O'Farrell–Roginskaya, *Conjugacy of real diffeomorphisms. A survey*, Algebra i Analiz 22 (2010) 3–56: real,
    on topic (conjugacy in Diff(I)); CITE as background.
  - Domański, Rev. Mat. Iberoam. 26 (2010) 175–238: OK, background only. Arb/FLINT links: OK (our certifications already use Arb).
  - Valid point taken: (iii)'s analyticity of c₁ in b has a one-line proof only; and (ii) is NUM, not certified (Arb enclosure owed).
- **Krassowska–Zdun 2011 read (PDF supplied by the user), 2026-10-31.** Hypothesis (R): f ∈ Diff¹[0,1], two fixed points, f′ = s + O(x^δ)
  at 0 and M + O((1−x)^δ) at 1, s < 1 < M. Thm 1: every C¹ iteration group is ψ⁻¹∘p_k^t∘ψ, k = −log M/log s, ψ a C¹ diffeo. Thm 19:
  Szekeres uniqueness of C¹ Schröder solutions on each half-open side. **Cor 20: at most one C¹ group on [0,1]; exactly two one-sided
  C¹ groups; f is C¹-embeddable iff they coincide.** Thm 2: without (R) (parabolic ends) a C¹ group need not conjugate to p_k.
  No single roots, no centraliser elements, no Fourier/period group, no b^x. **Grades:** `prop:two-end-centraliser` (i) CLASSICAL
  (Kopell–Szekeres; group form = K–Z Cor 20); (ii)–(iii) **NEW · lit. checked** (K–Z, Eynard-Bontemps–Navas §2, Karlin–McGregor).
  Consequence written into the book: K–M + K–Z Cor 20 ⇒ for every 1 < b < η, E_b embeds in no C¹ flow of [p,q].
- **Certified 2026-10-31**: c₁ at b = √2 by Arb (`transition_c1_arb.py`): |c₁| = 3.62608777301531e-25, strip |Im s| ≤ ½ certified holomorphic,
  aliasing < 4.2e-42. (iii) of the proposition now rests on this point and analyticity in b, not on Li's preprint. Grades unchanged (NEW).

## 12. Pass 2026-11-07: the truncated exponentials F_n (`~/papers/fn`)
- **Searched** (web, standard): fractional iteration of Taylor partial sums of exp; dynamics/fixed points of partial sums; Tetration
  Forum on truncated polynomials vs Kneser/Böttcher.
- **Trappmann (bo198214), Tetration Forum, 8 June 2011**, "Fractional iteration of x^2+1 at infinity and fractional iteration of exp"
  (showthread.php?pid=5969; page 1 read, page 2 not): proposes exactly the Böttcher-at-∞ half-iterate of Σ_{k≤n} x^k/k! as an
  approach to exp's, and leaves convergence open ("needs to be investigated", "possible to terribly fail"). No numbers for exp.
  **Our answer (NUM): no convergence for n ≤ 1000** (h_n oscillates, −0.058 at n = 57, +0.055 at n = 1000). Grade NEW · lit. checked.
- Szegő 1924 (zeros of s_n(nz) on |ze^{1−z}| = 1), Varga–Carpenter–Lewis ETNA 30 (2008), Ketcheson–Kocsis–Lóczi arXiv:1312.0216:
  zeros/stability regions only, nothing on fixed points or iteration. **Three-curve law for the fixed points**: NEW (heuristic + NUM).
- Nesargi–Roudenko arXiv:2509.24049 (2025): real-axis series for slog/half-exp; not truncations. Background only.
- **Grades:** Kneser-type (complex-end) half-iterates of F_n and h_n → h_∞ at rate ~1/(n+1)!: NEW (NUM). λ_n − n → e/(e+1) for the real
  fixed point of odd F_n: NEW (HEUR + NUM). C¹ uniqueness for odd n: CLASSICAL method (Koenigs + Kuczma/Szekeres), elementary proof in
  the paper. Positivity of even partial sums: CLASSICAL.

## 13. Pass 2026-11-19: since the 10-30 scout pass (critical path and the register)
- **Searched**: web (standard + extended) on Kneser/tetration, half-exp uniqueness, Abel/Fatou/Denjoy–Wolff, base holomorphy, Mather
  invariant, pentation, Lean; the arXiv API sorted by date (tetration, Kneser, Abel equation, half-iterate, fractional iteration,
  superfunction, Denjoy–Wolff, Fatou coordinate, iterative roots, Mather invariant, Koenigs+exponential, super-logarithm); Tetration Forum
  feed; `tetration-graph` commits.
- **Mino, arXiv:2611.08944 (2026-11-06)**, *Centralizers of elliptic univalent self-maps and the embeddability problem in the unit disc*.
  For an elliptic univalent non-automorphic self-map with multiplier 0<|λ|<1: for each branch μ_k = −Log λ + 2πik a local sector
  alternative decides embeddability with spectral value μ_k; the admissible k form ∅, a finite interval of integers, or ℤ. The inverse
  branch g: ℍ→ℍ of any f ∈ 𝒦_DW is such a map (DW point = the end), so this is the semigroup-embedding analogue of **BR** (exponents
  ℓ + 2πik) and bears on **T** (`prop:tkbranch`: Kneser's flow branched at L ⇒ expect the admissible set for g = Log to be ∅). Good
  charts are not semigroup embeddings, so no overlap is claimed yet. **Grade: CITE; read §§ sector alternative before regrading
  `thm:exponent-forced` and `prop:tkbranch`** (possible OVERLAPS for the embedding half).
- Not relevant: Thornton 2611.03895 (tower CDFs on [0,1]); Berezin 2611.23317 (ultralogarithm branches, Lambert-W type); Dağlı et al.
  2611.11641 (Collatz entire extension, Lean); 2611.10018 (integer tetration congruences); Liu, Zenodo 19372608 (Apr 2026, "Operational
  Mathematics": claims existence + uniqueness at every level, conditions not stated in the abstract; no theorem to check).
- Tetration Forum since 10-20: tid 1830 (online calculator), tid 1831 (computability of arrow notation). Nothing for the register.
- `tetration-graph`: no commits since 2026-10-25 (16e3a33); the C1 convexity-certificate watch is unchanged.
- Empty: anything on Kneser's construction, ⋄-type selection, Kneser for all b > η, off-window bases, pentation, half-exp convexity.

## 14. Pass 2026-11-23: the matrix ("intuitive") slog — what is proved

Question: is it known that the Walker–Robbins matrix slog converges, and that its limit is Kneser's? (`MATRIX-SLOG.md`)

**Sources read:**
- **Trappmann, "The Intuitive Logarithm", arXiv:1008.1409** (2010, v2 2011; preprint).
  - Defines the intuitive Abel function by truncated `N×N` systems at a non-fixed point.
  - Proves convergence only for `f(x) = bx`, `0 < b < 1`: there is a closed form via row operations, since the truncated system becomes triangular because `Poly_N` is invariant under affine maps. The limit is `log_b` (the regular Abel function).
  - States: "for `f(x) = eˣ`" convergence "seems out of reach" with these techniques. Numerically the coefficients do not converge uniformly but have a pointwise limit.
  - Open questions listed: for which `f` the intuitive Abel series exists, and its relation to regular iteration.
  - (One step in his uniform bound, `|R_j^(n)| = |R_n^(j)|`, is asserted, not checked; not verified here.)
- **Nesargi–Roudenko, arXiv:2509.24049** (2025). A different local Taylor system at `z = 1` with a `(log b)^{-k}` diagonal. No convergence theorem, no rate, no quantitative Kneser comparison.
- **Tetration Forum** (search snippets only; threads tid=358, 1203, 1292 not read in full):
  - "Kneser's solution would be equivalent to the intuitive slog, as there is a uniqueness condition": informal.
  - A 2009-era plan to prove that a matrix slog converges to Kneser's: no completed proof found.
  - A different slog matching Kneser to about 27 digits.

**Grade:** convergence for `exp` is **open in the literature read**. So the record's Thm A (selection by coefficient growth, `c < κ = 3.447`), Thm B (bound (B) ⇒ convergence), the one-mode error law `c_N ~ C N^{1−β̄}`, and the Möbius universality (`rate = π/θ − 1`) are graded **NEW (provisional)**. Regrade after reading forum threads 358, 1203 and 1292 in full.

**Note on Trappmann's case.** For `bx`, the modes `x^{2πim/ln b}` have purely imaginary exponents. Their coefficient growth matches `log`'s (`k^{−1}`), so Thm A's growth selection does not apply there, yet the method still converges to `log_b`. So in that case the method's selection goes beyond coefficient growth; for `exp` and the Möbius rotation it is the growth gap `κ > 0`.

## 15. Pass 2026-11-30: `newIdeasLiterature.md` (outside AI research map) and a sweep since §13

**Searched.** arXiv API sorted by date, from 2026-10-15, on 25 queries (tetration, Kneser, Abel equation/function, half-iterate,
fractional iteration, superfunction, Denjoy–Wolff, Fatou coordinate, iterative root, Mather invariant, Koenigs, Schröder, horn map,
semigroups of holomorphic functions, continuous iteration, super-logarithm, iteration group, functional square root, parabolic
implosion, Écalle–Voronin, holomorphic model, commuting/permutable entire functions, centraliser + univalent, embeddability). Also
the Tetration Forum RSS, GitHub (`tetration-graph`, `vaca22/kneser`, repo search), Zenodo, and the web. Nothing closes S1–S4, BR or B5.

### 15.1 Triage of the outside note (`~/papers/newIdeasLiterature.md`, untracked)
- **Already in the record (ignored).** §§1–3, the mechanism "periodic difference → Fourier/Laurent → ends kill modes →
  Liouville/univalence": the orbit space (Abel), TK uniqueness (formal), U_abs/fundamental arc, two-ends paper. Cylinder
  compactification = the orbit space. Simultaneous Abel equations = `jarczykloskotzdun1994`. Écalle–Voronin and the horn map =
  `ecalle1981`, `voronin1981`, Li's preprint (§4). Resurgence = R9 (owned elsewhere). Arosio–Bracci = §11, not useful.
  Szekeres, Kneser, Koenigs, TK = cited. Projects A, B, D, F of its §7 are the record's own programme. Project E = matrix-slog Thm A.
- **Unverified, ignored.** Bogdanov 2024 (Teichmüller), Bergweiler–Rempe 2025 (escaping sets): no tie to any register row.
  "Discrete iteration and continuous semigroups (2025), personal.us.es": not located. Teichmüller and Paley–Wiener are not used.
- **Gap the note does point to.** Holomorphic semigroup and centraliser theory on the disc: Berkson–Porta 1978, Cowen 1981/1984,
  and Contreras–Díaz-Madrigal–Gumenyuk (CDMG) were not cited anywhere in the record. Verified on arXiv:
  - CDMG, *Centralizers of non-elliptic univalent self-maps and the embeddability problem in the unit disc*, arXiv:2311.04134.
  - CDMG, *Simultaneous linearization and centralizers of parabolic self-maps I: zero hyperbolic step*, arXiv:2508.02809,
    Anal. Math. Phys. 15 (2025) 137.
  - CDMG, *… II: positive hyperbolic step*, arXiv:2607.19527.
  - CDMG, *On generalized embeddability of a non-elliptic self-map*, arXiv:2610.19225. If the identity is not isolated in the
    centraliser of a non-elliptic φ, then φ is univalent and the centraliser contains a continuous semigroup.
  - Mino, arXiv:2611.08944 (§13), **now read** (§§2–3): univalent centraliser Z(φ) ≅ B* = {a : aΩ ⊂ Ω}, Ω the Koenigs domain
    (Thm 3.2). The identity is non-isolated iff Z(φ) contains a continuous semigroup (Thm 3.4). Branch μ_k is admissible iff
    e^{−tμ_k}Ω ⊂ Ω for all t ≥ 0, with a sector alternative (Thm 3.5). The admissible set K is ∅, an interval or ℤ (Thm 3.6).
    Criterion: Ω is μ-spirallike iff Re[(z−τ)(1−τ̄z)h′/(μh)] ≥ 0 (Thm D).

### 15.2 Test: is the inverse branch in a continuous semigroup of ℍ? (`plan/centraliser_semigroup_check.py`)
Every continuous semigroup commuting with g has generator −v·h/h′ (Mino Thm 3.2 elliptic; CDMG models non-elliptic). Its
boundary values need Im ≥ 0 on ℝ. With R = h/h′ one has R(z) = z(ln b)R(g z). So the condition reduces to arg(vR) ∈ [0, π] on the
line Im z = π/ln b.
- **b = e, g = Log, elliptic, DW point L, λ = 1/L.** arg R on Im z = π covers 1.75π > π. Witness: 0 lies strictly inside the triangle of
  R(−10+iπ), R(0.5+iπ), R(100+iπ). So **no continuous semigroup lies in Z(Log)**. The identity is isolated (Mino Thm 3.4), and
  **K_Log = ∅**: no branch of regular iteration at L is a semigroup of self-maps of ℍ (NUM; three point values, Arb owed).
  This confirms the expectation stated at §13 for T / `prop:tkbranch` from the other side. It says nothing about good charts,
  which are not semigroup embeddings, so `thm:exponent-forced` and `prop:tkbranch` **keep their grades** (no OVERLAPS).
- **1 < b < η, g = log_b, hyperbolic, DW point q** (b = 1.3, √2, 1.44). arg R covers 1.39π. So **no continuous semigroup** lies in
  the centraliser in Hol(ℍ). In particular q's regular iteration (rule (α)) is not a semigroup of ℍ, so holomorphic-semigroup
  theory gives **no complex selection for R8**. This is the ℍ counterpart of the C¹ result (K–M + K–Z: E_b is in no C¹ flow of [p,q]).
- A sampled range x ∈ [−10, 15] wrongly admitted directions near v = 1. The reduction to the line is needed because R(x) = x(ln b)R(g x).
- Grade: NEW (NUM), provisional; Mino's and CDMG's examples do not include Log or log_b. Certify the Log witness with Arb before
  citing. Placement: a remark after `prop:tkbranch` (parity.tex), citing Mino and CDMG 2610.19225. Bib keys owed: `mino2026`,
  `cdmg2023`, `cdmg2025`, `cdmg2026a`, `cdmg2026b`, `berksonporta1978`, `cowen1981`.

### 15.3 New outside claims (since §13)
- **Seo, Kang (SNU), Zenodo 10.5281/zenodo.23590891 (2026-10-30)**: code and logs only; the two manuscripts are not public.
  - Paper 2, *Exponential convexity of the derivative singles out Kneser's tetration*. Thm 1.2(a), certified (Arb Newton–Kantorovich
    radius 1.6e−13 around a 2400-mode solution): κ′ is a bilateral Laplace transform of a positive density φ on (−2, ∞), with
    φ(0) = Im L/π. This is the b > η analogue of the Reshetnikov CM theorem below η (`lab/reshetnikov.pdf`), and a **competing
    real-variable characterisation** that bears on S3 and on Hilberdink 2023 (no Abel function of exp has F′ CM).
  - Sect. 7 counterexamples, relevant to the hypotheses of S2 and TK. Cor 7.2: monotone solutions G_c ≠ κ, real on (−2, ∞), G′ > 0,
    holomorphic on the cut plane, with one negative mode u₋₁/w. Thm 7.5, built on Newman 1976: G(x+iy) → L for every real x but not
    uniformly. So **pointwise convergence to L does not give TK uniqueness**. Check that no record statement uses (T3) pointwise.
  - Paper 1, *Where a Bohr–Mollerup theorem exists for tetration and the higher hyperoperations*. Below η the slog-convexity threshold
    is ε* = |ln s|/(2π√(4π²+ln²s)) (Kuczma's principal solution). It also gives **b₄\* = 1.6353244967** and **b₅\* = 1.7373559**:
    more digits for *Bases* Rem `prior` (B2: a₄ ≈ 1.6353, 1.738).
  - **Grade: CITE (S3, Reshetnikov, B2)**, and read both manuscripts when they appear. If paper 2's uniqueness direction holds, S3's
    "only rule" must be stated against it (a different kind of rule: global positivity, not an end).
- **`tetration-graph` 2026-11-23** (AI-assisted, author-checked in part):
  - (i) `hindernis_2026_11/spiral-contour-obstruction.md`. A harmonic-measure obstruction at a spiral corner of opening Θ, with
    corner exponent p = π(1+T²)/Θ. A far-field exponential bound (FA) and a bounded corner profile cannot both hold once
    Θ > Θ\* = 160.97°. They replace (FA) by the polynomial bound (A-pol). This is for their polynomial half-iterates
    p_N∘p_N = eˣ (mod x^{N+1}) → Kneser, with rank-one bordering ΔK_n = δ_nΛ_n/ℓ_nn, corner scale ρn^{−Re a},
    a = 1 + iL/(4π), and Andrievskii–Pritsker–Varga for the rate.
    **Same architecture as MATRIX-SLOG** (bordering identity, layer at L, Route 2 "harmonic measure"). The record's layer
    |ξ_N| = N^{−(1−Im L/2π)} and their N^{−(1−Im L/4π)} are the m = 1 and m = 2 cases of one law, N^{−(1−Im L/(2πm))}
    (half-iterate ⇒ multiplier √L). Lesson for (B)/(RG): do not plan on exponential far-field decay; a polynomial bound is what
    the obstruction allows. **Grade: CITE; priority watch** on the matrix/polynomial convergence theorems (theirs is conditional too).
  - (ii) `basiswechsel_phase_2026_11/kneser-base-change-phase.pdf` (11 pp). For b ≠ d > η, the base-change phase
    slog_b∘sexp_d − id is real-analytic nowhere. Its Fourier damping has exact liminf π² on the scale k·r_d(k), so it is Gevrey of
    every order s > 1. The proof uses real Abel coordinates and the two-constants theorem. Bears on *Bases* B2 (the base-change
    family is C^∞, not analytic) and on Framework `prop:infinity` (the +∞ conjugacy carries no analytic selection). **CITE**.
- **Li (`vaca22/kneser`), 2026-10-20**: a gap in Paulsen 2019 Prop. 1. Its first line uses a multivalued ψ₁, so the shift identity
  holds only up to 2πim/log s₁. Li imposes the degree-one end form explicitly; this matches KoenigsEndDegreeOne / the end
  label in our class. Li also cites **Paulsen, *Analyzing the function z↑↑a for fractional a*, Adv. Comput. Math. 52 (2026) 25**,
  doi:10.1007/s10444-026-10300-z. Not in `refs.bib`. Paywalled, not read. Per Li it has Prop. 1 (κ_b → the regular
  superexponential as b → η off (−∞, η]) and jump data G(b⁺) − G(b⁻) below η. By Li's rescaling these are O(Λ), with
  Λ = exp(4π²/log λ). Bears on B5/X7 (analyticity in b) and R8 (the non-real continuation). **CITE; read owed** (needs access).
- arXiv since §13: nothing else. Kourou–Zarvalis 2611.09686 (divergence rates of semigroup orbits) and Rawat–Sarkar 2610.25815
  (Denjoy–Wolff domains) are background only. Forum since §13: tid 1830/1831 only.

## 16. Pass 2026-12-05: the ten problems of `remaining/remaining.tex`, one by one

**Searched.** arXiv API sorted by date (28 queries: tetration, Kneser, Abel equation, half-iterate, fractional iteration,
superfunction, iterative root, functional square root, Fatou coordinate, horn map, Denjoy–Wolff, pentation, hyperoperation,
half-exponential, transexponential, Koenigs+semigroup, embeddability, Schröder, parabolic implosion, resurgence+iteration,
super-logarithm, Carleman matrix, partial sums of exp, entire+fixed points, iteration semigroup, continuous iteration, Mather
invariant, Écalle–Voronin); web (standard + extended) per problem; Tetration Forum feed; GitHub (tracked repos + repo search
pushed after 11-20); Zenodo (tetration, newest; Justus and Seo records). Read in full: forum tid 1834, 1824, 358, 1203, 1292.
**Nothing closes a register problem.** arXiv since §15: only one relevant item (Wen Si, below).

**P1 (Kneser's rule for the class).** No general existence theorem for Kneser-type charts of exp-like maps anywhere.
- Forum tid 1834 (tommy1729, 2026-12-03): conjectures that the "2sinh-type" method with `f = b^z − b^{k(b)z}`,
  `k(b) = 1/2 + (1/12)·asinh(e/2)/asinh(b/2) + (1/60)·sqrt[(asinh(e/2) − asinh(η/2))/(asinh(b/2) − asinh(η/2))]` (`k(e) = 3/5`), gives
  Kneser's tetration for every b > η. Numerics only; no reply supports it (RaeesHarris's reply is about a different method, which he
  says is not Kneser). These maps have the real fixed point 0, so they are outside the P1 class. **Not relevant.**

**P2 (below η).** Nothing new on Kneser's chart through the merger at η (vaca22/kneser: no commits since 11-20; Paulsen 2026 Adv.
Comput. Math. 52:25 still unread; its data repo `wpaulsen1/tetration` was last pushed 2024).
- **Wen Si, arXiv:2612.03119 (2026-12-02)**, *A Centralizer Dichotomy for the Arnold Family*. For `x ↦ x + a + b sin 2πx`,
  `0 < b < 1/2π`, the global real-analytic centraliser is the integer iterates unless the map is irrational and analytically linearisable.
  The **hyperbolic rational case** (attracting + repelling periodic orbits) is the circle analogue of `b^x`, 1 < b < η: there it
  excludes every iterative root. The parabolic case is Avila–Cheraghi–Eliad (AIHPC 39, 2022, arXiv:2003.13336; Écalle cylinders and
  horn maps). Methods: synchronised basin linearisers + critical-value spectrum (hyperbolic). **CITE** as the modern analogue of
  Karlin–McGregor (§10) for the two-ends paper and P2. Wen Si's 2610.18667 was already checked (§4.1(c)).
- Justus's five mixed-base preprints (forum tid 1824; Zenodo 21346804, 21361968, 21362207, 21363594, 21363810, all 2026-07-14) are now
  listed. All are above η, conditional on regular-branch hypotheses or on Paulsen's base holomorphy. Paper 5 (base-derivative via a
  Riemann–Hilbert problem) was logged in §10. Nothing about the passage through η. **CITE (B5/X7 context only).**

**P3 (pentation).** Nothing on the complex-fixed-point construction. The published real-fixed-point pentation is
Kouznetsov, *Evaluation of holomorphic Ackermanns*, Appl. Comput. Math. 3(6) (2014) 307–314 (doi:10.11648/j.acm.20140306.14):
regular iteration at L₀ = −1.85035452902718…, numerics. Not in `refs.bib`. **CITE** in the pentation section.
`Superboy234/bignum-plus` (GitHub, 2026-11-30) has `pentate` and Arb bounds only for regular sub-η tetration: not relevant.

**P4 (real rank).** **Correction owed.** Nixon, arXiv:1512.00831 (2015), *The Bounded Analytic Hyper-operators*, claims a closed form
`α↑^s z` **analytic in the rank s** for 1 < α < η, Re s > 1, Re z > 0, with `α↑^t(α↑^{t+1} x) = α↑^{t+1}(x+1)` for real t ≥ 1. The
record cites only the 2021 rewrite `nixon2021bounded` (arXiv:2106.03935), which states integer n only, and `framework.tex:1492`
says "integer-rank". The 2015 construction uses Ramanujan's master theorem (fractional calculus). That is a Carlson-type
uniqueness principle in the rank variable: the very thing P4's "key" asks for, available only where the integer-rank operations
are bounded (α < η). **Read 1512.00831 §§ on s** and check why the rewrite dropped the real-rank claim. Until then, the
framework sentence should say "integer-rank (2021); a real-rank claim in the 2015 version (arXiv:1512.00831), unchecked".
Rubtsov–Romerio (zeration, rank 3/2) and Crespo 2016 (Math. Probl. Eng., rank-3/2 interpolation by Vandermonde fit) have no
uniqueness. Background only.

**P5, P6.** Nothing found (no source maps the sheets of tetration's Riemann surface).

**P7 (matrix slog).** The read owed in §14 is done: forum tid 358 (2009), 1203 (2019–21) and 1292 (2021) **contain no proof** of
convergence or of the identification with Kneser.
- jaydfox (01/2019): the first coefficient of the *accelerated* Abel-matrix slog has error ≈ n^{−7} (fit, n ≤ 1024). Without the
  θ-fit the agreement with Kneser is 25–27 digits. Sheldon's 10^{−126}–10^{−153} figures need a fitted 1-cyclic θ with ~92 free terms, so
  they do not show the limit is Kneser. Jay also says the singularity at L has the form `(z−L)^{2πi/L}`.
- Walker (quoted in 1292): "These differences cannot be explained without at least a proof of convergence of the matrix method."
- Sheldon (02/2021) announced "a rigorous proof that one of my pari-gp matrix based slog programs converges to Kneser's
  conformal mapping". It was not found on the forum, arXiv or the web.
- **Grade: Thm A, Thm B, the one-mode law and Möbius universality stay NEW (provisional → NEW · lit. checked for the forum).**
  The empirical n^{−7} is for the accelerated variant; compare it with the record's `c_N ~ C N^{1−β̄}` before quoting either.

**P8 (critical bases).** `atenisoc/tetration-e-constants` (GitHub, 2026-11-27): the base `e_n` with `F_n′(0) = 1` at each rung,
e₂ = 2.3468900308 (two methods, ~9–11 digits), e₃ ≈ 2.225 and e₄ ≈ 2.165 (2–3 digits), conjecture e_n ↓ 2. A different normalisation from
the tangency bases η_n, with the same "→ 2" heuristic (every rung passes through F(1)=2, F(2)=4 at b=2). **CITE (weak, NUM)** next to TPID 10.

**P9.** Nothing beyond §12.

**P10 (speculative).**
- (a) **Lead, unchecked.** For an increasing real entire f with **no** fixed point whose inverse branch g maps ℍ into ℍ, g is a
  *non-elliptic univalent* self-map of ℍ. Cowen (Trans. AMS 265, 1981) gives a model σ∘g = Φ∘σ of one of three types (hyperbolic /
  simply parabolic / doubly parabolic), with σ univalent. Arosio–Bracci (arXiv:1401.6873; Arosio 1504.02259) show this canonical
  model is **essentially unique, and every semi-model factors through it**. So an Abel function of g with this universal property
  is unique up to the model's symmetries (a real constant). This is a *candidate natural selection with no fixed point*, and the
  Denjoy–Wolff point on ∂ℍ plus the Cowen type replace the end. Fractional iterates of g inside Hol(ℍ) exist iff g embeds in a
  continuous semigroup: CDMG arXiv:2311.04134 (dichotomies), 2610.19225 (non-isolated identity ⇒ embeds). **Open point:** whether σ extends
  real-analytically across ℝ. For exp-like f, ℝ lies in the Julia set (cf. Thm (H)), so this is the same boundary issue the gluing
  handles for Kneser. If it does extend, the expected answer "no" in `open-problems-formal.tex` P10 must be weakened. Worth one
  test (e.g. f = z + e^z, or a real map with a univalent Baker domain).
- (b) Resurgence: Dudko–Sauzin (CRAS 352 (2014) 255, arXiv:1307.8093; arXiv:1307.8095) prove that the Fatou coordinates of a simple
  parabolic germ are 2πiℤ-resurgent. That is the model statement for a "Borel-sum" description, but only for parabolic germs.
  Nothing found for exp or its half-iterate. Background (R9).

**Not new / ignored:** Seo's two manuscripts are still not public (Zenodo 23590891, v4: code only). tetration-graph: no commits
since 11-23. Forum tid 1830–1833: nothing. GitHub tetration repos pushed since 11-20 (claude-tetration, tet-line, TRD_Tetration,
MongLong0214/Tetration): computation or visualisation only.

**Actions:** bib keys `wensi2026arnold`, `ace2022`, `kouznetsov2014ackermann`, `nixon2015bounded`, `cowen1981` (owed since §15),
`arosiobracci2014`, `dudkosauzin2014`. ~~Fix `framework.tex:1492` after reading 1512.00831~~ (read 12-05, §16.3: withdrawn; no correction owed). Test the P10(a) lead (done, §16.1).

### 16.1 Test of the P10(a) lead (`plan/fixedpointfree_check.py`, 2026-12-05)
**Class remark (by hand).** Let f be increasing on ℝ with f′ > 0, have no fixed point, and have an inverse branch g mapping ℍ into ℍ
(the problem-1 class). If f(ℝ) = ℝ, Schwarz reflection makes g an entire univalent function, so g is affine and **f is a translation**. So
a fixed-point-free member of the class has f(ℝ) = (a, ∞). The natural fixed-point-free exp-type maps (z + eᶻ, z + 1 + eᶻ) have f(ℝ) = ℝ.
They are **not in the class** (for z + eᶻ: critical value f(iπ) = −1 + iπ ∈ ℍ, a branch point of g). So §16's Cowen/Arosio–Bracci route
does not apply to them, and they do not need it.

**z + eᶻ has a fixed point at infinity.** With v = eᶻ, f becomes G(v) = v eᵛ = v + v² + v³/2 + …, which has a parabolic fixed point at
v = 0 (z = −∞). The real line z ∈ ℝ is G's repelling axis v > 0. The test computes the regular iteration there: the repelling Fatou
coordinate α(v) = lim [Φ_N(Wⁿv) + n], with W = Lambert W and Φ_N = −1/v + ½ log v + Σ c_k v^k (exact rationals: −1/6, 1/16,
−19/540, 1/48, −41/4200, …; log G = log v + v makes the recursion exact). Results (mpmath, 60 digits):
- α(1) = −1.125981776574495578385255878980 (independent of the stopping point 0.01/0.004/0.002 and of N = 16/24, to 30 digits).
- The canonical half-iterate of z + eᶻ on ℝ: h(−8) = −7.99983228275, h(−1) = −0.830421185899, **h(0) = 0.414377348186394627**,
  h(1) = 1.92780545669, h(3) = 6.45343558724, h′(0) = 1.35381675063. |h(h(x)) − f(x)| ≤ 4·10⁻⁵² for x ∈ [−20, 3]. Real-analytic on all of ℝ
  (backward orbits along ℝ, f′ = 1 + eˣ > 0).
- Szekeres field X = 1/α′: X/v² = 0.99016, 0.99504, 0.99751 at v = 0.02, 0.01, 0.005, and X′ ≈ 2v, so X is C¹ at the end with X′(0) = 0.
  For the dressed Abel function α + ε sin 2πα (ε = 0.01), X̃′ oscillates with spread 0.765 at v ≈ 0.01 and **0.761 at v ≈ 0.001**
  (≈ 8π²ε). It does not converge, so X̃ is not C¹ at the end.
- c_k: (|c_k|/(k−1)!)^{1/k} = 0.164, 0.166 at k = 20, 24 (→ 1/2π = 0.159 expected): Gevrey-1, consistent with Borel singularities on 2πiℤ.

**Verdict.**
- (i) For z + eᶻ the answer to P10(a) is **yes, and classical**. Szekeres (Acta Math. 100, 1958) and Kopell (1970) give, for W = G⁻¹ on
  [0, ∞), a unique C¹ vector field whose time-1 map is W, and its flow is the whole C¹ centraliser (Sergeraert 1977; Yoccoz,
  Astérisque 231, 1995; Navas, *Groups of circle diffeomorphisms*, §4.1). So **exactly one** fractional-iteration group of f
  extends C¹ to the end z = −∞ in the chart eᶻ, and the test computes it. **Grade: CLASSICAL** (the numbers are NUM). The mechanism
  is the record's "the end is the Denjoy–Wolff point of the inverse branch": here that point is the boundary point −∞, parabolic.
- (ii) Bearing on P10(b): for this map the canonical iterate is the Écalle resummation of a divergent (Gevrey-1) formal Fatou
  series (Écalle; Dudko–Sauzin 2014). The "Borel sum" picture asked for κ holds classically for z + eᶻ.
- (iii) What stays open, sharpened. P10(a) is open only for maps with **no finite fixed point and no parabolic or translation-like
  end**. Inside the problem-1 class that forces f(ℝ) = (a, ∞), with f(x) − x not tending to 0 at +∞. Only there is the Cowen/Arosio–Bracci
  model of g the remaining candidate, and whether it extends across ℝ is still untested. Whether such a member exists with
  explicit formulas is itself not settled: z + e^{−γ}e^{A(z)}, with A(z) = ∫₀^z (1−eˢ)/s ds, has f(ℝ) = (0, ∞) and no fixed point, but it is
  parabolic at +∞ (f(x) − x ≈ exp(−eˣ/x)), and its class membership is unchecked.
- **Proposed text change (not made):** in `open-problems-formal.tex` P10, replace "The expected answer is no" with: "If an end of the
  real line is a parabolic or translation-like fixed point in a natural chart (as for z + eᶻ = v eᵛ at v = 0), regular iteration
  there is canonical (Szekeres–Kopell: a unique C¹ flow). The question is open only for maps with no such end." Same change in
  `remaining.tex` row 10.

### 16.2 Nesargi–Roudenko, arXiv:2509.24049 (v1 only, 2025-09-28): full read for P1/P9/P10 (2026-12-05)
Earlier passes: §3 (checked, not useful), §7 (re-read for the end exponent), §12, §14. This read covers the parts they skipped
(other functions; claimed numbers). Source: the arXiv HTML (the PDF text did not extract). Figures not inspected.
- **No theorem, lemma or proof anywhere.** Constructions: super-log series at z = 1 (= §14), the sin root at its fixed point 0
  (Chen–Scheinerman 2022 is cited for it), and loss minimisation for g∘g = f (ICA, additive correction, a genetic algorithm over
  Fourier/Taylor/spline ansätze) for sin, 1 + x² and eˣ. Residuals are reported only as integrated losses, with inconsistent figures (10⁻¹², 10⁻⁷, "within 10⁻¹",
  "within 10⁴").
- **Not treated:** maps without fixed points, sums of exponentials, Taylor polynomials of eˣ, Koenigs/Kneser charts. So nothing for
  P1, P9 or P10.
- The abstract claims a Kneser comparison. The body has none (§8.5 calls the method "a low-cost, real-axis approximation").
  §7.6 calls the half-iterate "the unique analytic function" with no proof.
- **Wrong value:** §7.6 gives exp^{[1/2]}(1) ≈ 1.291285997 as Kneser's. The functional equation forces κ(1) = e^{κ(0)}; with the
  certified κ(0) = 0.4985632879, κ(1) = 1.6463542338 (`hexp/tables.tex`). Their number would need κ(0) ≈ 0.2556.
- Other slips: §5's boxed general formula drops the 1/x exponent of its own example, and §9's second-derivative identity drops a
  chain-rule term (rin″(0) = 0 still holds).
- **Grade unchanged: background only.** Its references add nothing outside the record except Chen–Scheinerman (Amer. Math.
  Monthly 129 (2022) 816–830, sin root) and Curtright–Jin–Zachos (J. Phys. A 2011). Neither touches a register problem.

### 16.3 Nixon, arXiv:1512.00831v1 (2015-12-01), *The Bounded Analytic Hyper-operators*: full read for P4 (2026-12-05)
- **Withdrawn.** v2 (2016-04-06) is a withdrawal notice: "The method of proof is improperly worded, the result is being reproved
  in a slightly more aesthetic manner". The 2021 rewrite (arXiv:2106.03935, `nixon2021bounded`) proves integer rank n only and
  never mentions real rank. So the real-rank claim was withdrawn by its author and has not been reproved since.
- **What v1 claims (Thm 4.1).** For 1 < α < η: α↑^s z holomorphic for Re s > 1, Re z > 0; real and increasing for real t ≥ 1,
  x > 0; α↑^t 1 = α; α↑^t(α↑^{t+1}x) = α↑^{t+1}(x+1). The construction is a double Mellin/Ramanujan interpolation of
  (n, k) ↦ α↑^{n+2}(k+1): Γ-normalised fractional derivatives of ϑ(w₁,w₂) = Σ α↑^{n+1}(k+1) w₁ⁿw₂ᵏ/(n!k!).
- **The principle is sound.** Two holomorphic functions on Re s > 0 that are bounded (more generally, of type < π on the
  imaginary direction), and that agree at the integers, are equal (Carlson). So *if* the interpolation exists and is
  bounded in Re s > 0, it is the unique such interpolation in the rank. The recursion then follows by Carlson in s, once
  the composition is defined. This is a genuine uniqueness principle in the rank variable, the thing P4's "key" asks for.
  It is available only for α < η, where α↑ⁿ x → α as n → ∞ (Lemma 4.1: the fixed points ωₙ decrease to α). For base e the
  sequence is unbounded and the method has nothing to interpolate.
- **Where the proof fails as written.**
  (1) Joint boundedness |α↑^{s+1}z| < M on Re s, Re z > 0, which carries both Carlson steps and Lemma 4.2, is asserted with
  "We will not write this proof".
  (2) Section 3 shows differintegrability in n only through the integer-rank induction. Decay of ϑ(−w) along the negative
  axis needs n ↦ α↑ⁿ(k+1) − α to be the restriction of a Carlson-class function, which is the claim itself.
  (3) Lemma 4.2's uniformity in all Re s > 0 ("a trivial matter to figure R_m → 0") is pointwise in s, not uniform.
  (4) The injectivity in Thm 4.1 passes through an unproved periodicity of α↑^{t+m+1} in z.
  These match the author's own withdrawal reason.
- **Verdict for P4.** Nothing proved. P4 stays open, and the base-e question (the half-rank value at 2 in (e², eᵉ)) is untouched.
  For 1 < α < η the record has a precise open sub-question: does n ↦ α↑ⁿ x admit a bounded holomorphic interpolation on
  Re s > 0, at every fixed x > 0, and does it satisfy the rank recursion? If yes, Carlson makes it canonical. A numerical test
  needs α↑ⁿ at non-integer heights for n up to about 10 (recursive regular iteration at each ωₙ), and is not cheap.
- **Record.** `framework.tex` is frozen, and its live copy, `book/monograph/chapters/programme.tex:152`, says "integer-rank",
  which is correct. **No correction is owed**; the §16 action is withdrawn. An optional clause for the live text: "(a real-rank
  extension, claimed in arXiv:1512.00831, was withdrawn by the author)". If it is added, the bib key is `nixon2015bounded`. Grade:
  CITE as a withdrawn claim and a candidate principle, not as a result.

### 16.4 Out of scope: the invariant subspace problem on ℓ² (Claude/Anthropic, 2026-12-02)
- Source: `github.com/anthropics/formal-math/isp-hilbert-spaces`, which holds `paper.tex`/`paper.pdf` (5 pp.), *A counterexample
  to the invariant subspace problem on ℓ²*, by Claude (Anthropic), with a Lean 4 development (Lean 4.34.1, Mathlib d13f23b7).
  `Statement.lean` (imports Mathlib only) states `OnL2`, `ISP` and the existential form; `Solution.lean` proves `¬ ISP`.
  `DEVIATIONS.md` lists where the Lean route differs from the paper. The main differences: T is the strong limit of T_nP_n,
  not the norm limit of T̂_n; Â is not built; the Limit step has 2δ_N in place of δ_N. Not on arXiv. As of 12-05 it has no
  public referee report. (A press item cited "arXiv 2612.00458". That number is an unrelated paper.)
- **Construction.** Blocks are nilpotent operators with a cyclic vector, starting from K₀ = ℂ, T₀ = 0. K_{n+1} = K_n^D, with
  T_{n+1} = t ⊗ 1 + εR, a small perturbation that couples D copies through y = (u_j t v_j + τ v_{j−1}). The multipliers u_j
  (Lemma 3.1) make y^D = 0 and S^d = εy. Two properties are kept at each step. *Reach*: some A ∈ I₁(S) = (S²ℂ[S])₁ has
  Re⟨Av, w⟩ ≥ μ for v heavy in slot 0 and w heavy in slot D−1. *Split*: polynomials in S approximate A₋ ⊕ 0 ⊕ … ⊕ 0 ⊕ A₊
  to within 24Lτ. Then T = lim T̂_n. Given ξ ∈ M and ζ ⊥ M, the proof averages Reach over the 2^{N−n} sign paths (Fibers),
  realises the average as a polynomial in T_N (Splitting), and gets Re⟨q(T)ξ, ζ⟩ ≥ μ/4 − δ_N > 0 (Limit).
- **Checked here by hand (2026-12-05), line by line:** Lemma 3.1 (binomial series and root bound); Lemma 3.2: y^D = 0 by the
  flag F_i, the basis g_ij, S^d = εy, Reach via (B) and Q − d² ≥ d² + d, all Split constants; the construction's (2)–(4); and
  Fibers (Chebyshev, 7/8 − √2/4 > ½), Splitting and Limit. No gap found. The Lean was not built here. Building it needs a
  Mathlib v4.34.1 checkout of several GB, and the disk budget is tight.
- **Bearing on the programme: none.** No register problem involves invariant subspaces. Two side notes. Nixon's 2021 rewrite
  ends by suggesting iteration of Hilbert-space operators through the same fractional calculus, which is unrelated. And the
  release format (a minimal `Statement.lean` that imports only Mathlib, a proofs folder, `DEVIATIONS.md` giving the paper ↔ Lean
  differences item by item, and an axiom print) is a good template for publishing the Selection Theorem's Lean
  (`ocac_base`, `AxiomAudit`).

### 17. Real-rank no-go / counterexample pass for `existence/existence.tex` (2026-12-11)
Web + arXiv API (`hyperoperation(s)`, `"fractional rank"`, `pentation`, `superfunction`, since 2025-06: nothing on real rank) + Tetration Forum.
**No proved no-go theorem or counterexample about real/continuous rank was found anywhere.** Everything below is background or priority.
- **Trappmann (bo198214), forum tid 157, 2008-05-02**, "non-natural operation ranks": real rank = non-integer iterate of the operator
  E(f)(t) = f^{∘t}(1). Priority for the rank-operator formulation (record's 𝒮). No existence, no obstruction ("unclear how to express such operators").
- **Nixon (JmsNxn), tid 708, 2011**, "meta-superfunctions": laws F^m{F^n f} = F^{m+n} f asserted; tommy1729 shows the "diamond law" inconsistent
  (conceded); non-uniqueness via x + θ(x) asserted. No proof.
- **MphLee, "Introduction to the non-integer ranks problem", forum attachment aid=1536, 2015-01-06**: S_β superfunction map, Conjecture 1
  S^{∘σ}[H_{b,2}] = H_{b,2+σ} (semiflow from rank 2, consistent with Thm norankflow), Question 1 = uniqueness of real iterates of S ("unknown").
  = record's Problem `prob:canonical`. CITE.
- **tommy1729, tid 520, 2010-09-25**: a[r]b = exp^{[r]}(exp^{[-r]}a + exp^{[-r]}b) — the commutative real-rank family of h15/g22 (construction idea,
  no proof, iterate of exp unspecified). MphLee 2014: base-independence only at r = 0, 1 (plots); post #10 "proof" garbled. CITE as prior for
  `thm:commutative`.
- **Nixon, tid 1386, 2022**, "holomorphic semi operators": x<s>ω = exp^{∘(s+θ)}(log^{∘(s+θ)}x + ω), θ 1-periodic; holomorphy for |s−1| < δ(y),
  bases with attracting/neutral fixed point (b < η), via IFT (non-degeneracy unchecked) — asserted. MphLee: semi-operators "ramify" across bases
  for ranks ≠ 0, 1 (asserted). Only pages 1 (of 8) read.
- **tid 1234 (2019–22), tid 1654 "What are ranks?" (2022–24)**: opinions only ("extremely difficult", "no nice property"); bo198214 2022:
  "Maybe there is no obstacle, it is more about how to define this smoothness". Page 3 of tid 1654 not read.
- **Tony Ip (Nottingham), slides "Between Addition, Multiplication and Beyond: Hyperoperations of Non-integral Ranks", PDF 2026-06-15**
  (r-libre.teluq.ca/4152): wishes H_r(2,2) = 4, neutral element ε_r, mean relation H_{r+1}(m_r(a,b),2) = H_r(a,b); H_{3/2}(a,b) =
  (√a + √b − √ε)², ε = (2√2−2)² ≈ 0.6863 (power mean µ_{1/2}); H_{5/2} by recursion. No theorem. Note: H_r(2,2) = 4 is automatic in Goodstein
  ladders at base 2 (existence Cor `cor:forced`(i)) but false in the Kneser–Bennett family (g22: = 4 only at 1, 2). Background.
- **Heiber arXiv:2611.27510 (2026-11-20)**: integer levels m ∈ ℤ of f^{(−m)}(f^{(m)}x + f^{(m)}y), f = (1/a) ln; no real rank, no Kneser. Not relevant.
Grades: the six no-go items N1–N6 of `existence.tex` have no prior statement found (record's own); the constructions of Part I are not claimed new.
- **Same day, E3:** `existence.tex` Thm `thm:smooth` (C^∞ ladder in (z,x) for every a > 2: regular-iteration strip [2,3], gluing piece
  (1−ψ)a^u + ψ H_{w−1}(a^{u−1}), flat clock). No prior construction of a ladder smooth in rank was found in the sources of this section.
  Grade: no prior found (forum claims of holomorphy in rank are for b < η, unproved).
- **Same day, base 2:** `existence.tex` Thm `thm:smooth2` extends the C^∞ ladder to a = 2 (slow linear left shape, uniform slope bound;
  no rank order claimed, (L4) holds with equality). Grade: no prior found.

## 18. Pass 2026-12-12: claims check of `newIdeaOperations.md` (outside AI text on "new languages for iteration")
Web (standard + extended): Écalle quote, the cited 2026 "obstruction theorem / minimal Markov extension" preprint, the titles
"Categorical Meta-Operational Mathematics" and "Transcendental Operational Mathematics", abc ↔ dynamics. **Nothing closes or moves a register problem.**
- **Écalle, *WEB Scale*** (imo.universite-paris-saclay.fr/~ecalle/fichiersweb/WEB_Scale.pdf): the quote "seemingly unsurmountable
  indeterminacy inherent in the choice of transfinite exponential iterates" is genuine. It concerns ω-th and higher iterates of exp
  (ultra-/meta-exponential scales), i.e. the choice of a superfunction of exp: the transfinite form of our selection problem (Problem 4,
  `prob:canonical`). Left unresolved there. Not previously cited in the record. **Grade: CITE** (next to `ecalle1981`; bib entry owed).
- **Resurgence "sees and controls" the 10⁻²⁴ gap (Problem 2)**: half true. The gap between the two Koenigs charts of √2ˣ is
  exponentially small as the fixed points merge, the Écalle–Voronin near-parabolic regime, so resurgence is the right language
  (already R9; Dudko–Sauzin §15(b); Halfstep "verdict gap = Mather invariant"; h15 Stokes remark). It describes the ambiguity
  (Stokes constants / horn map) and does not remove it: a nontrivial horn map is the obstruction to a canonical flow. Consistent with
  Problem 2's expected answer "no". No change.
- **"2026 preprint: obstruction theorem for deterministic fractional iteration + unique minimal Markov extension"**: not found
  (two extended searches). Nearest in this log: Liu, Zenodo 19372608 (§13, "no theorem to check"). Classical background: every map embeds
  in the suspension flow (not canonical, so "unique minimal" would need proof); on a finite state space a non-identity deterministic
  matrix is not the time-1 map of a continuous Markov semigroup. Grade: unverifiable, ignored.
- **"Categorical Meta-Operational Mathematics", "Transcendental Operational Mathematics"**: no such records found. Nearest: T. O.
  "Operatiology" philosophy records (PhilArchive OCTACA; Zenodo 20470946). No theorems. Not relevant.
- **Model theory "proves existence and uniqueness of fractional/complex iterates"**: false as stated. Nonstandard iteration counts are
  hyperintegers; f^{[t/ε]} gives a flow only for f infinitesimally near the identity (not exp). No uniqueness from logic.
- **abc "bounds torsion on elliptic curves via dynamics"**: confused. Torsion bounds (Mazur, Merel) are unconditional; the real link is
  abc (abcd for degree 2–4) ⇒ uniform boundedness of preperiodic points of unicritical polynomials (Looper arXiv:1901.04385; Doyle–Hindes
  arXiv:2408.14657). Arithmetic dynamics, not relevant. "Classification of non-abelian groups" does not exist (finite *simple* groups).

## 19. Pass 2026-12-20: Taylor-coefficient asymptotics of κ (`hexp` Thm `coeff-asym`, `plan/phin_asymptotics/darboux.tex`)
Question: is `κₙ ~ 2Re(C L^{−n} n^{−α})`, `α = 2 + 2πi/L`, with its constant, already known? **Yes.**
- **tetration-graph, `kn.satz.halbexp_singularitaet_L`** (files public 2026-10-11, entry 10-12; repository read at 8a479f7). Same local form,
  `f_K = φ(√L·Ψ·e^{Lε(Ψ^γ)})`, exponents `1 + nγ + j`, no logarithms, and
  `a_k = 2Re[D₁ L^{−k} Γ(k−1−γ)/(Γ(−1−γ) k!)](1 + O(1/k))`, envelope `71.57 k^{−6.447}|L|^{−k}`.
  - `D₁ = −0.032003287962207982 − 0.011244050502060257i`. It gives C = 26.3153849163 − 24.2502302932i, inside our certified ball.
  - Further terms `d_n, e_{n,j}` are tabulated; `e_{1,1} = 0.6631957864 + 1.010512463i` is the number behind our `k₁`.
  - Their own status: derivation from Kneser's structure by Flajolet–Odlyzko, constants numerical, checked by a second AI pass, no human reading recorded.
  - This log already had the entry (§4.1(b): "`|a_k| ≲ 71.6 k^{−6.45}|L|^{−k}`"). It was missed on 2026-12-14, when the search of the record used other words.
- **Grade: KNOWN; dashed box (new proof or role).** Our part: proof from stated inputs with remainder `o(|L|^{−n}n^{−8})`, the closed forms
  `e_{1,1} = −(γ/2 − e^{L/2})/(L−1)` and `k₁`, the limit formula for τ, and certified enclosures. No prior statement found for these four.
- **Also theirs, so do not claim:** tet at 0, `c_n = (−1)^{n+1}/(n2ⁿ) + O(ρ^{−n})`, ρ < 3 (`kn.satz.taylor_darboux`, 10-18); slog near L
  (`kn.kor.slog_bei_L`, 10-18); certified `κ₀…κ₆₄₀` and tet to ~1e-168 (`kn.satz.kneser_e_zertifiziert`; proof not checked here).
- **Tetration Forum, tid 544 (Dec 2010).** sheldonison: the half-iterate has a mild singularity at L, with `exp^{1/2}(L) = L`, and notes the period
  `4.4470 + 1.0579i`. Qualitative; no exponent for κ and no coefficients. CITE as background. tid 863, 791, 1738: no coefficient asymptotics.
- Web (six extended queries: half-exponential coefficients, slog coefficients, fractional iterates with singularity analysis, MathOverflow): nothing else.
  General method classical (Darboux; Flajolet–Odlyzko 1990). Not searched: MathSciNet, zbMATH.

## 20. Pass 2026-12-20: whole arXiv categories since 20 November, and the large outside releases

**Why a different method.** arXiv is now past 29,000 papers by the 17th of a month, and the results that matter most here were not on
arXiv. So: all 2,660 papers of math.CV, DS, CA, LO, NA, SP, GM, HO and cs.LO submitted 11-20 to 12-20 were downloaded and filtered locally on
title and abstract (68 hits, read by title; 10 abstracts read). Plus GitHub, Zenodo, the forum feed, and the titles of `openai/math` (756 manuscripts).

### 20.1 Two results that change the record
- **Enes Unal, *Kneser's Tetration from Finite Julia Systems*, Zenodo 10.5281/zenodo.25332789 (2026-12-17, 23 pp; Lean at
  `github.com/enesunal/finite-julia-tetration`). Read in full.**
  - *System* (Paulsen 2016, p. 87): `deg p_n ≤ n`, `p_n(0) = 1`, `e^{−z}p_n(e^z) − p_n(z) = O(zⁿ)`. This truncates the equation of `1/slog′`.
    It is **not** the Walker–Robbins system of Problem 7, and he says so.
  - *Theorem 1:* `p_n → A′(1)/A′` (A = Kneser's slog) locally uniformly near `[0, 1]`, so every fixed coefficient converges. *Theorem 2:* the tetration
    rebuilt from `p_n` converges to Kneser's on compacts of `(−2, ∞)`. No rate.
  - *Theorem 12:* `max_{|z|=|L|}|p_n| > sⁿ` for some `s > 1` and all large n. No subsequence converges on the whole disc.
  - *Checked here.* The argument was followed line by line in §§2–10. Appendix A (the two charts) was read but its estimates were not recomputed.
    Numerically, n = 80 gives `κ(0) = 0.498563287941112` and `slog′(0) = 0.915946056499545`, which agree with the record. The Lean source
    contains no `sorry` and no axiom outside an optional Schanuel library. **Lean built here 2026-12-20** (`~/lean-checks/finite-julia-tetration`, commit cb14abe, Lean 4.24.0, Mathlib f897ebc): all 362 modules built, no `sorry`; `#print axioms` gives only propext, Classical.choice, Quot.sound for `Preprint.geometry`, `julia_kneser_limits`, `finite_julia_tetration`, `finite_julia_angular_divergence` and six more; kernel replay: 5,237 declarations (4,407 theorems), project axioms none. Schanuel enters only as a hypothesis of the separate `Schanuel.*` lemmas. Logs in `logs/`. What Lean certifies is its own statements; that its `kneser` is Kneser's function is on paper (§3) and agrees numerically. No human referee; AI-assisted (disclosed).
  - **Bearing.** First unconditional convergence theorem for a truncated-matrix method for tetration. Its proof appears to transfer to
    Problem 7: see `MATRIX-SLOG.md`, last section. **Grade: CITE (P7, `intuitive`, `hexp`).**
- **Transexponential o-minimality is claimed as solved** (the record lists it as open, with Fu's conditional result).
  - Chernikov–Kaplan–Padgett, *A transexponential o-minimal structure*: ℝ with `A(1+x²)`, A an analytic Abel function of `eˣ − 1`. Manuscript
    private; Lean at `github.com/archernikov/abel-formalization` (September 2026).
  - Gerko, *O-minimality of ℝ_{an,exp} with Kneser's tetration*, `github.com/agerko1729/o-minimality`, `papers/kneser` (2026-12-18/19). Lean
    statement read; not built here. No human referee.
  - **Gerko's Theorem 1.2 holds for every solution T that is analytic with `T′ > 0` on `[0, 1]`, not only Kneser's.** So o-minimality does **not**
    select. This turns "presumably o-minimal" in §2 into a (claimed) theorem, and it supports the record's conclusion that no condition at +∞ selects.
  - His Theorem 1.3 also gives existence and uniqueness of the normalised Abel map on Kneser's closed region, in Lean, by an integral equation.
    This is an independent construction beside `ocac_2`.
  - **Text now out of date:** `book/monograph/chapters/programme.tex` (the item on Fu) and `strategy-tree2/chapters/l-selection.tex` ("the deepest problem it touches").

### 20.2 Background only
- Hieronymi, arXiv:2612.16939: every transcendental *entire* function defines ℤ over the real field. No conflict with the above: there tet is used only on a real interval.
- Geyer, arXiv:2612.29380: Brjuno condition optimal for structurally finite entire functions. Irrational rotation numbers only, so no bearing on P2.
- Betsakos–Zarvalis, arXiv:2612.27108 (orbits of holomorphic semigroups): as §15.2.
- Forum tid 1836 (tommy1729, 12-19), a helper function with six exponentials: claims "thus equals Kneser" with no proof, and he withdraws condition 7 in the thread. Real fixed point 0, so outside P1.
- `FerencBrickner/Kneser-tetration-…` and others: numerics only.

### 20.3 Checked and not relevant
- arXiv:2612.18057, *The Tandelbrot set*: about the **tangent** family, not tetration.
- `openai/math`: no title in the catalogue is about iteration, tetration, Abel functions or Julia/Fatou theory. Only titles and summaries
  were searched, and the proofs of nearby items (Koebe, Brennan) were not read. Nothing there is used.

**P1–P6, P8–P10: nothing new found.** Keys owed: `unal2026`, `paulsen2016`, `ckp2026`, `gerko2026`.

## 21. Pass 2026-12-20 (cont.): the other claims of `hexp` against tetration-graph and the web
Repository read at 8a479f7 (2026-11-23, no newer commits): 654 entries searched by title and statement, plus the folder
`forschung/runde_2026_10_25/24_halbe_exponentialfunktion` (scripts only, round stopped, no report). Their scripts were read, **not run**.

| hexp | verdict | source |
|---|---|---|
| `thm:convex` (CV, 2026-12-02) | **CONCURRENT, theirs earlier (script)** | `s1_konvex_zert.py`, 2026-10-25: Arb enclosure of x\* with f′(x\*) = 1 and f″ > 0 on [x\*, e^{x\*}]. "Satz K2" is named but never stated. The step window ⇒ ℝ is proved in hexp, new Prop `slope-one`. This log flagged it on 10-30 ("C1, watch for priority"); the 12-02 entry did not follow it up |
| `thm:logconcave` (LC) | no prior found | they have f‴ > 0 on ℝ, numerical only (`s4_dritte_ableitung.py`); nothing on (log f′)″ |
| `prop:bands`, `cv-reduction`, `lc-reduction` | no prior found | — |
| `thm:coeff-asym` | KNOWN (leading term) | §19 |
| `thm:taylor-cert` | superseded in range | `kn.satz.kneser_e_zertifiziert` (κ₀…κ₆₄₀, 2026-10-12; their proof not checked) |
| `thm:growth` | classical in substance | as in §4.2; theirs `kn.satz.halbe_exp_wachstum` |
| `thm:domain` | (iv), (v) known numerically | forum tid 544 (2010): singularities at tet(−5/2) = −0.36237 + iπ and at L; (i)–(iii), (vi) and Ω_v: no prior found |
| `thm:half-turn` | no prior found | searched half-turn, involution, rotation (also in German) |
| `rem:lambert` | not searched, curiosity | — |
| h15 `lem:inflection` | KNOWN (conditional) | `gr.satz.ein_wendepunkt_e2`, 2026-10-15: bases e and 2, x_w = −0.52176479262…, under assumption H. Credit added in h15; g22 cites h15 |

- Wikipedia (*Half-exponential function*) gives a piecewise C¹ solution with f″ ≥ 0: convex half-exponentials are classical. The claim is about κ.
- Web: convexity or log-concavity of Kneser's half-iterate, convex iterative roots (Zdun and others): nothing on exp. The 2017 *Aequationes* paper
  10.1007/s00010-017-0483-x (convex iterative roots) could not be opened. **Read owed.** Not searched: MathSciNet, zbMATH.
- Bib: `tetrationgraph2026` now carries the author named in the repository's licence (J. Justus).


## 22. Pass 2026-12-26: since §20 (12-20), plus the new venue Hexagon and the relaxation literature for `quasi`
**Method.** arXiv API: all 762 papers of math.CV, DS, CA, LO, NA, GM, FA submitted 12-18 to 12-26, filtered on title and abstract; keyword
queries (tetration, Abel equation, iterative roots, fractional iteration, half-exponential, Mather invariant, Fatou coordinate,
transexponential, Koenigs/Denjoy–Wolff, parabolic implosion) back to 11-01. GitHub (tracked repos + new repos pushed since 12-19).
**Hexagon (hexagonmath.org), a preprint server not swept before:** searched for tetration, Kneser, Abel function, half-exponential,
iterative root, fractional iteration, superlogarithm. zbMATH titles 2025–26 (iteration theory: nothing on exp). Abstracts and READMEs
read; **no paper read in full.**

### 22.1 Items that touch the record
- **Etsuo Kato, *Abel functions for exponential maps: Kneser's construction, sharp growth and analytic dependence*, Hexagon
  2612.06091v1 (2026-12-22, 22 pp; github.com/etsuokato/kneser-tetration). Labelled "Primarily AI-generated text; human understanding:
  no parts".** Abstract: for b > e^{1/e}, holomorphic solutions of A(bᶻ) = A(z)+1 on the region bounded by a chord and its exponential
  image; injectivity up to the open edges ⇒ uniqueness mod constants and covering by integer translates; for locally univalent
  solutions a sharp criterion A″/A′ = o(δ^{−1−κ}) (counterexample at big-O); the quotient construction is identified with Kneser's
  periodic Riemann map; normalised Abel function and its real inverse jointly real-analytic in (b, z); for large b, T_b′(1) between
  b ln b lnln b and b ln b (lnln b)³. **Grade: CONCURRENT with the core** (ST2 for bˣ by the fundamental arc + thm:farc; the owed TK-model
  match; analyticity in the base, KB). **Read owed, first priority**: compare its uniqueness step with thm:farc (the unread counting
  argument) and its Riemann-map identification with the owed TK match.
- **Kato, *Change of base in tetration defines the integers*, Hexagon 2612.08229v1 (2026-12-26), same labels.** Tet as a ternary graph
  (base variable) defines ℕ without parameters; two analytic tetrations T_b, T_c (b ≠ c > η, or two at the same base) already give
  (ℝ;+,T_b,T_c) ⊇ (ℝ;+,·,ℤ). Uses CKP for "one tetration is o-minimal". Also: A(B⁻¹(t)) − t → continuous nowhere-analytic 1-periodic
  function for Abel functions of eˣ − p, eˣ − q (p ≠ q) (nowhere-analytic part credited to "a recent research note", cf. tetration-graph
  11-23, REGISTER 11-30). **Grade: CITE (consequences: hypothesis M is about one tetration; two break tameness).** The other three Kato
  preprints (Lie algebras at integer heights; linear relations of integer tetration; Bayesian/Cauchy family): not relevant.
- **kwv-max, *Minimum-Energy Tetration*, github.com/kwv-max/minimum-energy-tetration (2026-12-22; Lean 4.32, AI-assisted, disclosed).**
  Minimise ∫₀¹|g^{(k)}|² over g ∈ H^k(0,1), g(0) = 1, with the first k endpoint jets of Julia's equation; rebuild the height from
  1/g. Claims: limit = Kneser for 2 ≤ a ≤ e (Lean), a_c < a < 2 and e < a < 6.57·10²⁷²⁹ (manuscript); for 1 < a ≤ e^{1/e} the limit is
  the solution regular at the **attracting** fixed point (Lean; rate k(p/q)^k below η). At base e the comparison polynomial is
  Paulsen's/Unal's system (exact match stated); the minimiser differs from order 3 (energy 30/101 vs 36/121). Also: eventual convexity of
  log T′ singles out one solution iff 1 < a ≤ e^{1/e} (`shape_iff`); above η a continuum is globally log-T′-convex. **Grade: CITE.**
  Bearing: a *real* variational route to Kneser (limit of minimisers, so not in conflict with `thm:real-data-cannot-select` a priori —
  check); P2: it is a principle that picks the p-end below η and Kneser above, so it is a concrete test of the two-ends **coherence
  conjecture** (is the limit continuous across η?); P4: a candidate kind of principle to transport to the rank variable. Not built here.
- **Chernikov–Kaplan–Padgett, *A transexponential o-minimal structure*, arXiv:2612.33644 (2026-12-20).** Now public (§20 had it as a
  private manuscript). R_an expanded by A|[1,∞) for **any** real-analytic A with A′ > 0 solving A(eˣ − c) = A(x)+1, c ≤ 1. Non-selective,
  as §20 said for Gerko. Key `ckp2026` can now carry the arXiv number. (The family eˣ − c, c ≤ 1, is bˣ with b = exp(e^{−c}) ≥ η.)

### 22.2 Prior work for `quasi` (and for the pair relaxation f₁∘f₂ = exp of 2026-12-25)
- **M. C. Zdun, *On approximative embeddability of diffeomorphisms in C¹-flows*, J. Difference Equ. Appl. 20 (2014) 1427–1436, Zbl
  1310.39012.** Same setting as `quasi`: C¹ diffeomorphism of [0,1] with two hyperbolic fixed points, f(x) < x; under f′(x) = f′(0) +
  O(x^δ) (or convexity near the ends) he builds a C¹-embeddable f̃ equal to f near both ends, "differing from f as little as possible",
  whose flow is the regular flow near each end. Dual relaxation (perturb the map, keep the law). **Grade: CITE in quasi; read owed**
  (paywalled; check whether "as little as possible" is quantified, e.g. by the Mather invariant).
- **Hyers–Ulam stability of the translation equation**: *correction 2026-12-26 (later the same day)*: already cited in `quasi` (l. 246–251: Przebieracz 2012 = the AML interval paper, Chudziak 2012, Moszner–Przebieracz 2015, Moszner 2016 survey). Only Mach–Moszner 2006 (monoids) is not there; optional.
- **Hyers–Ulam stability for iterative equations**, Colloq. Math. 93 (2002) (G(f^{n₁},…,f^{n_k}) = F; approximate ⇒ exact solution
  nearby, C⁰). C⁰ version of the pair relaxation. **CITE (background).** Authors to confirm.

### 22.3 Background only
Yang–Zhang arXiv:2612.32812 (Brjuno optimal for e^{2πiα}(eᶻ−1), irrational multipliers only, as Geyer in §20); Bracci–Contreras–
Díaz-Madrigal 2612.38856 (boundary behaviour of disc semigroups; §15.2 background); Alekseyev 2611.19668 (pairs of finite endofunctions
with composition identities, incl. f^a = g^b and B = gAg: finite analogue of the pair problem); Aschenbrenner–Pynn-Coates 2612.30277
(surreals of countable length, transseries); Speissegger 2612.38233 (notes: o-minimality, Hardy fields, Dulac); Mayeux–Szumowicz
2612.01285 (natural functions with towers). Gerko's repo moved on to Dulac/Hilbert 16 (12-22); CKP repo README only; Unal unchanged.

### 22.4 Checked and not relevant
Frank 2612.11794 (Fatou–Bieberbach reals); Berezin 2611.23317 (ultralogarithm = Lambert-type equation, not slog); Thornton 2611.03895;
Ripà 2611.10018; Hexagon "Kneser" hits = Kneser graphs / Kneser–Poulsen (A. Kneser's textbook transcription aside).

**P1, P3, P5, P6, P8, P9, P10: nothing new.** Moves: core (Kato, concurrent), P2 and P4 (minimum-energy, test case), consequences
(Kato two-tetrations, CKP public), quasi (Zdun 2014, Hyers–Ulam). Keys owed: `kato2026abel`, `kato2026base`, `kwv2026energy`, `zdun2014`,
`machmoszner2006`, arXiv number for `ckp2026`.

### 22.5 Kato 2612.06091 read (2026-12-26): §§1–6, §7.1–7.3 and Appendix A line by line; §§8–9 (analyticity in b, large b, arithmetic) not checked
Source: github.com/etsuokato/kneser-tetration `abel.tex` (main, 1056 lines). AI-developed (ChatGPT), author reviewed.
- **Setting.** b > η, f = e^{λz}, g = Log/λ, L = a+iv. Q = {Re z ≥ a, |z| ≤ q} minus L, L̄: the TK region (TK (10)–(11)), bounded by the
  chord γ (Re z = a) and its image arc Γ = f(γ). Class 𝒜: holomorphic on Q°, extending through both open edges, A∘f = A+1 on γ.
- **Thm A (uniqueness and automatic coverage).** For each d ∈ Q exactly one injective A₀ ∈ 𝒜 with A₀(d) = 0; every injective A ∈ 𝒜 is
  A₀ + C and satisfies A(Q)+ℤ = ℂ, Im A → ±∞ at L, L̄. **Checked, no gap found.** Route:
  (1) Lemma 2.1: ξ = log χ/μ on S = Q∩ℍ meets its own integer translates only on glued pairs (Γ₊ ↔ γ₊). Proof by the lifted argument
      α_{j+1} = α_j + Arg D_g(z_j), steps in (−π,0); Re(g z − L) = ln(|z|/q)/λ ≤ 0 forces α₁ ≤ −π/2 with equality iff |z| = q. Correct.
  (2) Glue γ to Γ by f: a sphere X with punctures P± (chart t = e^{2πiξ}, |t| ≍ |z−L|^κ, κ = 2πθ/|μ|²); uniformise u: X → Ĉ;
      A₀ = log(u∘pr)/2πi. Injectivity, coverage, |A₀′| ≍ 1/δ read off. Correct.
  (3) Seam estimate: injective A ⇒ |A″/A′| ≤ C/δ (Koebe |a₂| ≤ 2 inside; across the seam p̃ = p(f z)f′(z) + λ continues p, and the
      submean of |p̃|^{1/2} bounds it on the edge). Correct.
  (4) Rigidity: H = (p_A − p_{A₀})/A₀′ is f-invariant on the seam, descends to X*, is O(1) = o(|t|⁻¹) at P±, so constant c; then
      A′ = D A₀′ e^{cA₀}, and the Abel equation on the chord forces c = 0, D = 1. Correct. (Appendix: second proof via Laurent Φ(U).)
- **Thm B.** Injective ⇔ A = A₀+C ⇔ A′ ≠ 0 and p_A = O(δ⁻¹) ⇔ A′ ≠ 0 and p_A = o(δ^{−1−κ}); sharp (Example 6.1, H = 2πiU). Checked.
- **Thm C (identification).** W = ξ(S)+ℤ is simply connected, ρ: W → ℍ with ρ(w+1) = ρ(w)+1 exists, and Kneser's Ψ = ρ∘ξ = A₀ + C,
  C ∈ ℝ. Proof via V = t(X₊), a Riemann map r: V → 𝔻 and ρ₀(w) = w + p(e^{2πiw})/2πi. Checked. Prop 7.1: real A ∈ 𝒜 is A₀+C iff
  Im A bounded below near L (one-sided test). Checked.
- **Comparison with the record.**
  - *ST2 (thm:farc).* **Not the same theorem.** Kato's uniqueness is on the one region Q (charts must contain Q and extend through its
    edges). Ours is for every good ⋄-chart, "whatever their regions" — that is what the counting argument does, and Kato has no
    counterpart. Kato does not supply, replace or contradict thm:farc; the person-reading of LEMMA-P-GATE §9 is still owed.
  - *What Kato adds that we lacked:* on Q, injectivity alone (no (T2) coverage, no (T3) end condition) already forces A₀ — TK's
    coverage hypothesis is automatic for this region. And Thm B, a sharp growth criterion (new type of statement).
  - *Existence by gluing (thm:exist-glue, 22 Nov, Lean `goodDiamond_base` 29 Nov):* **CONCURRENT method.** Same idea (glue a
    fundamental domain's two edges by f, uniformise); different domain (ours: [x*, L_b], its g-image and a real segment, glued
    to a half-cylinder; his: the TK region, glued to a twice-punctured sphere). Ours dated earlier in the record; his independent.
  - *Owed "glued chart = Kneser's construction" (REGISTER 11-28: TK-model match):* Kato Thm C is a hand proof that the Riemann-map
    construction equals the glued chart A₀ on Q. Closing our item needs one link: A₀ is a good ⋄-chart (T1–T4, orbit-closed, end-
    proper), then our ST2 / `diamond_unique` gives our chart = A₀ = Kneser. Short check owed; would replace the 12–13-digit agreement.
  - *Analyticity in b (Thm D):* the Kneser family b > η jointly real-analytic in (b, x) — not checked (§8). Record's KB row and the
    two-ends `prop:two-end-centraliser`(iii) concern b < η, so it does not fill that sketch.
- **Grades.** Thm A/C: CITE (concurrent with existence by gluing; TK coverage automatic = theirs). Our region-free ST2: stays **NEW**.
  Key `kato2026abel`.

## 23. Pass 2026-12-29: VibeMathed entry "Fatou's conjecture" (Hexagon 2612.05773, Part I 2612.05603)

Source: vibemathed.com/problem/fatou-s-conjecture (read 12-29), the Hexagon abstract of 2612.05773 v2, and the Lean *statement* files
of MathGenome v0.50.1 (commit fde8960, `Specs/YeChenII/Rigidity/{EnMain,MainRigidity,ClHyper,ClLattes,Converse}.lean`). Papers and
proof files **not read**.

- **Claim.** Ye–Chen–Zhao, *No Invariant Line Fields. Part II. Rational Maps* (Hexagon 2612.05773, v2 12-22/25; "primarily
  AI-generated", GPT-6.3 Astra + Codex): NILF for every rational map of degree ≥ 2 except flexible Lattès (Thm 1.1), hence by
  Mañé–Sad–Sullivan hyperbolic maps open dense in Rat_d for every d ≥ 2 (Thm 1.2, Fatou 1920). **Part I (2612.05603): the same
  for the exponential family λeᶻ** (energy method). Rempe, Hexagon 2612.07518 (12-25): AI-written extension to finite-type maps.
- **Status.** VibeMathed: "Candidate (review pending)", "Lean-checked, statement unaudited"; no independent mathematician has
  checked it; authors: human verification ongoing, "do not yet claim to understand the new techniques". No public objection found.
- **Our statement check (partial).** `hyperbolic_open_and_dense_type : ∀ d ≥ 2, IsOpen {Hyperbolic} ∧ Dense {Hyperbolic}` on the
  full `Rat d`; `Hyperbolic` = every critical point tends to an attracting cycle (superattracting included) — classical.
  `FlexibleLattes` = ∃ torus quotient by ±1 with z ↦ mz+β, m ≥ 2, 2β = 0 — classical. Statements are `Prop` defs; not read:
  `Rat`/`ratTopology`, `juliaSet`, `juliaFieldSubspace`, `Cycle`/`IsAttractingCycle`, and the proof files. Nothing weakening seen.
- **Touch on the record.** None on a register row: no selection, chart or ⋄ statement uses density of hyperbolicity or NILF
  (HB is real-axis multipliers, unrelated). Part I concerns λeᶻ ⊃ bˣ = e^{x ln b}; background only for KB/ST1 (no claim of ours
  rests on rigidity of the exponential family). Grade: background, CITE only if a paper discusses the parameter plane of bˣ.
- **Sweep gap.** §22's Hexagon search used iteration words only. Closed by §24 (whole corpus).

## 24. Pass 2026-12-29: Hexagon, whole corpus (2026-09-01 → 12-29)

**Method.** `plan/hexagon_sweep.py`: all 12,998 works from the Hexagon API (`/api/v1/works`, title + abstract + tags + subject),
filtered locally: (a) iteration/exp-dynamics/o-minimality keywords on math.DS, CV, CA, LO, FA, NA, GM, HO, SP and cs.LO, plus core
words (tetration, Kneser, Abel function, half-exponential, fractional iteration, superlogarithm, hyperoperation, Fatou coordinate,
transexponential, superfunction) on every subject: 247 hits; (b) a wider title filter on the same subjects (iterate, flow, commuting,
conjugacy, functional equation, univalent, Julia, embedding, growth, …): 287 more. All titles read; 18 abstracts read; **no paper read
in full.** Volume: NT 2,547, CO 2,448, … DS 357, CA 270, LO 214, CV 160. Most items are labelled "no human author claimed".

### 24.1 Items that touch the record
- **Kato, four new math.LO preprints on transitions between exponential Abel coordinates (Hexagon 2612.10176, 10405, 10576 of
  12-28; 10843 of 12-29), same labels as §22 (no human author, understanding "none").** Setting: A, B increasing C² Abel
  coordinates of eˣ − p, eˣ − q (p ≠ q), transition H = A∘B⁻¹.
  - 10843: (ℝ; <, +, H) interprets the real exponential field; the transition germ determines (p, q) and both coordinate germs.
  - 10405: a parameter-free formula recovers 1; ℤ and · are definable exactly when some definable set is dense–codense in an
    interval (via Hieronymi–Walsberg); "whether every unequal analytic transition defines multiplication remains open".
  - 10576: second-order profile of the defect at the halving width; without multiplication, definable functions with vanishing
    unit increments tend to 1-periodic functions.
  - 10176: a continuum of real-analytic time-one maps, each generating an o-minimal expansion of the real field, any two of which
    define ℤ without parameters (pairs define exactly the projective sets).
  - **Bearing.** `consequences` only. They continue `kato2026base` (§22): H_M concerns one tetration, two break tameness.
    10176 is a sharper form of the remark "o-minimality does not select": a continuum of individually tame iteration structures.
    All four hold for *every* C² Abel coordinate, so none selects. **Grade: CITE** (as a group, with `kato2026base`). **Added
    2026-12-29:** refs.bib keys `kato2026abel`, `kato2026base`, `kato2026pairs`, `kato2026scales`, `kato2026halving`,
    `kato2026interp`; `consequences` Remark `rem:two` (two tetrations are not tame), row M of Table 1, and `kato2026abel` beside
    `kneser1950` in the notation.
- **Perassi, *Escape speed, recurrence and ergodicity of exponential maps*, 2612.06509 (12-23).** For escaping λeᶻ, measures speed by a
  height H with H(eˣ) = H(x)+1 (an Abel function of exp on ℝ, any one) and finds a sharp ergodicity threshold
  H(|fⁿ(0)|) = H(n) − 1 + 1/H(n). Uses Abel functions as a growth scale; the threshold is stated for every such H. **Background**
  (an outside use of slog as a ruler; a remark for `hexp` or `consequences` if growth scales come up).

### 24.2 Background only
- **Exponential family / Fatou:** Ye–Chen–Zhao Parts I–II (§23), Rempe 2612.07518 (finite-type maps); **Jaswal, *The Mandelbrot set
  is locally connected*, 2612.06189 (12-22, "human understanding: none")** with companions 2612.06496 (primitive copies) and 06501
  (satellite nests); Ye–Chen do not rely on it (§23).
- **Exp dynamics:** Li 2612.10618 (wandering domain for a 17-term exponential sum; answers Bergweiler–Rempe), 2612.00665 (Borel
  complexity of escaping sets, negative), 2612.09530 (fast escaping in direct tracts); Bogdanov–Drach–Prochorov–Rempe 2612.00110
  (transcendental Thurston theorem) and 2612.00333.
- **Iteration, elsewhere:** Long 2612.09898 (Rippon's iterates P_{n+1} = exp(tP_n) − 1: coefficients ≤ 9.84; Rippon's 1 open);
  Spector 2612.04339 (ZF: Σaₖf^{∘k} = 0 solvable by Baire-2 f); Goel 2612.03303 (Pakovich: rational maps with infinitely many
  orbit intersections share an iterate; no fractional-iterate content); Litsey 2612.05010 and 2612.04497 (Böttcher transcendence);
  Feigenbaum items 2612.04495, 04677, 05045, 05228.
- **Formal:** Wildberger 2612.05794 (Lean: Carlson half-plane uniqueness, stock Mathlib; possible reuse if a Carlson step is ever
  formalised, cf. §16.3); Carney 2612.04971 (EML expressibility).

### 24.3 Checked and not relevant
Integer-tetration congruence speeds (2610.00589, 2611.00097, 2612.00043, 2612.02623: last digits of towers); Kneser graphs and
Kneser–Poulsen (2611.01327, 2612.00270, 00274, 04294, 04790, 01570, 05181); A. Kneser's textbook (2612.03253); Abel ODEs
(2612.08974, 09712); Kato 2612.06796, 06807, 07299 (as §22).

**Register: nothing closes or moves a row.** Moves: `consequences` (the Kato transition series, CITE). Kato 2612.06091 is still v1.
