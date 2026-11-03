# An agent swarm for the programme: what it can resolve, and how to run it

*Written 2026-10-30, after the first five-agent run (`plan/SCOUTS-2026-10-30.md`). For the owner. Plain language; the
register ids (S1–S4, F1–F4, BR, R2, …) are those of `plan/REGISTER.md`.*

## 0. The short answer

A swarm is good at the parts of this project that are **many independent, checkable pieces of reading, searching and
computing**. It is bad at the parts that are **one long sequential chain** (the Lean port) or **a choice only you can
make** (the D-END decisions). The critical path to the end of the programme has both kinds:

- **F4 readings and S3 write-up:** swarm-shaped. The first run already found real gaps there.
- **Decisions D-END-1/2/3:** not swarm work. A swarm can only prepare the case for each option.
- **X8a Lean port (S1 for bˣ):** split by module in principle, but builds must run one at a time (memory). Agents can
  draft in parallel; the machine builds serially.

So a swarm can remove most of the *reading and checking* workload on the way to the Selection Theorem. It cannot remove
the *human reading* that F4 asks for, and it cannot remove the build-time bottleneck of the port.

---

## 1. What today's run showed

Five agents ran in parallel on 2026-10-30, each with one task and no shared state.

| Agent | Task | Result | Tokens | Time |
|---|---|---|---|---|
| Literature scout | sweep since 2026-10-21 against the register | nothing closes S1–S4, BR, B5; **Karlin–McGregor 1968** turns R8's "the two regular iterations differ" from "measured" into a theorem for every 1 < b < η (original still to be read); two unlogged tetration-graph rounds, one aimed at C1 | ~157k | ~8 min |
| Market scout | uses and competitors for a fractional-iteration tool | clearest gap is a reference engine; LUT/ML framings have no demand | ~74k | ~3 min |
| Referee, S3 | adversarial reading of second-pair + selection-dw | no fatal error; **two repairs** (second-pair Thm 5.5 reality step; selection-dw Prop 6.1(ii) unwritten); S3 independent of the disc | ~125k | ~5 min |
| Referee, S2 | adversarial reading of the band lemma / `thm:uniqueness-exp` | no fatal error; **three local gaps** in the book's proof; the lab note still lacks the E-repair | ~163k | ~9 min |
| Prover, BR | attack the open problem BR | **a candidate theorem**: on 𝒦_DW every good chart's exponent is forced to ℓ_R(f), with no disc; corollaries for exp^∘6,7,8 | ~146k | ~10 min |

About 665k tokens and ten minutes of wall-clock time bought: two independent readings (one per hand proof feeding S2
and S3), one candidate theorem, one literature find that changes a register row, and one market verdict.

**What was weak, plainly:**

- **AI readings are not the readings F4 asks for.** F4 says every hand proof S1–S4 uses has had an *independent
  reading*; the register and the 2026-10-26 verification note both treat a human reading as the bar. Today's
  readings are maps for that reader, not a substitute.
- **Correlated blind spots.** All five agents are the same model with similar prompts. Two "independent" readers can
  miss the same thing for the same reason. Today's S2 and S3 readers were not even independent of each other's
  framing: both read the book's definitions as written, and both inherit any error in those definitions.
- **The BR proof is unread.** It is the most valuable output and the least checked. Nothing about it should move into
  the book as proved until someone else has tried to break it.
- **Citations seen second-hand.** Karlin–McGregor was read through a 2005 survey because the AMS page refused access;
  the record's own rule (`novelty-grading`) forbids citing it until the original is read.
- **No agent ran Lean.** Everything formal today was untouched.

---

## 2. Which open problems are swarm-shaped

"Resolve" can mean four things here: **closed** (proved and recorded), **reduced** (to a sharper named question),
**refuted** (a counterexample or a false step found), or **read** (an independent reading that survives a skeptic).

### On the critical path (END: S1–S4, F1–F4)

