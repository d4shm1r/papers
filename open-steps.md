# Open steps: what Sₙ can properly mean

*2026-12-20. A reformulation of `unkownIdeas.md` (kept unchanged). The numbers in §6 come from `plan/open_steps.py`.*

## 1. The idea, and what has to change

The idea worth keeping: **the place where a solution stops should itself be an object that can be named, classified and
worked on.** Four parts of the first version do not survive being made precise.

| first version | problem |
|---|---|
| `200 = 110 Skₙ + 90 Sₙ`, "55 % understood" | the total is not known before the solution is, and the percentage can be made anything (§3) |
| five categories S₁…S₅ | they overlap, and "conceptual" has no test; `Sₙ` also names both a step and a category |
| `C_total = Σ C(Sᵢ)` | costs do not add: steps share lemmas, and one route can make another's steps unnecessary |
| `Sₙ → Skₙ` or `Sₙ → M_new` | the commonest other outcomes are missing: the step is false, or it is no longer needed |

## 2. Definition

Fix a **checker** T: a formal system with a library, for example Lean with a given version of Mathlib. Let P be the target
statement.

- An **obligation** is a pair σ = (Γ ⇒ φ): finitely many premises Γ and a conclusion φ, all written in T.
- A **certificate** for σ is a proof of φ from Γ that T accepts.
- A **sketch** of P is a finite set Σ of obligations, without cycles, in which P is a conclusion and every premise is the
  conclusion of an earlier obligation.

> **Definition.** At time t, a **known step** of Σ is an obligation with a certificate. An **open step Sₙ** is an obligation of
> Σ without one. The **frontier** Open(Σ, t) is the set of all open steps.

So Sₙ is not "something the AI does not understand". It is an exact statement, `Γₙ ⇒ φₙ`, relative to three things: a checker, a
sketch and a date. In Lean it is a `sorry`.

**Proposition 1 (what a sketch proves).** The certificates of Σ give a proof in T of

    ( ⋀ over open steps of (⋀Γₙ → φₙ) )  →  P.

*Proof.* Induction along the order of Σ: each conclusion follows from earlier ones, by its certificate or by the hypothesis for
that open step. ∎

This is the correct replacement for the sum: an unfinished solution is a **conditional theorem**, and the frontier is its list
of hypotheses. If the frontier is empty, P is proved.

## 3. Why the steps cannot be counted

**Proposition 2.** Let P be open. For all p, q ≥ 1 there is a sketch of P with exactly p open steps and q known ones.

*Proof.* Let Pᵢ be P ∧ ⊤ ∧ … ∧ ⊤ with i copies of ⊤. Take the open steps (⇒ Pᵢ) for i ≤ p, then q − 1 trivial known steps
proving variants of ⊤, and one last known step deriving P from all of these. ∎

So every open problem is "55 % solved" in some sketch, and 1 % or 99 % solved in others. The trivial sketch {⇒ P} always has one
open step and no known ones.

**Proposition 3.** If T is consistent, effectively axiomatised and contains enough arithmetic, no computable function of the
statement bounds the length of its shortest proof.

*Proof.* Such a bound would decide provability in T, by searching all shorter proofs. ∎

So there is no general way to know in advance that a problem "requires 200 steps".

## 4. Classifying an open step

Two independent questions replace the five categories. Each has a test.

**What is missing?**

| kind | test | replaces |
|---|---|---|
| **unrun** | a finite procedure is known and proved correct; it has not been run | S₄ computational |
| **unproved** | φ is stated in T; no proof is known | S₂ logical |
| **undecomposed** | the step is still essentially Γ ⇒ P; nobody has proposed what comes between | S₃ structural, "what comes next?" |
| **unstated** | φ cannot yet be written in T. Not an open step until it is; the task is to write the definitions | S₁ representation, S₅ conceptual |

**How strong is the evidence?** None, numerical, a proof by hand, a proof read by someone else. These are the tags `hexp` already
uses. "The AI has a result but cannot prove it" is a level of evidence, not a kind of step.

