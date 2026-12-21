# Register of open problems

*Identifiers renamed 2026-12-02 (`TERMINOLOGY.md` §10; old → new in `IDENTIFIERS.md`). Each row shows its old id once.*

*Created 2026-09-26. One line of truth per open problem across the whole programme. **Rule:** new
work on an open problem names its register id, and is checked first against the entry's
"prior routes" and "other cone" columns. A result that closes or reshapes a problem updates its
entry here in the same session.*

## Scope: two cones, one register

| cone | tracked in | this file |
|---|---|---|
| `builds` — the Lean development `~/ocac_2` (PR6: Kneser's Abel chart for `exp`) | `~/book/strategy-tree/registry.yaml` (source of truth, 269 nodes), summarised in `~/book/record/STATE.md` (generated); open list in `~/book/record/OPEN_PROBLEMS.md` | **pointers only** — never restated here |
| `free`/`given` — the papers in `~/papers` | the papers' `problem`/`conjecture` environments, `plan/*.md`, `~/book/lab/FINDINGS.md` | **every open item, once** |

Refuted routes live in *Uniqueness* §4 (atlas TR1–TR12, papers cone) and in `registry.yaml` nodes with
`status: REFUTED` (C1, C5, C6, D2, F5, GR26, GR59, GR95, GR114, GR115, GR165, GR224; ocac cone). The record's
twelfth statement surgery (`OPEN_PROBLEMS.md`, PR6, 2026-08-03) retired the whole real end ladder
`P6End`/`P6EndAnalytic`/`P6EndHolomorphic`/`P6Common`.

Status words: **open** (no progress recorded), **active** (a note with partial results exists),
**reduced** (reduced to a sharper named question), **owned elsewhere** (tracked in the other cone).

---

## END — the statement that counts as the end of the programme

*Entered 2026-10-21. The programme ends when the **Selection Theorem** below is proved, independently read, and
the framework is frozen (FZ1–FZ4). It does not end when every row of this register is closed: rows not named in the
theorem's feeds are **sequel problems** (list below) and are off the critical path. Rationale: `SELECTION.md` §0 — no
theorem can declare a criterion correct, so "solving selection" means: here is the canonical rule, here is its exact
domain, and here is why it cannot be extended.*

**Selection Theorem (target).** Let `𝒦_b = {bˣ : e^{1/e} < b ≤ b_⋄}` together with its real affine conjugates (restricted 2026-10-26: `ln b_⋄ = 1.99551·10¹¹` NUM, the base past which the forced end's exponent leaves the disc; book Thm `thm:base-axis-ends`) (the sequel
target is `𝒦_DW`, `~/book/lab/selection-dw.pdf`).

- **ST1 Existence.** Every `f ∈ 𝒦_b` has a good ⋄-chart (*Framework* Def `def:diamond`).
- **ST2 Uniqueness, absolute.** Any two ⋄-charts of `f ∈ 𝒦_b`, on any admissible regions, agree up to translation.
- **ST3 Characterisation.** ⋄ is the only selection rule on `𝒦_b` that is real, natural under real affine conjugacy,
  and has an end at a fixed point. Its end is forced: the Denjoy–Wolff point of the inverse branch, i.e. the principal
  pair. So Kneser's two descriptions (α) construction and (β) ends coincide on the class.
- **ST4 Sharpness.** Outside the class the canonicity fails, and each failure is a theorem: (a) real data cannot
  select; (b) a real end never satisfies FC2 and FC3 together; (c) ⋄ is not closed under Kneser's own flow (no chart on
  the gaps); (d) at rank 5 the descriptions (α) and (β) give different rules.

| clause | status 2026-10-21 | feeds (register / record) | owed |
|---|---|---|---|
| **ST1** (was S1) | exp and affine conjugates: **LEAN** (`kneser_diamond_data`, `exists_unique_diamondChart_affine_exp`). `bˣ`: **LEAN + Arb on `[1.9, 4.75]`** (2026-11-07 for `[2.3, 4.5]`, 2026-11-19 for `[4.5, 4.75]` and `[2.21, 2.3]`, 2026-11-20 for `[1.9, 2.21]`; instance on `[1.9, 4.75]` by `OcacBase.Bridge.kneserInput_base_19`; `~/ocac_base` 06cf31f: XP1/XP2 proved for every `KneserInput`, collar band + QT1 certified by `collar_cert.py`); open elsewhere, split 2026-11-19 into ST1-port (Lean, entry n ≠ 1), ST1-cert on compacts, Lemma LT (transition bases `β_n`, where the margins vanish), Lemma LP (parabolic edge, research), Lemma LH (`[e^{π/2}, b⋄]`), `~/book/record/KNESER-INPUT.md` §"ST1 off [2.3, 4.5]". **False for all `b > η`** (2026-10-26): for `ln b > exp(π + exp π)` no fixed point carries an admissible exponent, **LEAN** `not_admissibleEndExponent_cpow` (`OCAC/LargeBaseNoDisc.lean`); at the forced end already for `ln b > 1.99551·10¹¹` (NUM) | **KB** (XP port done in `ocac_base`; TR3–TR7, TR9); CO (closed) | (i) ST1-port for n ≠ 1; (ii) the window's thin ends `(1.88394, 1.9)` and `(4.75, e^{π/2})` (Lemma LT at β₁, β₀; no finite run reaches them); (iii) Lemmas LT, LH, LP (P is the research piece); until P, DE1 (a) = ST1 on the certified compacts |
| **ST2** (was S2) | exp: **HAND**, now written in the book (`~/book/monograph/chapters/selection-theorem.tex`, Thm `thm:uniqueness-exp`; source `band-lemma.pdf` Thm 9.3). `bˣ`: **HAND at every `b > e^{1/e}`** (2026-11-21, `plan/LEMMA-P-GATE.md` Cor 9.4): the segment `[x*, L]` is a fundamental arc (Thm 9.3, **LEAN 2026-11-25**, `OcacBase.Glue`), and a fundamental arc gives ST2 (Thm 9.1), with no existence, column or disc needed. Earlier: given one chart with injective ψ (Thm 11.3), so XP2 ⇒ ∃! on `[2.3, 4.5]`. `𝒦_DW`: ⇐ the Fundamental Arc Conjecture (open; the segment works numerically for `e^z + εe^{2z}`). Lean `U_abs` stated only. The route through (P∞) is **withdrawn** (LEDGER §118: (P∞) false for exp) | KB; LEDGER §95–105, §117–118 | independent reading of LEMMA-P-GATE §9 and `thm:uniqueness-kdw`; the Fundamental Arc Conjecture on `𝒦_DW`; Lean `U_abs` optional for the end |
| **ST3** (was S3) | end forced on `𝒦_DW` ⊃ `𝒦_b`: **HAND** (`selection-dw.pdf` Thm 2.3); accessible pair for exp: **LEAN** (`goodDiamond_exp_end_im_le_pi`), for `bˣ` HAND (`second-pair.pdf`); affine naturality: **LEAN** (`diamond_affine_conj`). The axiomatic "only rule" statement is not yet written | AG (e) criterion choice, `SELECTION.md` §§2–3 | write the characterisation as one theorem in *Framework* §`sec:diamond`, assembling the above; independent reading |
| **ST4** (was S4) | (f) **NEW 2026-10-26**: the base axis ends, **LEAN** (threshold at the forced end NUM); same mechanism as (c)/(d) (`Re τ < 1`). (a) **THM** *Abel* Thm 3.3; (b) **THM** *Abel* Cor 6.3; (c) **THM** no chart on `(t*, 5.026) ∪ (8.315, ∞)` (*Framework* `prop:flowreach`), `t* = 4.44695` NUM; (d) **NUM only** (`|c₁| = 9.44·10⁻⁶`); a proof needs `pent_K` to exist | T (gaps only, not the second window); AG (a), (c) for (d) | **decision DE2** below |

**Decisions (yours).**
- **DE1, range of ST1.** *Settled by mathematics 2026-10-26:* option (b) is impossible beyond `b_⋄` (Thm `thm:base-axis-ends`); the book states ST1 on `(η, b_⋄]`, a target for bˣ. Original text: either (a) state the theorem for the bases where `KneserInput` is proved (now
  `[2.3, 4.5]`, at most the window `(1.88394, e^{π/2})`) and put all `b > η` as the first sequel conjecture; or (b) keep
  all `b > η`, which needs a route other than the exponential-type chain near `η` and above `e^{π/2}` (Li 2026's joint
  holomorphy gives Kneser's chart there, not its ⋄-goodness). Recommended: (a), widened as far as the chain reaches.
- **DE3, keep the disc in Def (I)?** (new 2026-10-26, from DS; 2026-10-30: on 𝒦_DW branch uniqueness holds without the disc, book `thm:exponent-forced`, so dropping it costs nothing there once that proof is read) Keep: ⋄ ends at b_⋄ on the base axis and on the flow gaps
  (theorems about the definition), branch uniqueness is free. Drop: Kneser's chart of every bˣ is a candidate (TK region), ST1 for all
  b > η becomes plausible from the literature, but branch uniqueness (BR) must be proved. **DECIDED 2026-11-03 (author): keep the disc**, read as an admissibility condition of the construction; on 𝒦_DW the exponent is selected without it (thm:exponent-forced). BR off 𝒦_DW stays a sequel problem.
- **DE2, rank 5 in ST4.** Either (a) keep (d) as a theorem, which puts AG (a) existence of `pent_K` and a certified
  `c₁ ≠ 0` (Arb) on the critical path; or (b) state (d) as a numerical remark next to the theorem, so the critical path
  stays at rank 4. Recommended: (b). AG is open-ended. **DECIDED 2026-11-03 (author): (b)**, a numerical remark (`|c₁| = 9.44·10⁻⁶`); AG is a sequel.

**Freeze criteria (after ST1–ST4).**
- **FZ1.** *Framework* §`sec:diamond`: Rem `diamondstatus` is replaced by the Selection Theorem. §`sec:assumptions` is
  restated: HD is retired or rewritten as a consumer of ST1.
- **FZ2.** Every row of this register is either closed or listed under *Sequel problems* with one line on why it is out
  of scope. Each paper's `problem`/`conjecture` environments match that list.
- **FZ3.** *Framework* App. `app:catalogue` and the cross-references across papers are consistent. Known stale:
  *Bases* numbering (Thm 3.5 / 4.2), `band-lemma` 9.3 vs 10.3 (REGISTER 2026-10-20, `second-pair`).
- **FZ4.** Every hand proof that ST1–ST4 use has had an independent reading: `second-pair`, `band-lemma`, `selection-dw`.

**Critical path, in order** (status 2026-11-19: ST3 write-up done as `thm:only-rule`; DE1/2/3 settled; XP port done, ST1 on `[2.3, 4.5]`). FZ4 readings (cheap; ST2 and ST3 are blocked on them) →
ST1-port n ≠ 1 → ST1-cert compacts, Lemmas LT, LH → Lemma LP (or stop at DE1 (a)) → FZ1–FZ3.

**Sequel problems (off the critical path).** CV, LC, CD remainder (Lean (iv)–(v)), T second window `5.026 ≤ t ≤ 8.315`,
CR, AG (unless DE2 (a)), HB–DP (TE = the real-end question below η: a sequel by ST4), BL–OS, CB values, LB
attainable set, AH, existence (E′) on `𝒦_DW` beyond the exponential family (test map `eᶻ + εe²ᶻ`).

---

## Level 0 — the half-iterate (*Half-exp*)

| id | problem | canonical statement | status | prior routes / other cone | next action |
|---|---|---|---|---|---|
| **CO** (was H) | the canonical object: Kneser's chart exists and is the TK-unique one | *Framework* §8 hypothesis HD; *Hyperoperations* §7 box (HI) | **closed in the other cone 2026-10-02** (existence; internal, not independently read) | ocac PR6: `abelChartData_exp : Nonempty (AbelChartData Complex.exp)`, no hypothesis, audit build passed. Source: `~/book/record/STATE.md`, `LEDGER.md` §48–55, registry GR259. TK-uniqueness on the chart's own region: `abelChart_exp_unique` (2026-10-02, LEDGER §57, GR261) — among `Criterion1` charts on the same `U` that are orbit-closed; an earlier entry here said this half "was already proved from `AbelChartData`", which overstated it (the engine needed `OrbitClosed`, proved only now). Refuted on the way: `hpath`, the corner anchor, the half-plane lemma (§45–47) | decide whether and how the papers may use it: today HD stays a hypothesis citing Kneser 1950; the puncture estimate is *Half-exp* Prop 8.8 |
| **CV** (was C1) | global convexity of the canonical half-iterate | *Half-exp* `prob:convex`; hexp `prob:CV` | **closed 2026-12-02, CERT** (CE lemma checked and repaired 2026-12-02 by a separate session, `C0-SPEC.md` §18; human reading owed): `0 < (log κ′)′ < 1` on ℝ, hexp Thm `convex`. Route: hexp Prop `cv-reduction` (hand, unread) with u = κ₀, κ(u) = 1, so the two inequalities live on s ∈ [−3/2, 0] for `x = tet(s)`; CE's `|tet − u₀| ≤ 2.2e-6` on `[−19/32, 19/32] × [−3/32, 3/32]` + Cauchy estimates (`~/book/numerics/c0_extract_cv.py`, Arb, 30 s): k ∈ [0.4245, 0.5071], κ′−1 ≥ 0.1408, eˣ−κ′ ≥ 0.5006, Q ≤ 0.5259. Same run: κ₀ ∈ 0.49856 ± 5.5e-6 (first certified digits) | shape does not select: *Half-exp* §5 (ranges reproduced 2026-09-26, earlier wider ranges withdrawn; full numerics in `halfexp/archive/`) | — |
| **LC** (was C2) | log-concavity of `f_{1/2}′` | *Half-exp* `prob:logconcave`; hexp `thm:logconcave` | **closed 2026-12-02, CERT** (same proviso as CV: CE lemma §18 checked, human reading owed): `0 < −k′ < k(1−k)` on ℝ, k = (log κ′)′, hence −½ < Sκ < 0. Route: hexp Prop `lc-reduction` (hand, unread): with R = −k′/(k(1−k)), `R(κ(x)) = k(x)(1−R(x))/(κ′(x)−1+k(x))`, so 0 < R < 1 propagates right where κ′ ≥ 1 and reduces on the left to 0 < R < B on (a, 1); `~/book/numerics/c0_extract_lc.py` (Arb, 1536 cells, |φ| ≤ 1.74e-7 from §18): R ∈ [0.3472, 0.5260] on [κ₀, 1], R ≥ 0.3472 and the R < B form ≥ 0.3063 on [a, 1] | same remark; log-concave range width `7.1·10⁻⁵`, `κ(0)` inside | — |
| **CD** (was C3) | the domain of the canonical rung (does it extend holomorphically at all?) | *Half-exp* `prob:omega`; restated as the last clause of (HI) | **answered 2026-10-08**: no invariant domain exists for any real solution (*Half-exp* Thm 6.2); open now: the largest non-invariant domain (*Half-exp* Problem 6.3) — **ill-posed** (`tet` attains `L`, LEDGER §73); **restated 2026-10-15** as the vertical star `Ω_v` (`~/book/record/PHI-DOMAIN.md`): solved on paper left of `Re L` (ρ(0) = `|L|`, branch points at `L` and `ln|a|+(2k+1)πi`, periodic half-plane, shift-periodic strip); **right of `Re L` solved on paper 2026-10-16** (Theorem 4: `φ` holomorphic on `Re z > Re L` via the first-entrance branch; `Ω_v = ℂ ∖ ({Re L + it : |t| ≥ Im L} ∪ {ln|a| + it : |t| ≥ π})`); *Half-exp* Thm `thm:domain`, Cor `cor:vstar` accepted 2026-10-16; **(i)–(iii) and (vi) machine-checked** (`exists_kneser_halfPlane`, `exists_kneser_vertical_star`; *Half-exp* note accepted 2026-10-16); open: Lean for (iv)–(v) (branch points), an independent reading | `Thm 6.3` (`L, L̄ ∉ Ω`); ocac PR6 builds the chart, not this domain — check `P6-FRONT.md` before starting | — |
| **TM** (was T) | ⋄ and time: does the selection commute with Kneser's own iteration, ⋄[f_t] = ⋄[𝔈]/t? | *Framework* App. B Problem `prob:extend`, `prop:flowreach`, Problem `prob:window` (accepted 2026-10-17) | **ill-posed on C_TK** (f_t branched at L for t ∉ ℤ: `prop:tkbranch` THM, θ₁ ≠ 0 NUM); **first answer 2026-10-17** in C_end (end exponent, FC3a): yes for 0 < t ≤ 2 (**corrected 2026-11-21**, LEMMA-P-GATE §8: FC1 on a vertical strip of width t needs `tet` injective on width 2t, certified width 4 (Arb, `kneser_strip_cert.py`, conditional on CE's lemma check); NUM to t*/2 = 2.2235; for t > t*/2 a vertical-strip chart violates FC1 at the top, checked at 𝔈³, 𝔈⁴; on (t*/2, t*] the exponent is admissible and existence on a slanted region is open); no chart on (t*, 5.026) ∪ (8.315, ∞) (THM); open: the second window 5.026 ≤ t ≤ 8.315 (incl. 𝔈^6, 𝔈^7, 𝔈^8) and a certified strip | LEDGER §83–84; `~/book/numerics/kneser_strip_width.py`, `kneser_theta1.py`; diamond.svg O7 | probe the k = 1 chart of 𝔈^6 (pent_K mechanism); certify width 4.4 |

## Level 1 — rank (*Hyperoperations*, *Uniqueness*, *Linearisation*)

| id | problem | canonical statement | status | prior routes / other cone | next action |
|---|---|---|---|---|---|
| **CR** (was R1) | coherence: a class `𝒦 ∋ exp` closed under promotion with TK-type uniqueness | *Hyperoperations* `conj:closed`; restated *Uniqueness* §9 item 1 | **reduced 2026-09-29** (`SELECTION.md` §4b): (CR-I) Kneser regime at the (α)-pair of every type-I step — checked rank 4 (classical), rank 6 on `pent_L` (computed: `z₆ = −2.25975+1.38442i`, repelling, arg > 0); (CR-F) the AG bit at every type-F step | TK needs no real fixed point, so fails at even ranks (*Uniqueness* atlas TR12 — wording to re-check, see AG) | AG first |
| **AG** (was R2) | agreement: is the PT2 pentation (regular at `q_4`) the PT1 one? | *Hyperoperations* `prob:evenselect`; restated *Uniqueness* §9 item 2 | **active** — `plan/GLUING.md` | **answered numerically: no** (`M_4` not a translation, `|c_1| = 9.44·10⁻⁶`); conditional proof Step 3′; domain-relative uniqueness Thm 4.1 = ocac `TKUniqueness.lean` Criterion 1 transposed to `tet` at `P` — *state it as that*. Withdrawn: GLUING Step 3 (half-plane holomorphy is false). Hardy chart = meaning-of-canonical only (record `PROPOSALS.md` §(iii); not the refuted end ladder, see GLUING Step 1) | (a) existence of `pent_K`; (b) **reduced 2026-09-27** (GLUING Step 6) to Conjecture U7 — far-right values ⊆ post-singular set of `tet` — plus a monodromy check at `[b_{F_1}]`; refuted route: Paulsen–Cowgill half-plane transposition (`tet(ℍ) ⊄ ℍ`); (c) certify univalence (Arb toolkit now exists, `~/book/numerics/.venv`); (d) re-read TR12 against TK; (e) **criterion choice, `plan/SELECTION.md`**: Kneser's two characterisations — (α) the fixed point the inverse map pulls ℝ to, (β) convergence at `±i∞` — give PT2 and PT1 at rank 5; open sub-question (α∧β) |
| **HB** (was R3) | hyperbolicity at every even rank: `H_n′(q_n) > 1` | *Uniqueness* §9 item 3 | open; **rescoped 2026-09-29**: needed only by rule (α) (`SELECTION.md` §4b) | `q_4`: multiplier `6.4607` (computed) | — |
| **RS** (was R4) | canonical continuous rank: a rank semiflow on ranks `≥ 3` | *Hyperoperations* `conj:canonical`; *Uniqueness* `conj:rankanalytic`; hypothesis (F) | open | rank 0 unreachable (*Hyperoperations* Thm 6.5; *Linearisation* §9 multiplier `−1`) — do not route through `σ` | needs CR |
| **HR** (was R5) | the half-rank value `H_{7/2}(2) ∈ (e², e^e)` | *Hyperoperations* `prob:halfrank`; *Uniqueness* §9 item 9 | reduced | `~/book/lab/FINDINGS.md` §5: `H_{7/2}(2) = H_{5/2}(e)`. **2026-09-27: the bracket itself is open** — it is monotonicity in `z` across a strip, which *Hyperoperations* Prop 3.3 (unit rank steps only) does not give; *Hyperoperations* had cited it as a consequence (corrected, table row moved to open) | a proof of monotonicity in `z` for a chosen semiflow; no digit is known. **Lab 2026-10-06** (`~/book/lab/mejdi.pdf`, not a paper): the bracket needs only monotonicity of `z ↦ H_z(2)` (pointwise axiom M4); a ladder satisfying it exists for every `a ≥ 2` (explicit, rank-ordered on `[a,∞)`); and under axioms pointwise in rank the bracket is **sharp** — every value in `(e², e^e)` occurs (strip reparametrisation `z ↦ ⌊z⌋+ρ({z})`), so a selection must compare ranks at non-integer distance, i.e. something like (F) |
| **JC** (was R6) | continuity across the transitions (joint continuity in `(z,x)`) | *Hyperoperations* `prob:transitions` | open | *Linearisation* Prop 10.1 assumes a transversal tangency here | — |
| **CX** (was R7) | complex rank | *Hyperoperations* `prob:complexrank` | open | — | — |
| **TE** (was R8) | two regular iterations below `η` | *Uniqueness* §9 item 4 | open (choice); **weak form closed 2026-10-31/11-01**: no C¹ root at both ends for any 1 < b < η (twoends, machine-read); **reformulated 2026-09-29** as the Mather invariant of `E_a` on `[p,q]`, (α) picks `q` (`SELECTION.md` §4b; lit. pass owed) | Li 2026 (preprint): the two Koenigs rules differ near η (`B₁ ≠ 0`); the continuation of ⋄ in `b` is **not real** below η (`Im K^W_{√2}(1/2) = −1.189·10⁻⁴⁸`) | `~/book/record/REAL-ENDS-SELECTION.md` (separate project) |
| **RI** (was R9) | inhabitation: is any half-iterate of `exp` resurgent? | *Uniqueness* §9 item 5 | **owned elsewhere** (in part) | ocac: resurgence closed at function level (D3); `A-GUC` conjecture, residual rewritten 2026-08-27 (no known obstruction); refuted D2 | check `registry.yaml` `A-GUC` first |
| **SB** (was R10) | the strip bound in the corrected periodicity rigidity | *Uniqueness* §9 item 6 | open | atlas TR6 | — |
| **HM** (was R11) | global uniqueness for the height matching field | *Uniqueness* §9 item 7 | open | atlas TR10–TR11; ocac PR5 (height coordinates) closed | check ocac PR5 nodes |
| **DP** (was R12) | the damping criterion for PT2 at `q_4` | *Uniqueness* §9 item 8, §`sec:criterion` | open | computable | — |

### The tangent theory (*Linearisation*, conditional on (F))

| id | problem | canonical statement | status |
|---|---|---|---|
| **BL** (was T1) | the boundary layer at a transition | *Linearisation* `prob:bl` | open |
| **AM** (was T2) | admissible modes | *Linearisation* `prob:modes` | open |
| **TC** (was T3) | the sharp transport constant | *Linearisation* `prob:sharp` | open |
| **SS** (was T4) | a scale of spaces for the whole tower | *Linearisation* `prob:scale` | open |
| **NA** (was T5) | non-autonomy | *Linearisation* `conj:nonauto` | open |
| **OS** (was T6) | transport determines the family up to one seed | *Linearisation* `conj:determine` | open |

## The base axis (*Bases*)

| id | problem | canonical statement | status | prior routes | next action |
|---|---|---|---|---|---|
| **RO** (was B1) | the rank order on `[2, e)` | *Bases* Thm 4.3 | **closed 2026-09-29** | upper order possible iff `a ≥ 2` (sign at `x = 2` is `sign(a−2)` for every seed, Prop 4.2); lower order for ranks ≥ 5; rank 4 vs 3 both orders iff `a ≥ e` | — |
| **CB** (was B2) | the cascade of critical bases | *Bases* Thm 5.5, §6 (1) | **reduced 2026-09-29**: shape proved for every family (`η < b* ≤ a₄ ≤ a₅ ≤ ⋯ ≤ 2`, ends attained, via propagation Lemma 5.1); values need a family | refuted: `a_n → e`, `a_4 ≤ 1.5596` (*Bases* Rem 3.3); lives on `(η, 2)`. **Prior numerics for the Kneser-type family** (*Bases* Rem `prior`): `a_4 ≈ 1.6353` (TK 2012), `1.635 / 1.738 / 1.799` for ranks 4/5/6 (Tetration Forum 2017) | choose the family `F_{n,a}` (a decision) |
| **LB** (was B3) | bases `≤ η`, the parabolic base, `a < 1` | *Bases* Thm 5.2, Prop 5.4, Rem 5.7 | **closed 2026-09-29** for increasing rungs; `a < 1` only through `a^{a^x}` (§6 (4)) | `lim s_n` set by the seeds (Thm 5.3: `a` attainable, and any lower bound `< min(2, a^a)`); attainable set open (§6 (2)) | — |
| **TA** (was B4) | the `a = 2` tower anomaly: shadow of Thm 2.5 or numerology? | `~/book/lab/FINDINGS.md` §3 | **closed 2026-09-27: numerology** | the discrete comparison's real threshold is `t_b → ≈ 2.158` (`t_2 = 2.0973`), not `2`; both thresholds lie in `(2,3)` | — |
| **KB** (was B5) | ⋄ for `bˣ` and the class-A theorem: `∃! 𝔄⋄` for `bˣ`, `e^{1/e} < b ≤ b_⋄` (none beyond, Thm `thm:base-axis-ends`), and for which other maps | `~/book/record/KNESER-INPUT.md` (interface, audit); roadmap `~/book/record/BASE-B.md` | **active (Lean cone)**. Interface `KneserInput f` (Lean, 2026-10-20): KI1 exponential type, KI2 `0 < Im L < π/2`, KI3 `Re L < e^c` in normal form `𝔈_c = exp(z+c)`; all other fixed-point facts derived, reach included. **Proved:** `kneserInput_base` (`b ∈ [2.3, 4.5]`), `kneserInput_base_wide` (`[2.21, 4.75]`, 2026-11-19), `kneserInput_base_19` (`[1.9, 4.75]`, 2026-11-20; ocac_base Bridge), UQ1 for every map, both sides of XP at `c = 0`. **XP PROVED** in `~/ocac_base` (2026-11-05, `X8aChart`, `X8aDiamond` for every `KneserInput`); ST1 certified on `[1.9, 4.75]` (2026-11-07/19/20). Open: UQ2 (stated only); off the window, see ST1. Geometric window of the chain `(1.88394, e^{π/2})`. Audit verdict: the chain is no more general than the exponential family; another class-A map needs the fundamental domain as data (KNESER-INPUT §6) | TR3–TR7, TR9 (Lean/Arb, BASE-B); certificates KC1/KC2 Arb on `[2.3, 4.5]`; Li 2026 (joint holomorphy in `b`, preprint) — not a ⋄ statement; Paulsen–Cowgill assumes item 4 (LIT §3a) | the port (KNESER-INPUT §5); separate, non-blocking: TR9 thresholds, openness at `e` (`OPENNESS-E.md`), XP3 emission |