| Item | Swarm-shaped? | What a swarm can realistically deliver |
|---|---|---|
| **F4 readings** (second-pair, band-lemma, selection-dw) | **Yes**, the best fit | 2–3 independent referees per proof with *different* prompts (line-by-line; "find a counterexample to each lemma"; "re-derive from the statement only"), then a skeptic on every claimed gap. Delivers **read** at AI level and a short, ranked list for your human reading. |
| **S3 write-up** (one theorem in *Framework* §`sec:diamond`) | Partly | One writer drafts from the pieces already proved; two referees check it. Writing is sequential; checking is parallel. |
| **S2 repairs** (the three local gaps) | Yes | One agent per gap drafts the inserted sentences; a referee checks each. Small, independent edits. |
| **S1 for bˣ: X8a port** (~50 modules, ~14k lines) | Drafting yes, **building no** | Agents can port modules in parallel *as new files*, but every build that touches X1 must run alone under `MemoryMax=12G` (15 GB machine; three OOM kills on 2026-10-05). The swarm's speed is capped by one serial build queue. Expect days, not hours. |
| **S4 (d)** rank 5 | Only if D-END-2 (a) | Certifying `c₁ ≠ 0` in Arb is one compute job, not a swarm job. |
| **D-END-1/2/3** | **No** | Your decisions. A swarm can write one page per option (what it costs, what it closes, what it leaves open). D-END-3 now has new input: today's BR result says the disc is not what makes the exponent unique on 𝒦_DW. |
| **F1–F3** (framework restatement, register consistency, cross-references) | Yes | Mechanical and checkable: one agent per paper/chapter checking labels, numbering (known stale: *Bases* Thm 3.5/4.2, band-lemma 9.3 vs 10.3), and register ↔ `problem` environments. |

### Sequel problems (off the critical path)