**How can it end?**

| fate | example from the programme |
|---|---|
| **proved** as stated | the seam at the puncture (registry G249, by G258) |
| **refuted**: the sketch was wrong there | `hpath` is false as stated (G242) |
| **replaced**: another route no longer needs it | a uniqueness statement was closed by neither of its two planned routes (G23) |
| **dissolved**: a better definition removes it | the branch integer "m = 0" in the κₙ theorem, once τ was defined as a limit |
| **independent**: T proves neither φ nor its negation | none known here |

**Where new mathematics enters (`M_new`).** There are two cases, and they behave differently.
- *New definitions* never change what is provable: they can always be unfolded. What they change is the length of proofs and
  what one thinks of trying. "Dissolved" is this case.
- *New axioms* can change what is provable. They are needed only if T does not prove P.

So "the language itself is the obstacle" is true about finding and shortening a proof. For a P that can be stated in T, it is true
about provability only in the second case.

**Shared unknowns.** The "cross-problem structure" becomes: a statement M with certificates for M ⇒ φᵢ, where the φᵢ are open
steps of different problems. One guard is needed, because the conjunction of all the φᵢ always qualifies: M must be simpler than
that conjunction. Example: the certified results of `hexp` (convexity, log-concavity, κ₀…κ₁₂, the constant C) all wait for the
same reading of the certified evaluator (C0-SPEC §§15, 18, 19.4).

## 5. Help from a theory nobody has named yet

Sometimes what closes a step comes from outside the problem. An unknown theory cannot be described, but **what it would have to do
can be**, before anyone has found it.

> **Definition.** A **wanted theory** for an open step Γ ⇒ φ is a specification with three parts:
> - **Deliver:** statements M, written in T, with a certificate for Γ, M ⇒ φ.
> - **Separate:** the list of *near misses*: objects that satisfy everything used so far but for which the conclusion is false.
> - **Connect:** the data in the problem that an outside theory could take as its input.
>
> An outside theory E **helps** if it proves such an M through a checked translation.

**Proposition 4 (what failures say).** Let Γ₀ be the hypotheses used so far, and let the object o satisfy Γ₀ but not the conclusion.
Then every M with Γ₀, M ⇒ φ is false for o.
*Proof.* Otherwise the conclusion would hold for o. ∎

So each failed attempt that ends in a counterexample describes the missing theory: it must see something that o lacks.

**Proposition 5 (what outside help cannot do).** Every M with Γ, M ⇒ φ implies (⋀Γ → φ).
*Proof.* This is the deduction theorem. ∎

So M is never weaker than the step itself. Outside help does not make the step logically smaller. It helps because M is already proved
elsewhere, or because it is easier to see there. If E is conservative over T (proves nothing new among statements of T), a proof inside T
also exists, though it may be much longer.

**Two limits.** With an empty specification, "an unknown theory might help" is true of every problem and says nothing. And a
specification can fit no theory, if φ is false.

**An example that already happened.** Real half-exponentials are the near misses: infinitely many satisfy every natural real condition
(*Abel*, Thm 3.3). By Proposition 4, whatever selects one must see something that is not on the real line. The outside theory that
delivered it is complex analysis: Kneser used the complex fixed point L and a Riemann map.

**A trial on an open problem** (the matrix slog, problem 7 of `remaining.tex`).

| part | read off the record (`plan/MATRIX-SLOG.md`) |
|---|---|
| deliver | the coefficient bounds (B_δ) and (B_pt) |
| separate | not a size estimate (no spectral gap in the norms tested), not a short recurrence (excluded exactly in the ranges tested) |
| connect | unknowns attached to the nodes k/N; about 290 digits of cancellation |