| **BN** (was B6) | the bottleneck law for the tower thresholds `ⁿt_n = n` | *Bases* `conj:bottleneck` → book Thm `thm:bottleneck`, Cor `cor:bottleneck-error` | **closed 2026-10-26** (hand, unread): limit `2π²η/e` as conjectured; `O(n⁻³)` false; third term `𝔄₋(n) + K`, `K = 1 − 𝔄₊(η) = −3.3626305` NUM | `lab/bottleneck.pdf`; numerics `numerics/counterexamples` | independent reading; optional rate `O(1/n)` |

## The disc condition

| id | problem | canonical statement | status | prior routes | next action |
|---|---|---|---|---|---|
| **DS** | is `|ℓ − πi| ≤ π` necessary for a good chart whose image is not strip-like? | book Prop `prop:disc-not-necessary` | **answered: no** (2026-10-26, hand; given Kneser's construction at every base, TK 2009 preprint Cor 1): Kneser's Ψ_b on TK's initial region G_b (segment [L̄_b, L_b] + its image arc) is good in every respect, image slanted along −ℓ̄_b, collision distance 2π/Im ℓ_b > 2; for b > b_⋄ its exponent is outside the disc. So the disc in Def (I) is a *choice* (vertical strips + branch uniqueness) | `trappmann2009slog` (new bib key) | DE3; BR |
| **BR** | which exponent without the disc: can one end carry good charts with exponents ℓ and ℓ + 2πik? | book Problem `prob:branch-without-disc`; Thm `thm:exponent-forced` | **answered on 𝒦_DW, no** (2026-10-30, hand, unread; `plan/SCOUTS-2026-10-30.md` §3): every good chart has exponent ℓ_R(f), a winding invariant of the real axis; off 𝒦_DW it reduces to a band lemma. Earlier text: **open** (2026-10-26). Radial regions (boundary meeting q along fixed directions) avoid collisions iff Im ℓ ≤ 2π, which picks 0 < Im ℓ ≤ 2π; are all good regions radial up to chart-preserving changes? | Thm `endchart`(iii) (disc ⇒ unique) | needed only if DE3 drops the disc |

## Workspace-only

| id | problem | where | status |
|---|---|---|---|
| **AH** (was W1) | the address space has a hole — "an open problem in disguise" | `~/book/lab/FINDINGS.md` §6 | open; read before assigning a paper home |

---

## Change log

- 2026-09-26 — created. AG entered as active with the GLUING results. Duplicates collapsed:
  *Uniqueness* §9 items 1, 2, 9 are CR, AG, HR; *Uniqueness* `conj:rankanalytic` is RS.
- 2026-09-27 — **CO** (other cone): TR1 / KC1 certified in Arb ball arithmetic, `~/book/numerics/kneser_x1_arb.py`,
  `LEDGER.md` §34. Lean emission still owed; status of CO unchanged.
- 2026-09-27 — step 2 (*Bases* literature check, web/arXiv/forum only — not MathSciNet): the ladder
  theorem (threshold 2) and Prop G: no prior found. The window's constant was seen numerically for one
  tetration (TK 2012: `b ≈ 1.6353`; forum 2017: `≈ 1.635`), never characterised; added as *Bases*
  Rem `prior`, refs `trappmannkouznetsov2012`, `sheldonison2017`. CB gains the forum's cascade values.
  "lit. unchecked" tags kept until a MathSciNet/zbMATH pass.
- 2026-09-27 — **AG** (b) reduced: GLUING Step 6. Paulsen–Cowgill's route checked and refuted for `tet`
  (`tet(ℍ) ⊄ ℍ`, witness `z = 2 + 0.0716i`); far-right singular values conjectured = post-singular set
  `{tetⁿ(L), tetⁿ(L̄)} ∪ {P, P̄}` (U7); TR12 sharpened: for `exp` the post-singular set is real, for `tet`
  it lies in `ℍ ∪ ℍ̄`. Next: the monodromy check at `[b_{F_1}]` on `pent_K` (finite computation).
- 2026-09-27 — **HR**: *Hyperoperations* Problem 7.4 derived `e² < H_{7/2}(2) < e^e` from Prop 3.3, which only
  compares rungs one rank apart; the bracket is interleaving (monotonicity in `z`) and is open. *Hyperoperations*
  problem text and summary table, *Uniqueness* §9 item corrected; both rebuilt.
- 2026-09-27 — **TA** closed as numerology (FINDINGS §3). **CO** (other cone, pointer only): the tiling
  obligation's numerical input *is* TR1's chord extent (`hgen` of `disjoint_translate_of_generator_extent`);
  the GR120 40×12 orbit file has no consumer (`certified_log_step_of_brackets` is used only by the worked
  example), so STATE's "tiling, ~45 min" is a stale double count. TR1 emission re-costed: `r₀ = 10⁻²`,
  tol 0.3 → 4 272 certified logs (LEDGER §34).
- 2026-09-28 — **CO** (other cone, pointer only): KC1 emission parts A–C done in `~/ocac_2` (LEDGER §35):
  `problemK1_of_disc_certificates` proved vacuous and replaced; `L` enclosed to `2·10⁻⁷` in Lean;
  spheres covered by 84 boxes. Part D (per-box `χ` enclosures, ~5.4k certified steps) owed.
- 2026-09-28 — **CO** (other cone, pointer only): **KC1 / TR1 machine-checked**, `kneser_x1_certified`
  (`~/ocac_2/OCAC/X1Emit/Final.lean`, axiom-clean), LEDGER §36. The PR6 critical path loses TR1 and the
  tiling numerics; remaining: Band's two crude containments + maximum principle, puncture regime, `V ≠ ℂ`,
  ST1, CH15.
- 2026-09-28 — papers renamed (series *Fractional Iteration and Hyperoperations*; README §Renaming);
  register ids unchanged. **AG**: *Uniqueness* `prop:differ` refined — hypotheses made explicit
  (regularity of `F` along `γ + 1` to `z_0`; `tet`'s asymptotics at `i∞` from HD), proof now says why
  every `slog` branch blows up at `L`; `M_4⁻¹ = A_L ∘ pent_K = id + θ` stated. An external restatement
  was reviewed (GLUING.md, before Step 2): correct in substance, four errors, nothing new.
- 2026-09-28 — vocabulary pass on all seven papers' abstracts and 33 section/theorem names (standard
  terms: Abel equation, hyperoperation/hierarchy, initial function, superfunction step, uniqueness
  criterion); *Bases*' "ladder theorem" is now **the alternation theorem** (label `thm:ladder` kept).
- 2026-09-29 — **AG** (e) opened: `plan/SELECTION.md` (choosing between criteria). Rank-4 Kneser has two
  characterisations, (α) the inverse-basin fixed point and (β) convergence at `±i∞`; at rank 5 (α) → `q₄`
  LP2, (β) → `P` LP1. Kneser's construction at `q₄` returns `pent_L` (sketch). Fixed-point menu of `tet`
  computed (`tet_fixed_points_wide.py`, `_count.py`): `P` the only attracting one, `q₄` the only real one;
  plus repelling complex `Q_j` for `Re ≳ 2.9`, 16 of them already in `Re ∈ [3.2, 3.5]`. Note:
  `tet_fixed_points.py` still imports `papers/construction/code` (pre-rename path) and no longer runs.
- 2026-09-29 — reformulation pass (`SELECTION.md` §§4a–4b). **AG** reduced to (α∧β) at the type-F step
  (real pentation → `q₄` at `±i∞`, branch `k = ±1`), with a necessary condition; **CR** split into (CR-I)/(CR-F),
  (CR-I) computed at rank 6 on `pent_L`: `pent_L⁻¹` pulls ℝ (via the line `Im w = T/2`) to the repelling
  `z₆`, Kneser's regime; `pent_L` also has an attracting `w₆ = 1.05778+1.54561i`. **HB** rescoped to rule (α).
  **TE** recast as a Mather invariant. *Uniqueness* §8's `m* = 2.248184` disagrees with `2.24817449`
  (`pent_L_fixed_points.py`, stable to `3·10⁻⁸`) — to check before correcting the paper.
- 2026-09-29 — **AG** (e): (α∧β) **empty in the TK class** (`SELECTION.md` §4c, proof sketch): a holomorphic
  superfunction tending to a real fixed point with multiplier `λ > 0` at `+i∞` is never injective on a width-1
  strip (`Re(2πi/ℓ_k) ∈ (0,1)` for every decaying branch; Hurwitz). Holds at every type-F step, so there (α) and
  TK-(β) are incompatible; what is left of the one-bit choice is existence of each side. Second external proposal
  reviewed there.
- 2026-09-29 — *Uniqueness* §8 gains **Thm `thm:disc`** (strip injectivity confines the end exponent to
  `|ℓ − πi| ≤ π`) and **Cor `cor:realend`** (no TK-type criterion at a real fixed point with multiplier `> 0`);
  full proofs (periodicity + Laurent estimate, then Rouché). Rebuilt, 13 pp. Closes AG (e)'s (α∧β) in the TK class.
- 2026-09-29 — papers upgraded with the day's results. *Uniqueness*: abstract, §3 (odd promotions look like rank 4),
  §8 (the (α)/(β) reading; computed census + rank-6 box), atlas TR12, open problems (item 2 rewritten, new item 3:
  converse of Thm 8.3); §8 renumbered (basin 8.3→8.5, differ 8.4→8.6). *Hyperoperations* Rem `evenselect`, *Framework*
  §7 + catalogue, *Abel* §5 (only `P` is attracting), README, GLUING pointer. All seven build; no unresolved refs.
- 2026-09-29 — section-1 pass (PLAN "what's next"). Import paths fixed (`pent_kneser.py`, `tet_fixed_points.py`; both
  reproduce). `λ > 1` **reduced**, not certified: *Uniqueness* Lemma `lem:mult`, `tet′(q) = tet′(q+2)e^{−q−e^q}`, so
  `λ > 1` ⇐ `tet′ > 0.5315` on `[0,1]` (computed min `1.0918`, factor 2); certification needs certified `tet` (owned by CO).
  Literature (web/arXiv/forum, not MathSciNet): Thm 8.3 / Cor 8.4 — no prior found; **PT2 = the forum's pentation and
  `z₆` + Kneser-type hexation at it are sheldonison 2017** (thread 1177) — cited, `sheldonisonhex2017`; *Uniqueness* V-flag
  in §3 resolved. Rule (α) is the forum's practice; the new content is why it is forced.
- 2026-09-29 — **Part I rebuild started**: the object of the series is the orbit space `Ω_f` with its ends; draft
  `abel/abel_next.tex` (§§1–2 written, 6 pp; §§3–8 planned in the file). Swap with `abel.tex` and renumber citations
  of Part I only when complete.
- 2026-09-29 — Part I draft complete (`abel/abel_next.tex`, 11 pp, 8 sections): general-`f` versions of the rigidity
  theorem (TK), tail lemma, basin obstruction, disc theorem + corollary; new Thm `nogo` (no real-analytic-equivariant
  half-iterate, proof via the centraliser of `T_1`); Prop `regular` (regular iteration ⇔ holomorphic iterates at the end);
  transition map `M` (Mather-type); tangent structure (kernel = periodic, cokernel 0). Not yet swapped in.
- 2026-09-29 — **Part I swapped in** (`abel/abel.tex` = *The Orbit Space of a Map*, 11 pp; old version archived in
  `~/book/sources/composition/archive/`). Citations renumbered across Uniqueness, Linearisation, Framework, README,
  `fundamental/`. *Uniqueness* 8.1–8.5 now specialisations of *Abel* 4.4, 5.1, 6.1–6.3 (proofs point there; numbering
  kept). `fundamental/README.md` §6 "Home" rule updated. All seven papers build; no unresolved references.
- 2026-09-29 — notation standard v1 (`plan/NOTATION.md` §7) written and applied to *Abel* (test pass, 11 pp, clean).
- 2026-09-29 — *Bases* extended to 10 pp: §4 the rank order (RO closed), §5 propagation, below-`η` regime, parabolic
  base, the cascade for every family (CB reduced to the choice of family; LB closed for increasing rungs). Checks in
  `bases/code/rankorder_check.py`. Framework catalogue updated.
- 2026-09-30 — **CO** (other cone, pointer only): KC2 steps 1–2 machine-checked in `~/ocac_2` (`BandBranch`,
  `K2ChordRegion`; LEDGER §38): band fixed at `[−π/2 − ½, Im L − π/2 + ½]`; chord, corner, arc strip from KC1 alone.
  Correction: the old tiling route's `hS` is false at the puncture, so obligation (1) = KC2 ∧ QT1. Owed: collar
  connectivity, exhaustion assembly, seam-strip + puncture numerics.
- 2026-09-30 — **CO** (other cone, pointer only): CH15/QT4 discharged in `~/ocac_2` (`Q4FromSeam`, LEDGER §39):
  injectivity of the reflected chart is the open mapping theorem; `reduction_theorem_of_seam` drops QT4 and
  asks the seam for `SeamData ∧ SeamExtension`. Obligation (2) is now closed modulo the seam (ST1/QT3).
- 2026-09-30 — **CO** (other cone, pointer only): QT2 (`V ≠ ℂ`) proved from `hfib` in `~/ocac_2` (`Q2FromFibres`,
  LEDGER §40): the omitted value is the seam's boundary value at `1/2`. `reduction_theorem_of_split_seam`:
  `K2 ∧ Q1 ∧ Seam ⟹ AbelChartData exp` — three antecedents left.
- 2026-09-30 — **CO** (other cone, pointer only): KC2 assembled in `~/ocac_2` (`K2Assembly`, LEDGER §41) from two
  certificates (seam strip — Arb-certified, emission owed; puncture semicircle — uncertified). Top-level:
  `reduction_theorem_of_certificates`: seam-strip cert ∧ puncture cert ∧ QT1 ∧ Seam ⟹ AbelChartData exp.
- 2026-09-30 — **CO** (other cone, pointer only): both KC2 certificates emitted and machine-checked; KC2 proved
  (`problemK2_certified`, LEDGER §43). Top: `reduction_theorem_Q1_seam`: QT1 ∧ Seam ⟹ AbelChartData exp.
  `framework.tex` §8 paragraph and `fundamental/README.md` §5 table updated.
- 2026-09-30 — *Bases* §5: Thm 5.3 (the limit `s_∞` of the decreasing fixed points is set by the seeds; `a` attained,
  lower bounds up to `min(2, a^{a−θ})`, sharp for the piecewise-linear family) and Prop 5.6 (any odd number of fixed
  points of `tet_a` in `(−2,−1)`, every base: the old "pair inside the bracket" question, answered yes). Remark on
  `a < 1` gains the oscillation around `x*`. Renumbered: parabolic 5.4, cascade 5.5, small bases 5.7.
- 2026-09-30 — **AG** (e): `SELECTION.md` §2 extended — restricted equivariance (each principle under the
  stabiliser of its own data) as a possible structural reason for the rank-5 split; the transition
  `𝔏_(α)(𝔊(Ψ_β))∘Ψ_β⁻¹` is GLUING's `id + θ`. Also recorded: the integral form `Ψ′ = 1/V` (Julia's iterative logarithm),
  candidate remark for *Abel*. Prior record checked: *Abel* Thm `nogo`, *Framework* Prop `conj`, SELECTION §2.
- 2026-09-30 — *Bases* extended to 12 pp: §2 the base as a parameter (Lambert fixed points, table; `Im L_a > 1` iff
  `a ∈ (1.48970, e^{π/2})`, `L = i` at `e^{π/2}`), §7 the base under the level step (rank 3: crossover `ln a/ln(1+1/a)`,
  18/64 cells; rank 4: argument wins for `a ≥ 3`, base for `a = 2`, `b ≥ 2` — proved). **TA** confirmed numerology
  (the `a = 2` rank-4 exception is `3³ > 2^{2²}`, not Lemma `four`). *Speculative* Thm `barch` corrected to a window.
- 2026-10-01 — **CO** (other cone, pointer only): LEDGER §44 reduced QT1 to `hpath` (connectivity of puncture
  returns); **`hpath` is false as stated** (LEDGER §45, numerical): tile returns from `B(1, 1/1000)` exist at
  `r = 6, 7, 11, 16`, where the anchor set `G_r` is empty. QT1 itself holds at every return tested (`w = −1, −2`,
  equal to `−round(r·arg L/2π)`); candidate repair anchors at the corner `L`. PR6 = QT1 ∧ Seam; row CO's critical
  path (TR1, Band, `V ≠ ℂ`, ST1, CH15, tiling) is superseded by LEDGER §§43–45.
- 2026-10-01 — **CO** (other cone, pointer only): the corner-`L` anchor of §45 is refuted too (`R_7`, `R_16` have
  island components around `1`; LEDGER §46). New route for QT1, numerically confirmed (407/407) and sketched:
  on `ℍ` slit along `{sL, s ≥ 1}` the winding is a visit count, `w_r(t) = −#{j < r : logʲ t ∈ W}`, and every
  puncture return visits `W`. Owed: the extended branch, the two one-step integers, two elementary orbit facts.
- 2026-10-01 — **CO** (other cone, pointer only): a proposed shortcut for QT1 — `χ(D)` in a half-plane, so
  `w = −round(r·arg L/2π)` on all of `R_r` — is refuted at `r = 8` (LEDGER §47; it contradicts GR209). The visit
  count of §46 was reproduced independently and stays the route; the slit half-plane is star-shaped about `L/2`.
- 2026-10-01 — **CO** (other cone, pointer only): QT1 machine-checked from the hypothesis `SlitBranch`
  (`~/ocac_2/OCAC/Q1VisitCount.lean`, LEDGER §48): the winding is minus the number of visits to `W`, and both
  kinds of puncture return visit it. PR6 = `SlitBranch` ∧ Seam; `SlitBranch` is an existence statement about the
  continued chart logarithm, not proved.
- 2026-10-01 — **CO** (other cone, pointer only): **QT1 machine-checked** (`problemQ1_certified`,
  `~/ocac_2/OCAC/Q1SlitBranch.lean`, LEDGER §49): the extended branch is `Log(−(z−L)/L) + log(χ/(z−L))`, the
  one-step integer is `−1` exactly where `arg p + arg q ≤ −π`. Top theorem `reduction_theorem_seam`:
  **Seam ⟹ `AbelChartData exp`**. PR6 owes the seam only.
- 2026-10-01 — papers upgraded with the day's result. *Abel* Prop 4.5 (the winding of an orbit segment: `χ = (v−q)e^H`,
  the integer read off the factor `v − q`; 12 pp). *Half-exp* Prop 8.8 + Rem 8.9 (`log χ` along orbits of `log`: the
  winding is minus a visit count; the estimate at `z = 1`; 30 pp). *Framework*: Example `ex:kneser`, the §8 status
  paragraph (one named statement left), programme table, catalogue (two rows). README, `fundamental/README.md`,
  `fundamental/ABEL.md`, PLAN, LAYERS, `refs.bib` (Part I's title). Row CO rewritten. All eight build, no unresolved refs.
- 2026-10-01 — **CO** (other cone, pointer only): audit build passed (8551 jobs). Seam strategy recorded, LEDGER §50:
  heights `Im Ψ → 0` at the real points by fibre rigidity (at `1`: the visit count), then Schwarz reflection without
  assumed continuity, via a primitive. A plan, nothing proved.
- 2026-10-01 — **CO** (other cone, pointer only): strategy tree upgraded (`~/book/strategy-tree`): registry nodes
  GR231–GR247 for LEDGER §34–§50, 30 older nodes discharged or superseded, `STATE.md` no longer stale. **Correction to
  the seam plan** (LEDGER §50, node GR247): the reflection step is already proved (GR170, GR184); what the seam owes is
  the boundary limit of `h` off the puncture, the puncture, the assembly and the hypothesis interface.
- 2026-10-01 — **CO** (other cone, pointer only): the seam is split into registry nodes GR248–GR251 (boundary away from
  `1`, the puncture, assembly, the interface). One-page status: `~/book/record/SEAM.md`; maps:
  `~/book/strategy-tree/progress.svg`, `seam.svg`, and two canvases in the Obsidian vault.
- 2026-10-02 — **CO** (other cone, pointer only): ST1 split by interval (GR252–GR254). Its real content is one lemma — the
  limit of `h` at a general real point, now hard-wired at `p = 1/2`; the three ranges are domain bookkeeping
  (`~/book/record/SEAM.md`).
- 2026-10-02 — **CO** (other cone, pointer only): seam ST1's limit machine-checked (`seam_reach_off_puncture`,
  `~/ocac_2/OCAC/SeamLimit.lean`, LEDGER §51): at every real `p ∈ (Re L, ‖L‖)`, `p ≠ 1`, the quotient map has a
  nonzero limit on `∂V`. The interface (ST4) is now the gate for the rest of ST1 and for ST3.
- 2026-10-02 — **CO** (other cone, pointer only): seam ST4 done (`SeamContract`, `reduction_theorem_seam_contract`,
  `~/ocac_2/OCAC/SeamInterface.lean`, LEDGER §52), and with it `Im Ψ → 0` at every real `p ∈ (Re L, ‖L‖)`, `p ≠ 1`.
  The seam owes: the points `p ≤ Re L`, the puncture `p = 1`, and the assembly.
- 2026-10-02 — **CO** (other cone, pointer only): **PR6 closed, audit build pending.** `abelChartData_exp :
  Nonempty (AbelChartData Complex.exp)`, no hypothesis, standard axioms (`~/ocac_2/OCAC/SeamAssembly.lean`, LEDGER
  §53–55; registry GR257–GR259, GR4 discharged). The seam: height `→ 0` at every real point (off the puncture by a
  boundary limit of `h`, at the puncture by properness without a limit), then harmonic reflection. Uncommitted;
  not independently read. Row CO and the papers' status paragraph are to be updated once the audit passes.
- 2026-10-02 — **CO**: audit build passed (8556 jobs, 1330 pins); row CO rewritten; *Framework* §8 status paragraph and
  `fundamental/README.md` updated (the development now constructs the chart; the papers still cite Kneser 1950 and
  keep HD as a hypothesis). `~/book` strategy tree, `STATE.md`, maps regenerated. Open decision recorded in row CO.
- 2026-10-02 — **CO**: committed. `~/ocac_2` 0782b6d (branch `p6-k1-k2-q2-q4`); `~/book` branch `p6-closed` (record,
  registry GR231–GR259, maps as a chapter of `main.pdf`). Not merged, not pushed.
- 2026-10-02 — papers brought in line with the closed construction. *Speculative* §9: the theorem that reduced the
  puncture to connectivity of returns was false (it cited `problemQ1_of_return_paths`, whose hypothesis is refuted);
  replaced by the visit count and the final statement (`abelChartData_exp`); L12 reworded; the ladder integer is now
  stated, not measured. *Hyperoperations* (HI): a sentence on which clauses are formalised and which is open (22 pp).
  *Uniqueness* P1, *Half-exp* Rem 8.9(c), `refs.bib` (`ocac2` is a construction, not a reduction), README, PLAN.
  **Correction:** *Framework* §8 and README said the development, once closed, would turn "one hypothesis in
  Half-exp" into a theorem. It does not: HD asks for an invariant domain of holomorphy (CD, *Half-exp* Problem 8.7),
  which a chart near the real segment does not give. Both now say so. All eight papers build, no unresolved refs.
- 2026-10-02 — **CO**: landed. `~/ocac_2` and `~/book` `master` fast-forwarded to the PR6 commits. No remotes.
- 2026-10-02 — **CO**: the constructed chart is orbit-closed on its region and unique there (`OCAC/KneserOrbitClosed.lean`:
  `orbitClosed_reflectExtend_seamExt`, `abelChart_exp_unique`; LEDGER §57, registry GR261). Scope: same region, same
  base point, competitor orbit-closed; not uniqueness of the half-iterate, and HD in the papers is untouched.
  Row CO corrected: uniqueness was not "already proved from `AbelChartData`" before today. Uncommitted in `~/ocac_2`
  and `~/book`. Next in that cone: restate the half-iterate existence without `MapsTo exp U U` (false for this `U`).
- 2026-10-02 — **CO**: Theorem A restated and discharged for `exp` (`OCAC/KneserHalfIterate.lean`,
  `exists_holomorphic_halfExp`; LEDGER §58, registry GR262): a holomorphic half-iterate on an open set containing the
  real segment `(Re L/2, Re L)`, anchored to Kneser's chart, `φ∘φ = exp` there, the same for every orbit-closed
  `Criterion1` chart on that region. The original Theorem A hypotheses are machine-checked false at the chart. Local
  only — **CD / HD not addressed** (no invariant domain, no statement on the real line). Uncommitted.
- 2026-10-02 — **CO**: the corner uniqueness theorem of the other cone (`exists_abel_diff_const_near_corner`,
  "`ker T = ℂ`") is vacuous: an Abel chart cannot contain the fixed point `L` (machine-checked,
  `OCAC/CornerUniquenessVacuity.lean`; LEDGER §59, registry GR263). `fundamental/README.md` §5 said "closed
  (`ker T = ℂ`)"; corrected to the uniqueness that is proved (same region, orbit-closed). `~/book/paper/abel-kneser.tex`
  rewritten as a red/green diff view, awaiting reading.