| Item | Swarm-shaped? | Notes |
|---|---|---|
| **BR off 𝒦_DW** | Yes, as attack + skeptic pairs | Today reduced it to "a band lemma for maps without an inverse branch ℍ → ℍ". Natural test: the flow maps f_t. One prover, one counterexample hunter, one skeptic. |
| **BR on 𝒦_DW** (today's Theorem A) | Yes, as **refutation** work | First job is not to extend it but to try to break it: 2 referees + 1 counterexample hunter. Also a literature check before any NEW grade. |
| **C1/C2** convexity, log-concavity of the half-exp | Partly | The 2026-10-26 hunt judged them reducible to a compact certified check. The certificate is compute-bound (Arb), one job; agents can write and review the reduction. Watch tetration-graph's unfinished Arb certificate for priority. |
| **R2** existence of `pent_K` | Mostly no | Deep construction; one sustained effort, not many small ones. A swarm can survey routes and re-check numerics. |
| **R5** half-rank bracket | Little | The lab already showed every value in the interval occurs without a monotonicity axiom; the question is now which axiom to adopt, not a computation. |
| **T** second window 5.026 ≤ t ≤ 8.315 | Yes for exploration | Today's BR corollary settles the integer cases 6, 7, 8 for good charts (if it survives reading). Non-integer t: numerical probes in parallel over t, one script each. |
| **R8** | Yes, small | One agent reads Karlin–McGregor in the original and checks its group hypotheses; one checks what remains open (which rule to choose). |
| **Literature sweeps** | **Yes**, clearly | Split by topic, one scout each, merged against LITERATURE-2026-10.md. Today's sweep was a single agent across five topics; splitting gives depth. |
| **Counterexample hunts** | **Yes** | Proven value: the 2026-10-26 hunt refuted O(n⁻³) and found b⋄. One hunter per unproved statement in the book's STATUS list. |
| **B2 values, R1, R3, R4, R6, R7, T1–T6** | Mostly no for now | Either they wait on a choice (B2's family, R4's semiflow) or on R1/R2. A swarm would generate activity, not progress. |

---

## 3. A design that fits this project

### Roles

| Role | Does | Never does |
|---|---|---|
| **Scout** | literature and repository sweeps for one register id | grade novelty alone |
| **Referee** | line-by-line reading of one hand proof, verdict per result (ACCEPT / REPAIRS / REJECT), file:line for each gap | fix the proof it reads |
| **Prover** | attacks one open item; labels every claim THM / NUM / CONJ | mark its own result as read |
| **Counterexample hunter** | tries to break one statement numerically or by construction | treat absence of a counterexample as proof |
| **Numerics certifier** | turns a NUM into an Arb certificate where feasible | run more than one heavy job at a time |
| **Lean porter** | ports one module of X8a as a new file, builds it alone | edit any module upstream of `X1Emit` |
| **Skeptic** | re-checks the *key claims* of other agents (one per claim); default stance: wrong until shown right | accept "the agent said so" |
| **Integrator** | the only role that writes into the book, the register, the strategy tree; one at a time | write anything not passed by the gates |

### How work is split

- **One register id per agent.** The register is the single queue; an agent's output names its id.
- **Two independent readers per hand proof,** with different prompts, and preferably a different model tier for one
  of them, to reduce shared blind spots.
- **A skeptic pass on every claimed theorem** before it is called anything but CONJ.
- **Outputs are notes,** never direct edits: `plan/` for the papers' cone, `~/book/monograph/notes/` for the book.
  Scratch scripts in a scratch directory, kept only if the result is used.

### The gates (what enters the book as what)

1. **Proved (Lean):** builds, axiom audit clean. A swarm can reach this only through the serial build queue.
2. **Proved (hand):** two referee readings + a skeptic pass that found no unrepaired gap, **and your human reading**
   for anything S1–S4 uses (F4). Before your reading it enters as "hand, AI-read" with the readings linked.
3. **NUM / certified:** script path recorded; certified only with Arb.
4. **Novelty:** NEW only if a scout found no prior (the existing `novelty-grading` rule), regraded at every cutover.
5. **Register updated in the same session** as any result that closes or reshapes a row (the register's own rule).

### Stop rules

- A prover stops after one serious attempt and writes either the result or a reduction to a named question.
- Two referees agreeing on "no gap" ends AI reading of that proof; more AI readers add little after that.
- A wave stops when its outputs are integrated, not when agents run out of ideas.
- If two waves in a row produce only activity (no row of the register changes), pause and re-plan.

### Cost control

Today's figures: 75k–165k tokens and 3–10 minutes per agent. Budgets that fit:

| Role | Budget per task |
|---|---|
| Scout | ≤ 150k tokens |
| Referee | ≤ 175k tokens per proof |
| Prover / hunter | ≤ 200k tokens, one attempt |
| Skeptic | ≤ 60k tokens per claim |
| Lean porter | per module; bounded by build time, not tokens |

**Wave size: 4–6 agents.** Integration, not compute, is the bottleneck: every output needs a careful merge into the
book and the register, and that merge is sequential.

---

## 4. A plan for the next weeks

### Wave 1: close the reading debt (about a week)

| Agents | Work |
|---|---|
| 2 skeptics | re-check today's key claims: BR Theorem A, and the S2 gap 1 (cluster set in λ(∂V ∪ {∞})) |
| 2 referees | second, differently-prompted readings of second-pair and selection-dw (S3) |
| 1 referee | the book's `thm:uniqueness-exp` after the three S2 repairs are inserted |
| 1 scout | reads Karlin–McGregor in the original; literature check for BR Theorem A |

**Expected yield:** S2 and S3 each with two AI readings and a skeptic pass; BR Theorem A either confirmed as "hand,
AI-read" or broken; R8's citation settled. **Your part:** insert or approve the repairs; start the human reading of
second-pair §5 and selection-dw §2 (they are short).

### Wave 2: write S3, prepare the decisions (about a week)

| Agents | Work |
|---|---|
| 1 writer + 2 referees | S3 as one theorem in *Framework* §`sec:diamond`, assembled from proved pieces |
| 3 analysts | one page each for D-END-1, D-END-2, D-END-3: what each option closes, costs and leaves open; D-END-3 with today's BR result |
| 1 consistency checker | F3: cross-references and numbering across papers and book |

**Expected yield:** S3 written and read; three decision pages. **Your part:** the three decisions. Nothing after this
wave moves until they are made.

### Wave 3: the X8a port (two weeks or more)

| Agents | Work |
|---|---|
| 3–4 Lean porters | modules from KNESER-INPUT §5, new files only, in normal-form coordinates |
| 1 build steward | owns the single build queue: serial, `systemd-run --scope -p MemoryMax=12G`, `lake build --no-build` first to avoid needless rebuilds |
| 1 skeptic | checks each ported statement against the exp original (the audit found exp used only through exponential type; the port must not quietly use more) |

**Expected yield:** progress on S1 for bˣ on [2.3, 4.5], measured in modules ported and built. The pace is set by the
build queue (about 2 minutes and ~11 GB per heavy module), not by agents. **Your part:** review the port plan once;
approve commits.

After the three waves, F1 (restating *Framework* around the theorem) and F2 (every register row closed or a listed
sequel) are mostly editing, again swarm-friendly with one integrator.

---

## 5. Risks and limits

- **False confidence.** Agreement between AI readers looks like verification and is not. The gates keep "AI-read"
  visible as its own status until your reading.
- **Shared blind spots.** Same model, same definitions, same mistakes. Mitigations: different prompts, a different
  model tier for one reader, a counterexample hunter alongside every reader.
- **Integration debt.** Five agents produce more than one person can merge carefully in a day. Waves of 4–6, one
  integrator, register updated in the same session.
- **Machine limits.** 15 GB RAM: one heavy Lean build at a time, ever. A swarm that ignores this kills the session
  (it happened three times).
- **Cost.** At ~100–150k tokens per agent, a six-agent wave is roughly a million tokens. Worth it for F4 and BR; not
  worth it for rows that wait on a decision.
- **Activity without progress.** Many register rows (R1, R4, B2, T1–T6) wait on a choice or on R2. Agents pointed at
  them will produce notes, not closures.
- **Novelty claims.** Agents find what they search for. The NEW grade stays tied to a recorded literature check.

---

## Recommendation

Use a swarm, but only where the record shows it pays: **reading, refuting and searching**. Run Wave 1 now. It costs
about a million tokens, directly reduces the F4 debt that blocks S2 and S3, and puts today's most valuable and least
checked result, BR Theorem A, under real pressure. It is now in the book as `thm:exponent-forced`, marked unread and grade pending, and stays so until it survives. Keep the decisions and the
final human reading for yourself, and treat the Lean port as a serial build project with parallel drafting rather
than as a swarm. If two waves in a row change no register row, stop and re-plan instead of adding agents.


---

## Wave 1, as run (2026-10-30, evening)

Six agents (two skeptics, three referees, one scout), about 650k tokens; five were stopped by the 5-hour usage limit and resumed after it reset.
Every report is in `~/book/monograph/notes/wave1-2026-10-30/`.

| target | result | now in |
|---|---|---|
| S3: `second-pair`, `selection-dw` | second readings agree with the first: nothing fatal; one real repair (F(real) ⊂ ℝ) and the missing proof of Prop 6.1(ii) | the lab notes (both rebuild clean) |
| S2: the book's proof | the skeptic caught two of the afternoon's own repair sentences describing the transport wrongly; the referee found three more gaps (Θ of degree one, normalisation at x₀, class version) | the book |
| BR: `thm:exponent-forced` | stands under a skeptic; four precision repairs; numerics agree; no prior found | the book, grade NEW |
| R8: Karlin–McGregor | read in the original; settles "not one group" for every b < η, weak form only | the book, floor plan |

**What the stop rule says:** the wave changed four register rows (S2, S3, BR, R8), so it paid. **What it did not change:** F4. Every reading
above is a machine reading. The next step that only you can take is unchanged: read `thm:uniqueness-exp` as repaired, `second-pair` §5,
`selection-dw` §2 and `thm:exponent-forced`; the notes say where to look.