These rows point to an existing theory that the record did not name: **polynomials orthogonal on discrete nodes**. Borrowing only its
first step, s_k = q(k)·w_k with Lagrange weights w_k, had two results:
1. it explains the alternating Poisson law at the top, which had only been measured;
2. it exposed a mistake in the notes: a ratio recorded as slowly decreasing in fact oscillates with N (held-out test in
   `plan/matrix_dual.py`).

**The outcome: the theory does not apply** (20 December, after reading its assumptions in Baik et al.). It needs orthogonality against weights
given in advance, and a degree well below the number of nodes. Here the right-hand sides contain the unknowns, and the degree is N − 1.

The failure adds a line to the specification: *the tool must handle equations whose n-th right-hand side is the n-th unknown.* This is
the loop the method is for: specify, find a candidate, check its hypotheses, sharpen the specification. So far it has produced one explanation,
one correction and one excluded route, and no progress on the bound itself.

Outside help did arrive the same day, by another road: a literature search found E. Unal's convergence proof for a neighbouring system
(Zenodo 25332789). Its method appears to carry over to the matrix slog (`plan/MATRIX-SLOG.md`, last section: by hand, not yet read
by a person, resting on one of his propositions). If that holds, the bound in the "deliver" row was the wrong thing to ask for.

In this trial the "separate" row lists failed methods, not counterexamples, so it is a guide and Proposition 4 does not apply to it.

## 6. A test on real data

The proof registry of the Kneser formalisation (`~/book/strategy-tree/registry.yaml`) is a dated list of steps with statuses and
links. Its main target, P6, was open in every version up to 20 September 2026 and closed in the version of 2 October.

| version | nodes | share PROVED | unresolved by status | frontier | blocking |
|---|---|---|---|---|---|
| 18 Sep | 257 | 62.3 % | 69 | 40 | 35 |
| 20 Sep, last before | 269 | 59.5 % | 80 | 51 | 44 |
| **2 Oct, P6 proved** | 298 | **59.1 %** | 90 | **7** | **0** |
| now | 307 | 60.3 % | 90 | 6 | 0 |

*Frontier*: the unresolved nodes left after following the registry's links from a step to the one that closed it.

1. **The percentage carried no signal.** It was slightly lower when the problem was solved than before.
2. **The frontier records closure, not distance.** It emptied of blocking steps when P6 closed, but in the two recorded days
   before that it grew, because steps were being split. Its size is not a progress bar.
3. **Part of the solution was not on the list.** P6's final node and everything it links back to make 223 nodes; 24 of
   them did not exist in the version of 20 September.

Limits: this is one project. The registry is a log, so a low share PROVED is partly a matter of bookkeeping. Its links also
include context and failed attempts, not only logical premises.

## 7. The closing question: A or B?

- **B, "it knows where its understanding breaks down"**, is now defined: the system outputs a sketch, and the checker accepts it
  with gaps only at the declared open steps. This can be tested today.
- **A, "it knows more than it can explain"**, cannot be tested as worded. A testable version: for each open step, record *in
  advance* a probability that φ is true and a guess at its fate, then score the guesses when the step ends. If they beat a simple
  baseline, the system has information it cannot yet prove.

A then becomes a measurement on the output of B, so B comes first.

## 8. What is not new

The definition is standard practice under other names:
- proof sketches with open conjectures: [Draft, Sketch, and Prove](https://arxiv.org/abs/2210.12283) (Jiang et al.);
- dependency graphs with stated/proved status: [leanblueprint](https://github.com/PatrickMassot/leanblueprint) (Massot);
- minimal sets of assumptions supporting a conclusion: de Kleer's assumption-based truth maintenance (1986);
- filling a declared gap as a benchmark: [FormalML](https://arxiv.org/abs/2510.02335).

Propositions 1–5 are elementary, and §5 is close to *abduction*, the search for a missing hypothesis, for which the proof assistant
Isabelle already has an automatic mode. The part that may be worth something is §7 applied to a record like the one in §6: scored
predictions about the fate of open steps in real research. Whether that has been done was not searched.