- 2026-10-03 — **CO**: post-PR6 work landed on `master` in both repos (`ocac_2` c431f1a). Papers brought in line:
  *Hyperoperations* (HI) said both of its first two clauses "have been formalised" — overstated; now says a part of
  each (the chart, not `tet` on `(−2,∞)`; uniqueness on the chart's region). *Framework* §8 and *Uniqueness* §2, §7
  name the uniqueness and the local half-iterate. `PLAN.md` §0, §8 no longer say the development turns HD into a
  theorem. All eight build, no unresolved references.
- 2026-10-03 — **CO** (other cone): Kneser's chart continued to all of `ℝ` by the Abel equation, and the pieces
  shown to agree (`OCAC/KneserRealAbel.lean`, `exists_kneserRealAbel`; LEDGER §60, registry GR264). Step 1 of 3
  toward Kneser's theorem on `ℝ`; regularity and monotonicity on `ℝ` and the half-iterate on `ℝ` are not done.
  CD / HD unchanged.
- 2026-10-03 — **CO** (other cone): **Kneser's theorem machine-checked** — a real-analytic, strictly increasing
  half-iterate of `exp` on `ℝ`, canonical in the constructed chart (`OCAC/KneserRealAbel.lean`,
  `KneserRealAbelRegular.lean`, `KneserHalfExpReal.lean`; `exists_kneser_halfExp`; LEDGER §60–62, GR264–GR266).
  The papers still cite Kneser 1950 and say the development is internal and unaudited; whether to change that is
  the author's decision. **CD / HD unchanged**: an invariant domain of holomorphy is not proved.
- 2026-10-03 — **CO** (other cone): Kneser's `tet` machine-checked (`exists_kneser_tet`, GR267, LEDGER §63) — the first
  clause of (HI). Papers refined: *Framework* §8, *Hyperoperations* (HI), *Uniqueness* P1, *Speculative*, *Half-exp*
  Rem 8.9(c), README, `fundamental/README.md`, `PLAN.md`, `LAYERS.md`. Kneser stays a citation; HD/CD open.
- 2026-10-03 — **CO** / **CD** context: *Half-exp* §4 now constructs the canonical rung from Kneser's chart on one
  fundamental interval (Prop 4.2, Def 4.3, Rem 4.4; read and accepted by the author). Only the chart is imported;
  HD unchanged. Book paper `abel-kneser.tex` §9 (Kneser's theorem) accepted.
- 2026-10-03 — *Half-exp* cut from 32 to 8 pp at the author's request: §1 states the function and what it does (Thm 1.1);
  §§2–6 keep the classification, smoothness, the canonical construction, shape, the complex plane. Dropped: rung-by-rung
  displays, status tables, dynamics (invariant measures, escape times, integrals), left-tail expansion, selection-range
  details. The full version is `halfexp/archive/halfexp-full-2026-10-03.{tex,pdf}`. Cross-references renumbered:
  Prop 8.8 → 6.5, Problem 8.7 → 6.4, Thm 8.6 → 6.3 (*Framework*, *Hyperoperations*, *Speculative*, *Abel*,
  `fundamental/ABEL.md`, `PLAN.md`). All eight build.

- 2026-10-04 — literature pass (arXiv Jun 2025–Oct 2026, web, forum), `plan/LITERATURE-2026-10.md`. No
  register problem closed. **AG** (a), at rank 3 only: Padgett 2022 (arXiv:2211.06736) makes every strictly
  increasing real-analytic solution of `E(x+1)=e^{E(x)}` Hardy, not just Kneser's (her proof is generic
  in `E`). With GLUING Step 1(a)'s lemma, no solution lies in `E(ℝ)`, and the hyperserial/formal route
  (Bagayoko 2025) does not select a germ either. Hilberdink 2023: complete monotonicity at +∞ is empty. So at
  rank 3 the end-based criteria select nothing. Rank 4 is conjectured the same and needs a Padgett-type
  theorem for `tet`. **RS**: Hilberdink 2026 (arXiv:2605.18107) states continuous rank in growth form as open.
- 2026-10-04 (cont.) — tests, `LITERATURE-2026-10.md` §2b. (i) Padgett's proof is generic in `E`: every
  solution is Hardy, so rank-3 non-selectivity is confirmed. The claim "same eventual sign of every term"
  was withdrawn the same day (terms with parameters read local values). (ii) Rank 4: growth layer transfers (`P' < P⁹`); open part is rebuilding §§3–5 over
  `M_R`. (iii) **New measurement**: the Kneser→Szekeres half-iterate transition `D(θ)`, `|c_1| = 7.95e-4`,
  consistency 4.5e-11 (`~/book/numerics/kneser_szekeres_dressing.py`). This is the rank-3 analogue of AG's `M_4`.
- 2026-10-04 (cont. 2) — `LITERATURE-2026-10.md` §2b (iv)–(v), `~/book/numerics/szekeres_walker_dressing.py`. Full
  Kneser→Szekeres Abel dressing `p`: `|p_1| = 3.97e-4`, `|p_2| = 3.5e-6` (even part, new), clean to k = 11.
  Walker's approximants: nearest singularity at distance `π/(2∏E^k(0))` (0.038 at m = 5, 1e-8 at m = 6).
  Whether Szekeres's half-iterate is analytic stays open (Walker 1991); conjectured non-analytic,
  borderline quasi-analytic. Candidate new register item (not yet entered).
- 2026-10-04 (cont. 3) — **papers edited** (backups in `framework/archive/` and `speculative/archive/`, suffix
  `-2026-10-04-pre-padgett.tex`). *Framework* (17→20 pp):
  - the three layers restated in Padgett's format (language `𝓛`, universal theory `T`, models);
  - new Prop. "selection is invisible at +∞" (graded R, V — regraded from N the same day; part (i) rests on our reading that Padgett's proof
    is generic in `E`);
  - new row in the obstruction table and in the main results (X), literature paragraph, catalogue row.

  *Speculative* (11→13 pp):
  - new §8 "Infinity cannot tune" (models of `T_F`, the drone acts on models, Hardy incompatibility, Walker's
    approximants, a conjecture that Szekeres' tuning is not analytic);
  - Thm "rank-four comma" (NUM);
  - corrected Pythagorean provocation (Szekeres differs already at rank 4);
  - catalogue L23–L26, two dictionary rows.

  Eight bib entries added (`boshernitzan1986`, `padgett2022`, `fu2026`, `bagayoko2025`, `hilberdink2023`,
  `hilberdink2026`, `walker1991`, `morrisszekeres1961`).
- 2026-10-04 (cont. 4) — **AG (a) audit**, `plan/R2-AUDIT.md`. The milestone "both rank-5 branches exist and are
  distinct" splits into M1–M4. M3 (relative uniqueness) and M4 (Prop 8.6) are already proved *given* M2 and
  numerical inputs. **U7 and the monodromy check are off the path** (they concern absolute uniqueness in 𝒦),
  and a certified `|c₁|` is an alternative to Prop 8.6, not an extra step. The critical path is **CE: a
  certified evaluator of Kneser's complex `tet`** (gives `λ > 1` and `pent_L`'s regularity), then **CV:
  Newton–Kantorovich for `pent_K`** (gives M2, M3 and M4's inputs). Also: check whether `tet − L ∼ c_L L^w`
  needs HD at all. The `m*` flag in SELECTION.md was stale (fixed 2026-09-29) and is now marked resolved.
- 2026-10-04 (cont. 5) — **HD check done:** *Uniqueness* Prop 8.6 no longer cites HD. The proof's "every branch
  of slog is unbounded at L" needed `tet` to omit `L`, which is not established. The proposition now assumes
  directly that `F` is unbounded along `γ` (singular at `b₁`), which was measured (monodromy `2πi/L`) and is
  certifiable by CV. Backup: `uniqueness/archive/uniqueness-2026-10-04-pre-H.tex`. **CE specified:**
  `plan/C0-SPEC.md`. The existing rank-4 scheme is overdetermined (least squares), so CE uses a square *seam*
  formulation: unknowns `F` on the core strip plus the tail series `p` in the Koenigs form at `L`; equations are
  the functional equation on the seam, core/tail matching, and `F(0) = 1`. The approximate inverse is the
  periodic Cauchy (cot) transform conjugated by `F′`, i.e. TK uniqueness read as an inverse. The space is
  weighted `H¹` on the seam. Next: a floating-point prototype of `G`, `DG`, `A` to measure `‖I − A·DG‖`
  before any Arb code.
- 2026-10-04 (cont. 6) — **CE prototype done** (`C0-SPEC.md` §9). All four design risks are resolved favourably:
  the approximate inverse is exact up to the defect of the differentiated functional equation (`DG(Ar) = r` to
  `10⁻¹⁴`), the core is clean to `Y = 6` with the finer solve, and the Koenigs tail at `L` is two numbers
  (`c = 1.717640195946 − 2.384443011729 i`, stable to 12 digits, no negative modes). The float radii
  polynomial closes for every `r` from `10⁻¹¹` to `0.67`. Next: Arb enclosures of the residual and of `D` over
  the continuum.
- 2026-10-04 (cont. 7) — **CE step 1 certified** (Arb): on the seam `Re z = −½`, `|Im z| ≤ 6`, the residual of
  `u₀` is `≤ 2.05·10⁻¹⁶`, the derivative defect `≤ 7.3·10⁻¹⁶`, `|F₀′(z+1)| ≥ 0.00151`, and the weighted residual is
  `≤ 8.8·10⁻¹⁴`. `u₀` is an exact rational function (`c0_u0.json`). Scripts: `c0_export_u0.py`,
  `c0_arb_residual.py`. Next: the neighbourhood boundary, an enclosure of `Ψ_L` with the tail matching, and
  the cot-transform bound.
- 2026-10-04 (cont. 8) — CE: the residual is certified on the seam *neighbourhood* `|Re z + ½| ≤ 0.1`, `|Im z| ≤ 6`
  (weighted `≤ 8.8·10⁻¹²`). With these numbers the Newton–Kantorovich closure gives the radius interval
  `(3.5·10⁻¹⁰, 0.0156)`. Still missing for a proof: the written inverse lemma, the enclosure of `Ψ_L` with the tail
  matching, and the TK identification.
- 2026-10-04 (cont. 9) — TK read (arXiv:1006.3981, Def 3, Thms 1, 2, 5, Criteria 1–3). CE's identification with
  Kneser's tet reduces to one certified computation: a curve `ζ = F⁻¹(ℓ)` (`ℓ` the segment from `L̄` to `L`) with
  `Im ζ` strictly increasing to `±∞`. Then TK's Criterion 3, then Theorem 1. The Darboux–Picard univalence
  certificate is no longer needed (`C0-SPEC.md` §11).
- 2026-10-04 (cont. 10) — CE tail certified (`c0_arb_tail.py`): `Ψ_L` is univalent on `|v| < 0.0817`; the tail is
  defined for `Im z ≥ 4`; the core/tail matching defect is `≤ 4.4·10⁻¹²`. Every residual block of CE is now
  certified. Left: the inverse lemma with exact constants, `sup|F₀′|`, the NK assembly, the `ζ`-curve
  certificate, and extraction.
- 2026-10-04 (cont. 11) — **CE existence lemma written** (`C0-SPEC.md` §13). It is a contraction for a shift correction
  `φ` with pointwise jumps. Two defects of the NK sketch are found and repaired: domain loss (removed by
  pointwise implicit jumps) and log singularities at the seam/interface corners (removed by a corner
  projection, which vanishes at fixed points because matching and the cap's functional equation are exact).
  With the certified numbers: `q ≈ 3·10⁻⁷` and `ϱ ≈ 4.5·10⁻⁸`, so `|tet − u₀| ≲ 10⁻⁷`. To certify: `μ` on the
  interface band, `u₀″`, `β`, and the corner deformation argument.
- 2026-10-04 (cont. 12) — **CE: every number of the contraction lemma is certified** (`c0_arb_bounds.py`,
  `c0_assemble.py`): `q ≤ 8.3·10⁻⁶`, `ϱ ≤ 3.3·10⁻⁷`, `|tet − u₀| ≤ 6.1·10⁻⁷` on the core. `u₀′(·+1)` is zero-free on
  the seam neighbourhood (2-D cover), which closes a gap in the earlier maximum-principle step. Not yet a
  proof: the lemma's argument (`C0-SPEC.md` §13) needs writing out and an independent check (four items in §14).
  Then the `ζ` curve and extraction.
- 2026-10-04 (cont. 13) — **CE lemma written out** (`C0-SPEC.md` §15: Lemmas A–D and the Theorem). Lemma A (Rouché for
  the scalar jumps) corrected a missing factor 2 in the Lipschitz bound. Lemma C (the nodes) raised the
  effective transform constant from 23 to 55, so `C_T ≈ 782`. Reassembled in Arb: `q ≤ 5.8·10⁻⁵`, `ϱ ≤ 1.25·10⁻⁶`,
  `|tet − u₀| ≤ 2.3·10⁻⁶` on the core. Still ample for `λ > 1`; adequate for Prop 8.6 (to be confirmed in
  extraction). The interface jump dominates, so a better tail fit or a larger `Y` would tighten it. The proof
  needs an independent check (§15 checker's list a–d).
- 2026-10-04 (cont. 14) — **`λ = tet′(q₄) = 6.461 ± 0.0006 > 1` certified** from the CE enclosure, with
  `q₄ ∈ [−1.8503564, −1.8503516]` the unique fixed point in its bracket (`c0_extract_lambda.py`). This is AG-AUDIT M1(a).
  Conditional on the CE lemma check (§15) and the `ζ`-curve identification (§16; cap half certified, core run
  in progress).
- 2026-10-04 (cont. 15) — **Identification curve certified, both halves**: core `t ∈ [0, 0.993]`, 4838 Krawczyk cells,
  `Re(tet/tet′) ≥ 1.021`; cap `t ∈ [0.993, 1)`, `Re(tet/tet′)·|u| ≥ 0.950`. With TK Theorems 1 and 5, **the CE function
  is Kneser's tet**, so `λ = 6.461 ± 0.0006` is a statement about Kneser's tet. The only remaining condition on
  CE is the independent check of the existence lemma (`C0-SPEC.md` §15).
- 2026-10-16 — series notation accepted in every paper (𝔄, 𝔰, 𝔈, 𝔎 in the shared preamble); *Abel* Remark 2.7 accepted. Register statements still quote some old symbols (Φ, χ, σ); read them as the new ones.
- 2026-10-16 — *Framework* notation pass accepted: 𝔄 (Abel chart), 𝔰 (successor), 𝔈 = E_e (exponential), 𝔎 (Koenigs) alongside 𝔇, 𝔏, 𝔓, 𝔑. Other papers unchanged (Φ, σ) pending a decision.
- 2026-10-16 — ***Speculative* merged into *Framework*** (accepted): *Framework* §10 the transport calculus (𝔇, 𝔏, 𝔓, 𝔑; rank = depth; transitions a 𝒵-cocycle), App. B the speculative layer (status-marked). No register problem changes; the conjectures formerly in *Speculative* now live in *Framework* App. B.
- 2026-10-16 — **CD residual answered on paper**: the vertical star `Ω_v` in closed form (`~/book/record/PHI-DOMAIN.md`, Theorems 1–4). Theorem 4's first-entrance branch `S* = α∘Log^k + k − c` is holomorphic off the chord below `L`, with `Im S* > 0`, and matches the tracked continuation to 1e-16.
- 2026-10-18 — literature check of the 41 "lit. unchecked" results (`plan/LITERATURE-2026-10.md` §4).
  **TE (lit. pass, partial):** Guanghao Li's GitHub preprint (`vaca22/kneser`, not on arXiv, not refereed) proves the
  confluence `τ_n → B_n e^{2πina}` as `b→η⁻` for the transition `R_b⁻¹∘S_b` between the two regular solutions. Its
  `B₁ ≠ 0` (inverse horn map of `e^u−1`) gives `t₁ ≠ 0`, so the two regular iterations **differ for `b` near η**:
  a proof, near the cusp, of the 2026-10-06 measurement. TE's open part, which of the two (α) picks, is untouched.
  **CB / ⋄ TR7:** Li's Prop `exterior-real-parameter` proves the Kneser chart of `b^x` jointly holomorphic in `(b,z)`
  along `(η,∞)` (TK chord region + Fischer–Grauert). Existence and analyticity in `b` are thereby literature,
  pending a refereed source; the ⋄ conditions are not. Paulsen 2019 Prop. 2 is false as stated (Li's
  counterexample); PC 2017 is unaffected.
- 2026-10-16 — literature follow-up for the ⋄ theorem's open nodes (`plan/LITERATURE-2026-10.md` §3). Nothing closes a register problem. `paulsen2019` (κ_b analytic in `b`) is relevant to CB and to existence for `b^x`, and is uncited. The ⋄ map's ST4 node is corrected: below η both real ends select (Koenigs), so TE is the choice between them, not the absence of a selection.
- 2026-10-06 — **TE measured** (`~/book/numerics/r8_mather_below_eta.py`, mpmath at 80–220 digits; cross-checked by the
  Float64 sweep in `papers/lab/abel-lab`, which agrees where resolved). The Mather invariant of `E_a` on `[p, q]` —
  `Δ(u) = A_q(A_p⁻¹(u)) − u`, `A_p, A_q` the two Koenigs charts — is **non-trivial for every `a` measured in
  `[1.05, 1.44]`**, with `|c₁(a)| = C(a)·exp(−2π²/ℓ_a)`, `ℓ_a = −ln λ_a = −ln(p ln a)`, and `C(a)` slowly rising
  `0.0850 → 0.0890` (`a = 1.05 → 1.44`). At `a = √2`: `|c₁| = 3.626087773·10⁻²⁵`. Also `|c₂|/|c₁| = 0.8387·e^{−2π²/ℓ_a}/2`
  throughout (a singularity of `Δ` near height `π/ℓ_a`, as in `mather_m4.py`). Fitting against `1/ℓ_r`, `1/ℓ_a + 1/ℓ_r`
  and others: `1/ℓ_a` wins. Consequence for TE: the two regular iterations below `η` are distinct functions, and the
  difference is exponentially small in `1/ℓ_a` (invisible in double precision from `a ≈ 1.29`). Uncertified; the
  `e^{−2π²/ℓ}` form is the expected near-parabolic size, so the literature pass (still owed) should look there first.
  Which one is canonical is unchanged by this.
- 2026-10-06 (cont.) — **TE: the constant is the horn map.** Literature pass, first round: the frame is the analytic
  classification of unfoldings of a parabolic point (Mardešić–Roussarie–Rousseau 2004, Moscow Math. J. 4: the
  unfolded modulus is an unfolding of the Écalle–Voronin modulus; Glutsyuk). Kouznetsov–Trappmann 2010 (√2) and
  Trappmann–Kouznetsov 2011 (base `η`, arXiv 1105.4735) construct the regular superexponentials but do not quantify
  their difference. Test made (`~/book/numerics/r8_horn_eta.py`): horn map of `exp(x/e)` at `e`, Fatou coordinates
  real on their real petals: `b₀ = −iπ/3`, inverse-horn coefficients `|b̃₁, b̃₂, b̃₃| = 0.0890584, 0.0373493, 0.0224638`.
  TE's `C_k(a) = |c_k(a)|·e^{2π²k/ℓ_a}` → `0.08906` (k = 1, extrapolated), and `C₂/C₁, C₃/C₁` at `a = 1.36` agree with
  the horn ratios to 2·10⁻⁵ (k = 3 out of sample). **Conjecture (numerical)**: `lim_{a→η} |c_k(a)| e^{2π²k/ℓ_a} = |b̃_k|`
  — TE's Mather invariant, rescaled, converges to the inverse horn map of the parabolic limit. Probably a consequence
  of the unfolding theory; read MRR 2004 (and Glutsyuk's convergence theorem) for whether it is stated before using it.
- 2026-10-06 (cont. 2) — **TE novelty check.** The limit above is an instance of known theory: in the MRR modulus
  the unfolded dynamics decomposes into "a wild linear part, which depends only on ε and a(ε) (the formal part) and has
  no limit when ε → 0" — the Lavaurs map `w ↦ exp(−2πi c(ε)/√ε) w`, here the factor `e^{−2π²k/ℓ_a}` — "and a nonlinear
  part which has a limit when ε → 0" (C. Rousseau, Zagreb lectures 2018, slides 41–42; MRR 2004). So the conjecture
  is expected, not new; what is specific to TE is the explicit data for `a^x` (the constants `|b̃_k|` of `exp(x/e)` at `e`,
  and `C(a)` within 5% of its limit on all of `1.05 ≤ a < η`). For TE itself this says: the gap between the two
  regular iterations below `η` is the unfolding of the Écalle–Voronin modulus of `exp_η` at `e`, never zero for these
  `a`; choosing between them is a genuine choice (unchanged). Still to read: MRR 2004 itself, for the precise statement.
- 2026-10-07 — **TE: double precision suffices on the cylinder.** Method (Abel Graph v4.3, `papers/lab/abel-lab`,
  `CCore.cylinderModes`, test `test_cyl.js`): sample `Δ = A_q − A_p` on lines `Im u = y` of `A_p`'s cylinder, right
  next to `p`, where `A_p⁻¹` is explicit (`φ = λ^u`, `z = p + φ − b₂φ²`); a DFT in `Re u` gives `ĉ_k(y) = c_k e^{−2πky}`.
  Near the edge of the strip, `|y| → π/ℓ_a`, the mode `ĉ_{±1}` is large, so `|c₁| = |ĉ₁(y)| e^{2πy}` is read at
  signal/noise ≈ 10⁷ in Float64 (noise = change under a read-off 10× closer to `p`). Reproduces the mpmath values of
  `r8_mather_below_eta.py` to ≤ 10⁻⁴ relative for `a = 1.1, 1.2, 1.25, 1.3, √2`; at `√2`: `3.6261·10⁻²⁵` vs
  `3.626087773·10⁻²⁵`, where the real-line Float64 floor is ~10⁻¹⁰. The lines stay single-valued for `|y|` up to about
  `0.92 π/ℓ_a` (two of 49 lines fail, at the edge), consistent with a singularity of `Δ` near height `π/ℓ_a`. Requires
  a backward-orbit fix in the repelling Koenigs chart (monotone approach enforced only inside the local disc). Not a
  certificate; a cheap independent route to the TE numbers. Not valid in general: for `z² + c` (attracting vs repelling)
  and for `eᶻ` at `L` vs `L̄`, no line is single-valued (`A₂` branches along the backward orbits).
- 2026-10-08 — **CD / HD: the invariant form is impossible, for every real solution (proposed; read before
  using).** Suppose `f` is holomorphic on a connected open `Ω ⊇ ℝ` with `f(Ω) ⊆ Ω` and `f∘f = exp` on `ℝ`.
  (1) `f∘f = exp` on `Ω` (identity theorem), so `exp(Ω) = f(f(Ω)) ⊆ Ω`. (2) `J(exp) = ℂ` (Misiurewicz 1981),
  so `{expⁿ}` is not normal on `Ω`. By Montel, `⋃ expⁿ(Ω)` omits at most one point, and it lies in `Ω`; so
  `ℂ \ Ω ⊆ {p}`. (3) `exp(Ω) ⊆ Ω` gives `exp⁻¹(p) ⊆ {p}`. Here `p ≠ 0`, since `0 ∈ ℝ ⊆ Ω`, and then
  `exp⁻¹(p)` is infinite; so `Ω = ℂ`. (4) Then `f` is entire with `f∘f = exp`, contradicting *Half-exp*
  Prop `prop:noentire`. Consequences:
  - *Half-exp* Thm 6.3 (`L, L̄ ∉ Ω`) and its numerics become moot.
  - `prob:omega` is answered **no**.
  - Read with invariance, the last clause of (HI) in *Hyperoperations* and HD in *Framework* are
    unsatisfiable. *Framework* l.799 states HD without invariance and l.945 with it; check which form each
    downstream use needs.
  - Without invariance the clause is immediate: Kneser's `φ` is real-analytic (machine-checked,
    `exists_kneser_halfExp`), so it extends holomorphically to a thin neighbourhood of `ℝ` avoiding `L, L̄`.
  What remains meaningful is the **maximal (non-invariant) domain of holomorphy of `φ`**, and complex `tet` on
  `ℂ \ (−∞, −2]` (invariance there is in the time variable, so there is no such obstruction). Literature check
  owed: the argument is elementary given Misiurewicz and is probably known. Found while assessing an external
  review that ranked "an invariant domain for `φ`" as the best next theorem.

- 2026-10-08 (cont.) — **Accepted by the author**: the red/green diffs of *Half-exp*, *Framework*, *Hyperoperations*,
  *Speculative* now build the accepted text (`\diffviewfalse`; markup kept in source). CD row updated.
- 2026-10-08 (cont. 2) — **Kneser's `tet` holomorphic on `ℂ \ (−∞, −2]`, machine-checked** from the formal
  chart (`~/ocac_2` `OCAC/KneserTetComplex.lean`, `exists_kneser_tet_complex`; plan and status in
  `~/book/record/COMPLEX-TET.md`). The left continuation is by principal `Log`. In a half-plane the chain
  never meets the cut, and on `ℝ` it meets `(−∞, 0]` exactly when `w ≤ −2`. The series cites this as
  classical (*Uniqueness* l.130); it is now also in `ocac2`, for information. For CE (`C0-SPEC.md`) this
  supplies the function, but identifying CE's evaluator with it still needs a uniqueness theorem (TK) or the
  identification curve. Not done: `tet(w) → L` as `Im w → ∞`, and TK uniqueness of `tet`.
- 2026-10-08 (cont. 3) — **Cusp limits of the formal complex `tet`**: `T(w) → L` as `Im w → +∞`, and `→ L̄` as
  `Im w → −∞`, uniformly on bounded `Re w` (`~/ocac_2` `OCAC/KneserCuspAsymptotics.lean`,
  `exists_kneser_tet_complex_cusp`; plan in `~/book/record/CUSP-ASYMPTOTICS.md`). All hypotheses of
  Trappmann–Kouznetsov's uniqueness theorem now hold for the formal `tet`. Next: the uniqueness argument
  itself, which would identify CE's certified evaluator with it.
- 2026-10-09 — **Structure of the formal complex `tet`, derived and checked numerically**
  (`~/book/numerics/kneser_complex_tet.py`, built on the strip chart of `kneser_lean_window.py`; not certified).
  - (a) *Koenigs form.* From the proof of `exists_kneser_tet_complex_cusp`, `χ(T(w)) = e^{Lw} Π(e^{2πiw})` on the
    upper region, with `Π(q) = exp(L(c + d₀) − (L/2πi) G(Φ⁻¹(λq)))`, so `Π` is zero-free and `Π(0) = κ`.
    Measured: `κ = 1.71765 − 2.38451i`, `log κ = 1.07798 − 0.94653i`. This appears to match Kouznetsov's (2009)
    constant `r` in `tet(z) ≈ L + exp(Lz + r)`; that value is recalled from memory and needs checking.
    Rate: `|T(iy) − L| ≈ |κ| e^{−Im L·y}`.
  - (b) *No critical points, one zero.* `T(w) = exp T(w−1) ≠ 0` off `(−∞, −1]`, so the only zero is `−1`.
    Locally `T` is a composition of `α⁻¹`, `exp` and `Log`, so `T′ ≠ 0` everywhere.
  - (c) *`L` is attained.* `z* = Log Log(L + 2πi) = 0.9333 + 0.6452i ∈ U` has `exp³ z* = L`, so
    `T(w*) = L` at `w* = 3.03398 + 0.62604i` and at `w* + n` (residual 3e-15). Consequence for *Half-exp*
    Problem 6.3: continuing `φ = T(T⁻¹ + ½)` from `ℝ` reaches `L` on sheets where `φ` is holomorphic at `L`
    (through `w*`), and on the cusp sheet, where circling `L` shifts `T⁻¹` by `2πi/L ∉ ℤ` and `L` is a branch
    point. So "the largest domain `Ω ⊇ ℝ`" is not well-defined, and the problem should be restated for the
    Riemann surface of `φ` (or its principal branch).
  - (d) The singular points of that surface lie over the asymptotic values of `T` (`L`, `L̄`, and possibly
    other fixed points of `exp` on other sheets) and over the values `T(−n − ½)`; the first are `−0.3624 ± iπ`.
    **Conjecture:** the Taylor radius of `φ` at `0` is `|L| = 1.3746`, the distance to the principal-sheet branch
    point `L`. Testable.
- 2026-10-09 (cont.) — **TK's criterion at `L` in its own form, machine-checked**
  (`~/ocac_2` `OCAC/KneserTKCriterion.lean`, `abelChart_exp_unique_of_log_asymptotics`; plan in
  `~/book/record/TK-TET.md`). A real `Criterion1` chart on Kneser's region with `β − log χ/L` bounded near
  `L` (TK's FC3; *Abel* Thm 5.1, *Uniqueness* Thm 8.2) is Kneser's chart, and Kneser's chart satisfies FC3.
  This is uniqueness *relative to the domain*, as the record defines TK.
  - Superfunction form still open. It needs (i) the Koenigs form of an arbitrary `F` (*Abel* L.6.1),
    (ii) exponent confinement (*Abel* Thm 6.2), and (iii) a common domain for the two inverses.
  - Also: Julia's equation and the flow ODE `∂ₜE = 1/A′(E)` are formal (`AbelFlowGenerator`).
  - Lab sheet `~/book/lab/diamond.tex`: a notation for canonical charts, graded against the record.
- 2026-10-09 (cont. 2) — **`∀ f ∈ C, ∃! A⋄,f`, machine-checked for a first infinite class**
  (`~/ocac_2` `DiamondGeneric`, `DiamondConj`; lab sheet `~/book/lab/diamond.tex` §6).
  - `diamond_unique`: for *every* map `F`, an orbit-closed, end-proper ⋄-chart (Criterion1, real, FC3 at
    `q`) agrees with every ⋄-chart, so existence ⇒ `∃!`.
  - `exists_unique_diamondChart_exp_generic`: Kneser's chart gives `∃! A⋄,exp`.
  - `diamond_affine_conj`: `A⋄,h⁻¹Fh = A⋄,F ∘ h` for real affine `h`.
  - Hence `∃!` for every `(e^{az+c} − c)/a`, `a > 0`.
  - The class is exactly the affine conjugates of `exp`; the multiplier is invariant, so `b^x` with
    `b ≠ e` is not in it. Next member: `b^x`, `b > e^{1/e}`, which needs a parametric Kneser existence
    theorem (*Bases*).
- 2026-10-09 (cont. 3) — **The visit count holds for every base `b > e^{1/e}`, machine-checked**
  (`~/ocac_2` `OCAC/VisitCountBase.lean`).
  - `Im q < 0` on `ℍ` for `g = Log/ln b`.
  - Given any Koenigs datum `χ = μ χ∘g`, winding = −visits (`slitLogB_iterate`).
  - Kneser's `χ` is the case `b = e`.
  - Roadmap to `∃! A⋄,b^z` in `~/book/record/BASE-B.md`: fixed point; Koenigs function of `g` on `ℍ`;
    reach in `N(b)` steps (the rotation `arg μ = λ Im L → 0` as `b ↓ e^{1/e}`); certificates in `b`; then the
    generic steps.
- 2026-10-17 — **TM** entered (⋄ and time): former *Framework* Conj B.3 withdrawn as ill-posed; first answer
  in C_end (time-homogeneous for 0 < t < 4.447, gaps without charts, second window open). LEDGER §83–84.
- 2026-10-17 — **TM**: strip injectivity certified (Arb) at width 4 ⇒ ⋄[f_t] = ⋄[𝔈]/t for 0 < t ≤ 4 (conditional on CE's lemma check). LEDGER §84.
- 2026-10-20 — **KB** entered: ⋄-existence for `bˣ` gets its own row (was only in change-log notes). `KneserInput f` formulated and compiled (`OCAC/KneserInput.lean`, `KneserInputExp.lean`, branch `reach-base`, uncommitted); dependency audit in `~/book/record/KNESER-INPUT.md`. Corrections: BASE-B's `Re L_b > 1` below `b ≈ 2.2` is wrong (threshold 1.88394); XP "⟹ ∃!" skipped the ⋄ layer; TR9 is partial until the `L_b` instantiation is complete (two of its hypotheses now Lean, `fixedPoint_base_bounds`). **TE**: the proposed third selection (⋄ continued in `b`, Li's `K^W_b`) is not real on ℝ, so it is not a real selection rule; reformulated as a monodromy question in `~/book/record/REAL-ENDS-SELECTION.md`.
- 2026-10-20 — **KB / U-abs (lab, hand proofs):** `~/book/lab/second-pair.pdf`, `band-lemma.pdf`. The accessible pair is forced (exp: only L; bˣ: the principal pair). U-abs holds for every good chart of exp (Thm 10.3). For bˣ, uniqueness holds given one chart with injective ψ (Thm 11.3), so XP2 ⇒ ∃! on [2.3, 4.5]. LEDGER §95–105. Awaiting an independent reading.
- 2026-10-20 — **TE (side result):** Reshetnikov's 2016 conjecture (CM-derivative tetration for `1<b<η` is unique) **proved**, `~/book/lab/reshetnikov.pdf`; LEDGER §111. It characterises the forward (Koenigs at the attracting end) rule for tetration by a real condition; on `[p,q]` it rejects both Szekeres flows, so TE is unchanged. Lean: `OCAC/Accessibility.lean` (label lemma, ladder obstruction), LEDGER §110.
- 2026-10-21 — **Selection restated on a class** (`~/book/lab/selection-dw.pdf`, LEDGER §117). On `𝒦_DW` (real entire maps
  with an inverse branch `g: ℍ → ℍ`), the end of every good ⋄-chart is the Denjoy–Wolff point of `g` (THM, hand). So rule (α)
  is forced on the class, and no interior Denjoy–Wolff point means no chart. `J` is simple off the puncture (THM), so
  Paulsen–Cowgill / BASE-B item 4 reduces to (P∞). Uniqueness given one injective-ψ chart extends to the class (THM by
  audit). Existence beyond the exponential family is open; the first test map is `eᶻ + εe²ᶻ`. Also: `band-lemma` U-abs is
  Thm 9.3 in the current build (cited as 10.3 above).
- 2026-10-21 (cont.) — **(P∞) is false for exp** (`selection-dw.pdf` Thm 3.4, LEDGER §118). Q has no limit at the puncture: its
  cluster set contains the outer translate λ₀⁻¹J (κ = −1, proved), so J̄ ⊇ ⋃ λ₀^{−k}J is unbounded. This withdraws the previous entry's "Paulsen–Cowgill / BASE-B
  item 4 reduces to (P∞)". band-lemma §8's numerical "Q → ∞" was pre-asymptotic.
- 2026-10-21 — **END entered** (top of file): the programme ends at the Selection Theorem ST1–ST4 on `{bˣ : b > η}` plus
  freeze criteria FZ1–FZ4. All rows not feeding ST1–ST4 are reclassified as sequel problems. Their own statuses are unchanged.
  Open decisions DE1 (range of ST1) and DE2 (rank 5 as a theorem or a remark).
- 2026-10-21 (cont.) — **ST1 for f_ε numerically** (LEDGER §119): Kouznetsov-type real superfunctions of eᶻ + εe²ᶻ (ε up to 2),
  injective on a width-1.2 strip, ending at the Denjoy–Wolff point. That is a good ⋄-chart outside the exponential family: ST1
  numerically. Uniqueness there needs injective ψ (audit, LEDGER §120); ψ is injective numerically down to height 0.05 (LEDGER §121). A proof of ST1 on 𝒦_DW is still open; it is KNESER-INPUT §6's
  "new construction".
- 2026-10-21 (cont.) — **Accessibility = Denjoy–Wolff, machine-checked** for every map with an inverse branch g: ℍ → ℍ
  (`OCAC/AccessibilityDWChart.lean`, `goodDiamond_end_eq_of_omits`, standard axioms; LEDGER §122). Rule (α) is a Lean theorem
  on 𝒦_DW.
- 2026-10-21 (cont.) — audit passed (8554 jobs, 1414 pins); accessibility, KneserInput and AccessibilityDW committed as
  `57d5620` on `reach-base` (LEDGER §123).
- 2026-10-21 (cont.) — *Framework* diffs proposed (LEDGER §124): accessibility = Denjoy–Wolff after Def 10.9 (the pair in (I)
  is forced), and Remark 10.10(e). Awaiting the author; hand-only results held back until read.
- 2026-10-22 — **END / ST2, ST3**: the hand proofs (second-pair, band-lemma, selection-dw) are now the book's `selection-theorem`
  chapter, final proofs only; floor S lists exactly what is owed (independent readings of that chapter and of the printed
  formal statements of `kneser-chart`). D3 adopted (LEAN = proof once its formal statement is printed and read).
- 2026-10-22 — **END / ST4**: the book's `parity` chapter now states sharpness as five clauses (a) real data, (b) the fixed
  point is forced, (c) no real end, (d) the flow gaps, (e) rank five. New there: **Theorem `thm:even-promotions`** (hand, grade
  pending): at every even promotion rule (α) points to the real fixed point q_n and rule (β) cannot sit there, so the two rules
  point to different fixed points. That is the even half of the parity statement (V4), proved at the level of fixed points.
  That the *functions* differ stays V3 (NUM, |c₁|). The odd half stays conditional on V1. Hypothesis KI3 is replaced.
- 2026-10-26 — **counterexample hunt** (`~/book/numerics/counterexamples/README.md`; lit. not checked, grade pending).
  (1) **CB / *Bases* `conj:bottleneck` false in its error term**: the limit 2π²η/e is right, but
  n − π√(2/(eε_n)) = K + Φ(n) + O(1/n), K = −3.362631, Φ the escaping Fatou coordinate of η^x (unbounded), so
  t_n − η − A/n² is not O(n⁻³) (NUM to n = 1.6·10⁶). (2) **END / ST1 as stated (all b > η) false**: for
  ln b > 1.99551·10¹¹ the principal exponent log(−W₀(−ln b)) has |ℓ − πi| > π on every branch, so by `thm:endchart`(ii)
  and (ST3) bˣ has no good ⋄-chart; GSP (selection-dw) fails at those bases. Bears on DE1: (b) is impossible, (a) is
  forced; a new ST4 clause is available.
- 2026-10-26 (cont.) — **bottleneck correction proved** (hand, unread): `~/book/lab/bottleneck.pdf` Thm 3.1,
  n − π√(2/(eε_n)) = Φ(n) + 1 − Φ⁻(η) + o(1) (Φ, Φ⁻ the Fatou coordinates of η^x at e, normalised −2e/u + ⅓ln|u|);
  Cor 3.2: n³(t_n − η − A/n²) = 2A(Φ(n) + K) + o(1) → ∞, K = −3.3626305 NUM. *Bases* `conj:bottleneck` is now a theorem
  for its limit and false for its error term; the chapter text awaits the author.
- 2026-10-26 (cont.) — **END / ST1 counterexample machine-checked**: `~/ocac_2/OCAC/LargeBaseNoDisc.lean`,
  `not_admissibleEndExponent_cpow` (standard axioms, uncommitted on `reach-base`): for ln b > exp(π + exp π) no fixed point of
  b^z carries an end exponent in the disc, so `def:diamond` (I) fails. Flag: `thm:endchart`(ii) assumes a vertical strip
  in α(U) through its proof but not in its hypotheses; `prop:flowreach`(ii) (no chart on the gaps) inherits this.
- 2026-10-26 (cont.) — **folded into the book** (build clean, 189 pp, 0 load-bearing violations): *bases* `thm:bottleneck`,
  `cor:bottleneck-error` (replace `conj:bottleneck`); *selection-theorem* `thm:base-axis-ends` (LEAN), target restated on
  `(e^{1/e}, b_⋄]`, floors V1 (E′ needs the disc proviso) and V2 (range ends at b_⋄); *parity* sharpness clause (f), `thm:endchart`(ii)
  given its strip hypothesis, `prop:flowreach`(ii) restated (⋄ undefined; no strip chart), new `prob:disc-without-strip` (= DS);
  *transport* remarks; *speculative* every-base cone conjecture corrected to `(η, b_⋄]`; floor plan rows ST1, ST4, DE1, DS, T,
  KB, BN. Constants `\Kbottle`, `\lnbdiamond` in `constants.tex`. Strategy Tree II: chapter N, nodes TR14–TR15, SD9, SE10, SC11,
  remaining-work cards V6, KB, FZ3; wall card (E′) carries the disc proviso.
- 2026-10-26 (cont.) — **b_⋄ certified** (`numerics/counterexamples/b_diamond_cert.py`, Arb, 81 boxes + elementary tails): with
  the multiplier `y cot y + iy`, disc ⇔ `D(y) = ln²(y/sin y) + y² − 2πy ≤ 0` ⇔ `ln b ≤ 1.9955130989·10¹¹` (rel. width 4e-11); book
  `prop:b-diamond`. **DS answered (no)** by TK's own initial region (preprint *Uniqueness of holomorphic superlogarithms*, Cor 1):
  the ST1 counterexample and sharpness (d), (f) are statements about the disc clause of Def (I), not about Kneser's chart. New
  decision DE3, new problem BR. Book `prop:disc-not-necessary`, `rem:disc-is-a-choice`, `prob:branch-without-disc`.
- 2026-10-26 (cont.) — **verification pass of the Selection Theorem for exp** (`~/book/monograph/notes/verification-2026-10-26.md`;
  machine reading, FZ4 still needs a human). Formal: all central theorems on standard axioms, modules up to date; **new Lean**
  `OCAC/AccessibilityBase.lean`: `goodDiamond_exp_end_eq`, `goodDiamond_base_end_eq` (ST3 for exp formal; the end of every good
  chart of b^z is its principal pair, every base). Hand: accessibility, band lemma, uniqueness-exp correct; one gap in
  `prop:canonical-psi` (zero drift) repaired in the book by a periodic-function argument.
- 2026-10-30 — **scout pass** (`plan/SCOUTS-2026-10-30.md`; all machine work, nothing here is a human reading). **ST3**: AI reading of
  second-pair + selection-dw: no fatal error; repairs owed — second-pair Thm 5.5 (F(a) real by reflection + injectivity; path step) and
  selection-dw Prop 6.1(ii) (unwritten; five-line proof in the note); ST3 is independent of the disc. **ST2**: AI reading of book
  `thm:uniqueness-exp`: no fatal error; three local gaps (cluster set in λ(∂V ∪ {∞}); equality of the two cluster sets at ζ\*; one branch
  factor λ); lab `band-lemma.tex` still lacks the E-repair — the book is the text of record. **BR answered no on 𝒦_DW** (HAND, unread,
  lit. check owed): every good chart's exponent is ℓ_R(f), a winding invariant of the real axis, with no disc (Thm A); corollaries: exp
  and bˣ (all b > η) principal exponent; exp^{∘n} has ℓ = nL, so no good chart of exp^{∘6,7,8} at nL − 2πi (`prob:window` for good charts).
  Open: BR off 𝒦_DW = a band lemma. **DE3** leans to dropping the disc (or defining ℓ := ℓ_R). **TE**: Karlin–McGregor 1968 would make
  "the two regular iterations differ" a theorem for every 1 < b < η (grade OVERLAPS; read the original first). Tool: `lab/abel-lab/halfstep/`
  computes the TE gap (Mather invariant, peak-to-peak) for any user map; reproduces the lab's amplitudes for x + c·x(1−x).
- 2026-10-30 (evening) — **swarm wave 1** (`plan/SWARM.md`; reports in `~/book/monograph/notes/wave1-2026-10-30/`, six agents, all machine
  work). **ST3:** second, independent readings of `second-pair` and `selection-dw` — no fatal error; the one real repair (F maps real points to
  real points, by reflection + injectivity) and the missing proof of `selection-dw` Prop 6.1(ii) are now **written into the lab notes**, with the
  minor repairs (both notes rebuild clean). **ST2:** a skeptic of the afternoon's book repairs found two sentences describing the transport near the
  puncture wrongly (log^∘k needed; Q∘exp = Q only on {0 < Im z < Im L}); a cold referee added the degree-one map Θ behind "traced once", the
  normalisation at x₀ and the comparison, and a global real Abel function for the class version — **all repaired in the book**. **BR:** Theorem
  `thm:exponent-forced` stands under a skeptic (four precision repairs made, independent 40-digit numerics agree); lit. check found no prior →
  **grade NEW** (partial overlaps: TK Thm 1 on one region; tetration-graph r25, AI, unchecked). **TE:** Karlin–McGregor read in the original:
  the two regular groups are not one group for any 1 < b < η (weak form; C₁ ≠ 0 at every b and the choice stay open). FZ4 is unchanged: no person
  has read any of this.
- 2026-10-31 — **literature (`newLiterature.md`, LITERATURE §11)**: nothing closes a problem. **TE**: Kopell's lemma and Eynard 2011
  (centralisers of interval diffeomorphisms; flow iff Mather invariant trivial) are new priors; lit. pass owed before citing.
  New paper `abelsets/` (Abel Sets, 4 pp, non-technical; no new results).
- 2026-10-31 — **TE, smoothness half closed**: book `prop:two-end-centraliser` (orbit-space): by Kopell–Szekeres the C¹
  centraliser of `E_b` on `[p,q]` is the period group of the transition; `|c₁|` NUM-nonzero at b = 1.3, √2, 1.44 (stable over 120/200/300
  digits, `~/book/numerics/transition_fourier.py`), and with Li's `B₁ ≠ 0` nonzero off a discrete set of b. So no non-integer
  iterate is C¹ at both ends: smoothness cannot select. TE's question (which end, if any) is unchanged. Hand, unread; Li unrefereed.
- 2026-10-31 — **Krassowska–Zdun 2011 read**: Cor 20 (C¹-embeddable iff the two one-sided regular groups coincide) + Karlin–McGregor ⇒
  `E_b` embeds in no C¹ flow of `[p,q]` for every 1 < b < η (book, orbit-space §transition-map). `prop:two-end-centraliser` (ii)–(iii)
  graded NEW, lit. checked: single non-integer times are not treated there.
- 2026-10-31 — **c₁(√2) certified (Arb)**: `|c₁| = 3.62608777301531…e-25`, aliasing < 4.2e-42 (`~/book/numerics/transition_c1_arb.py`,
  0.4 s). So no non-integer iterate of `√2^x` is C¹ at both 2 and 4; with analyticity in b, the same off a discrete set of b in (1,η),
  **without Li**. `prop:two-end-centraliser` (ii) CERT, (iii) THM (analyticity in b: sketch). TE's choice question unchanged.
- 2026-10-31 — **audit extended**: `KneserChartRegion` (TR12), `LargeBaseNoDisc` (TR14), `AccessibilityBase` (bˣ end = DW point) pinned in
  `OCAC/AxiomAudit.lean`; `lake build` of the audit passes (8557 jobs). The last two modules are still uncommitted in ocac_2.
  diamond.svg now shows verification levels (Lean audited / not pinned / certified / hand AI-read / hand unread).
- 2026-10-31 — **committed** in ocac_2 (branch `reach-base`): `00f24d1` (LargeBaseNoDisc, AccessibilityBase), `1177d36` (audit pins).
  Maps: selectionRule.svg now uses the same verification levels as diamond.svg; new node SC12 (smoothness cannot select at real ends).
- 2026-10-31 — **TE written up as an open-problem paper** `~/papers/twoends/` (*Which Fractional Iterate?*, 8 pp, standard notation): master
  problem (one property across the three regimes) + four problems (Denjoy–Wolff principle = (α) picks q; **median of Kneser's lateral
  continuations** — the Abel equation is affine, so REAL-ENDS-SELECTION's 'averaging is not a solution' holds for superfunctions only;
  non-vanishing law; parabolic limit). **New NUM law**: −ln|c₁(b)| = π²(1/|ln λ| + 1/ln μ) − δ(b), δ: 0.79 → 0.872
  (`~/book/numerics/transition_law.txt`).
- 2026-10-31 — **twoends strengthened** (v1 kept as twoends-v1.tex). **New theorem (hand, unread)**: for every 1 < b < e^{1/e}, bˣ has no C¹
  root of any order on [p,q]; C¹ centraliser = {fᵏ}; Fourier support of Δ_b generates ℤ (a C¹ root continues, via global Koenigs/Poincaré
  functions and the inverse branch's DW point q, to an entire root of b^z, which Picard excludes). Supersedes 'off a discrete set'.
  Conjectures: **welding** (continued Kneser = conformal welding of T_b; predicts |Im| on (−∞,p) ≈ |c₁|e^{−2π²/|lnλ|} = 1.478e-48 at √2 vs
  published 1.189e-48), **Stokes** (canonical tet C^∞ not analytic in b at e^{1/e}), **coherence** (no canonical rule analytic across e^{1/e});
  the median idea of v1 conflicts with regularity on (−∞,p) at second order. Lit check owed for the theorem.
- 2026-11-02 — **TE, two ends (Strategy Tree II ch. Q).** The refined two-ends PDF (outside revision, source not in repo) was machine-read:
  the no-C¹-root theorem stands (two small gaps: the G_q domains, and the order of the diffeomorphism argument). **Gauge fixed**: Li's lemma
  "Real structure" (`vaca22/kneser@0bf6829`) gives S = A_q⁻¹ and R⁻¹ = A_p + iπ/|ln λ| + real, so |τ_n| = |δ̃_n|Λ^{−n/2}. The certified
  c₁(√2) and Li's sewing c₁(√2) agree to 2e-12. So the **2026-10-06 conjecture** lim|c_k|e^{2π²k/ℓ} = |b̃_k| holds for k = 1, **conditional
  on Li Thm A**. The 10-06 b̃_k are the forward horn coefficients A_k: Li's B₂ = −A₂ + 2πiA₁² gives |A₂| = 0.03735 ✓. Near the cusp:
  |c₁| = |B₁|e^{π²/3}exp(−2π²/r + π²r/4 + O(r²)), r = √(2(1−e ln b)), deficit → π²/3 + ln|B₁| = 0.8714056. The 10-31 law π²(1/|lnλ|+1/lnμ)
  is superseded. Bottleneck time = cylinder height across η: h = N₀ − π/3 − πr/4 + O(r²). **Reshetnikov**: a real-variable uniqueness proof
  (Laplace edge; spectrum = lattice {−n ln λ}) was added to `~/book/lab/reshetnikov.tex` as Remark `rem:edge`. Its source is the outside note
  `papers/monograph.md` §1; the note's other items were judged cosmetic, and its cusp-monodromy claim unfounded. (b⋄'s closed form, rederived, is the book's
  prop:b-diamond: not new.) Li erratum (tab:chat √2 row). Sheet: `papers/top10/top10.pdf`. Open: which end (unchanged),
  and the Gevrey-2 conjecture for the cusp expansion. All of this is machine work; FZ4 is unchanged.
- 2026-11-02 — **Selection progress report** `papers/selection/` (9 pp, added to build.sh): the whole history of the selection theory
  (29 Sep → 2 Nov) with every clause's verification level, and an assessment: closed for exp modulo FZ4; ST1 for bˣ closable by the XP port on
  [2.3, 4.5]; no route on (η, 1.88394] ∪ [e^{π/2}, b⋄]. No new mathematics.
- 2026-11-02 — **ST1 off the window gets a route** (second outside note, `monograph.md`; checked). The KneserInput window (1.88394, e^{π/2}) is exactly the
  **entry index n = 1**: the real orbit of 0 under a·e^z enters the tile's fundamental interval [Re L, ‖L‖) at step 1. KI3 fails ⇔ n ≥ 2 (n = 283 at
  b = 1.4447, unbounded at e^{1/e}); KI2 fails ⇔ n = 0 (0 lies in the tile). |Im| < π on the tile holds to ln b = 26.308. So off-window ST1 = the seam modules
  for n ≠ 1, not a new construction (book `rem:entry-index`, `record/KNESER-INPUT.md` §Entry index, Strategy Tree II TQ9/TR16, `papers/selection` Rem 6.2). The
  parabolic edge (n → ∞) stays the hard part. Also: `prop:b-diamond` monotonicity is now a sum of squares. Rejected from the note: "the construction uses
  log_b∘γ" (it uses the chord-and-arc lens already) and "Im z < θ on the upper lens" (false for θ > π/2). DE1's recommendation (a) still stands until n ≠ 1 is done.
- 2026-11-02 (later) — third outside note checked. Kept:
  (i) **entry transport**, in corrected form. Q∘g = Q makes the orbit-space objects independent of the fundamental interval, so n ≠ 1 is a transported
  puncture lemma plus the tile estimates, not 13 new modules.
  (ii) **ST1 is pointwise**: no uniformity in n is needed for b > e^{1/e}; the base e^{1/e} itself is a separate parabolic statement.
  (iii) separate fields for the entry index and the logarithm lift (deck index) past ln b = 26.3.
  (iv) DE2 → remark, DE3 → keep the disc (both agree with the recommendations; still the author's).
  NUM: n·θ → π (n = 8197 at b = 1.4446679), the offset drifting like the bottleneck law's. Corrected: the note's A₀ = A_n∘f^n − n is only the Abel extension.
  Plan in `record/KNESER-INPUT.md` §Entry transport.
- 2026-11-02 (night) — **ST3 written as one theorem**: book `thm:only-rule` (with `def:end-rule`). Every end rule (a good ⋄-chart at a pair the rule chooses)
  equals 𝔄⋄ near x₀: on exp and its conjugates outright, and on 𝒦_DW given one chart with injective ψ. Naturality follows rather than being assumed.
  An assembly of accessibility, `thm:endchart`(iii) and the two uniqueness theorems; hand, awaits FZ4. This closes the ST3 row's "only rule not yet written".
  **Lean**: `OCAC/EntryTransport.lean` (four theorems, standard axioms, not pinned): the entry index exists for every b > e^{1/e}, plus the Q-step drift
  lemma and the deck condition for exp. KNESER-INPUT.md §Entry transport has a branch caveat: Q∘g = Q only along a continuous branch; crossing Γ gives
  λ₀^{−m}.
- 2026-11-03 — **audit passed** (8558 jobs; the audit file alone took 2262 s, so run it in the background with no timeout). `OCAC/EntryTransport.lean`:
  11 theorems pinned on the standard axioms. They cover the entry index for every b > e^{1/e}, the drift-free transport of the puncture's inverse orbit,
  n = 0 ⇔ Re L ≤ 0, and the deck condition for exp. Uncommitted on `reach-base`. FZ4 reader's packet: `~/book/monograph/notes/F4-reader-packet.md`.
- 2026-11-03 — **decisions** (author): DE2 → (b), rank 5 is a numerical remark; DE3 → keep the disc, read as admissibility of the
  construction. **Commits**: papers `selection-2026-11` (3), book `paper-restructure` (4), ocac_2 `reach-base` (EntryTransport pinned; KneserInputEntry).
  **ST1 interface widened in Lean**: `EntryInput` (entry step instead of KI2, KI3); the current input is entry = 1; an entry input exists for every
  b > e^{1/e}. What remains for ST1: the seam group over `EntryInput` (entry = 1 first, then transported n ≠ 1), the lift past ln b = 26.3, and the
  XP port itself.
- 2026-11-03 (evening) — **ST1 interface work, Lean, audited** (8561 jobs).
  - `EntryInput` audited and fixed: principal-pair field; the entry step is unique.
  - The seam's real-axis geometry is proved over `EntryInput` for every n (`EntrySeam`).
  - The transport composes, has nonzero derivative and coherent drift.
  - The logarithm-lift field `EntryLiftInput` (principal for ‖L‖ ≤ π; otherwise any lift ⇔ deck condition).
  - Tests with exact fixed points L(θ): n = 0 (all θ ∈ [π/2, π)), 1 (π/3), 2 (π/4).
  Still owed for ST1: the analytic seam modules (quotient map, boundary limit, local extension) restated over `EntryLiftInput`, then the XP
  port. Strategy Tree II TQ11, TR18–TR21; `record/KNESER-INPUT.md`.
- 2026-11-03 (evening) — **port part A done** (`~/ocac_base`, audited there): the Koenigs datum and TK model of the normal form for every
  input (every b > e^{1/e}), via KoenigsBase §1–§2 plus a new general injectivity lemma; tests n = 0, 1, 2. Parts B–F remain (`ocac_base` README).
- 2026-11-04 — **port part B done** (`~/ocac_base`, audited): the lens geometry, the puncture e^c on the seam, coverage and the half-disk chart for every
  KneserInput (94 general theorems imported, the exp-specific ones restated); tested at θ = π/3. Parts C–F remain.
- 2026-11-04 — **port part C core done** (`~/ocac_base`, audited): the winding theory for any Koenigs datum and log; SplitInput's band KC2 now consumed
  (winding ≤ −1 off the puncture). Rest of C re-scoped: certificate modules and exp-numerics reach are replaced, not ported; C and D interleave.
- 2026-11-04 — **port part D through the normalized chart** (`~/ocac_base` ec472dd, audited 282 + 20): for every KneserInput the quotient map,
  route S, the raw Abel equation, hlim and hcusp are PROVED; a new Koenigs uniqueness lemma carries SplitInput's KC2/QT1 to the chain's own chart.
  `exists_normalizedChart_of_splitInput`: SplitInput + N-step reach + V ≠ ℂ ⟹ the normalized chart. Owed in D: N-step reach over KneserInput (exp's
  two-step reach used exp numerics; ReachBase's is in base coordinates), QT2 (with ChordSectorBC §2), Q4FromSeam, the Reduction Theorem.
- 2026-11-04 (later) — **port part D complete; test (a) passes** (`~/ocac_base` 187e29b, audited 318 + 20). For every KneserInput:
  **N-step reach PROVED over KneserInput** (soft proof: c > −1, height growth, drift; replaces exp's two-step numerics;
  ReachBase, TR6, already had reach for e^{λz} with a uniform bound), **QT2 from hfib**, QT4 from the seam
  extension, and `reduction_theorem`: **SplitInput + seam ⟹ AbelChartData (e^{z+c})**. Instantiated at θ = π/3. Remaining hypotheses on the
  path: SplitInput (KC2/QT1 certificates) and the seam (part E).
- 2026-11-05 — **port part E done: the seam is a theorem for every input; XP1 PROVED** (`~/ocac_base`, audited, uncommitted).
  Six modules (Contract, Limit, Height, Puncture, Assembly, TestsE; ~1.3k lines), restating ocac_2's SeamInterface/SeamFrontier/SeamLimit/
  SeamHeight/SeamPuncture/SeamAssembly for `𝔈_c` (logN in place of log, puncture e^c in place of 1). Field KI3 `Re L < e^c` is exactly what
  the continuation right of the puncture needs. The puncture needs no numerics: exp's `1/10 < e^{−2}` becomes `η = e^{c−‖L‖}`.
  **`abelChartData_of_splitInput : K.SplitInput δ → Nonempty (AbelChartData (expN K.c))`**, so `x8aChart : X8aChart`; test (b) at θ = π/3.
  Remaining for ST1 (bˣ): the ⋄ layer (XP2, exp: 8 modules ~2.4k lines, two call certificates); SplitInput (KC2/QT1) for bˣ;
  entry ≠ 1 and the lift past ln b = 26.3.
- 2026-11-05 (later) — **⋄ layer ported: XP2 PROVED** (`~/ocac_base`, uncommitted). Four modules (Port/Diamond: OrbitClosed, Cusp,
  Exists, Tests; ~890 lines) restating KneserOrbitClosed, KneserCuspAsymptotics §0–§1, KneserTetration §1, KneserTKCriterion FC3,
  KneserRouteA §1, `kneser_diamond_data`; Kneser's `tet` is not needed. exp's numerics in this layer (two-step reach, `orbit_short`) are
  replaced by soft arguments: the first exit time, and a **winding bound at L** (Im Λ grows by Im L per step along an orbit in D, while
  χ ≈ z − L misses the ray ℝ₊L on D near L, so Im Λ has a window of width 2π: ≤ 2π/Im L steps). **`diamondExistsN_of_splitInput`**,
  **`x8aDiamond : X8aDiamond`**, and in the bridge **`diamondExists_base`**: for b ∈ [2.3, 4.5], `SplitInput δ ⟹` a good ⋄-chart of bˣ,
  unique on its region. **ST1 for bˣ on [2.3, 4.5] now rests on SplitInput (KC2/QT1) alone.** Remaining for ST1: SplitInput for bˣ; bases
  outside [2.3, 4.5] (entry ≠ 1, lift).
- 2026-11-06 — **certificate interface weakened; the corner L is a theorem** (`~/ocac_base`, audited, uncommitted). Parts E and ⋄ now
  take tile injectivity only; `NoZeroReturn` (no zero-winding return tile → tile under logNʳ, r ≥ 2) implies it, and SplitInput implies
  `NoZeroReturn`. **`noZeroReturn_near_L`** (Lean, no numerics): no such return starts near L — the tile's corner has opening arg L = Im L,
  χ ≈ z − L keeps Im Λ in a window of width (3/2)Im L there, and a zero-winding return moves it by r·Im L ≥ 2 Im L. So
  **`diamondExistsN_of_off`**: ∃ ρ₀ > 0, ∀ ρ ≤ ρ₀, `NoZeroReturnOff K ρ` ⟹ good ⋄-chart. **What remains of ST1 for bˣ is
  `NoZeroReturnOff` on the compact part of the tile away from L** (KC2/QT1 there). OPENNESS-E step 2 (uniform Koenigs germ at the corner)
  is no longer needed for route B.
- 2026-11-06 (later) — **KC2 reduced to a collar certificate** (`~/ocac_base` Port/Band, audited 465 + 21, uncommitted). Corner band soft
  (any κ > 0); exp's K2Assembly (frames, exhaustion, maximum principle, one branch) ported for every input. **`diamondExistsN_of_collar`:
  CollarArg (1-D arg χ band on chord, arc collar, seam strip, semicircle, away from L) ∧ QT1 ⟹ good ⋄-chart.** ST1 for bˣ now = Lean +
  {CollarArg (Arb), QT1 (port owed: Q1Base, ~1.2k lines)}.
- 2026-11-06 (end) — **commits** (ocac_base master): d6db4b4 (part E, ⋄ layer, TileInj interface, corner; audit 429 + 21), 56daa20
  (KC2 → collar certificate; 465 + 21), and **GlobalArgumentBand ⟹ NoZeroReturn** (`Port/Diamond/Return`; 473 + 21): one window of width
  < 2 Im L for Im Λ excludes zero-winding returns, so the numerics owe exactly (i) that window on the excised tile (CollarArg) and
  (ii) `PunctureNonzero` (winding ≠ 0 at the puncture; weaker than QT1). **QT1 analysis** (ocac_base README, step 8): branch coherence
  (winding = −visits, VisitCountBase) ports without numerics; the M = 5 thresholds all become "M large, δ small" (exact logN p = 0;
  the real orbit of e^c escapes, and 𝔈(e^c) > ‖L‖ forbids short returns into the ball), but δ₀ is then non-explicit while the band
  certificate needs an explicit δ — an elementary explicit δ₀ estimate is the remaining number.
- 2026-11-06 (night) — **QT1 proved, soft** (`~/ocac_base` Port/QT1, commit after 9113a2b; audit 514 + 21). Winding = −visits ported
  (no numerics); **`exists_punctureNonzero`**: ∃ δ₀ > 0, ∀ δ ≤ δ₀, every return touching B(e^c, δ) has nonzero winding — none of the
  M = 5 machinery. **`diamondExistsN_of_collar_only`: for every KneserInput the good ⋄-chart follows from `CollarArg` alone** (arg χ band
  of width Im L + 2κ on the 1-D collar of the excised tile, away from L). Owed before a certificate can be applied: an explicit lower
  bound for δ₀ (elementary); then the Arb collar run at that δ for b ∈ [2.3, 4.5] (ST1 = Lean + Arb).
- 2026-11-06 (night, later) — **QT1 at an explicit radius** (`~/ocac_base` Port/QT1/Explicit; audit 523 + 21): `punctureNonzero_explicit`
  with every constant explicit (M an admissible parameter, k, two Lipschitz moduli). Numbers for bˣ (mpmath, uncertified,
  `ocac_base/numerics/q1_delta0.py`): admissible relative radius δ₀/e^c ≥ 5.3·10⁻⁴ on [2.3, 4.5]; the existing bˣ frontier run at radius
  10⁻³ is admissible except on b ∈ [3.26, 3.47] (there: rerun the semicircle at ≈ 5·10⁻⁴, or sharpen case (b)). What remains for ST1 on
  [2.3, 4.5]: the Arb collar certificate in the CollarArg form (chord, arc collar, seam strip, semicircle, away from L) at such a radius.
- 2026-11-07 — **ST1 for bˣ on [2.3, 4.5] CERTIFIED (Lean + Arb)** (`~/ocac_base` 06cf31f; audit 525 + 21, all standard).
  Lean: `diamondExistsN_of_certificate` (Port/QT1/Certificate) — `CollarArg K δ η κ 0` + side conditions + the explicit QT1 inequalities ⟹
  good ⋄-chart. Arb: `numerics/collar_cert.py` checks all of them for every b ∈ [2.3, 4.5] at δ = 5·10⁻⁴, η = 10⁻⁵ (base coordinates):
  corner disc B(L, 0.04) by the Koenigs tail, chord/arc collar/seam strip/semicircle by a two-part centred form (disc iteration at the
  midpoint base, λ-derivative of w − L over the cell); 3 660 cells, gap-free (`check_cover.py`), worst margin min(y/2, π/4) − κ ≥ 0.183.
  The 10-17 frontier run (book/numerics/frontier_pieces, 2 880 cells, radius 10⁻³) certified curves only (chord, seam, circle, arc), not
  the CollarArg form (2D strips, fixed band position, corner); it is superseded, not wrong. Remaining for END:
  window edges outside [2.3, 4.5], FZ1–FZ4 (human readings).
- 2026-11-19 — **ST1 off [2.3, 4.5] stated precisely** (`~/book/record/KNESER-INPUT.md` §"ST1 off [2.3, 4.5]"; NUM `book/numerics/entry_margins.py`,
  `entry_relpos.py`). The entry index jumps at transition bases β_n (β_1 = 1.88394, β_2 = 1.63568, β_3 = 1.55524, … ↓ e^{1/e}; β_0 = e^{π/2}).
  The certificate's δ-margins vanish at both ends of every entry interval, so a finite run covers compacts only. This includes the
  window itself, which corrects "the rest of the window is the same run" (selection report item 3, Strategy Tree II RO). Near e^{1/e},
  away from the β_n, the shrinkage is only scale: the relative puncture position σ̃ stays O(1), and the band condition κ < Im L/2 is scale-free.
  ST1 split into ST1-port (Lean, n ≠ 1), ST1-cert (compacts), Lemma LT (transitions, lens perturbation), Lemma LP (parabolic edge in renormalised
  coordinates, Lavaurs phase; research, no prior found), Lemma LH (n = 0, lift, s = ln ln b ∈ [0.45, 26.02], b⋄ NUM). ST1 and KB rows updated
  (both still said the bˣ construction / XP was open). Literature pass §13 (Mino 2611.08944 for BR/T).
- 2026-11-19 (later) — **NUM test of Lemma LP** (`book/numerics/entry_band_renorm.py`, `entry_band_sweep.py`; KNESER-INPUT §"ST1 off", later
  entry). The renormalised band variable u = (arg χ + π/2)/y converges at fixed σ̃ as n → ∞ (n = 2 … 89; e.g. u_min → −0.262 at σ̃ = 0.4), and
  the limit margin is ≥ 0.16 (κ/y ≈ 0.34 < 1/2): LP1 and LP2 supported. The band does not degenerate at the β_n; only the frame's room for the
  semicircle does. arg χ has a limit at the puncture (u_P ≈ 0.2, logarithmic rate), so the band holds on the whole punctured half-disc.
  The explicit QT1 radius is ~exp(−e^{π/y}) near e^{1/e}, so it is unusable there; route via soft QT1 (`diamondExistsN_of_collar_only`) +
  CollarArg uniform in δ + a puncture-limit lemma. Lemma LT reduces to the exact bases β_n; Lemma LP to proving the renormalised limit LP1.
- 2026-11-19 (night) — **correction + QT1 obstruction near e^{1/e}** (KNESER-INPUT, night entry; `book/numerics/entry_puncture_deep.py`,
  `entry_w_visit2.py`, `entry_w_before_tile.py`). Retracted: "arg χ has a limit at the puncture" (it has none, by `thm:no-limit-puncture`; the
  earlier numerics were the ln ln drift). Found: QT1's far-left route needs ln ln(1/δ) ≥ T ≈ π/y, and that threshold is sharp for W's far-left part.
  At that depth the seam band is already lost near e^{1/e} (u(T) = 1.70 > 3/2 at n = 462), so the current QT1 + round-ball CollarArg design cannot
  give ST1 on (e^{1/e}, b_par]. Repair: the orbit visits W at an r-independent step n + O(1…31), at re-entry into the bottleneck from the right,
  before it returns to the tile (tested to n = 462, r down to 10⁻⁶⁰). New lemma **QT1-re** (to prove) replaces far-left QT1 off the window.
- 2026-11-19 (late night) — **QT1 without the far-left threshold, Lean** (`~/ocac_base` `Port/Q1/Cross.lean`, standard axioms, uncommitted).
  `mem_WN_of_cross`: a step from strictly above the line L + ℝL to on/below it is a visit to W. Far-left points are above the line and
  tile points below it, so every return stretch from a far-left point to the tile visits W. `punctureNonzero_cross` = QT1 without
  exp T ≤ M, with case (a) weakened to (3/2)δ/p ≤ e^c; `diamondExistsN_of_certificate_cross`. Window radii unchanged (T small there). Off the
  window the doubly exponential radius is gone; left for n ≠ 1 is case (b)'s crude 2q per-step growth (≈ 2^{−π/y}), plus the ST1-port transport.
- 2026-11-20 — **ST1 for bˣ on `[1.9, 4.75]`** (LEAN + Arb). Run `run_left.sh` finished: `[1.9, 2.21]` at δ = 10⁻⁴, 13 130 cells, all
  12 chunks CERTIFIED, no failure; margin 0.291 (2.17) → 0.155 (1.9), the approach to β₁. `check_cover.py 1.9 4.75`: gap-free, 17 365 cells,
  min margin 0.1547 at b = 1.9. Instance: `OcacBase.Bridge.kneserInput_base_19` — KI3 for λ ≥ 0.6405 from `x = r cos y`, `y = r sin y`,
  `r = λe^x` (split at y² = 1.04; Taylor bounds `sin y ≥ y − y³/6`, `cos y ≤ 1 − y²/2 + y⁴/24`, proved by monotonicity), replacing
  `λe^λ > π/2` (false below 2.108); `goodDiamond_base_of_N_19`. Left in the window: `(1.88394, 1.9)` and `(4.75, e^{π/2})`, Lemma LT.
  Selection report updated (Thm 7.2 on `[1.9, 4.75]`).
- 2026-11-19 (night, 2) — **Correction and widening: ST1 for bˣ on `[2.21, 4.75]`.** The entry below claimed `[2.3, 4.75]`, but the Lean
  instance `kneserInput_base` (ocac_2) is stated only on `[2.3, 4.5]`, so `[4.5, 4.75]` had the certificate without an input to apply it to.
  Fixed: `OcacBase.Bridge.kneserInput_base_wide` (`[2.21, 4.75]`, same two bounds `λ < π/2`, `π/2 < λe^λ`) and `goodDiamond_base_of_N_wide`
  (DiamondExistsN ⟹ good ⋄-chart of bˣ), standard axioms. The left-edge engine (λ-part by disc iteration, `LAM_DISC`; centre-point depth
  `PT_STOP = 10⁻¹²` to stop rectangular-ball wrapping) certified `[2.21, 2.3]` (450 cells, δ = 5·10⁻⁴, min margin 0.3017); gap-free cover of
  `[2.21, 4.75]`: 4 235 cells, min margin 0.1708. `[1.9, 2.21]` at δ = 10⁻⁴ is running; every accepted cell there is 2.5·10⁻⁵ wide
  (1.25·10⁻⁵ near 1.9), margins ≥ 0.155. Below b ≈ 2.108, `λe^λ > π/2` fails, so the instance needs a sharper proof of KI3 (true down to
  β₁ = 1.88394). `check_cover.py` now restricts the gap scan and statistics to the requested range (it used to report gaps beyond `hi`).
  Selection report updated (§7.1, the six pieces; Thm 7.2 on `[2.21, 4.75]`; Rem. on the left edge).
- 2026-11-19 — **ST1 for bˣ on `[2.3, 4.75]`** (ocac_base 2be5b23; *instance only on `[2.3, 4.5]`, see the correction above*): collar + QT1 certified on `[4.5, 4.75]`, 125 cells, δ = 5·10⁻⁴; gap-free
  cover of `[2.3, 4.75]`, 3 785 cells, min margin 0.1708. The left edge `[1.9, 2.3]` is not run: the engine's λ-part bound (box iteration,
  Bv ≈ 123 at b = 1.95) fails at any cell width; it needs disc iteration (KNESER-INPUT). The QT1 radius there dips to 1.3·10⁻⁴ (b ≈ 2.204).
- 2026-11-21 — **END / ST1, Lemma LP: a route through the gate** (`plan/LEMMA-P-GATE.md`, HAND, unread). The ⋄-definition is local, so the
  near-parabolic (Douady–Lavaurs–Shishikura) Fatou coordinate of bˣ on the gate between `L_b, L̄_b` is itself a good ⋄-chart. The FC3 bound
  comes from hyperbolic geometry: univalence onto a strip of width `k` gives growth `e^{π Im w/k}`, which is below the `e^{2π Im w}` of a negative
  mode. Orbit-closed comes from the convexity of the strip; end-proper from Carathéodory; reality from Liouville on the cylinder. Consequence:
  Lemma LP holds non-effectively, covering every `β_n < b_par` with no puncture analysis. LP1/LP2 (the renormalised collar band) are no longer on
  the path. External input (G): the perturbed Fatou coordinate for **complex** α (repelling pair; `arg α → 0`). The version read is Zhang
  arXiv:2202.12372 Prop. 3.11, for real α; the exact Shishikura 2000 / Lavaurs reference is owed. New sub-items: **P-eff** (explicit
  `b_par`) or **G-cert** (certify (G) at one base), to join the certified range. Lavaurs convergence gives `MathProblem.md` Conjecture 2
  items 1–2 *for the ⋄-chart*, with `Re(1/α_b) = π√(2/(eσ)) + O(√σ)` and `Im(1/α_b) → π/3 = π(1 − ι)` (NUM, consistent with Bases
  `prop:torus-at-eta`); the identification with Kneser's construction is ST2 at these bases. Grade pending a literature pass (likely dashed).
- 2026-11-21 (2) — **END / ST2 at the gate bases: ψ-injectivity proved** (`plan/LEMMA-P-GATE.md` §6, Thm 6.3, HAND, unread). The
  hypotheses of Thm 6.3 are a good chart on `𝒦_DW` whose image contains a vertical strip of width 3 down to ℝ (Σ), and whose upper
  half lies in `g(ℍ)` (B). Under them, the canonical map ψ is injective. The proof cuts ℍ along the chart's own column `Γ* = F(c₀ + iℝ₊)`.
  The jump `h* = u*∘f − u* − 1` is then 0 off the column `C` just before the cut, and a single value `±τ` on `C`. A ψ-collision forces a
  zero-sum orbit segment (`χ` injective), while every re-entry into the chart passes through `C` (last-exit argument). This replaces
  the case analysis of returns near the end, near ℝ and through the puncture. Corollary 6.4: for every `b ∈ (η, b_par]`, the gate chart
  meets (Σ) and (B), so with `thm:uniqueness-kdw` the ⋄-chart exists and is unique (ST1 + ST2), modulo the input (G). The
  near-parabolic Fatou coordinate *is* `𝔄⋄[bˣ]` there. NUM check: 3 910 sampled returns, all through `R_up`, none with zero winding.
  Next target: (Σ) and (B) for some chart of a general `f ∈ 𝒦_DW`, which would give ST2 on the class with no ψ hypothesis.
- 2026-11-21 (3) — **END / ST2 on 𝒦_DW: column criterion** (`plan/LEMMA-P-GATE.md` §7, Thm 7.1, HAND, unread). If some good chart of
  `f ∈ 𝒦_DW` has a *column* (a closed curved band of width 1 in its image, from ℝ to the top, with `F(K) ⊂ g(ℍ)`), then ψ is injective,
  and ST2 holds for `f`. The proof cuts along the column's right edge. The jump `h'` is `τ' ≠ 0` on the column and in `{0, τ'}` elsewhere:
  steps cross the cut only left to right, and the disc condition `|ℓ − πi| ≤ π` is exactly `Re τ ≥ 1`. A ψ-collision then needs a
  zero-sum orbit that starts in the column, which is impossible. This supersedes Thm 6.3. Cor. 7.2: ST2 holds wherever ST1 is known
  (exp, bˣ on [1.9, 4.75], gate bases). The whole class is reduced to the **Column Conjecture**: every f with a good chart has a column
  chart. The open part is the middle heights of a pathological region.
- 2026-11-21 (4) — **Column Conjecture attacked; withdrawn as stated; record error found** (`plan/LEMMA-P-GATE.md` §8; hand,
  unread; numerics `plan/t1_top_collision.py`).
  - **Lemma 8.1 (FC1 at the top).** A good ⋄-chart whose image contains, above some height, a band of direction `d` and width 1
    has `r(d) = Re τ − cot(arg d) Im τ ≥ 2`. For a vertical strip this is `Re τ ≥ 2`, that is `|ℓ − πi/2| ≤ π/2` (half the disc).
    Proof: Rouché at `w + 1 − τ` gives `f(F(w)) = F(w')` with `w' ≠ w + 1`.
  - **Consequence for the conjecture.** No vertical column exists when `1 ≤ Re τ < 2` (`bˣ`: `ln b ∈ (62.535, 1.99551·10¹¹]`), so
    the Column Conjecture as stated is withdrawn.
  - **Thm 8.2.** The column criterion holds for slanted columns.
  - **Cor 8.3.** For `bˣ` with `ln b ≤ 26.308`, Kneser's Ψ_b being biholomorphic on the TK region `G_b` gives ST2, hence `∃!`.
    Beyond 26.308 (the deck lift) the column is owed.
  - **New target: the Slanted Column Conjecture** (open, middle heights).
  - **Book errors flagged, not edited.**
    - `prop:flowreach`(iii)–(iv): `A/t` on `tet` of a vertical strip violates FC1 for `t > t*/2 = 2.2235`. Checked at `exp^{∘3}`
      and `exp^{∘4}`: `tet(w') = exp³(tet(w))` to `6·10⁻¹⁷` with `w' ∈ S`. The claim is certified only for `t ≤ 2` (FC1 needs injectivity on width `2t`) and numerical to `2.2235`;
      "`A/n` selected for `n ≤ 4`" holds only for `n ≤ 2`.
    - `rem:disc-is-a-choice` and the comment after `def:diamond`: "the disc admits exactly the ends at which a vertical strip works"
      is false; it is the half disc. The rationale for DE3 needs rewording; the decision itself stands.
  - **Not affected:** the ST1 window `[1.9, 4.75]` (`Re τ ≥ 3.70`), `exp`, the gate, Lemma LH (slanted TK charts), and `b⋄`.
- 2026-11-21 (5) — **ST2 for `bˣ` at every base `b > η`; ST2 on `𝒦_DW` reduced to the Fundamental Arc Conjecture**
  (`plan/LEMMA-P-GATE.md` §9; hand, unread).
  - **Thm 9.1.** If `f ∈ 𝒦_DW` (D4) has a fundamental arc, every good chart has injective `ψ`, and ST2 holds with or without the
    disc. A fundamental arc is a Jordan arc `Γ ⊂ B₀` from `x* ∈ ℝ ∖ P` to `q`, transverse at `x*`, with `Γ ∩ g(Γ) = {q}`.
    - Proof outline: cut along `Γ`, glue `gΓ ~ Γ` by `f`, uniformise to get `ψ_Γ`. The jump `h` is computed at the real axis via
      `ℓ_ℝ`: `τ'` on `C`, 0 on `O`. Telescoping shows `ψ_Γ` is injective. The `q`-end is a puncture (harmonic measure). Then the
      counting argument of `thm:uniqueness-kdw` with `ψ_Γ` as reference.
    - Needs no chart region, no column interior, no end geometry and no disc. It contains Thms 7.1 and 8.2.
  - **Thm 9.3.** For `e^{λz}`, `λ > 1/e`, the segment `[x*, L]` (`x* > 0`) is a fundamental arc. In polar form, `log R` is convex
    on the segment and linear on its image, and the two meet only at `L`.
  - **Cor 9.4.** ST2 for `bˣ` at every `b > e^{1/e}`, so ST2 on `𝒦_b` is closed (hand). It depends on `thm:uniqueness-kdw` (audit)
    and `thm:exponent-forced` (machine-read twice), and supersedes the ST2 parts of Cor 6.4, 7.2 and 8.3.
  - **Open:** the Fundamental Arc Conjecture on `𝒦_DW`. Numerically the segment works for `e^z + εe^{2z}`
    (`plan/fundamental_arc_check.py`).
  - **Slanted Column Conjecture:** not proved, and no longer needed for ST2.
  - **Noted, not pursued:** ST1 by gluing needs `f(C) ∩ C = f²(C) ∩ C = ∅`.
- 2026-11-22 (6) — **Proposal.md read; the gluing route to ST1 is the next step** (`plan/LEMMA-P-GATE.md` §9, last paragraph).
  - The proposal's "fundamental-arc Kneser construction" is the existence half of Thm 9.1. Of its three decisive questions, the
    conformal type and the ⋄-asymptotics are answered (Thm 9.1, Step 7). FC1 reduces to `f(C) ∩ C = ∅`, given collars on the `Γ`
    side only and `r = 2π/Im ℓ > 2`.
  - Numerics (`plan/glue_t1_check.py`): `f(C) ∩ C = ∅` for `bˣ`, `ln b ∈ [0.38, 1000]`, three `x*` each. `f²(C) ∩ C ≠ ∅` for
    `ln b ≥ 20`; it is not needed.
  - **Lemma LG** (`gΓ` radially inside `Γ`, `x* > 1`) would give ST1 by hand on `(η, b⋄]`.
  - The hybrid and exhaustion variants are kept as fallbacks near `η`; the extremal one is a sequel.
  - Book coverage checked: PR6 in full. PR1–PR5 appear only as atlas refutations (PR2, PR3, PR5); PR4 is "its own paper"; PR1 is absent.
- 2026-11-22 (7) — **telescoping.md reviewed** (outside proposal).
  - §§1–4 and §6 are the affine structure of the solution set: `thm:chart-torsor`, solutions affine over `I(f)`. Affine combinations
    with `Σaⱼ = 1` are Abel solutions but generally not charts (injectivity and FC3 fail), and complex weights break reality. Nothing
    new.
  - §5 (limits) is the exhaustion variant of Proposal.md: it needs normality, Hurwitz and a uniform FC3 bound.
  - §7 ("iterative Abel selection" by Fourier-mode elimination): selection is one step (Liouville) once an admissible chart exists. As
    an existence method it is a convergence proof for a Kouznetsov/Paulsen-type iteration. Kept as a fallback, after Lemma LG.
  - The telescoping that matters in the record is along orbits (the jump cocycle `Σ h(ζ_j)` in Thms 7.1 and 9.1), not across
    solutions.
- 2026-11-22 (8) — **Lemma LG proved; ST1 for `bˣ` at every base `b ∈ (η, b⋄]`, by hand** (`plan/LEMMA-P-GATE.md` §10, Thm 10.1;
  HAND, unread).
  - **Lemma LG.** The line `l` through `x*` and `L` separates `C` from `f(C)`, for every `x* > 0` and every `λ > 1/e`.
    - `G(t) = (g(w_t) − x*)/(L − x*)` has `G' = 1/(λw_t)`, so `Im G` decreases strictly to `G(1) = 1`. Hence `gΓ` lies on the
      `0`-side of `l`.
    - `fΓ` lies beyond `l` (Thm 9.3).
    - So `C ⊂ H₀` and `f(C) ⊂ ℂ ∖ H̄₀`.
    - No polar argument, no `x* > 1`, no asymptotics. NUM agrees at 40 digits up to `ln b = 1.99·10¹¹` (`plan/lemma_g_check.py`).
  - **Thm 10.1.** The glued chart on `U = C ∪ Γ° ∪ f(V)`, symmetrised, is a good ⋄-chart: FC1–FC4, orbit-closed, end-proper.
    Near `L`, FC1 needs only `y = Im ℓ < π`. With Cor 9.4, `∃!𝔄⋄[bˣ]` holds on all of `𝒦_b`.
    - It needs no Lean, Arb, Lemma LP, (G) or Lemma LT.
    - It rests on Thm 9.1 Steps 3–7 (hand) and `thm:exponent-forced`.
  - **Paulsen–Cowgill's unproved simple connectivity** (LIT §3a) is filled by another route. Grade NEW, to regrade.
  - **(E′) on `𝒦_DW`** reduces to a *Separated Fundamental Arc Conjecture* (an arc with `f(C) ∩ C = ∅` and `Im ℓ < π`).
  - **Not edited:** the book, the selection report (`sec:existence`, `sec:split`), the strategy-tree maps.
  - **Owed:** a human reading (it now carries ST1 and ST2 for `bˣ`); a numerical comparison of `𝔄_Γ` with Kneser at `b = e`.
- 2026-11-22 (9) — **The glued chart is Kneser's chart at `b = e` (NUM)** (`plan/glued_chart_compare.py`; LEMMA-P-GATE §10, Owed).
  - **Method.** `𝔄_Γ` was computed directly from Thm 10.1's data. The domain is `D = C ∪ C̄` for `Γ = [x*, L]`, `x* ∈ {1.5, 2, 2.5}`;
    the gluing is `log w ↦ w` on `Γ`; the asymptotics are Koenigs at `L, L̄`. It uses the strip-coordinate least-squares method of
    `kneser_lean_window.py`, and no Kneser, TK or `H` data.
  - **Agreement with Kneser.**
    - The gluing residual is `≤ 2·10⁻¹¹`.
    - `φ(0)` matches TK to `≤ 3.8·10⁻¹³`, and `tet(1/2)` matches to `≤ 6.4·10⁻¹³`.
    - `A(x) − A(0)` matches the Lean-window chart on `[−3, 12]` to `≤ 1.6·10⁻¹¹`.
    - So the existence construction lands on the expected chart, independently of the arc.
  - **Pitfalls recorded:** keep `K/X ≈ 3.75`; compute the corner data in mpmath (`e^L − L` in double precision); use a gentle
    switch (`a = 0.5`).
  - **Not certified.**
- 2026-11-22 (10) — **Selection report updated** (`selection/selection.tex`, 14 pp; clean build).
  - New Thm `thm:exist-glue`: Lemma LG with its proof, and the gluing route.
  - The NUM comparison with Kneser.
  - Timeline rows for 22 Nov.
  - `thm:selection-target`: (ST1) at every base by hand.
  - `sec:split` relabelled as the machine route.
  - (E′) reduced to the Separated Fundamental Arc Conjecture.
  - Remains item 1′: read LEMMA-P-GATE §§9–10.
  - Verdict: proved by hand on all of `(η, b⋄]`, unread.
  - The book and the strategy-tree maps are still not edited.
- 2026-11-22 (11) — **Book updated** (`~/book/monograph`, 200 pp; clean build: 0 errors or undefined refs, load-bearing, citecheck and lint pass).
  - **New §10.5 "Existence by gluing"** (selection-theorem chapter):
    - `def:farc-separated`;
    - `thm:exist-farc` (a separated fundamental arc gives a good ⋄-chart on `𝒦_DW`);
    - `lem:segment-separated` (Lemma LG);
    - `cor:exist-unique-base` (∃! at every base up to `b⋄`);
    - `rem:gluing-check` (numerics, Paulsen–Cowgill, the Separated Fundamental Arc Conjecture).
    - Each is in a "grade pending, 2026-11-22, by hand, unread" box.
  - **Stale text corrected** (the book still stopped at 4 Nov for ST1):
    - the status table, now including the Lean + Arb result on `[1.9, 4.75]` (formal statement not yet printed);
    - the "target" sentence: the title is kept until floor V2 is read;
    - the chapter intro, contract and general form;
    - `rem:exponential-type` and the "Existence beyond 𝔈" paragraph;
    - floors V2 and V1;
    - floor-plan rows ST1, ST2, DE1 and KB;
    - the programme contribution paragraph and the Paulsen–Cowgill row.
  - **Catalogue:** `thm:farc`, `thm:exist-farc` and `cor:exist-unique-base` added.
  - **Scripts:** `lemma_g_check.py` and `glued_chart_compare.py` copied to `~/book/numerics/` and cited there.
  - **Not committed.** The book also carries the uncommitted 21 Nov edits (parity, transport, STATUS). The strategy-tree maps are not regenerated.
- 2026-11-22 (12) — **Strategy Tree II maps updated** (`~/book/strategy-tree2`, clean build; uncommitted, together with the 21 Nov edits).
  - **Lane T, now "the fundamental arc (21–22 Nov)":**
    - T11 (ST1 by gluing) goes from open to by hand;
    - new cards: T13 (Lemma LG, by hand), T14 (glued chart = Kneser at `b = e`, NUM), T15 (Separated Fundamental Arc Conjecture, open).
  - **⋄ map:**
    - TR43 goes from owed to unread (ST1 at every base);
    - new TR44 (NUM) and TR45 (owed);
    - U11's reading now includes U12, U13 and TR43;
    - TR40, TR41, TR16 and RI–HM are relabelled "machine route".
  - **Selection-rule map:** new SE12 (unread) and SE13 (owed).
  - **Goal and target texts:** ∃! for `bˣ` at every base `≤ b⋄`, by hand.
  - **Remain map:** 38 cards cover the 67 unfinished nodes.
    - The bˣ lane is now "machine route optional".
    - BN is now the Arb enclosure for T14.
    - E1 is the Separated Fundamental Arc Conjecture.
    - V1 includes the reading of gate §§9–10 (book §10.5).
  - **Selection report:** rebuilt with the new map (14 pp).
- 2026-11-22 (13) — **The segment is separated for `f_ε = e^z + εe^{2z}`, every `ε ≥ 0`** (gate §11; `plan/sep_arc_check.py`).
  - **Lemma LG′ (class; HAND, unread):** `Im f′ > 0` on `Γ ∖ {x*}` and on `gΓ`, `Im f > 0` on `Γ`, and `Γ ⊂ B₀` imply that `Γ = [x*, q]` is a separated fundamental arc
    (`f(C̄) ∩ C̄ = Γ`, `f` injective on `C̄` by Darboux–Picard), and that `y ∈ (0, π)`. For `bˣ` its step 2 replaces Thm 9.3 in Lemma LG by one line.
  - **Thm 11.1 (HAND, unread):** `0 < Im q_ε < π/2` for all `ε`. The hypotheses hold for any `x* > 0` if `Re q ≥ 0`, and for `x* = |Re q|` if `Re q < 0`.
  - **NUM:** 50 values of `ε ∈ [0, 10¹⁰]`, 5 values of `x*`, all pass. A grid test on `C` finds 0 hits; the opening at `q` is `y`. LP2 can fail pointwise at tiny `x*`, but separation still holds there.
  - **Disc:** `ℓ_ℝ = Log f′(q)` (NUM winding). `|ℓ − πi| ≤ π` iff `ε ≤ ε⋄ = 9.9775754508·10¹⁰` (unimodal, NUM).
  - **Consequence (conditional on the class version of Thm 10.1, three substitutions listed in §11):** `∃!𝔄⋄[f_ε]` on `[0, ε⋄]` by hand. This is the first existence proof outside exponential type; LEDGER §119 had it only NUM, for `ε ≤ 2`.
  - **Owed:** readings; `ℓ_ℝ = Log f′(q)` by proof; monotonicity of the disc distance; `Σ c_k e^{kz}` with `K ≥ 3` as the next test, where the termwise sign argument needs `Im q < π/K`.
  - Book, report and maps not updated.
- 2026-11-22 (14) — **The glued chart off the window, numerically** (gate §12; `plan/glued_chart_bases.py`). Segments `[x*, L]` for several `x*`, plus Kneser's tile taken as a glued arc, give one chart at every base tested.
  - **Bases:** 1.446, 1.45, 1.5, 1.7, 1.88, 1.89, `e`, 4.78, 4.85, 10, 30, 100 (entry indices 42, 20, 5, 2, 2, 1, 1, 1, 0, 0, 0, 0).
  - **Agreement:** `φ_b(0)` agrees to 10⁻¹³–10⁻¹¹ for `b ≤ 4.78`, and to 10⁻¹⁰–10⁻⁸ for `b ≥ 4.85`; the spread follows the gluing residual. At `b = e` it equals TK.
  - **Both uncertified window ends** (1.89 and 4.78) agree to 10⁻¹².
  - **Not resolved:** `b = 1.4447` (`y = 0.011`), only to 3·10⁻⁸ with narrow domains. The numerics need parabolic coordinates there.
  - **The tile is valid off the window** (`n = 0`, where 0 is in its window): the machine route's obstruction is technique, not geometry.
  - NUM, not certified. Owed: an independent Cauchy/TK reference at a few off-window bases.
- 2026-11-22 (15) — **Kneser's φ: explicit convergent representations** (`plan/KNESER-SERIES.md`, `plan/kneser_series.py`).
  - **Proved (given Ch. 6):** `h∘φ = R∘h`, where `R` is the half-turn of the quotient domain `V` about 0; Kneser's flow is the lift of `Aut(V, 0)`. So a closed form for `φ` is the Riemann-map problem for `V`.
  - **NUM:** Taylor series from the glued chart. `tet` at 0 has radius 2 (`log(w+2)`; subtracting it gives radius 3). `slog` and `φ` at 0 have radius `|L|`; `φ` is `C⁵`, not `C⁶`, at `L` (exponent `1 + 2πi/L`). 30 terms of `φ` give 1.5·10⁻¹² on `[0, 1]`.
  - **Walker–Robbins matrix slog** approaches the glued chart like `N⁻³` (7.6·10⁻¹⁰ at `N = 300`). Literature check owed.
- 2026-11-22 (16) — **Matrix slog → Kneser: reduced to one a priori bound** (`plan/MATRIX-SLOG.md`, `plan/matrix_slog.py`).
  - **Thm A (HAND, unread):** a real Abel solution at 0 with coefficients `O(k^c|L|^{−k})`, `c < κ = 2π Im L/|L|² − 1 = 3.447`, is Kneser's. The proof is a transition `Q` (TKGlue; second function needs only holomorphy and the Abel relation), sector estimates at `L`, and Fourier.
  - **Thm B (HAND):** the bound (B) `sup_N max_k |s_k^{(N)}|k^{−c}|L|^k < ∞` implies `a_N → a` on `|x| < |L|`.
  - **NUM:** (B) holds with `c = 0` (sup 1.259 at `k = 1`, `N ≤ 360`). The error is one mode, `Re(c_N(e^{2πia} − 1))`, with `c_N ≈ (−0.1368 + 0.0352i)N^{1−β̄}`: exponent −3.4466 vs −κ = −3.4470.
  - **Open:** a proof of (B). Literature check owed.
- 2026-11-23 (17) — **Matrix slog: Möbius model and the sharp missing lemma** (`plan/MATRIX-SLOG.md` §2026-11-23, `plan/matrix_mobius.py`).
  - **The model** `(x+t)/(1−tx)`, `A = arctan/θ`, reproduces the law `rate = π/θ − 1` (4.007, 5.009, 6.53 for κ = 4, 5, 6.5), the one-mode error (residual 10⁻¹⁶), and (B) with `c = 0` (sup `= 1/θ`).
  - **Ruled out:** no closed form for `N ≤ 4`; weighted singular values spread geometrically, so operator-norm stability fails.
  - **The sharp lemma:** for exp, `max_{|x|=|L|}|a_N| = (log N)/|L| + o(1)`, attained at `L` and `L̄`. Conjecture (B\*), `|a_N| ≤ C(1 + log 1/(1 − |x|/|L|))` uniformly in `N`, implies (B) and hence convergence.
  - **Next:** (B\*) for Möbius, via the maximum principle on `Re w > 0`.
- 2026-11-23 (18) — **Matrix slog: literature and dead ends** (`MATRIX-SLOG.md` cont., `LITERATURE-2026-10.md` §14).
  - **Literature:** the only proof is Trappmann's (arXiv:1008.1409; `bx`, `0 < b < 1`, triangularisation via affine invariance of `Poly_N`); exp is called "out of reach" there; Kneser equivalence exists only as forum claims. Thms A and B, the error law and Möbius universality are graded NEW (provisional; forum threads 358, 1203 and 1292 still to read).
  - **Dead end:** the orbit-averaging identity (`d_N` explodes off the disc).
  - **Möbius critical-circle law:** `max_{|x|=1}|a_N| = log N/(2θ) + O(1)`.
  - **What remains for (B\*):** Riemann–Hilbert or saddle-point asymptotics for the two-point Hermite–Padé system.
- 2026-11-23 (19) — **(B\*) attack plan** (`MATRIX-SLOG.md` cont. 2).
  - **E1:** no spectral gap in any matched analytic norm (Möbius), so all stability/Galerkin routes are dead.
  - **E2:** no exact Trappmann binomial structure at `L`.
  - **New exact reformulation:** a Padé-type problem with fixed poles at `1..N`: `Σ s_k/(z−k) = 1/z + Σ m! s_m z^{−m−1} + O(z^{−N−1})`.
  - **Plan:** L1 Padé/Rice asymptotics for exp (main); L2 Riemann–Hilbert for Möbius (fallback); L3 bordering bound; L0 forum threads.
- 2026-11-23 (20) — **Bordering identity, exact** (`MATRIX-SLOG.md` "Bordering"; `plan/matrix_bordering.py`).
  - **Identity:** `a_{N+1} = a_N − λ_N W_N`, where `W_N` is the monic degree-`(N+1)` approximate invariant (`ΔW_N = σ_N x^N + …`), `λ_N = ρ_N/σ_N = −s_{N+1}^{(N+1)}`, and `σ_N = det M_{N+1}/det M_N`.
  - **Proof:** uniqueness; Schur complement for `σ_N`.
  - **Telescoping:** `slog + 1 = x − Σ_{n≥2} λ_n W_n` whenever the series converges in the `|L|^k`-weight.
  - **NUM:** identity exact to working precision; weighted increments `~N^{−5}`; `W_N` on `[0, 1]` is a trigonometric polynomial in `2πa` to 10⁻⁶ (1 mode) or 10⁻¹¹ (2 modes). So the increments are near-invariants, which explains the one-mode law.
  - **L3 target:** bounds on `λ_N` and on the normalised `W_N`.
- 2026-11-23 (21) — **No recurrence or GF for `W_N` (exact evidence).**
  - `D_N = det[kⁿ − n![k=n]]` has large prime factors, so no product formula.
  - No `xᵃθᵇW_{N−j}` recurrence (rank tests over ℚ).
  - No holonomic recurrence for `D_N` or `σ_N` up to order 4, degree 5 (nullity 0).
  - Structural reason: the biorthogonality pairing `⟨φ,q⟩ = (φ(θ)q)(1) − (φ(∂)q)(0)` has no displacement structure: `⟨φ,θq⟩ = ⟨sφ,q⟩ − (φ(∂)[(x−1)q′])(0)`.
  - (T) needs asymptotics of `σ_N`, `ρ_N` and the shape of `W_N`.
- 2026-11-23 (22) — **`W_N` shape convergence** (`MATRIX-SLOG.md`; `plan/matrix_wshape.py`).
  - **Shape (NUM):** `W_N/C_N → c̃₀ + Re(e^{iφ}e^{2πia})` on compacts of `|x| < |L|` (relative errors at r = 0.6, 0.9, 1.1, 1.25 fall in `N`; 1.7·10⁻¹³ on `[0,1]` at `N = 240`; second mode `~N^{−3.4}`).
  - **Amplitude:** `c_{N+1} − c_N = −λ_N C_N`; increments `~N^{−4.447}`, alternating with parity (the earlier `N^{−6}` was aliasing).
  - **(T) = KI3 + (Am):** `‖W_N‖_w ≤ CN^p|C_N|` with `p ≈ 1.6`, and `|λ_N C_N| ≤ CN^{−q}` with `q ≈ 4.447`; margin `q − p − 1 ≈ 1.85`.
- 2026-11-23 (23) — **Shape rigidity proved modulo tightness** (`MATRIX-SLOG.md` "Shape rigidity").
  - **Lemma D (rigorous, given Ch. 6):** Kneser's chart extends holomorphically to `|x| < |L|` (`α∘exp − 1` covers the slit); slog's Taylor radius is `|L|`.
  - **CR/AG (rigorous):** limits of normalised near-invariants are invariants. Growth `c < 2κ+1` forces them into `V₁ = {Re(γ(e^{2πia} − 1))}`; `c < κ` forces 0.
  - **Thm S:** (BW_c) `sup ‖W_N‖_c/|C_N| < ∞` for some `c < 2κ+1` ⇒ `W_N = Re(C_N(e^{2πia} − 1)) + o(|C_N|)` on compacts. Failure of (BW) means high-frequency mass escape.
  - **Thm R:** (BW_{c′}) + `Σ|c_{N+1} − c_N|N^{c′−κ+ε} < ∞` ⇒ (B) ⇒ convergence. `C(q) = 2∫₀¹ q(a⁻¹(u))e^{−2πiu}du` makes `c_{N+1} − c_N = −λ_N C_N` exact.
  - **NUM:** (BW_c) for `c ∈ [κ, 7]` with constant ≤ 7.8, attained at `k ≤ 2`; the amplitude margin is about 3.4.
- 2026-11-23 (24) — **(BW) in the Möbius model.**
  - No explicit coefficient profile: the ratio to the mode is ≈ 1 for `k/N < 0.35`, then a growing middle bulge (≈ 12 at `k/N ≈ 0.8`, `N = 240`), then ≈ 0 at the top.
  - `sup_k |w_k|k^{−c}/|C_N|`: `c = κ` grows like `0.9 ln N` (the coefficient form of the critical-circle `log N`); `c ∈ [κ+1, 2κ+1)` is bounded (≈ 2–3, attained at `k = 1`).
  - **Assessment:** (BW) needs a local parametrix at the fixed points (the bulge at `k ≈ 0.8N` is the cut-off boundary layer). Everything else in the reduction chain is proved by hand.
- 2026-11-23 (25) — **Universality for `e^x + εe^{2x}`, and the draft paper.**
  - `ε = 0.05, 0.1, 0.2`: κ_ε = 3.204, 3.002, 2.706 against measured rates 3.23, 2.94–3.18, 2.67–2.78; one mode to ≤ 1.4·10⁻⁶; (BW) bounded with the max at `k ≤ 2` (`plan/matrix_feps.py`).
  - Draft `papers/intuitive/intuitive.tex` (6 pp, in `build.sh`). Proofs unread; novelty provisional (forum threads unread).
- 2026-11-23 (26) — **Exp (BW) to `N = 400`:** bounded (1.3–6.5, `k ≤ 2`) for `c ∈ [κ, 2κ]`; the high-frequency part at `c = κ` decreases (0.46 → 0.28). Paper draft updated (6 pp).
- 2026-11-23 (27) — **Outside reading of the draft checked** (`MATRIX-SLOG.md` "Outside reading"; `plan/matrix_layer.py`).
  - Radial form (RG) ⇔ (BW) up to one exponent; adopted as the target.
  - NUM: (RG) holds with `σ = κ+1`; the supremum is 3.67 → 5.23 for N = 60 → 320, increasing to the outer limit.
  - The sharp-truncation boundary layer `Φ_β` at scale `1/N` is **FALSE**: `|W_N(L)| ≈ 1.13|C_N|N^κ`, one power below. The
    coefficients follow the mode plateau up to a soft cutoff `K_N = o(N)` (`K_N/N` = 0.75, 0.52, 0.43) and are suppressed beyond.
  - PROVED:
    - the contour identity: `C_N = 2i∫_0^∞ ΔW_N(tet(−is))e^{−2πs}ds`, and `W_N` on the strip equals the cot-kernel transform of
      its defect on `tet(iℝ)`;
    - `M_N` nonsingular for all `N ≤ 200` (exact `fmpz` determinants).
  - Draft now 7 pp.
- 2026-11-23 (28) — **The layer law** (`MATRIX-SLOG.md` "The layer law"; `matrix_layer.py scaling|collapse`).
  - The layer at `L` has the complex scale `ξ_N = N^{1/β−1}`, `|ξ_N| = N^{−0.787}`: the one-mode error is O(1) there.
  - NUM:
    - `a_N(L) = (1/(2πi) − 1/L) log N + O(1)` (slope to 3 digits);
    - `|W_N(L)| ≈ 1.126|C_N|N^κ`, via the exact identity `W_N(L)/C_N = Δ_N a(L)/Δ_N c`;
    - the switch `Δa_N(L − Lηξ_N)` collapses to a universal `S(η)` (4 digits by N = 200).
  - PROVED: `q(z) = q(L) + Σ_j Δq(log^j z)` for every polynomial q.
  - Proof plan for (RG): outer one-mode law + inner cap via `S` + matching. Open: identify `S(η)`, the local parametrix.
  - Draft 8 pp.
- 2026-11-24 (29) — **The switch as a Laplace transform** (`MATRIX-SLOG.md`; `matrix_layer.py coeff|big`).
  - The inner limit is the Laplace transform of the scaled coefficient profile `h(τ)`, `τ = k|ξ_N|`.
  - NUM (N ≤ 600): `h = 1` up to τ ≈ 1, then a smooth edge (midpoint 1.37, width 0.4, Gaussian-like tail).
  - So `K_N ≈ 1.4/|ξ_N|`, and `S` is converged to 5 digits.
  - Two-scale structure: rows `n ≳ eK_N` see only a tiny tail.
  - Open: the equation for `h` (inner problem).
- 2026-11-24 (30) — **The layer is universal** (`matrix_layer_feps.py`).
  - For `eˣ + εe^{2x}` (ε = .05, .1, .2), the slope of `a_N(q)` = `1/(2πi) − 1/ℓ` to 2–3 digits.
  - The coefficient profile `h(τ)` is the same function as for exp (edge ≈ 1.37, zero ≈ 1.75; differences ≤ .05, the size of
    the finite-N drift).
  - `S` shifts slightly with the multiplier. So the inner problem is local to the exponential-type class.
  - Next: the equation for `h` from the Laplace/Padé form at `k ~ |ξ_N|^{−1}`.
- 2026-11-24 (31) — **The equation for h** (`MATRIX-SLOG.md` "The equation for h"; `matrix_layer.py wkb`).
  - WKB form `s_k ≈ 2Re[−e^{−kL}e^{−Nφ(k/N)}/(Lk)]` with `φ = b x^β + (b²β²/(2(L−1)))x^{2β−1} + …`, `b_exp = −.0086+.1221i`.
  - φ solves the Legendre eikonal `ψ(xψ') = ψ + xψ'(log ψ' − 1)`, `ψ = Lx + φ`.
  - Its linearisation `φ(Lx) = φ(x)` gives β, ξ_N and the error-law exponent at once. The second order predicts the measured drift
    of b. The switch computed from h matches S to 1e-3.
  - b is a top-boundary constant and map-dependent (.122i, .144i, .162i, .19i). This corrects (30): the class shares the FORM
    `exp(−bt^β)`, not one function.
  - (BW) ⇔ `Re φ ≥ −O(1/N)`.
  - Open: b from the top boundary layer; stability around the WKB approximant.
- 2026-11-24 (32) — **b and the bounds** (`MATRIX-SLOG.md` "b: value, meaning…").
  - NUM: `b_∞ ≈ 0.1208i` (`Re b ~ −0.195/√N → 0`).
  - b IS the error-law constant: `c̄_∞ = 2bΓ(β)/(L A_L)`, with `A_L = −1.104−11.786i`, predicts −.1354+.0410i vs measured
    −.1368+.0352i.
  - b is fixed by a top boundary problem: an equilibrium/Chebyshev problem for the top coefficients (formulated, not solved).
  - Formal WKB prediction: `Re φ < 0` on `x ∈ (0.0026, 0.051)`, so `|h_k|` reaches `e^{1.9·10⁻⁸N}`.
    - (B)/(BW)/(RG) are predicted false for `N ≳ 5·10⁷`.
    - Convergence holds on `|x| < |L|e^{−4.8·10⁻⁷}`, with predicted divergence on the thin annulus outside it.
  - The reduction is restated as Theorem B′, with (B_δ) + (B_pt) and the same proof. That pair is the proof target now.
- 2026-11-24 (33) — **The top boundary, partly solved** (`MATRIX-SLOG.md` "The top boundary"; `plan/matrix_top.py`).
  - Solved: b scales out of the eikonal, `ψ = x(L + G(bx^{β−1}))` with a UNIVERSAL G.
    - Series to m = 50; singularity at `w* ≈ 0.032i`.
    - Matches the data to 1e-3 for x ≲ 0.45.
  - Refuted: "b = the singularity of G".
  - NUM:
    - Poisson top layer `s_{N−j} ≈ s_N(−νN)^j/j!`, `ν → ≈0.52`;
    - `|s_N| ≈ |L|^{−N}e^{−0.2266N}/N`;
    - the rows cancel ~290 digits between `(0.73N, 0.9N]` and `(0.9N, N]`.
  - So b is fixed by a collective equilibrium problem on `(1/|L|, 1]`. Formulated, not solved.
- 2026-11-24 (34) — **Lemma LT by a slanted chord** (`~/book/record/KNESER-INPUT.md` 2026-11-24; `plan/lemma_t_slant.py`; NUM).
  - Lemma LG makes the lens move free: `Γ = [x*, L]` is a fundamental arc for every `x* > 0`.
  - Frame with foot `x*` and puncture the first orbit point beyond it: nothing degenerates at `β_n`. k = 1 passes from ≈ 1.81 to b⋄
    (β₀ margin 0.47; λ up to 1.99551·10¹¹, margins ≥ 0.30). k = 2 straddles β₁ at margin 0.48, k = 3 straddles β₂ at 0.47.
    Calibrated: the vertical chord reproduces the certified 0.1547 at 1.9.
  - So Lemma LT (machine route) becomes finite ST1-cert runs with slanted frames. Owed: slanted corner lemma, QT1 for the slanted
    frame, a 2D test, and the Lean chord generalisation. Off the critical path (ST1 holds by hand, Lemma LG).
- 2026-11-24 (35) — **The slanted frame passes the three checks** (`KNESER-INPUT.md` 2026-11-24 later; `plan/lemma_t_checks.py`,
  `plan/lemma_t_deep.py`; NUM).
  - Calibrated against the vertical chord at 1.9: QT1 radius 2.77e-4 (record 2.8e-4), margin 0.1587 (certified 0.1547).
  - Corner: the tile stays in the rotated cone, cost 0.015 rad.
  - 2D band: the interior stays inside the boundary range. Margins 0.11–0.13 (k = 1) and 0.48 (k = 2) at β₁, 0.73 at β₀.
  - QT1: not-above holds. Two Lean changes: `etaB` in distance form (the radius form fails at 1.86), and "above the line" for Re L < 0.
  - Band at the true QT1 radius `≈ e^{−λ}/2λ²` holds to b⋄ (u-margin ≥ 0.37).
  - Next for the machine route: Lean chord-as-data plus `collar_cert.py` parametrised, then runs on (4.75, e^{π/2}] and [1.85, 1.9].
- 2026-11-24 (36) — **Lean: the slanted frame's certificate layer** (`~/ocac_base/OcacBase/Port/Slant/`, 4 modules, compile;
  record `KNESER-INPUT.md` 2026-11-24 night).
  - The chord is data only in the certificate layer. `NoZeroReturn` is transferred to the vertical tile (`noZeroReturn_of_slant'`,
    one-step relation `oneStepA` proved), so the ocac_2 pipeline is reused unchanged.
  - `diamondExistsN_of_slant_certificate`: band on the excised slanted tile, plus QT1 with `etaB` in distance form, gives ⋄.
  - Owed: the slanted Frame (band from collar), `collar_cert.py` parametrised, the runs.
- 2026-11-24 (37) — **The slanted frame in Lean; correction on β₀** (`KNESER-INPUT.md` 2026-11-24 late).
  - `Slant/Frame.lean` (band on the line-cut half-disk from a collar certificate) and `Slant/Corner.lean` (corner lemma), then
    **`diamondExistsN_of_slant_collar`**: slanted collar plus QT1 gives ⋄. No chord, room measured from the foot.
  - NUM margins at β₁: 0.113 (x* = 0.95).
  - Correction: the β₀ end needs a right tilt, hence `diskLog` past ‖L‖; the left-tilt machinery covers the β₁ end only.
  - Owed for β₁: `collar_cert.py` for `CollarArgS`, KI3 on (β₁, 1.9) in Lean plus an instance below 1.9, the run.
- 2026-11-25 (38) — **The slanted certificate across β₁: CERTIFIED on [1.8839, 1.9]** (`~/ocac_base/numerics/slant_cert.py`,
  `numerics/slant_logs/`; record `KNESER-INPUT.md` 2026-11-25).
  - 644 cells, gap-free, minimum margin 0.1088, on the cell containing β₁ = 1.8839388747.
  - Band region cut at Re z ≤ X = 1.85: at β₁ the arc foot is q₁ = f(1), where χ is singular. The tile lies in Re z < X
    (`slantTile_re_lt`), which also gives QT1's distance condition.
  - Lean `diamondExistsN_of_slant_collar` revised for the cut.
  - Left for ST1 by machine on (β₁, 1.9): KI3 and a `KneserInput` instance below b = 1.9. Either down to an explicit b₁ (gap about
    10⁻⁶), or monotone in b.
- 2026-11-25 (39) — **ST1 for bˣ by Lean + Arb on [1.88394, 4.75]** (`Slant/Low.lean` KI3 for λ ≥ 0.6333653;
  `Bridge.kneserInput_base_b1`; slanted run on [1.8839, 1.9]).
  - The machine window now reaches within 1.1·10⁻⁶ of β₁.
  - Still open on the window: (β₁, 1.88394) (a monotone KI3) and (4.75, e^{π/2}) (right tilt).
- 2026-11-25 (40) — **Lemma LG and Theorem 9.3 in Lean, at every base** (`~/ocac_base/OcacBase/Glue/`: `FixedPoint`, `LemmaG`, `LemmaGBase`,
  `Slices`; uncommitted; record `plan/LEMMA-P-GATE.md` §10, note 2026-11-25).
  - `lemmaG_base`: for every `λ = ln b > 1/e` and `x* > 0`:
    - `C` is nonempty, `C ⊂ H₀`, and `f(C) ∩ H̄₀ = ∅`, so `f(C) ∩ C = ∅`;
    - `fΓ ∩ Γ = {L}`;
    - `C` lies in the strip `0 ≤ λ Im z ≤ π`, and `f` is injective there.
  - `gΓ` is a graph over the height (`Slices`), so `C = int J`.
  - Audit: 715 theorems pinned on the three standard axioms (47 new). `scripts/gen_audit.py` now also collects `Glue/`.
  - The proof needs no Jordan curve theorem and no convex hull. `C` is defined by its slices, and `f(C)` lies beyond the line by
    `σ(ρu) = x* Im L (1 − ρ)`, `ρ > 1`.
  - Verification levels: ST2's Thm 9.3 (thm:farc part 2) and ST1's Lemma LG (thm:exist-glue part 1) move from HAND to LEAN.
  - Still by hand: the gluing (Thm 9.1 Steps 3–8, Thm 10.1), which carries ST1 and ST2 off [1.88394, 4.75].
  - Next: the fibre hypothesis of `SqrtDescent` from Lemma LG.
- 2026-11-25 (41) — **The fibre core of Thm 9.1 (Steps 1–6) in Lean, at every base** (`~/ocac_base/OcacBase/Glue/`: `Telescope`, `Koenigs`,
  `Region`, `Jump`; uncommitted; record `plan/LEMMA-P-GATE.md` §10, note "later").
  - `fibre_core_base`: for every `λ > 1/e` and `x* > 0` there are a Koenigs function `χ` of `g` on `ℍ` and `ℓ ≠ 0` with `e^ℓ = λL`.
    For the branch `lχ = Log((z − L)/d) + Φ + Log d`, cut along `Γ`:
    - the raw jump `lχ∘f − lχ` is `ℓ − 2πi` on `F = C ∪ Γ°` and `ℓ` on `O`;
    - `exp(2πi lχ/ℓ)` is injective on `F`.
  - This is the injectivity of the glued map (`ψ_Γ` injective mod ℤ). The proof needs neither `ℓ = ℓ_ℝ` nor the disc.
  - Topology without the Jordan curve theorem: `F` and `O` are shown preconnected by explicit paths.
  - Audit: 795 theorems pinned on the three standard axioms (80 new).
  - Owed for `SqrtDescent`:
    - (a) the forward-ray branch `û` on `D = F ∪ f(V)` and the deck relation `h∘f = h`;
    - (b) the fibres on `D`;
    - (c) the remaining descent hypotheses: square roots on `D`, the cusp at `L`, `0 ∉ h(D)`.
  - Then come the uniformisation (Step 7) and Thm 10.1.
- 2026-11-27 (42) — **The deck relation `h∘f = h` in Lean, at every base** (`~/ocac_base/OcacBase/Glue/Deck.lean`; record
  `plan/LEMMA-P-GATE.md` §10, note 2026-11-27). Item (a) of the `SqrtDescent` hypotheses.
  - `deck_base`: for `λ > 1/e`, `x* > 0`, the forward-ray branch `û = (Log(−sl) + Φ + Log d)/ℓ` has `û∘f = û + 1` on all of
    `F = C ∪ Γ°`. So `h = exp(2πi û)` has `h∘f = h` on `F`, is injective on `F`, is holomorphic on `F ∪ f(F)`, and never vanishes.
  - The proof is the identity `Log(−s) = Log s ∓ iπ` on the two sides of `l`, plus `Kf = ℓ − 2πi` (`fibre_core`).
  - As by-products, `0 ∉ h(D)` is free, and the deck relation holds for any `E ⊆ F`.
  - Owed: (b) the fibres; (c) `D` open, square roots on `D`, `h → 0` at `L` (needs `Im ℓ > 0`), `hcusp`, `D ∩ B(L,ρ)` preconnected.
- 2026-11-27 (43) — **The exponent is principal: `ℓ = Log(λL)`, `Im ℓ = λ Im L ∈ (0, π)`, in Lean at every base**
  (`~/ocac_base/OcacBase/Glue/Exponent.lean`; record `plan/LEMMA-P-GATE.md` §10, note 2026-11-27 later).
  - The jump constant on `O` is read at `L` along `ζ_r = L − i r d`, giving `ℓ = Log(−iλL) + iπ/2` (`jump_eq_of_O`).
  - So `fibre_core_base_principal` and `deck_base` now carry `ℓ = Log(λL)`. This closes the earlier caveat that the Lean fibre core
    "needs neither `ℓ = ℓ_ℝ` nor the disc": `ℓ` is now identified.
  - Next: `h → 0` at `L` (`hlim`), then the fibres (b).
- 2026-11-27 (44) — **`h → 0` at `L` in Lean, at every base** (`~/ocac_base/OcacBase/Glue/Cusp.lean`; record `plan/LEMMA-P-GATE.md` §10).
  - `tendsto_hq_L`: `h → 0` on the punctured neighbourhood of `L`. The reason is that `Im û → +∞`: `Re lχf → −∞`, `Im lχf` stays
    bounded, and `Im ℓ > 0`.
  - `deck_cusp_base` packages this with `deck_base`. Of the descent hypotheses, `hgh`, `hgc`, `hv₀` and `hlim` are now done.
  - Owed: `hfib` (b); `D` open with square roots; `hloc` on `f(V)`; `E`, `hgcl`, `hDc`; `hcusp`.
- 2026-11-28 (45) — **`D`, `E` and `hfib` in Lean, at every base** (`~/ocac_base/OcacBase/Glue/Descent.lean`; record
  `plan/LEMMA-P-GATE.md` §10).
  - `E = C`, `D = C ∪ Γ° ∪ f(C)`. The thin `V` is not needed for the descent, because `h(D) = h(F)`.
  - The key lemma is `C = {σ > 0, 0 < Im < Im L, σ∘f < 0}`, which makes `C`, `f(C)` and `D` open.
  - `hfib`: one deck step back from `f(C)`, then injectivity on `F`.
  - `descent_core_base` holds all the descent hypotheses but four.
  - Owed: `hsqD` (square roots on `D`), `hloc`, `hDc`, `hcusp`.
- 2026-11-28 (46) — **`hloc` in Lean** (`Glue/Descent.lean`, `KData.loc`).
  - Equal `h`-values on `D` mean the points are equal or `g`-related. `D` has no `g`-fixed point, so a small ball misses `g` of itself.
  - Descent owes `hsqD`, `hDc`, `hcusp`.
- 2026-11-28 (47) — **`hcusp` in Lean, at every base** (`~/ocac_base/OcacBase/Glue/CuspCover.lean`; record `plan/LEMMA-P-GATE.md` §10).
  - The sector `|arg(−sl z)| ≤ ¾ λ Im L` near `L` lies in `D`. The proof uses first-order expansions of `f` and `g` at `L`, with
    uniform margins from compactness; it needs `arg d > arg L`.
  - Sheet choice: `exp(2πi W/ℓ) = ζ` with `W` in a band of height `Im ℓ`, and `Re W → −∞` as `ζ → 0`.
  - `χ` is a local homeomorphism at `L`, so `−e^W = χ z` for some `z` near `L`. The `Im` bounds force the branch `j = 0`.
  - `descent_base` holds every descent hypothesis except `hsqD` and `hDc`.
- 2026-11-28 (48) — **`hDc` in local form, in Lean, at every base** (`~/ocac_base/OcacBase/Glue/SqrtDescentLoc.lean`, `Glue/LocalConn.lean`;
  record `plan/LEMMA-P-GATE.md` §10).
  - The descent uses `hDc` only at one small radius. `hasHolomorphicSqrt_of_descent_loc` is ocac_2's proof with local
    preconnectedness at `L`; ocac_2 is unchanged.
  - `locConn_D`: points of `D` near `L` join `Γ°` by a horizontal segment (from `C`) or a radial one (from `f(C)`), with exact
    distance bounds.
  - `descent_base_loc` holds every hypothesis of the local descent except `hsqD`.
  - Mathlib caveat: `ContinuousSMul ℝ ℂ` fails to synthesize in this build.
- 2026-11-28 (49) — **`hsqD` in Lean; the descent of Thm 9.1 is closed at every base** (`~/ocac_base/OcacBase/Glue/StarConvex.lean`;
  record `plan/LEMMA-P-GATE.md` §10; numerics `plan/descent_star_check.py`, `plan/descent_convex_check.py`).
  - `C` is convex, by the concavity of `sin` and the convexity of `exp`.
  - `f(C)` is convex: a sector intersected with the inside of a log spiral, by the tangent half-plane inequality `spiral_key`.
  - So `D` is star-convex about `w(1/2)`, and holomorphic square roots exist on `D`.
  - **`hasHolomorphicSqrt_quotient_base`** (standard axioms): `h(D) ∪ {0}` has holomorphic square roots, for every `λ > 1/e` and
    `x* > 0`.
  - Next: Step 7, the Riemann map of `V = h(D) ∪ {0}` (open, preconnected, `≠ ℂ`); then the puncture at `L`; then Thm 10.1.
- 2026-11-28 (50) — **Step 7 in Lean: the quotient is the punctured disc** (`~/ocac_base/OcacBase/Glue/RiemannMap.lean`; record
  `plan/LEMMA-P-GATE.md` §10).
  - `V ≠ ℂ` by ocac_2's soft argument: `h` has a nonzero limit at a real `x₀ ∈ (0,1)`, via the second branch `G₂` of `g∘g`; and
    the deck class of a point near the real axis stays near the real axis.
  - `riemannMap_quotient_base`, for `λ > 1/e` and `0 < x* < e^λ`: `Ψ = φ∘h` is holomorphic on `D`, `f`-invariant, injective on
    `F`, onto `𝔻∖{0}`, and `→ 0` at `L`.
  - Next (Thm 10.1): the Abel chart `A = log Ψ/2πi`, its realness on the real fundamental interval (boundary correspondence), and
    FC1–FC3.
- 2026-11-28 (51) — **Thm 10.1 scoped; the normalised chart in Lean** (`~/ocac_base/OcacBase/Glue/NormChart.lean`; record
  `plan/LEMMA-P-GATE.md` §10).
  - `normChart_base`: `A = û + G(h)/2πi` is holomorphic on `D`, satisfies `A∘f = A + 1` on `F`, is injective mod `ℤ`, has
    `Im A > 0`, covers the upper half-plane, and has `A − û` bounded near `L` FC3 and `Im A → ∞` at `L`.
  - Owed: (b) `|Ψ| → 1` on the real interval, by compactness and `eq_or_eq_g`, on paper.
- 2026-11-28 (52) — **Thm 10.1 part (b) in Lean** (`Glue/NormChart.lean`: `tendsto_norm_one_of_fibres`; `normChart_base` extended).
  - On the real fundamental interval, including the puncture-class point `0`, `Im A → 0` from `ℍ`, and nearby points of `ℍ` lie
    in `C`.
  - The proof uses compactness and the fibre fact `Ψ⁻¹Ψ(z) ⊆ {z, f z}` for `z ∈ C`; no boundary continuation of `h`.
  - Left for Thm 10.1: (c) harmonic reflection (the Mathlib gap), then (d) the assembly.
- 2026-11-28 (53) — **Thm 10.1 (c), piece M: the weak maximum principle in Lean** (`~/ocac_base/OcacBase/Harmonic/MaxPrinciple.lean`;
  Kneser-free, Mathlib-only).
  - `le_of_forall_mem_frontier_le`, `ge_of_forall_mem_frontier_ge`, `eqOn_closure_of_eqOn_frontier`: on a bounded open `U`, for
    `u` harmonic on `U` and continuous on `closure U`, with no connectedness assumed.
  - Remaining for (c): D (Dirichlet problem on a disc), S (odd symmetry), R (assembly).
- 2026-11-28 (54) — **Thm 10.1 (c), piece D: the Dirichlet problem on a disc in Lean** (`~/ocac_base/OcacBase/Harmonic/Dirichlet.lean`;
  Kneser-free, Mathlib-only).
  - `exists_dirichlet`: the Poisson integral of continuous boundary data is harmonic inside and attains the data continuously.
  - Harmonicity: `P = Re(2C − C(c))`, with `C` the Cauchy integral. Boundary values: approximate identity.
  - Remaining for (c): S (odd symmetry) and R (assembly).
- 2026-11-28 (55) — **Thm 10.1 (c), piece S: odd symmetry in Lean** (`~/ocac_base/OcacBase/Harmonic/Symmetry.lean`).
  - For a disc centred on `ℝ`, odd data has an odd Poisson integral (`poissonIntegral_conj`), and the odd Dirichlet solution
    vanishes on the real diameter (`exists_dirichlet_odd`).
  - Remaining for (c): R (assembly).
- 2026-11-28 (56) — **Thm 10.1 part (c) closed in Lean: the chart continues across the real interval** (`~/ocac_base/OcacBase/Harmonic/Reflection.lean`,
  `Glue/Reflect.lean`).
  - `exists_reflection` is Schwarz reflection from `Im F → 0` alone; it uses M, D and S, and no continuity across the axis.
  - `normChart_reflect_base`: at every point of `(g x*, x*)`, `A` continues holomorphically across `ℝ`, real there, with
    `G(z̄) = conj G(z)`.
  - Left for Thm 10.1: (d) the region `U`, `Criterion1`, `OrbitClosed`, `EndProper`, and the FC3 model comparison.
- 2026-11-29 (57) — **Thm 10.1 in Lean: `bˣ` has a good ⋄-chart at every base `b > η`** (`~/ocac_base/OcacBase/Glue/Chart.lean`,
  `Chart2.lean`, `Chart3.lean`; `NormChart.lean` extended by (d0); record `plan/LEMMA-P-GATE.md` §10).
  - `goodDiamond_base`: for `λ > 1/e` and `0 < x* < e^λ`, there are `S` (with `S.lam = λ`, `S.xs = x*`), `κ`, `ℓ = Log(λL)`, `U`, `d`, `α` with
    `GoodDiamond (z ↦ e^{λz}) L (û_ℓ ∘ f) U⁺ U d α`. Standard axioms only.
  - (d0): `Im A → 0` on `(max(0, g x*), f x*)`, the corner `x*` included, by the fibre argument of (b) with the three-point fibre `{z, f z, g z}`.
  - (d1): reflection of `A` across all of `(g x*, f x*)`.
  - The region: `U⁺` is the component of `{z ∈ B₀ : σ z > 0, f z ∈ D}` containing `C ∪ gΓ°`; `α = A∘f − 1` there, reflected by conjugation,
    and the boundary limit `Â(e^{λx}) − 1` on `J = (g x* − ε₁, x*)`. Normalised by `α(g x*) = 0`.
  - Injectivity, orbit-closedness and `n = 1 ⇒ f u = v` on the axis come from one transfer lemma: open mapping moves an equation
    `α v = α u + n` from `J` into `U⁺`, where `A` is injective on `D`. No collar and no asymptotics at `L` beyond FC3 and `Im A → ∞`.
  - The model `ψ = û∘f` on `U⁺` is a branch of `log χ/ℓ`. **Owed:** comparison with ocac_2's TK model (`KneserHalfDisk`,
    `DiamondExistsN`) by `diamond_unique` across the two models; a human reading of the hand Thm 10.1 remains owed as before.
- 2026-11-30 — Literature pass §15 (outside note `newIdeasLiterature.md` + sweep). No row closes. Mino read: K_Log = ∅ and no
  continuous semigroup in the centraliser of Log on ℍ, nor of log_b below η (NUM, `plan/centraliser_semigroup_check.py`), so no
  complex selection for T or TE from semigroup theory. New outside claims to read: Seo (Zenodo 23590891: κ′ exponentially convex,
  "singles out Kneser"; ST3, Reshetnikov, CB digits), tetration-graph 11-23 (harmonic-measure obstruction, MATRIX-SLOG route; base
  change nowhere analytic), Paulsen 2026 (Adv. Comput. Math. 52:25; KB/TE).
- 2026-12-02 — hexp audit (`hexp/AUDIT-2026-12-02.md`). **CV reduced** to a compact check (row above). Every number of hexp
  re-derived independently (Kouznetsov's Cauchy scheme from the asymptotics alone, `hexp/code/cauchy_check.py`): κ₀ to 1.8e-15,
  κ₀…κ₂₄ to 7.8e-14 absolute. Fixed in hexp: Hilberdink 2023 misreported (it proves no Abel function of exp has F′ CM, so the
  condition selects nothing), two accuracy figures, the 4e-11 "Cauchy" comparison (was a rounding of the 10-digit constant),
  the e^{x^ε} bound now proved, false precision of κ_n for n ≥ 18 flagged.
- 2026-12-02 (cont.) — **CV closed, CERT** (conditional on the CE lemma check). hexp Thm `convex`: `0 < (log κ′)′ < 1` on ℝ.
  Extraction from CE (`C0-SPEC.md` §§13–16) by `~/book/numerics/c0_extract_cv.py`: maximum principle for `tet − u₀` on a
  rectangle around the core (exterior parts by the functional equation and the certified seam residual; principal Log
  justified by `Re tet(w+1) ≥ 1.484`), Cauchy estimates, then hexp Prop `cv-reduction` at u = κ₀ on 192 Arb cells. Margins
  ≥ 0.14. Also the first certified digits of κ: κ₀ ∈ 0.49856 ± 5.5e-6, a ∈ −0.69602 ± 9.2e-6, κ₁ ∈ 0.8763 ± 7.9e-5. Owed:
  independent readings of CE §15 and of Prop `cv-reduction`. LC stays open (no one-interval reduction).
- 2026-12-02 (cont. 2) — **CE existence lemma checked** (`C0-SPEC.md` §18; a separate Claude session, not a human reading).
  The conclusion holds. One structural gap was repaired: the jump data must be two-sided holomorphic, so the unknown is now
  the jump density, continued with the current jump rather than the new one. Three constants were corrected: Lemma C's
  outer integral (0.736a → 0.853a), the arg slack, and C_Γ with κ_{a/2}. Checker item (a) needs the injectivity radius m/M.
  All certified inputs were re-run and reproduce. Re-assembled (`~/book/numerics/c0_assemble_check.py`): q ≤ 5.81e-5,
  **sup|φ| ≤ 1.74e-7** (tighter than §15's 1.25e-6, so every downstream RHO_T = 1.26e-6 use stands: λ, strip width 4,
  CV). Still owed: a human reading of §15 + §18.
- 2026-12-02 (cont. 3) — **LC closed, CERT** (hexp Thm `logconcave`; same proviso as CV). Differentiating the propagation law gives
  R(κ(x)) = k(x)(1 − R(x))/(κ′(x) − 1 + k(x)) for R = −k′/(k(1−k)). So LC ⟺ 0 < R < 1 on ℝ, and as for CV it reduces to two
  compact checks (hexp Prop `lc-reduction`). Certified from CE to third order with the repaired bound |φ| ≤ 1.74e-7
  (the record's 1.26e-6 leaves tet‴ too wide; 6E/DC³ = 0.016 vs 0.0023). Margins ≥ 0.30. Consequence: −½ < Sκ < 0 on ℝ.
  Every shape property of hexp §9 is now proved. Owed: readings of Prop `lc-reduction` and of C0-SPEC §§15/18.
- 2026-12-03 — **CE re-certified at interface H = 2; κ₀…κ₁₂ certified** (`C0-SPEC.md` §§19–20).
  - Audit of the record's interface H = 4: 97% of the certified matching defect was Taylor-tail overhead at one edge cell
    near u₀'s poles. The true defect was dominated by a **sign error in the stored tail coefficient a₁**
    (`c0_tail_p0.json`); it was harmless for correctness, but made the bound about 10³ worse.
  - Higher-order tail: `tet = exp^k∘Ψ_L(e^{L(z−k)}p(ξ))`, valid down to Im ≈ 0.6.
  - Certified height scan: H = 2 is best, at `sup|φ| ≤ 1.73e-12` (the record had 1.74e-7). H = 5, 6 give 8.9e-10 and
    3.8e-9; H = 8 fails (u₀ is coarse above Im 7).
  - The H = 2 solution is Kneser's tet: transfer into the record's uniqueness region, shift ≤ 9.8e-11.
  - New independent certifier (Cauchy integral on |z| = 1, slog by Krawczyk, branches by continuation):
    **κ₀ = 0.498563287941114 ± 1.3e-11**, κ₁…κ₁₂ to ±1.6e-11 (10.7 digits down to 4.2). hexp Thm `taylor-cert`; the
    hexp special values now carry ten-digit certified enclosures.
  - Owed: readings of §§19.4 and 20 (new arguments) and of §§15/18.
- 2026-12-05 — **Problem 10 (speculative) reworded** after the test in `plan/LITERATURE-2026-10.md` §16.1 (`plan/fixedpointfree_check.py`).
  - Maps with no fixed point can still have an anchor at infinity. z + eᶻ is conjugate by v = eᶻ to v eᵛ, which is parabolic at v = 0, and
    the C¹-at-the-end iteration there is unique (Szekeres 1958, Kopell 1970; CLASSICAL, NUM check: h(0) = 0.414377348186394627).
  - Class remark (hand): a fixed-point-free map of the problem-1 class with f(ℝ) = ℝ is a translation.
  - (a) is now open only for maps with no parabolic or translation-like end. In the class, that means f(ℝ) bounded below and f(x) − x not
    tending to 0; no example is known, and the Cowen model of g is the untested candidate. (b) now notes that the Borel-sum picture holds for
    z + eᶻ (Écalle).
  - Edited: `open-problems-formal.tex` (book, p:spec) and `remaining/remaining.tex` row 10; both rebuilt.
- 2026-12-05 — **Problem 1, K = 3 test** (`plan/LEMMA-P-GATE.md` §13; `plan/k3_arc_check.py`; NUM).
  - Class (hand): `e^z + c₂e^{2z} + c₃e^{3z}` with `c₂, c₃ ≥ 0` is in `𝒦_DW` iff `c₂² ≥ 3c₃`. In particular `e^z + ce^{3z}` is not.
    Sufficient for every K: `P′` real-rooted.
  - Over 258 maps, `Im q > π/3` in most cases, so the termwise sign argument fails. Even so, with `x* ≤ |q|` (or `x* = |Re q|`) the segment
    `[x*, q]` satisfies AS1–AS4 and is separated (grid test). The sign comes from the sum. `y < π`, and the disc holds throughout.
  - New: for large `x*` (≥ 3|q|, small `s`) the line criterion fails, and at `x* = 20|q|` the segment leaves B₀. So for K = 3 the arc theorem must
    choose `x*`, unlike K = 2.
  - Proof route proposed: monotonicity of `arg f′` along the segment (Lemma M) reduces AS1 to `y < π` and makes AS3 free; AS2 and `y < π` remain.
  - Problem 1 stays open (no proof); the test supports the Separated Fundamental Arc Conjecture at K = 3.
- 2026-12-05 (cont.) — **Lemma M for K = 3: partly proved** (`plan/LEMMA-P-GATE.md` §14; `plan/lemma_m_check.py`).
  - HAND: the identity `h′ = Σ Im(d(½ + m_i))`; the angle form (each term is positive iff the angle at `u_t` subtended by `[−ρ_i, −ρ_i/3]` is `< β`);
    and the bound that this angle is `≤ π/6` in the right half-plane.
  - **Theorem M (HAND, given H1: θ < π/2):** for `0 < x* ≤ Re q + √3θ`, `arg f′` increases along `[x*, q]`, so AS1 ⟺ `y < π`.
    The same proof gives AS3 for `s ≤ 3/4`.
  - Not reached: `Re q < −√3θ` (larger `c₂`; 89 of 161 grid maps). There a sufficient criterion (M★) in `(q, c₂, s)` holds in 155 of 161 (NUM),
    the exact `h′ > 0` in all 161 (min 0.755θ), and large `c₂` is sketched.
  - Owed: H1 by hand; (M★) rigorous (interval arithmetic over parameter boxes; hard corner small `s`, large `c₂`); complex-σ AS3 for `s > 3/4`;
    AS2; `y < π`.
- 2026-12-06 — **H1 proved: `0 < Im q < π/2` on the whole K ≤ 3 class, and `q` exists** (`plan/LEMMA-P-GATE.md` §15, HAND, unread; `plan/h1_check.py`).
  - Lemma B: no fixed point of `f` has `Im z ∈ [π/2, 2π/3]`. It follows from the trig identities and `c₃ ≤ c₂²/3`.
  - Lemma R: `|P(u)/u| ≥ 3/4` on the first quadrant.
  - Lemma C: the (D3) branch is continuous in the parameters.
  - Conclusion: the set of parameters with an interior Denjoy–Wolff point and `Im q < π/2` is non-empty (`e^z`), open (Schwarz–Pick, Rouché)
    and closed (a priori bounds, Lemma B, `f(x) > x`), so it is all of `Par = {c₂² ≥ 3c₃}`.
  - Theorem M (§14) now holds without hypothesis on its region `0 < x* ≤ Re q + √3θ`, and the existence of `q` for the family is proved.
- 2026-12-06 (cont.) — **AS2 for the K = 3 class** (`plan/LEMMA-P-GATE.md` §16, HAND, unread; `plan/as2_check.py`, `plan/as2_bump_check.py`).
  - **First-crossing argument.** With `H(t) = arg f′(g(w_t))` and `H′ = Im(M ż)`, `H` cannot first reach π where `arg M < β`. Lemma M3 gives `arg M < π/6`
    wherever `Re e^{g(w)} ≥ 0`, and `Im g(w) ≤ arg w` (maximum principle) supplies that for `Re w ≥ 0`.
  - **Theorem AS2.** AS2 ⟸ `y < π` for the vertical segment when `Re q > 0`. In the Theorem M region it also needs the segment to avoid an explicit
    "bump" `{Re w ∈ (−c₂/c₃, 0), Im w < h(Re w)}`, which holds in all 30 test maps (NUM).
  - AS4 follows from AS3.
  - NUM: AS2 in all 513 `(map, x*)` pairs (133 maps); the criterion certifies some `x*` for every map.
  - Problem 1 for K = 3 now hinges on `y < π`, plus rigour in the large-`c₂` region.
- 2026-12-06 (cont. 2) — **`y < π` for K = 3: proved off a thin window, false inside it** (`plan/LEMMA-P-GATE.md` §17; `plan/ypi_check.py`).
  - **Theorem Y (CAP + HAND).** `y = π` forces `s ≤ 8.82·10⁻⁵` and `c₂ ≥ 1.62·10⁸`. The proof reduces `y = π` to `a = G(a, κ)` with `G` increasing in `a`,
    then uses interval iteration on 4000 κ-boxes and hand bounds at the κ-ends. By continuity of `q` (§15), `y < π` holds for every K = 3 map with `s ≥ 8.82·10⁻⁵`
    or `c₂ ≤ 1.62·10⁸`, and for all of K = 2.
  - **NUM.** Inside the window `y > π` (up to 3.187), including maps whose exponent is admissible (`|ℓ − πi| ≤ π`), e.g. `s = 3·10⁻⁵`, `c₂ = 5.6·10⁸`.
  - **Consequence.** The Separated Fundamental Arc Conjecture as stated (`Im ℓ < π` built in; entries 2026-11-22 (8) and (12), compendium `conj:arcs`(b)) is **false**
    on the K = 3 class (given `ℓ_ℝ = Θ(q)`).
  - **New open question (B_y).** Does a map with admissible exponent and `π ≤ Im ℓ < 2π` have a Kneser chart? Thm 10.1 does not reach it.
  - **Owed.** Restate the conjecture with the hypothesis `y < π`; a numerical test of (B_y) at one window map.
- 2026-12-06 (cont. 3) — **AS3 (and AS4) for the K = 3 class, every `s`** (`plan/LEMMA-P-GATE.md` §18, HAND, unread; `plan/as3_check.py`).
  - Along Γ, `d/dt Im f(w_t) = |f′||d| sin(h + arg d)`. Since `h` increases (Theorem M) and `arg d + y < 2π`, `Im f` is unimodal. It is 0 at `x*` and `θ` at `q`,
    hence positive in between.
  - This replaces §14's `s ≤ 3/4` argument; no complex-σ lemma is needed.
  - Region `Re q > 0` (vertical segment): AS1–AS4 all hold by hand. Region `−√3θ < Re q ≤ 0`: AS1, AS3 and AS4 by hand, AS2 given the bump inequality.
  - Owed: a crude bound tying large `c₂` to `Re q < −√3θ`.
- 2026-12-06 (cont. 4) — **Lemma L and a correction on `x*`** (`plan/LEMMA-P-GATE.md` §19; `plan/lemma_l_check.py`).
  - **Lemma L (HAND).** `|q| ≥ (3/8)c₂|e^q|²`. Hence `Re q > −√3θ ⇒ c₂ < 2640` (closing §18's caveat) and `Re q > 0 ⇒ c₂ < 7.9`. NUM: the actual crossings are at
    `c₂ = 0.447` and `c₂ = 31.6–282`.
  - **New (NUM).** AS2 fails for small `x*` when `Re q` is moderately negative (`s = 0.5`, `c₂ = 44`: `max H = 3.196` as `x* → 0`). So the hand route closes near
    `Re q = −√3θ`.
  - Hand coverage: fully by hand for `Re q > 0`; by hand plus the explicit bump test in the middle region; NUM near the boundary and beyond; false in the `y > π` window.
  - Next for a complete proof: a CAP over a compact parameter region, large-`c₂` asymptotics, and (B_y).
- 2026-12-06 (cont. 5) — **(B_y) answered, NUM: `y < π` is not a boundary; spiralling arcs work** (`plan/LEMMA-P-GATE.md` §20; `plan/by_test.py`).
  - **Local theory (hand).** Near `q`, in Koenigs log-coordinates, the fundamental region of an arc with ζ-direction `ℓ(k + i)` has angular width
    `V = |ℓ|²/(y − k Re ℓ)`. Separation near `q` ⟺ `V < π`. Radial arcs give `V = y`, which is the source of the `Im ℓ < π` condition; spiralling arcs make `V < π`
    for any `ℓ`.
  - **NUM.** At two window maps (`y > π`, admissible), segment plus spiral arcs with `V/π ∈ {0.95, 0.8, 0.6}` are separated: 0 f-hits on global and
    local grids (up to 1.8·10⁶ points). The radial arc fails exactly near `q` (1101–3610 hits, as predicted).
  - **Correction to entry (cont. 2).** The Separated Fundamental Arc Conjecture is false only in its radial (`Im ℓ < π`) form. Restated with spiral ends
    allowed (`V < π`), it holds at the window maps.
  - **Owed.** The near-`q` KT1 step of Thm 10.1 for spiral ends; restating `conj:arcs` (author's decision).
- 2026-12-06 (cont. 6) — **Near-`q` injectivity for spiral ends** (`plan/LEMMA-P-GATE.md` §21, Theorem S, HAND, unread).
  - The shear `(X, Y) ↦ (X, Y − sX)` in `ζ = log χ` commutes with `+2πi`, makes the end of Γ horizontal, and turns `f` into a shift of height `V = y − s Re ℓ`.
    §10's near-`L` argument then goes through with `y → V`: injective and Abel near `q` iff `V < π` (some `δ` with `δ < V`, `2V + δ < 2π`), with (T3)
    for exponent `ℓ`. Lemma 8.1's necessary condition is exactly `2π/V ≥ 2`.
  - Away from `q`, the segment-specific line argument of §10 is replaced by `f(C̄) ∩ C̄ = Γ` and thinness.
  - **Consequence.** The class gluing theorem holds for every separated fundamental arc with end width `V < π`. The window maps of §17 have Kneser charts
    (HAND reduction + NUM arcs of §20). Restated conjecture: separated arcs with `V < π` (spiral ends allowed).
  - **Owed.** Readings; the compendium §6 sentence and `conj:arcs`(b) restated (author's decision).
- 2026-12-06 (cont. 7) — **Compendium v4.2** (`~/book/compendium`, 17 pp, clean build; previous text in `archive/compendium-pre-arcs-2026-12-06.tgz`).
  - `def:farc`: "separated" now means `f(C̄) ∩ C̄ = Γ` and end width `0 < V < π`, with `V = y − s Re ℓ` for an end of slope `s`. Radial ends have `V = y`.
    Spiral ends are added as a remark.
  - §6: the near-`q` KT1 sentence is replaced by the shear argument (§21 Theorem S).
  - Thm C(iii): adds the three-exponential vertical segment for `Re q > 0`.
  - §8: a remark under `conj:arcs` (spiral ends allowed, radial ends not enough); "the test case" is rewritten as "Three exponentials" (§§13–20).
  - Tools list and verification appendix updated: reading status, the mpmath interval certificate for the `y = π` curve, two constants.
- 2026-12-06 (cont. 8) — **Open-problem lists updated for Problem 1** (`open-problems-formal.tex`, book, rev 12-06, 4 pp; `remaining/remaining.tex`, 1 p; both rebuilt).
  - Near the fixed point the curve may spiral in, which always works.
  - Three exponentials: proved on part of the family; holds in every case computed; open for large `c₂` and near the edge of the proved region.
  - Open in general for four or more terms.
  - "What would unlock it" is now a computer-assisted check plus large-`c₂` asymptotics, then an argument that does not depend on the number of terms.
- 2026-12-06 (cont. 9) — **Quadratic family `x² + c`: two ends, started** (`plan/quadratic_ends.py`, NUM).
  - Proposal studied: go `x² → x² + c → eˣ` to find what makes global fractional iteration hard.
  - For `c > 1/4`, `g(w) = √(w − c)` maps ℍ into ℍ and has Denjoy–Wolff point `q = ½ + i√(c − ¼)`. That end gives a Kneser-type chart; `∞` gives Böttcher's.
    Both are real and univalent on `(0, ∞)`, and they differ for every `c` in `[0.28, 10]`, by `10⁻⁹` to `6·10⁻⁵`. `c = 3/4` reproduces the fn paper's `F₂`.
  - Reading: univalence plus real normalisation does not single out an end. The selection is the end, and the conformal type of its quotient (Böttcher:
    a strip of height `π/ln 2`; `q`: a punctured disc). `x²` is degenerate: `log x` is one global coordinate linearising every end.
  - Open: the solver for `c ≥ 30` and for `c → 1/4` (the parabolic limit, the analogue of `b → η`, Problem 2); real ends for `c < 1/4`; exact agreement at
    `c = 0, −2`.
- 2026-12-06 (cont. 10) — **Problem 1 beyond K = 3** (`plan/LEMMA-P-GATE.md` §22; `plan/kgen_check.py`, `plan/band_general_check.py`).
  - For real-rooted `P′`, every `K`: Theorems M, AS3, A1/A2 and S generalise (`π/6 → α_K = π/2 − 2 arctan(1/√K)`).
  - H1's band step reduces to "no fixed point at `Im z = π/2`". Proved for `K ≤ 4` (`K ≤ 3` in two lines; `K = 4` by Maclaurin). False for `K ≥ 5` for fixed
    points outside `B₀`, while the DW point stays at `Im q ≤ 0.62·π/2` (NUM).
  - **NUM (48 maps, `K = 4–8`).** H1, `y < π`, and the segment with `x* ∈ {0.05, 0.3}|q|` are separated in all 48. Theorem M's hand range is non-empty in only 15.
    Clustered roots give `y > π` from `K = 9` on, so spiral ends are needed often.
  - **Next, highest leverage.** A scale-separated proof of Lemma M (and of `arg M < β`) for `Re q ≪ 0`, uniform in `K`.
- 2026-12-07 — **Corner arcs** (`plan/LEMMA-P-GATE.md` §23; `plan/corner_arc_check.py`).
  - For `Re q < 0`, take Γ = up `ε` at `x*`, left at height `ε` to `Re q`, then up to `q` (`0 < x* < f(Re q)`).
  - **HAND for every `K`** (real-rooted `P′`, given H1 and `y < π`): AS1 and AS3 on all legs. On the vertical leg `d/dy arg f′ = Re M > 0`, which removes Theorem M's range
    restriction. Also `f(Γ)` lies right of `Re z = Re q` or of `x*`.
  - **NUM.** Separated in 32/32 maps with `Re q < 0` (`K = 3` with `c₂ ≤ 10⁵`, and `K = 4–8`), for `x* ≤ f(Re q)/2`.
  - **Open.** A separation lemma (cross-cut). The vertical ray works in 27/32 and misses by `≤ 4.3·10⁻³` in 5; a bent cross-cut is needed.
- 2026-12-07 (cont.) — **Corner arcs with a Koenigs end** (`plan/LEMMA-P-GATE.md` §24; `plan/tilted_corner_check.py`, `plan/corner_spiral_check.py`).
  - **Diagnosis.** §23's 5 cross-cut failures are the maps with `y` nearest π (3.007–3.114). The vertical leg is not straight in Koenigs coordinates, and with a gap of
    `2(π − y)` at `q` no straight cross-cut separates. Tilting does not help.
  - **Remedy.** End the corner arc with a ray in `log χ` (`V = y`, or `V < π` by spiralling). NUM: 18/18 cases separated (global grid and ~10⁶-point local grid), `K = 6, 8`.
  - **Proof status (every `K`, real-rooted `P′`).** Hand for the legs (AS1, AS3, `fΓ` on the right) and for the Koenigs end (Theorem S bands).
  - **Open.** Lemma D (`arg χ` drift of the legs vs `π − V`); the middle-zone cross-cut; H1 for `K ≥ 5`.
- 2026-12-07 (cont. 2) — **H1 for every `K` (real-rooted `P′`)** (`plan/LEMMA-P-GATE.md` §25).
  - **Lemma B′ (HAND, every `K`).** The image `γ(t) = P(it)` of the imaginary axis is a left-turning convex spiral with increasing radius of curvature. So on `i(0, y*)` a
    root of `Im P(ir) = π/2` has `Φ ≤ π/2`, hence `r > 1`, hence `Re P(ir) < 0 < ln r`. No fixed point has `Im z = π/2` with `e^z` on that segment.
  - **Lemma T (NUM).** `U₀ ∩ iℝ₊ = i(0, y*)`: exact membership 0/72, restricted flood fill 0/932.
  - **H1 for all `K`** follows by the §15 continuity argument, modulo Lemma T and the compactness bounds. Lemma B′ replaces Lemma B (§15) and the `K = 4` Maclaurin argument.
- 2026-12-07 (cont. 3) — **Lemma T proved; H1 for every `K` modulo compactness** (`plan/LEMMA-P-GATE.md` §26; `plan/polar_angle_check.py`).
  - **Lemma P.** `γ(t) = P(it)` has strictly increasing polar angle: `D = R∫ w sin` with `w` decreasing, because the radius of curvature `ρ_c = R/Φ′` increases.
  - **Lemma T.** `U₀ ∩ iℝ₊ = i(0, y*)`. Each later positive stretch of `Im γ` starts on the positive real axis, so `U(γ(t)) → U(x_a) > 0`. That is incompatible with
    `U(γ(t)) = it`.
  - **H1 (every `K`)** now rests only on compactness bounds.
  - **Open (real-rooted `P′`).** Compactness, Lemma D, the middle-zone cross-cut.
- 2026-12-08 — **Koenigs arcs; Theorem K** (`plan/LEMMA-P-GATE.md` §27; `plan/koenigs_arc_check.py`).
  - `χ` is univalent on all of ℍ (limit of univalent maps), so `log χ` is a global coordinate on `ℍ ∖ {q}`.
  - **Theorem K (HAND).** The `χ`-preimage of one straight `log χ`-ray with `V < π` is a separated fundamental arc if it lands at `x* > 0` (L), lies in `B₀` (B), and the
    real segment `[g x*, x*]` maps into the strip between `c − ℓ` and `c` (S). This makes Lemma D and the middle-zone cross-cut unnecessary.
  - **NUM.** All 20 maps (`K = 3` including the `y > π` window, `K = 4–8`) have a ray satisfying (L, B, S), and all such rays are separated, with no contradictions.
    The good rays are those landing just right of 0.
  - **Open.** The Koenigs-ray conjecture: existence of such a ray, via continuity in the offset near the ray landing at 0. Also compactness for H1.
- 2026-12-09 — **Open-problem lists: Problems 2 and 3 updated after the Problem 1 work** (`open-problems-formal.tex`, book, rev 12-09, 4 pp; `remaining/remaining.tex`, 1 p; both rebuilt).
  - Problem 2 (**TE**): "nobody controls Kneser's chart through the merger" was out of date. Just above `η` the chart is the near-parabolic (Douady–Lavaurs–Shishikura)
    Fatou coordinate on the gate (`LEMMA-P-GATE.md` §2 item 3, §6 Cor 6.4; HAND, unread; (G) for complex `α`: reference owed; `b_par` not explicit). Open = the
    crossing and the side below `η`; "what would unlock it" is now the parabolic unfolding (MRR 2004, Glutsyuk) applied to Kneser's chart from above and the real pair from below.
  - Problem 3 (**AG** (a)): the fundamental-arc method (separated curve, glue, Riemann map; Thms 9.1, 9.3, 10.1) named as a second, **untried** route to existence of the
    complex-fixed-point pentation; the curve must also miss the branch cut of `tet`. No Problem 1 theorem applies to `tet` directly (branch cut, real fixed point `q₄`, `tet(ℍ) ⊄ ℍ`).
  - Checked the same day and logged nowhere else: Alpöge's 41-file statements-only Lean package (abc, Vojta, effective Mordell/Faltings, …; every proof `sorry`).
    Ackermann appears only as integer-rank effective bounds (`ack 6` … `ack 32`, Mathlib `ack`); nothing on fractional ranks or analytic iteration; closes no register item.
- 2026-12-09 (cont.) — **HR / Problem 4: Kneser's tetration at rank 4 of the lab ladder** (`~/book/lab/mejdi.tex` §10, `mejdi_kneser.py`, `.log`; lab sheet, nothing in the series depends on it).
  - Pieces `g_w(1+t) = a e^{E_w(t)}`; `E_4 = (tet_a − 1) ln a` puts Kneser's `tet_a` (glued-arc solver, validated at e) at rank 4; rank 3→4 interpolates `E` with weight `λ(s)` fixed by the seam; ranks ≥ 4 reuse Kneser's profile `φ* = (tet_a − 1)/(a − 1)` (rank 5 not canonical: AG).
  - **Threshold** `a_K = 2.3468900308` (NUM): `tet_a′(0) = 1`. `tet_a ≥ aˣ` on `[1,2]` ⇔ `tet_a(t) ≥ 1+t` on `[0,1]` (THM) ⇔ `a ≥ a_K` (NUM: `tet_a` convex on `[0,1]`, `tet_a′(0)` increasing, tested `a ∈ [2,20]`). So below `a_K` no ladder with Kneser's rank 4 is rank-ordered on `[1,∞)`.
  - **Existence with Kneser at rank 4** (THM given (K_a), i.e. `a ≥ a_K`): M0–M4 and the full rank order of Thm 7.3; proof = Thm 7.3 plus (K_a). Below `a_K` (2, 2.2, 2.3): M0–M4 still hold NUM, order on `[a,∞)` and `[2,a]` holds, on `[1,2]` fails (forced).
  - `H_{7/2}(2)` unchanged (ranks ≤ 3); first new value `H_{9/2}(2) = H_{7/2}(e) = 137.4024109671` (standard ladder: 220.8723744821). Indeterminacy and "rank has no clock" unchanged: selection as open as before.
  - Inherited remark: for `s > 0`, `H_{2+s}` grows like `(1+(a−1)s)^x`, so `H_{3+s}` is tower-like (`H_{3.025}(7) > 10^{300}` at e); rank continuity pointwise only.
- 2026-12-09 (cont. 2) — **The five-level paper** `~/papers/realrank/realrank.pdf` (13 pp, clean; numbers from `code/realrank_numerics.py`, cert `code/cert_kneser_condition.py`).
  - Level 1 (PROOF, in the paper): **interpolation theorem** — every ordered integer ladder (`H_n ≤ H_{n+1}` on `[1,2]`, n ≥ 3) fills in to a real-rank ladder with recursion at every z ≥ 1 (rank strip `[0,1]` added: `H_s = x+1+(a−1)s`), pivot, **joint continuity on `[0,∞)²`** (new), full rank order, (L4); standard ladder = geometric pieces, a ≥ 2. Completeness: **rank clock** `z ↦ z+p(z)` (p 1-periodic, p(0)=0) preserves (L0)–(L4) and any regularity, incl. real-analytic ⇒ no rank-blind condition (regularity, pointwise properties, integer-distance relations) selects; same torsor as `α ↦ α+p∘α` at Level 0. Remark: continuity in rank steep (one-sided quotients at (3,7): 3.5e3 / 5.9e5, NUM).
  - **Level 2 at base e: CERT** (conditional on the CE lemma, like every CE consequence): `tet′ ≥ 1.091762 > 1` on `[0,1]` ⇒ (K_e) ⇒ real-rank ladder through `x+1, e+x, ex, eˣ, tet` (Kneser). General a: THM given (K_a); threshold `a_K` NUM (HR row).
  - Levels 3–5 reformulated (no new claims): rank semiflow + end condition in rank (RS), half rank (HR), "end of 𝒮" (Level 3 = fractional iteration of the superfunction operator; successor useless by Hyperoperations); pentation, hyperbolicity, coherence, (K_n) at every rung (AG, HB, CR); accessibility principle, uniqueness of the hierarchy, base dependence (TE). Commutative (Bennett) ladder cited as Level 3 solved (h15, g22).
  - `refs.bib`: added `compendium`.
- 2026-12-20 — **Matrix slog: the top layer oscillates in N** (`MATRIX-SLOG.md` last section, `plan/matrix_dual.py`; NUM).
  - Correction: the recorded `ν` = .621, .550, .535, .526 is not a decreasing sequence; `q(N−1)/q(N) ≈ 0.523 − 0.013 cot(π(0.469N + 0.11))`, held-out test N = 171–302.
  - Exact step: `s_k = q(k)·(−1)^{N−k}/((k−1)!(N−k)!)` explains the alternating Poisson law. The open bound is unchanged.
- 2026-12-20 (cont.) — **Matrix slog: the discrete-orthogonal-polynomial route is ruled out as it stands** (Baik et al. §1.1 read). No orthogonality (`Σ s_k kⁿ = n!·s_n`), and degree N − 1 instead of cN with c < 1. Zeros of `R_N` are pinned to the nodes (certified for all but 3 nodes, N ≤ 160).
- 2026-12-20 (lit.) — **Matrix slog: convergence by transfer of Unal's method** (`MATRIX-SLOG.md` last section; `LITERATURE-2026-10.md` §20; `plan/weight0_multiplier_check.py`).
  HAND, unread, conditional on Prop. 6 of Zenodo 25332789, whose Lean was built here the same day (axioms clean, kernel replay of 5,237 declarations passed); the transfer itself is not in Lean.
  - Claim T: `a_N → slog + 1` near `[0, 1]`, and `det M_N ≥ 1` for every N. Claim D: `(B)` and `(B*)` are **false** (exponential growth on `|z| = |L|`), as the WKB of 11-24 predicted.
  - Problem 7 stays **open** in the lists until a person has read it. Error law and rate: open either way.
  - Same pass: o-minimality of `(ℝ_an,exp, tet)` is claimed (Gerko; Chernikov–Kaplan–Padgett), for every analytic increasing solution, so it does not select.
  - `intuitive/intuitive.tex` rewritten the same day around Claims T and D (9 pp; old draft archived in `intuitive/archive/`).
- 2026-12-20 (cont.) — **CV: an earlier certificate exists** (tetration-graph `s1_konvex_zert.py`, 2026-10-25, script only; LITERATURE §21). Our 2026-12-02 result stands and is independent, but is not first. New: hexp Prop `slope-one` (f′(x\*) = 1 and f″ > 0 on [x\*, e^{x\*}] ⇒ f″ > 0 on ℝ, HAND). LC: no prior found.
- 2026-12-21 — **Consequences paper** `papers/consequences/consequences.tex` (9 pp; in `build.sh`). Each problem of `remaining.tex` as a hypothesis H0–H10 (expected resolution, status), plus M = o-minimality of `(ℝ_an,exp, tet)` (Gerko; Chernikov–Kaplan–Padgett; claimed).
  - New, unconditional apart from H0: Kneser's flow `𝔉_t = tet(A + t)` is strictly ordered in t; for 0 < s < 1, `𝔉_s < eˣ` and is not bounded by any polynomial (Prop `prop:growth`, proved).
  - New, unconditional: no half-exponential is definable in `ℝ_an,exp` (Marker–Miller 1997 Theorem + levels add under composition; they make the remark themselves, p. 245).
  - Under M: the flow is definable, lies in one Hardy field, times strictly separated; `(ℝ_an,exp, tet)` is neither levelled nor e-bounded (Marker–Miller's "plausible" expansion, with κ). o-minimality does not select.
  - Under H1: canonical real-analytic flow for every map of 𝒦, affine naturality (proved from uniqueness). Other items graded derived/expected; a "what does not follow" section.
- 2026-12-21 — **Quasi-fractional iteration and the embedding defect** (`papers/quasi/quasi.tex`, 9 pp, in `build.sh`; `quasi/code/mather_sqrt2.py`). HAND, unread.
  - Without a regularity budget the defect is 0 for every interval map with hyperbolic ends (compact K: attained; Euclidean: gluing pushed to an end; intrinsic Abel metric: slow gluing over n domains, defect ≤ 2‖θ‖*/n). Prop `prop:triv`.
  - Thm A: with a C^{1,1} budget B (and ∂ₓF ≥ 1/B) the minimum is attained; δ_{1,B} = 0 ⟺ C¹ flow within budget. Cor B: nontrivial Mather ⇒ δ_{1,B} > 0 ∀B, → 0 as B → ∞; for every bˣ, 1 < b < e^{1/e} (via twoends no-C¹-roots).
  - Fast gluing: intrinsic defect ≤ 2‖θ‖*(1+o(1)). Mather invariant computed (80 digits): √2 on [2,4] ‖θ‖* = 7.25e-25 (pure first harmonic, θ₂ = 1.2e-48); b = 1.3: 1.75e-10; b = 1.2: 2.65e-7 (all satisfy (S)).
  - Thm C (chart duality): chart residual r ⇒ quasi-flow with exact endpoint, defect ≤ osc r (exact identity); quasi-flow ⇒ exact C⁰ chart with seam ratio 1 − ∂ₜe(0,x₀)/∂ₜF(1,x₀). Matrix slog = local quasi-iterations of exp (Cor `cor:matrix`).
  - Conjecture (corrected, with budget): δ ≍ ‖θ‖*/log(B/‖θ‖*). Lower bound = quantitative Kopell lemma, open. Stability citations verified from Moszner 2016 (Przebieracz 10δ theorem).
