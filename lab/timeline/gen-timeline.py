#!/usr/bin/env python3
"""Generate data.json for the programme timeline (timeline.html).

One chapter = one tab on the horizontal strip, January to December 2026. Its contents are cards
coloured by state. Three sources, oldest first:

  * pre-OCAC (Jan-Jun): curated below from the .docx record (~/archive/research, ~/Downloads, the
    Green/Yellow/Red documents of 5 April, the verification report of 18 June);
  * volume I (Jun-Oct 5): ~/book/strategy-tree/registry.yaml, split into the subchapters of
    98-hypothesis-ledger.tex; the P6 lanes and the seam come from gen-graph.py (LANES, SEAM_COLS);
  * volume II (Oct-Nov): every \\attempt in ~/book/strategy-tree2/chapters, labels and dates
    from gen-progress.py;
  * the papers (Sep-Nov) and the register (December = what is next): curated below.

Run:  python3 gen-timeline.py   (writes data.json next to this file)
"""
import collections, glob, importlib.util, json, os, re, sys, contextlib, io

HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
T1 = os.path.join(HOME, "book", "strategy-tree")
T2 = os.path.join(HOME, "book", "strategy-tree2")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


GG = load("gen_graph", os.path.join(T1, "gen-graph.py"))
GP = load("gen_progress", os.path.join(T2, "gen-progress.py"))
import yaml
REG = yaml.safe_load(open(os.path.join(T1, "registry.yaml")))
BY = {n["id"]: n for n in REG}


def cut(s, n):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def item(i, t, s, d="", n="", later="", lean=""):
    o = {"id": i, "t": t, "s": s}
    if d: o["d"] = str(d)
    if n: o["n"] = n
    if later: o["later"] = later
    if lean: o["lean"] = lean
    return o


CH = []


def chapter(key, title, start, end, status, verdict, groups, source="", era="", short=""):
    CH.append(dict(key=key, title=title, short=short or title, start=start, end=end or start,
                   status=status, verdict=verdict, groups=groups, source=source, era=era))


# =====================================================================================  JAN - JUN
chapter("genesis", "Genesis: the question", "2026-01-01", "2026-03-07", "grey",
        "What lies between addition and multiplication? Two months of the question, before any version existed.",
        [{"name": "The question", "items": [
            item("Q", "If addition and multiplication are two ways of combining numbers, what is halfway between them?", "note",
                 n="Version Alpha's own account: 'a question that felt almost childish when it first occurred to me'."),
            item("Bet", "Addition, multiplication, exponentiation are points on one line, not three different objects", "note"),
            item("Gap", "The operation index has holes: there is an operation at 1 and at 2, none at 1.5", "note"),
        ]}, {"name": "What survives", "items": [
            item("—", "No dated file from January or February is left in the workspace", "note",
                 n="This card is rebuilt from 'A Note on Origins' in OCAC_Version_Alpha_New.docx (rewritten 21 May). "
                   "VersionOS has a pre-α genesis page (versions/alpha/genesis.md), but it was never filled in."),
        ]}], source="~/Downloads/Refined_Arithmetic/OCAC_Version_Alpha_New.docx · ~/versionos2/docs/versions/alpha/genesis.md",
        era="pre", short="Genesis")

chapter("foundation", "Foundation: versions α–ζ", "2026-03-08", "2026-03-08", "yellow",
        "Six versions in one day. A boundary-layer formula per unit interval, one pivotal theorem stated and not proved, three negative results.",
        [{"name": "α · β · γ", "items": [
            item("α1", "Boundary-layer strategy: solve each [n, n+1] on its own, with G = z − n", "retired",
                 n="Superseded by the fixed point of a recursion operator (η onward)."),
            item("α2", "Foundation function F(x,y,1+G) = S + D·G·[1 + G(1−G)·L*], L* = L/(1+L)", "retired"),
            item("α3", "Error envelope E = ±D·G(1−G)·Q·[L*]²·c, one free constant c", "retired"),
            item("β1", "The operation derivative dF/dG: how a result changes as the operation index moves", "partial",
                 later="Returns as the rank tangent ∂_z H_z (Linearisation paper)."),
            item("γ1", "Placed in the literature on fractional iteration and Abel functions", "done"),
        ]}, {"name": "δ · ε · ζ", "items": [
            item("δ1", "Fixed-point universality, checked numerically on both intervals", "num",
                 n="External review by GPT-o1, Gemini and Grok plus two numerical passes."),
            item("δ2", "Log-convexity (Bohr–Mollerup) as the selection criterion", "refuted",
                 n="F₁₂ is log-concave for large x, y (Result 3). Red document, dead end 4."),
            item("ε1", "Conjecture 1: the slope at z = 1 is D·(1 + L*)", "open", later="Yellow Y6, still open in April."),
            item("ε2", "Boundary-slope circularity identified; differential-equation reframing", "partial"),
            item("ζ1", "No one-parameter Lie group contains both + and × (Result 7)", "refuted",
                 n="φ₁∘φ₁ = y + 2x ≠ xy. Proved negative; kept in Green as G10a."),
            item("ζ2", "The Pivotal Theorem: the interpolation is the fixed point of the recursion", "open",
                 later="Existence claimed in κ (Schauder)."),
            item("ζ3", "Proof route: differentiate the recursion in n", "refuted",
                 n="Circular: f(x,y,0) = x+1 has no n-dependence (found by DeepSeek R1 in η). Dead end 1."),
        ]}], source="~/archive/research/01Foundation/ocac_{1..6}_*.docx (all created 8 March)", era="pre", short="α–ζ")

chapter("shift", "Structural shift: versions η–κ", "2026-03-08", "2026-03-16", "yellow",
        "From conjectures to theorems: the first proved statement, the (v,u) coordinates, existence by Schauder.",
        [{"name": "η · θ", "items": [
            item("η1", "Theorem 1, polynomial form: D = xy − x − y is the unique lowest-degree symmetric slope", "retired",
                 n="The irreducibility proof only works for polynomials (dead end 8); re-proved in λ."),
            item("η2", "The ζ proof strategy is circular", "done", n="Found in the η review."),
            item("η3", "Dropping invertibility (semigroup) does not save the group law", "refuted", n="Dead end 3."),
            item("η4", "Five principal claims checked for novelty by search", "done", n="Green G11 (Perplexity, Eta pipeline)."),
            item("θ1", "Theorem 1 written to publication standard", "retired"),
            item("θ2", "Schauder fixed-point argument, stage 1", "partial"),
            item("θ3", "The primality continuum: z-primes for non-integer z", "partial", later="Continuous nesting stays open (Y5)."),
        ]}, {"name": "ι · κ", "items": [
            item("ι1", "(v,u) = (x, xy−x−y): the recursion R(x,y) = (x, x+y−1) becomes u ↦ u + (v−1)²", "done",
                 n="Green G1. Check at (3,4): u = 5 → 9 = 5 + 2²."),
            item("ι2", "Theorem 2: integer z-prime classes are strictly nested", "done", n="Green G4. 6 is a 3-prime, not a 2-prime."),
            item("ι3", "Symbol₂ notation and the informal prime names", "retired", n="Rejected by all six reviewers. Dead end 9."),
            item("κ1", "Schauder stage 2 closed with the weight φ(v) = v − 1", "partial"),
            item("κ2", "Pivotal Theorem, existence half (Schauder)", "done", n="As claimed in κ; uniqueness 'needs one more version'."),
            item("κ3", "Global Banach contraction with the α = 1 norm", "refuted", n="L_eff → 1 as u → ∞. Dead end 7."),
        ]}], source="~/archive/research/02StructureShift/ocac_{7..10}_*.docx", era="pre", short="η–κ")

G_DOC = [
    ("G1", "Coordinate change: the recursion becomes a translation", "ι"),
    ("G2", "Geometric lemma: D is the canonical transverse coordinate", "ι"),
    ("G3", "Theorem 1: unique base slope D = xy − x − y", "λ"),
    ("G4", "Theorem 2: integer z-prime classes are nested", "ι"),
    ("G5", "T is Volterra-causal in u", "λ pipeline"),
    ("G6", "|∂ₓH_{z−1}| > 1 on the whole domain", "λ pipeline"),
    ("G7", "The cancellation L_eff ∼ u^{1−α}", "λ pipeline"),
    ("G8", "Global Banach contraction in the α-norm, α > 1", "λ"),
    ("G9", "The foundation function lies in 𝔉_α for α > 1", "λ pipeline"),
    ("G10", "Three negative results: Lie group, semigroup, log-convexity", "ζ–δ"),
    ("G11", "Five principal claims confirmed novel", "η"),
]
Y_DOC = [
    ("Y1", "The Liouville step in Theorem 1", "refuted", "Critical: blocks the λ submission. Rated 'low difficulty'.",
     "False as written: periodicity does not force constancy (Lean, periodic_bounded_not_const, 18 June). Replaced by a Phragmén–Lindelöf conjecture."),
    ("Y2", "Extension to the [2,3] slab and higher", "open", "Critical: blocks the [2,3] extension. u₂₃ = xʸ − xy is asymmetric.", ""),
    ("Y3", "C∞ regularity of the fixed point", "partial", "Bootstrap argument expected.",
     "The abstract Cᵏ bootstrap of the fixed-point family is proved in Lean (18 June)."),
    ("Y4", "The optimal weight class", "open", "Conjectured to resemble (v−1)·u^{α−1}/Γ(α).", ""),
    ("Y5", "Continuous z-prime nesting (Conjecture 10)", "open", "Downstream of Y2.", "Still a conjecture in the 18 June report."),
    ("Y6", "The L* correction factor: slope D·(1 + L*)?", "open", "A direct calculation, not a conceptual gap.", ""),
]
R_DOC = [
    ("R1", "Differentiating the recursion in n", "circular"),
    ("R2", "Lie group structure", "false (Result 7)"),
    ("R3", "One-parameter semigroup", "false (Result 7b)"),
    ("R4", "Log-convexity as the selection criterion", "false (Result 3)"),
    ("R5", "The Abel equation as uniqueness mechanism", "Baker 1958: no unique analytic fractional iterate"),
    ("R6", "A semigroup property in z for H₂", "structural impossibility"),
    ("R7", "Global Banach contraction with α = 1", "L_eff → 1"),
    ("R8", "Polynomial assumption (A1): the proof technique", "retired"),
    ("R9", "Symbol₂ notation", "retired"),
]
chapter("gyr", "Green, Yellow, Red: the work split", "2026-04-05", "2026-04-05", "yellow",
        "Three documents written within four minutes of each other (01:18–01:22). Green holds what is established, Yellow holds the queue of open problems, Red holds the dead ends. When Yellow is empty, Green becomes the paper.",
        [{"name": "Green: established (11)", "note": "Every entry is a proved theorem, a verified fact, or a definition.", "items": [
            item(i, t, "partial" if i == "G3" else "done", n="First established: " + v,
                 later=("Step 3 rests on Yellow Y1, which turned out false as written." if i == "G3" else
                        "Lean (18 June) proves existence and uniqueness of the abstract fixed-point family." if i == "G8" else ""))
            for i, t, v in G_DOC]},
         {"name": "Yellow: open (6)", "note": "Solved entries move to Green; impossible ones move to Red.", "items": [
            item(i, t, s, n=n, later=l) for i, t, s, n, l in Y_DOC]},
         {"name": "Red: dead ends (9)", "note": "'Do not revisit.' Read before starting new work.", "items": [
            item(i, t, "refuted" if v not in ("retired",) else "retired", n="Verdict: " + v,
                 later=("Still true: the Abel equation alone does not select. From October the programme selects with a rule on top of it (the ⋄-chart)." if i == "R5" else ""))
            for i, t, v in R_DOC]}],
        source="~/Downloads/green_established.docx · yellow_open.docx · red_dead_ends.docx", era="pre", short="Green · Yellow · Red")

chapter("dynamical", "Dynamical arc: versions λ–ο", "2026-04-05", "2026-04-18", "yellow",
        "Uniqueness on the [1,2] slab by Volterra contraction, then transport, log-renormalisation and cubic stability.",
        [{"name": "λ · μ · ν", "items": [
            item("λ1", "A recursion coordinate system and uniqueness on the [1,2] level (α-norm, α > 1)", "done", d="2026-04-05",
                 n="'The first clean arXiv-ready proof' (Third Paper)."),
            item("λ2", "Theorem 1 re-proved: real-analytic + linear growth, Weierstrass division", "partial", d="2026-04-05",
                 n="The constancy step is Yellow Y1."),
            item("μ1", "Operation flow law Φ; Volterra contraction; existence and uniqueness of F̃* on [1,2]", "partial", d="2026-04-10"),
            item("μ2", "Process primes at z = 1.5", "partial", d="2026-04-10"),
            item("ν1", "Log-renormalisation G = log F; the β-problem resolved", "done", d="2026-04-13"),
            item("ν2", "Derive Assumption A2 without the non-degeneracy condition", "open", d="2026-04-13"),
        ]}, {"name": "ξ · ο", "items": [
            item("ξ1", "∂_z H_z satisfies a discrete transport equation in y; positivity propagates", "done", d="2026-04-15"),
            item("ξ2", "Lemma A (chain rule): uniform control for the limit passage", "open", d="2026-04-15", later="Gap A1, closed in Π."),
            item("ξ3", "Lemma B (non-degeneracy); conditional global corollary", "partial", d="2026-04-15"),
            item("ο1", "Lemma C: D²T = 0 at z = 2", "done", d="2026-04-18"),
            item("ο2", "Theorem 5: asymptotic expansion; Lemma D: product formula", "done", d="2026-04-18"),
            item("ο3", "Sign of D³T; base case ∂_z H_z(x, y₀) > 0 (Gap B1)", "open", d="2026-04-18", later="Both answered in Π (May)."),
        ]}], source="~/archive/research/03Dynamical/ocac_{11..15}_*.docx", era="pre", short="λ–ο")

chapter("versionos", "VersionOS: the version tree", "2026-04-17", "2026-04-23", "green",
        "A local MkDocs site that draws every version α → σ on one horizontal spine, with a theorem map and diffs between versions.",
        [{"name": "The spine", "items": [
            item(g, "Version " + n, s) for g, n, s in [
                ("α", "alpha (stub page)", "note"), ("β", "beta (stub page)", "note"), ("γ", "gamma (stub page)", "note"), ("δ", "delta (formal paper v1)", "done"),
                ("ε", "epsilon (formal paper v2)", "done"), ("ζ", "zeta (stub page)", "note"), ("η", "eta (stub page)", "note"), ("θ", "theta (stub page)", "note"),
                ("ι", "iota (stub page)", "note"), ("κ", "kappa (stub page)", "note"), ("λ", "lambda (stub page)", "note"), ("μ", "mu", "done"),
                ("ν", "nu", "done"), ("ο", "omicron", "done"), ("π", "pi (in progress)", "partial"), ("σ", "sigma (next)", "open")]]},
         {"name": "The site", "items": [
            item("map", "Theorem map (docs/map.md)", "done"), item("diff", "Version diffs (diff.js)", "done"),
            item("graph", "Dependency graph page", "done"), item("genesis", "Pre-α genesis page", "open", n="A template, never filled in.")]}],
        source="~/versionos2 (commits 17 and 23 April)", era="pre", short="VersionOS")

chapter("variational", "The Arithmetic Continuum: variational line", "2026-04-20", "2026-05-20", "yellow",
        "A parallel paper: the coincidence coordinate, a minimum-curvature functional, and the Δ-invariant at the multiplication boundary.",
        [{"name": "Results", "items": [
            item("u", "The coincidence coordinate u = xy − x − y: zero exactly where + and × agree, forced by the axioms", "done"),
            item("H*", "Minimum-curvature selection on [1,2]: H*(x,y,z) = x + y + (z−1)·u(x,y)", "partial",
                 n="Linearity in z is presented as a theorem of the variational problem."),
            item("Δ", "Δ(x,y) = xʸ − 2xy + x + y: the slope mismatch at z = 2, zero on one curve through (2,2)", "done"),
            item("op", "Operad-theoretic reading of the piecewise structure", "partial"),
        ]}, {"name": "Drafts", "items": [
            item("v1", "paper / v3 / final", "retired", d="2026-04-20"), item("pol", "polished", "retired", d="2026-04-20"),
            item("ref", "refined (first with an author line)", "retired", d="2026-05-07"), item("v2", "v2: the coincidence coordinate", "retired", d="2026-05-10"),
            item("alp", "alpha: back to the OCAC title", "retired", d="2026-05-20")]}],
        source="~/Downloads/arithmetic_continuum_*.docx", era="pre", short="Variational")

chapter("pi", "Version Π: closing the critical gaps", "2026-05-18", "2026-05-19", "yellow",
        "Gap B1 and Gap A1 closed, the D³T sign computed, the Liouville step written. Rated '~95% arXiv ready'.",
        [{"name": "Claimed closed", "items": [
            item("B1", "Base-case positivity: T(2) = ∂_z H_z(x,2) = x − 1 > 0", "done"),
            item("A1", "Uniform control for the chain rule, via the ‖·‖_{α,1} norm", "done"),
            item("D³T", "D³T[G](h,h,h) < 0 at z = 2: cubic stability at the coincidence boundary", "done",
                 later="In Lean the cubic coefficient was still an opaque placeholder on 18 June; it became problem P1 (closed 21 August)."),
            item("Y1", "The Liouville step: bounded, analytic and periodic in u, so constant", "refuted",
                 later="False as written (periodic_bounded_not_const, 18 June)."),
            item("T3", "Theorem 3 upgraded to unconditional", "partial"),
        ]}, {"name": "Left open", "items": [
            item("Y2", "The [2,3] slab: needs a new coordinate for u₂₃ = xʸ − xy", "open"),
        ]}, {"name": "The write-up", "items": [
            item("SA", "Stability Analysis of the Arithmetic Manifold: 100 numbered steps", "done", d="2026-05-18"),
        ]}], source="~/Downloads/OCAC_Stability_Analysis_VersionPi.docx · ~/archive/research/OCAC/OCAC_Fourth_Paper.docx",
        era="pre", short="Version Π")

chapter("pedagogy", "Notation and teaching notes", "2026-05-04", "2026-05-21", "green",
        "The material written to explain the programme: M-notation, a derivation chain, and Version Alpha rewritten with its origin story.",
        [{"name": "Documents", "items": [
            item("pα", "part_alpha, part_alpha_v2", "done", d="2026-05-04"),
            item("M", "M-notation algebra v2; 17 algebra rules in M-form", "done", d="2026-05-12"),
            item("chain", "From hyperoperations to the translation flow: the (v,u) engine derived step by step", "done", d="2026-05-16"),
            item("note", "HyperOper.txt: a one-page arXiv-style note on the coordinate change", "done", d="2026-05-18"),
            item("nb", "vu_coordinate_engine_experiment.ipynb", "done", d="2026-05-19"),
            item("αN", "Version Alpha, new: 'A Note on Origins'", "done", d="2026-05-21"),
        ]}], source="~/Downloads/*.docx · ~/book/record/ocac-notes/HyperOper.txt", era="pre", short="Notation")

chapter("fifth", "Versions ρ σ τ: toward the half-iterate", "2026-06-01", "2026-06-16", "yellow",
        "C¹ regularity, the holomorphic Abel bundle, an explicit H₁.₅. Here the problem turns into the half-iterate of exp, and Lean enters.",
        [{"name": "ρ · σ · τ", "items": [
            item("ρ", "C¹ regularity of the Volterra fixed point at every level z ≥ 3 (Gap A1)", "done",
                 n="Base case ∂ₛHₛ|ₛ₌₃ = (y−1)·ln x·x^{y−1}, checked on 35 cases."),
            item("σ1", "The holomorphic Abel bundle over [1, ∞); Universal Obstruction c = 1/log 2", "partial"),
            item("σ2", "Canonical Section Theorem: Schröder regularity as the selector", "partial"),
            item("σ3", "Borel summability of the geodesic expansion (Gevrey-1, resurgent)", "partial", later="Becomes problems P2 and P3."),
            item("τ1", "H₁.₅ in closed form; leading Stokes constant C₁ = 2π/log 2", "num", n="m = 1 by a Wronskian computation."),
            item("G2", "Theorem G2: the fixed-point s-series is Gevrey-1, M = 8 (closes OPEN 3)", "done"),
        ]}, {"name": "Lean", "items": [
            item("EA", "Engine A: exists_expFlow", "refuted",
                 later="Contradicted by the no-go theorem (18 June): no global real flow of exp exists."),
            item("EB", "Engine B: canonical_halfExp_unique (sorry)", "open", later="Becomes P6, the last open problem (closed 2 October)."),
        ]}, {"name": "Open list", "items": [
            item("O2", "OPEN 2: the interior D³Tₛ", "open"), item("O4", "OPEN 4: the Δ-invariant", "open"),
            item("Cm", "Stokes constants C_m for m ≥ 2", "open"),
        ]}], source="~/archive/research/OCAC/OCAC_Fifth_Paper.docx", era="pre", short="ρ σ τ")

chapter("five", "The five OCAC papers", "2026-06-14", "2026-06-16", "green",
        "Twenty versions consolidated into five papers in three days.",
        [{"name": "Papers", "items": [
            item("I", "Foundation Paper: α–ζ (7 verified results, 6 conjectures, 1 pivotal unproven theorem)", "done", d="2026-06-14"),
            item("II", "Structural Shift: η–κ (3 theorems, 9 novel contributions)", "done", d="2026-06-15"),
            item("III", "From Volterra Contraction to Spectral Stability: λ–ο (8 proved, 9 dead ends closed)", "done", d="2026-06-16"),
            item("IV", "Version Π: Closing the Critical Gaps (12 proved, 9 unconditional)", "done", d="2026-06-16"),
            item("V", "From C¹ Regularity to Explicit Fractional Hyperoperations: ρ σ τ (33 proved, 8 open)", "done", d="2026-06-16"),
        ]}], source="~/archive/research/OCAC/OCAC_{First..Fifth}_Paper.docx", era="pre", short="Five papers")

chapter("audit", "Verification report: P1–P6", "2026-06-18", "2026-06-18", "yellow",
        "The first machine-checked audit. It sorts every claim into proved, a faithful gap, or conjecture, and records eight statements that were false as written.",
        [{"name": "The six gaps (each became a chapter)", "items": [
            item("P1", "Level-3 cubic stability (stability_core)", "open", later="Chapter F, closed 21 August."),
            item("P2", "Level-4 derivative recursion (derivative_recursion_bound)", "open", later="Chapter C, closed 28 July."),
            item("P3", "Resurgence", "open", later="Chapter D, closed 13 July (function level)."),
            item("P4", "Coordinate invariance", "open", later="Chapter E, closed 12 July."),
            item("P5", "Kneser existence, sharpened (exists_strictMono_sqrt_exp)", "open", later="Chapter B, closed 29 June."),
            item("P6", "Canonical uniqueness (canonical_halfExp_unique)", "open", later="Kneser's Abel chart, closed 2 October."),
        ]}, {"name": "Honesty ledger: false as written (8)", "items": [
            item("L1", "Level-2 differentiability from uniform contraction alone", "refuted", n="Needs A1; now proved via the implicit function theorem."),
            item("L2", "Level-4 Gevrey from A1 + A2", "refuted", n="Counterexample ½x + s; needs A3."),
            item("L3", "Stability hypothesis ∀s, C(s) ≤ 0", "refuted", n="Too weak; corrected to C(s) ≤ −ε."),
            item("L4", "Stable defined as the hypothesis; the proof was id", "refuted", n="A tautology."),
            item("L5", "H₁.₅ via a global real flow or Abel function", "refuted", n="Impossible (no-go theorem)."),
            item("L6", "Base-slope uniqueness: periodicity ⇒ constancy", "refuted", n="periodic_bounded_not_const."),
            item("L7", "The 'fix': variable-period joint analyticity ⇒ constancy", "refuted", n="variable_period_not_const."),
            item("L8", "'The exponential flow Φ is machine-verified'", "refuted", n="Contradicted the no-go."),
        ]}, {"name": "Proved substrate", "items": [
            item("S1", "Existence, uniqueness, Cᵏ dependence of the fixed-point family", "done"),
            item("S2", "Neumann-resolvent bridge; factorial-growth engine", "done"),
            item("S3", "H₁.₅ algebra: conjAdd, both boundary recoveries, exp = φ∘φ", "done"),
            item("S4", "No global real flow, no global real Abel function of exp", "done"),
        ]}], source="~/book/sources/ocac-drafts/OCAC_Verification_Report.tex", era="pre", short="Audit P1–P6")

# =====================================================================================  VOLUME I
SMAP = {"done": "done", "owed": "open", "partial": "partial", "refuted": "refuted", "superseded": "retired",
        "conditional": "partial", "design": "partial", "downstream": "partial"}


def reg_item(nid, label=None):
    n = BY[nid]
    st = SMAP[GG.state(n)]
    note = n.get("residual") or n.get("note") or ""
    return item(nid, label or cut(n.get("statement"), 220), st, d=n.get("date") or "", n=cut(note, 320),
                lean=cut(n.get("lean") if n.get("lean") not in (None, "None") else "", 140))


def idnum(i):
    m = re.match(r"G(\d+)([ab]?)$", i)
    return (int(m.group(1)), m.group(2)) if m else None


def in_ranges(i, spec):
    k = idnum(i)
    if not k: return False
    for part in spec.split(","):
        part = part.strip()
        if "–" in part:
            a, b = part.split("–")
            if idnum(a)[0] <= k[0] <= idnum(b)[0]: return True
        elif part == i: return True
    return False


SUB = [  # key, title, ranges (98-hypothesis-ledger.tex), verdict, source
    ("G-A", "G-A: the TK engine and the Riemann map", "G1–G12, G12a, G12b, G13–G15, G15a, G16, G260–G262, G264–G267",
     "Canonical uniqueness: Trappmann–Kouznetsov's criterion as a machine-checked engine. Closed 12 August.", "p6-canonical-uniqueness.tex"),
    ("G-B", "G-B: local Koenigs theory", "G37–G45", "The Koenigs coordinate χ for exp at L, built from scratch.", "kb-local-koenigs.tex"),
    ("G-C", "G-C: boundary welding", "G17–G23, G23a, G23b, G24–G35, G263",
     "The history of the welding routes, closed on 2 October by abelChartData_exp.", "p6b-kneser-abelchart.tex"),
    ("G-D", "G-D: Kneser's periodic-domain method", "G36", "Kneser's own route: the periodic union.", "kd-periodic-domain.tex"),
    ("G-E", "G-E: the global Koenigs chart", "G58, G68–G72, G74", "χ extended from a ball to all of ℍ, holomorphic, injective, Schröder throughout.", "ke-global-chart.tex"),
    ("G-F", "G-F: the geometry of Ω₀", "G46–G51", "What Kneser's fundamental-domain candidate actually looks like.", "kf-omega0-geometry.tex"),
    ("G-G", "G-G: disjointness and harmonic extent", "G55–G57, G67, G73, G75–G76, G87–G104, G117–G120, G146, G148, G178–G259",
     "Obligation (1)'s extent estimate, and the injectivity it once shared a bottleneck with.", "kg-disjointness-extent.tex"),
    ("G-H", "G-H: coverage", "G59–G66, G77–G86, G105–G116, G121–G145, G147, G149–G177",
     "The coverage criterion, its refutation, the reformulation, and the phased programme that led to the seam.", "kh-coverage.tex · kh2-coverage-phases.tex"),
    ("G-I", "G-I: assembling the Abel chart", "G52–G54", "Everything put into the one signature P6 needs.", "ki-instantiation.tex"),
]

used = set()
# lanes and the seam first, so their nodes are not repeated in G-G / G-H
lane_ch, seam_ids = [], set()
for lid, title, verdict, chain, side in GG.LANES:
    ids = [a for a, _ in chain] + [a for a, _ in side]
    groups = [{"name": "The chain, oldest first", "chain": True, "items": [reg_item(a, l.replace("`", "")) for a, l in chain]}]
    if side:
        groups.append({"name": "Side branch: what failed", "items": [reg_item(a, l.replace("`", "")) for a, l in side]})
    dates = sorted(str(BY[a]["date"]) for a in ids if BY[a].get("date"))
    lane_ch.append(dict(key=lid, title=title.replace("`", ""), verdict=verdict.replace("`", ""), groups=groups,
                        start=str(dates[0]), end=str(dates[-1]), ids=ids))
    used.update(ids)

seam_groups = []
for cid, title, verdict, cols, routes in GG.SEAM_COLS:
    its = [reg_item(cid, "Column statement: " + verdict.replace("`", ""))]
    for col in cols:
        for x in col:
            if x == "parallel": continue
            its.append(reg_item(x[0], x[1].replace("`", "")))
    for rid, text, st in routes:
        its.append(item(rid, re.sub(r"\*\*", "", text.replace("`", "")), "done" if st == "done" else "retired"))
    seam_groups.append({"name": title.replace("`", ""), "items": its})
    seam_ids.update([cid] + [x[0] for col in cols for x in col if x != "parallel"])
iid, ititle, ilist = GG.INTERFACE
seam_groups.append({"name": "S4: " + ititle, "items": [reg_item(iid, "The interface between the reduction and the seam")] +
                    [reg_item(a, l.replace("`", "")) for a, l in ilist]})
seam_ids.update([iid] + [a for a, _ in ilist])
seam_groups.append({"name": "Dead routes", "items": [
    (reg_item(a, why.replace("`", "")) if a else item("—", why.replace("`", "").replace("“", "'").replace("”", "'"), "retired"))
    for a, why in GG.SEAM_DEAD]})
seam_ids.update(a for a, _ in GG.SEAM_DEAD if a)
used.update(seam_ids)


def status_of(items):
    c = collections.Counter(i["s"] for i in items)
    live = sum(v for k, v in c.items() if k not in ("retired", "note", "dropped", "sec"))
    if not live: return "grey"
    good = c["done"] + c["hand"]
    if c["open"] == 0 and c["partial"] == 0 and c["num"] == 0: return "green"
    if c["open"] > good: return "red"
    return "yellow"


def by_status(items):
    order = [("done", "Proved / closed"), ("hand", "Proved by hand"), ("partial", "Partial"), ("num", "Numerics only"),
             ("open", "Open"), ("refuted", "Refuted / false"), ("retired", "Superseded"), ("dropped", "Dropped")]
    out = []
    for k, name in order:
        xs = [i for i in items if i["s"] == k]
        if xs: out.append({"name": name, "items": xs})
    return out


def span(ids):
    ds = sorted(str(BY[i]["date"]) for i in ids if BY[i].get("date"))
    return (ds[0], ds[-1]) if ds else ("", "")


V1 = []  # (start, chapter-dict)
for ch, title, verdict, src, key in [
        ("B", "B: a monotone square root of exp (P5)", "Existence: the height coordinate gives a monotone square root of exp. Closed 29 June.", "p5-kneser-existence.tex", "P5"),
        ("C", "C: the Gevrey engine (P2)", "The derivative-recursion majorant. Closed 28 July.", "p2-gevrey-engine.tex", "P2"),
        ("D", "D: resurgence (P3)", "Resurgence at function level. Closed 13 July; the formal series stays a conjecture.", "p3-resurgence.tex", "P3"),
        ("E", "E: coordinate invariance (P4)", "The normalised cubic constant does not depend on coordinates. Closed 12 July.", "p4-invariance.tex", "P4"),
        ("F", "F: cubic stability (P1)", "Frontier I: stability of the fixed-point family on Lᵖ. Closed 21 August (Hanner).", "p1-cubic-stability.tex", "P1"),
        ("A", "A: the master problem", "One Φ that exists and is Gevrey-controlled, resurgent, invariant, stable and canonical. Still a conjecture; its recorded refutation was over-read (27 August).", "00-master-problem.tex", "Master")]:
    ids = [n["id"] for n in REG if n["chapter"] == ch]
    its = [reg_item(i) for i in ids]
    s, e = span(ids)
    if not s: s, e = "2026-07-17", "2026-10-02"     # chapter A carries no node dates; its chapter file runs 17 Jul - 2 Oct
    V1.append(dict(key=key, title=title, verdict=verdict, start=s, end=e, status=status_of(its), groups=by_status(its),
                   source="~/book/strategy-tree/chapters/" + src + " · registry.yaml chapter " + ch, short=title.split(":")[0] + (" · " + key if key != "Master" else "")))

gnodes = [n["id"] for n in REG if n["chapter"] in ("G", "H")]
for key, title, ranges, verdict, src in SUB:
    ids = [i for i in gnodes if in_ranges(i, ranges) and i not in used]
    if key == "G-G": ids += [i for i in ("G89", "G90") if i not in ids]
    if not ids: continue
    its = [reg_item(i) for i in ids]
    s, e = span(ids)
    V1.append(dict(key=key, title=title, verdict=verdict, start=s, end=e, status=status_of(its), groups=by_status(its),
                   source="~/book/strategy-tree/chapters/" + src, short=key))
    used.update(ids)

for L in lane_ch:
    its = [i for g in L["groups"] for i in g["items"]]
    V1.append(dict(key=L["key"], title=L["title"], verdict=L["verdict"], start=L["start"], end=L["end"],
                   status=status_of([i for i in its if i["s"] != "refuted"]) if L["groups"][0]["items"][-1]["s"] == "done" else status_of(its),
                   groups=L["groups"], source="~/book/strategy-tree/progress.svg · gen-graph.py LANES", short=L["key"]))
s, e = span([i for i in seam_ids if i in BY])
V1.append(dict(key="seam", title="The seam", verdict="The boundary of the chart on the real line: Im Ψ → 0 at every real point, the puncture x = 1 included. A theorem on 2 October (G255–G259).",
               start="2026-09-18", end="2026-10-02", status="green", groups=seam_groups,
               source="~/book/strategy-tree/seam.svg · record/SEAM.md · gen-graph.py SEAM_COLS", short="Seam"))
for c in V1:
    chapter(c["key"], c["title"], c["start"], c["end"], c["status"], c["verdict"], c["groups"], c["source"], "v1", c["short"])

chapter("ocac2", "ocac_2 and the Reduction Theorem", "2026-09-18", "2026-09-20", "green",
        "The Lean formalisation of the Abel–Kneser construction moves to its own repository, with a paper beside it. Seven tasks become three problems.",
        [{"name": "Commits", "items": [
            item("RT", "The Reduction Theorem, and the gap that formalising it exposed", "done", d="2026-09-18"),
            item("Q", "K3–K6 renamed Q1–Q4; the parent repository's unique modules merged", "done", d="2026-09-19"),
            item("band", "The band is a boundary statement: Im Λ is harmonic, not assumed", "done", d="2026-09-19"),
            item("K2c", "K2 is four frontier certificates and nothing else", "done", d="2026-09-19"),
            item("ladder", "The ladder law: constancy is a theorem, only the integer is owed", "done", d="2026-09-19"),
            item("14th", "The 14th catch: a vacuous hypothesis that compiled", "refuted", d="2026-09-20",
                 n="Retroactive vacuity audit: the defect was one theorem, not a pattern."),
            item("P6", "P6 closed: Kneser's Abel chart for exp exists (ocac_2 0782b6d)", "done", d="2026-10-02"),
        ]}], source="git log ~/ocac_2 · ~/book", era="v1", short="ocac_2")

# =====================================================================================  PAPERS
PAPERS = [
    ("framework", "Framework", "Fractional Iteration and the Hyperoperation Hierarchy: a framework", "2026-09-21", "34 pp",
     "The frame: promotion = Abel linearisation, the three layers, the theorem catalogue, the transport calculus (merged from Speculative 16 Oct).",
     [("S1", "Selection Theorem (S1) existence", "partial", "exp: Lean. bˣ: Lean + Arb on [1.9, 4.75]; by hand on (η, b⋄]."),
      ("S2", "(S2) uniqueness, absolute", "hand", "exp and every bˣ by hand; unread."),
      ("S3", "(S3) characterisation: the end is the Denjoy–Wolff point", "hand", ""),
      ("S4", "(S4) sharpness: each failure outside the class is a theorem", "partial", ""),
      ("F1–F4", "Freeze criteria: Rem diamondstatus replaced, register reconciled, cross-refs, independent readings", "open", "")]),
    ("abel", "Abel", "The Orbit Space of a Map", "2026-09-29", "13 pp",
     "The object paper: Ω_f and its ends, charts as uniformisations, no equivariant real selection, the disc condition |ℓ − πi| ≤ π.",
     [("Th3.3", "Real data cannot select (Thm 3.3)", "done", ""), ("Co6.3", "A real end never satisfies (T2) and (T3) together", "done", ""),
      ("frz", "Frozen 22 October: now the book's orbit-space chapter", "done", "")]),
    ("halfexp", "Half-exp", "Iterative Square Roots of the Exponential Function", "2026-10-03", "10 pp",
     "The argument axis, short form: every continuous solution, smoothness, Kneser's half-iterate on one window, the complex plane.",
     [("C1", "Global convexity of the canonical half-iterate", "open", ""), ("C2", "Log-concavity of f′_{1/2}", "open", ""),
      ("C3", "Domain of the canonical rung", "done", "Answered 8 October: no invariant domain for any real solution (Thm 6.2)."),
      ("Ωv", "The domain of holomorphy along vertical lines (thm:domain)", "partial", "Accepted 16 October; positive half machine-checked.")]),
    ("hyperops", "Hyperoperations", "Hyperoperations of Real Rank", "2026-09-26", "23 pp",
     "The rank axis: the ladder e+x, ex, eˣ, tet, pent, its invariants, three obstruction theorems, the diagonal.",
     [("R1", "Coherence: a class closed under promotion with TK-type uniqueness", "partial", "Reduced 29 September."),
      ("R4", "A canonical continuous rank (semiflow on ranks ≥ 3)", "open", ""), ("R5", "The half-rank value H_{7/2}(2)", "partial", "Reduced; the bracket is open."),
      ("R6", "Continuity across the transitions", "open", ""), ("R7", "Complex rank", "open", "")]),
    ("bases", "Bases", "Fixed Points of Continuous Hyperoperation Hierarchies of Base a", "2026-09-29", "13 pp",
     "The parameter axis: the alternation theorem (iff a ≥ 2), the window a > b* = 1.6350…, the rank order, the cascade.",
     [("B1", "The rank order on [2, e)", "done", "Closed 29 September."), ("B2", "The cascade of critical bases", "partial", "Shape proved; values need a family."),
      ("B3", "Bases ≤ η, the parabolic base, a < 1", "done", ""), ("B4", "The a = 2 tower anomaly", "done", "Closed 27 September: numerology."),
      ("B6", "The bottleneck law ⁿtₙ = n", "hand", "Closed 26 October by hand; O(n⁻³) false.")]),
    ("uniqueness", "Uniqueness", "Uniqueness Criteria for Superfunctions", "2026-09-29", "14 pp",
     "Three principles and where they apply; the refutation atlas; the damping criterion; why Kneser's construction does not climb.",
     [("R2", "Is the P2 pentation the P1-type one?", "num", "Answered numerically: no (|c₁| = 9.44·10⁻⁶)."),
      ("R3", "Hyperbolicity at every even rank", "open", ""), ("R8", "Two regular iterations below η", "partial", "Weak form closed 1 November (Two ends)."),
      ("R9", "Is any half-iterate of exp resurgent?", "partial", ""), ("R10", "The strip bound in periodicity rigidity", "open", ""),
      ("R11", "Global uniqueness for the height matching field", "open", ""), ("R12", "The damping criterion at q₄", "open", "")]),
    ("linearisation", "Linearisation", "The Derivative of the Superfunction Operator", "2026-09-30", "13 pp",
     "The rank tangent ∂_z H_z, its ladder, weighted space, kernel and transition law.",
     [("T1", "The boundary layer at a transition", "open", ""), ("T2", "Admissible modes", "open", ""), ("T3", "The sharp transport constant", "open", ""),
      ("T4", "A scale of spaces for the whole tower", "open", ""), ("T5", "Non-autonomy", "open", ""), ("T6", "Transport determines the family up to one seed", "open", "")]),
]


def sections(folder):
    f = os.path.join(HOME, "papers", folder, folder + ".tex")
    if not os.path.exists(f): return []
    s = open(f).read()
    s = s.split("\\begin{document}", 1)[-1]
    out = []
    for m in re.finditer(r"\\section\*?\{((?:[^{}]|\{[^{}]*\})*)\}", s):
        t = m.group(1)
        t = re.sub(r"\\texorpdfstring\{[^{}]*\}\{([^{}]*)\}", r"\1", t)
        t = re.sub(r"\$([^$]*)\$", r"\1", t)
        t = re.sub(r"\\(emph|textit|textbf|mathrm|operatorname|mathbb|mathcal|code)\{([^{}]*)\}", r"\2", t)
        t = t.replace("\\diamond", "⋄").replace("\\eta", "η").replace("\\varphi", "φ").replace("\\ph", "φ").replace("~", " ")
        t = re.sub(r"\\[a-zA-Z]+", "", t).replace("{", "").replace("}", "")
        out.append(cut(t, 120))
    return out


for folder, short, title, start, pages, verdict, probs in PAPERS:
    secs = sections(folder)
    groups = [{"name": "Sections (" + pages + ")", "items": [item("§%d" % (k + 1), t, "sec") for k, t in enumerate(secs)]}]
    groups.append({"name": "Open problems and status (REGISTER)", "items": [item(a, b, c, n=d) for a, b, c, d in probs]})
    its = [i for g in groups[1:] for i in g["items"]]
    chapter("paper-" + folder, short + ": " + title, start, start, status_of(its), verdict, groups,
            "~/papers/" + folder + "/" + folder + ".tex", "paper", short)

# =====================================================================================  VOLUME II
att = collections.OrderedDict()
for f in sorted(glob.glob(os.path.join(T2, "chapters", "*.tex"))):
    s = open(f).read()
    for m in re.finditer(r"\\attempt(?!graph)", s):
        aid, _t, chips = GP.brace_args(s, m.end(), 3)
        names = re.findall(r"\\chip([a-z]+)", chips)
        att[aid] = GP.CHIP[names[-1]]
S2 = {"done": "done", "hand": "hand", "partial": "partial", "informal": "num", "owed": "open", "refuted": "refuted",
      "vacuous": "retired", "retired": "retired"}
V2SRC = {c: os.path.basename(f) for f in glob.glob(os.path.join(T2, "chapters", "*.tex"))
         for c in [os.path.basename(f)[0].upper()]}
chapter("II-A", "A: what P6 handed over", "2026-10-02", "2026-10-02", "green",
        "Kneser's Abel chart for exp, constructed with no hypothesis (G259). The input to everything in volume II.",
        [{"name": "Handed over", "items": [reg_item("G259"), reg_item("G260"), reg_item("G261"), reg_item("G262")]}],
        "~/book/strategy-tree2/chapters/a-handover.tex", "v2", "II·A")
for letter, title, verdict in GP.LANES:
    ids = [a for a in att if re.match(letter + r"\d", a)]
    its = []
    for a in ids:
        nx = GP.NEXT.get(a, "")
        its.append(item(a, GP.LABEL.get(a, a), S2[att[a]], d=GP.DATE_OVERRIDE.get(a, ""), n=("next: " + nx) if nx else ""))
    if letter == "D":
        for a, st in GP.D_ITEMS:
            nx = GP.NEXT.get(a, "")
            its.append(item(a, GP.LABEL.get(a, a), S2[st], n=("next: " + nx) if nx else ""))
    start = GP.DATE.get(letter, "")
    dates = [i.get("d") for i in its if i.get("d")]
    end = max(dates + [start]) if start else ""
    chapter("II-" + letter, title, start, end, status_of(its), verdict, by_status(its),
            "~/book/strategy-tree2/chapters/" + V2SRC.get(letter, ""), "v2", "II·" + letter)

# =====================================================================================  NOVEMBER papers + workspaces
chapter("ocac-base", "OcacBase: the base-b workspace", "2026-11-03", "2026-11-20", "green",
        "A new Lean workspace on top of ocac_2 for bˣ. X8aChart and X8aDiamond proved; S1 for bˣ on [1.9, 4.75] certified with Lean and Arb.",
        [{"name": "Milestones", "items": [
            item("1–3", "The shell, the library (57 certificate-free modules), Core restated", "done", d="2026-11-03"),
            item("X8a", "X8aChart and X8aDiamond proved", "done", d="2026-11-07"),
            item("S1a", "S1 for bˣ on [2.3, 4.5]", "done", d="2026-11-07"),
            item("S1b", "S1 extended to [4.5, 4.75] and [2.21, 2.3]", "done", d="2026-11-19"),
            item("S1c", "S1 extended to [1.9, 2.21]; instance kneserInput_base_19", "done", d="2026-11-20"),
            item("Cross", "Q1 by crossing (Cross.lean) removes Lemma T", "done", d="2026-11-19"),
            item("off", "Off the window: the split into Lemmas T, P, H", "partial", d="2026-11-19"),
        ]}], "~/ocac_base", "v2", "OcacBase")

for folder, short, title, start, status, verdict, items_ in [
    ("twoends", "Two ends", "Which Fractional Iterate?", "2026-11-01", "yellow",
     "R8: no C¹ root of bˣ at both ends, for every 1 < b < e^{1/e}; the gauge δ ↔ τ fixed to 12 digits at √2.",
     [("thm", "No-C¹-roots theorem for every b < e^{1/e}", "hand", "Proof checked 1 November."),
      ("gauge", "|δ₁| = |τ₁|·Λ^{1/2} via Li's real structure", "num", "12 digits at √2.")]),
    ("selection", "Selection report", "The Selection Theory of Fractional Iteration", "2026-11-03", "yellow",
     "History and verification levels: exp closed modulo F4; ∃! for bˣ at every base by hand; machine on [1.9, 4.75].",
     [("exp", "exp: closed modulo the independent readings (F4)", "hand", ""),
      ("bx", "bˣ: ∃! at every base by hand (thm:exist-glue + thm:farc)", "hand", "Unread."),
      ("mach", "bˣ by machine on [1.9, 4.75]", "done", "")]),
    ("gallery", "Gallery", "Figure gallery", "2026-11-06", "green", "24 curve and statistic figures with captions; |θ₁| ~ e^{−4π²/(ln μ − ln λ)} found there.", []),
    ("iterates", "Iterates", "Iterates of truncated exponentials", "2026-11-07", "green", "y = x + 1 form, k! blocks of 8, sums at x = 1.", []),
    ("fn", "F_n family", "From x+1 to eˣ", "2026-11-07", "green", "Complex-end half-iterates converge to Kneser; the real end and Böttcher do not (Trappmann 2011).", []),
    ("intuitive", "Intuitive", "The matrix slog (draft)", "2026-11-22", "yellow",
     "Matrix slog → Kneser, reduced to one bound; the layer law and the WKB form of the coefficients.",
     [("B", "The bound (B): numerically true with c = 0", "num", ""), ("RG", "The radial bound (RG)", "open", "The current target.")]),
]:
    secs = sections(folder)
    groups = []
    if secs: groups.append({"name": "Sections", "items": [item("§%d" % (k + 1), t, "sec") for k, t in enumerate(secs)]})
    if items_: groups.append({"name": "Status", "items": [item(a, b, c, n=d) for a, b, c, d in items_]})
    chapter("paper-" + folder, short + ": " + title, start, start, status, verdict, groups, "~/papers/" + folder, "paper", short)

# =====================================================================================  DECEMBER
chapter("next", "Next: the road to END", "2026-12-01", "2026-12-31", "red",
        "The programme ends when the Selection Theorem is proved, independently read, and the framework is frozen. This is what is left, in critical-path order.",
        [{"name": "Critical path", "chain": True, "items": [
            item("F4", "Independent readings of the hand proofs: second-pair, band-lemma, selection-dw", "open", n="Cheap; S2 and S3 are blocked on them."),
            item("S1-port", "S1 port for n ≠ 1 (seam modules)", "open"),
            item("S1-cert", "S1 certificates on compacts; Lemmas T and H", "open"),
            item("P", "Lemma P, or stop at D-END-1 (a)", "partial", n="The gate route (21–22 Nov) makes P unnecessary for bˣ."),
            item("F1–F3", "Freeze the framework: Rem diamondstatus → Selection Theorem; register; cross-references", "open"),
        ]}, {"name": "Open research", "items": [
            item("K≥3", "The K ≥ 3 test of the class theorem", "open"),
            item("RG", "Matrix slog: the radial bound (RG)", "open"),
            item("win", "⋄ along its own flow: the window 5.03–8.32", "open"),
            item("Mino", "Read Mino 2611.08944 (embedding branch indices ≈ BR)", "open"),
        ]}, {"name": "Housekeeping", "items": [
            item("D.3", "Merge ocac_2 branches; set a remote; archive ~/ocac", "open", n="Author's decision."),
            item("F4-lean", "Lean phase 2: the serial X1Emit rebuild", "open", n="Never in parallel (11 GB per module)."),
        ]}], "~/papers/plan/REGISTER.md (END) · strategy-tree2 z-next.tex", "next", "Next")

# =====================================================================================  WHERE IS IT NOW
# (chapter, card) -> (current state, chapter it lives in now or "", date, one line). Applied to every card that was
# partial / open / numerics when its chapter was written. The card keeps "was"; the destination gets an arrivals column.
NOW = {
    # pre-OCAC
    ("foundation", "β1"): ("done", "paper-linearisation", "2026-09-30", "The rank tangent ∂_z H_z is the object of the Linearisation paper."),
    ("foundation", "δ1"): ("done", "audit", "2026-06-18", "Superseded by the abstract fixed-point family, proved in Lean (existence, uniqueness, Cᵏ)."),
    ("foundation", "ε1"): ("dropped", "", "2026-06-16", "Never settled. The slab interpolation was left behind when the problem became the half-iterate of exp."),
    ("foundation", "ε2"): ("retired", "", "", "Superseded by the fixed-point operator T (η onward)."),
    ("foundation", "ζ2"): ("done", "audit", "2026-06-18", "Existence and uniqueness of the fixed-point family: machine-checked."),
    ("shift", "θ2"): ("retired", "dynamical", "2026-04-05", "Schauder replaced by the Banach contraction in the α-norm (λ)."),
    ("shift", "κ1"): ("retired", "dynamical", "2026-04-05", "Schauder replaced by the Banach contraction in the α-norm (λ)."),
    ("shift", "θ3"): ("dropped", "audit", "2026-06-18", "Last stated as the 'Continuum primes' conjecture; not carried into the register."),
    ("gyr", "G3"): ("refuted", "audit", "2026-06-18", "Its constancy step (Y1) is false as written; the Phragmén–Lindelöf replacement was not pursued."),
    ("gyr", "Y2"): ("open", "paper-hyperops", "2026-09-26", "Restated as the rank axis: register R4 (a canonical continuous rank) and R6 (continuity across transitions)."),
    ("gyr", "Y3"): ("done", "audit", "2026-06-18", "The Cᵏ bootstrap of the fixed-point family is proved in Lean."),
    ("gyr", "Y4"): ("dropped", "", "", "Not carried past June."),
    ("gyr", "Y5"): ("dropped", "audit", "2026-06-18", "Last stated as the 'Continuum primes' conjecture; not in the register."),
    ("gyr", "Y6"): ("dropped", "", "2026-06-16", "Never settled; the slab interpolation was left behind."),
    ("dynamical", "λ2"): ("refuted", "audit", "2026-06-18", "The constancy step is false as written (periodic_bounded_not_const)."),
    ("dynamical", "μ1"): ("retired", "audit", "2026-06-18", "The fixed-point family ∃! is proved; the global flow Φ is impossible (no-go theorem)."),
    ("dynamical", "μ2"): ("dropped", "audit", "2026-06-18", "Primes at non-integer z: a conjecture in June, not in the register."),
    ("dynamical", "ν2"): ("dropped", "", "", "Not carried past June."),
    ("dynamical", "ξ2"): ("done", "pi", "2026-05-18", "Gap A1 closed with the ‖·‖_{α,1} norm; C¹ regularity in ρ."),
    ("dynamical", "ξ3"): ("retired", "", "", "Superseded by the Lean audit's substrate."),
    ("dynamical", "ο3"): ("done", "P1", "2026-08-21", "Gap B1 and the D³T sign in Π; cubic stability machine-checked as P1 (Hanner)."),
    ("versionos", "π"): ("done", "pi", "2026-05-18", "Version Π written."),
    ("versionos", "σ"): ("done", "fifth", "2026-06-16", "Versions ρ σ τ written (Fifth Paper)."),
    ("variational", "H*"): ("dropped", "", "2026-05-20", "The variational line stops at its 20 May draft."),
    ("variational", "op"): ("dropped", "", "2026-05-20", "The variational line stops at its 20 May draft."),
    ("pi", "T3"): ("retired", "audit", "2026-06-18", "Superseded by the audit's proved substrate."),
    ("pi", "Y2"): ("open", "paper-hyperops", "2026-09-26", "Restated as the rank axis: register R4 and R6."),
    ("fifth", "σ1"): ("done", "paper-abel", "2026-09-29", "Became the orbit-space picture: charts as uniformisations (Abel paper)."),
    ("fifth", "σ2"): ("done", "II-G", "2026-10-09", "Selection is now the ⋄-chart: exists and is unique for exp (9 October)."),
    ("fifth", "σ3"): ("partial", "P3", "2026-07-13", "Gevrey engine closed (P2) and resurgence at function level (P3); the formal series is still open (E5)."),
    ("fifth", "EB"): ("done", "seam", "2026-10-02", "P6 closed: Kneser's Abel chart for exp exists (G259)."),
    ("fifth", "O2"): ("done", "P1", "2026-08-21", "Cubic stability closed as P1."),
    ("fifth", "O4"): ("dropped", "", "", "Not carried past June."),
    ("fifth", "Cm"): ("dropped", "audit", "2026-06-18", "Left as the 'higher Stokes constants' conjecture; not in the register."),
    ("audit", "P1"): ("done", "P1", "2026-08-21", "Closed: cubic stability on Lᵖ (Hanner)."),
    ("audit", "P2"): ("done", "P2", "2026-07-28", "Closed: the derivative-recursion majorant."),
    ("audit", "P3"): ("done", "P3", "2026-07-13", "Closed at function level."),
    ("audit", "P4"): ("done", "P4", "2026-07-12", "Closed."),
    ("audit", "P5"): ("done", "P5", "2026-06-29", "Closed: exists_strictMono_sqrt_exp."),
    ("audit", "P6"): ("done", "seam", "2026-10-02", "Closed: Kneser's Abel chart for exp (G259)."),
    # volume I
    ("P4", "E2"): ("done", "", "", "A definition, not an owed result."),
    ("G-C", "G20"): ("retired", "seam", "2026-10-02", "Bypassed: P6 closed by route S without the numerical solve."),
    ("G-F", "G51"): ("retired", "seam", "2026-10-02", "Bypassed: the chart was constructed (G259)."),
    ("G-H", "G111"): ("done", "II-E", "2026-10-05", "Coverage closed by route S (2 Oct); the real Abel flow E_t is G268."),
    ("G-G", "G226"): ("done", "K2", "2026-09-30", "The Band Theorem is machine-checked (G240); the evidence is no longer needed."),
    ("G-G", "G230"): ("done", "", "2026-09-20", "An audit with nothing owed."),
    ("Master", "A-GUC"): ("partial", "II-E", "2026-10-05", "Existence, invariance, stability proved; canonicity is the ⋄-chart; the Gevrey/resurgence conjuncts are E3/E5 (research)."),
    # papers
    ("paper-framework", "S1"): ("hand", "II-T", "2026-11-22", "By hand on all of (η, b⋄] by gluing (Lemma G, unread); Lean + Arb on [1.9, 4.75]."),
    # volume II
    ("II-I", "I5"): ("refuted", "II-T", "2026-11-21", "Withdrawn: the certificate stops at t ≤ 2, numerically at 2.2235 (T4, T6)."),
    ("II-J", "J2"): ("hand", "II-T", "2026-11-22", "Lean + Arb on [1.9, 4.75] (R); ∃! by hand at every b ≤ b⋄ (T13)."),
    ("II-K", "K12"): ("partial", "II-P", "2026-10-30", "Machine readings found no fatal error and repairs were made; a human reader is still owed (F4)."),
    ("II-L", "L8"): ("hand", "II-W", "2026-11-22", "Lemma G′: ∃!𝔄⋄[f_ε] for ε ≤ ε⋄ by hand (unread)."),
    ("II-L", "L9"): ("hand", "II-W", "2026-11-22", "Covered by Lemma G′: the segment is separated for every ε."),
    ("II-L", "L11"): ("open", "II-T", "2026-11-22", "Restated as the (Separated) Fundamental Arc Conjectures on 𝒦_DW (T10, T15)."),
    ("II-N", "N8"): ("hand", "II-P", "2026-10-30", "BR answered on 𝒦_DW (P3, hand); D-END-3 decided 3 Nov (keep the disc); off 𝒦_DW continues as P7."),
    ("II-Q", "Q9"): ("hand", "II-T", "2026-11-22", "∃! on all of (η, b⋄] by gluing, by hand; the machine route still needs seam modules for n ≠ 1 (R10)."),
    ("ocac-base", "off"): ("hand", "II-T", "2026-11-22", "Off the window by hand (Lemma G); Lemmas T and P are no longer needed for bˣ."),
    ("II-R", "R2"): ("hand", "II-T", "2026-11-21", "Lemma P from the gate (T1), by hand."),
    ("II-R", "R9"): ("retired", "II-T", "2026-11-22", "Not needed for the by-hand ∃! (Lemma G); it stays the machine route's gap."),
    ("II-R", "R10"): ("retired", "II-T", "2026-11-22", "Not needed for the by-hand ∃! (Lemma G); it stays the machine route's gap."),
    ("II-R", "R11"): ("hand", "II-T", "2026-11-21", "Lemma P from the gate (T1), by hand."),
    ("next", "P"): ("retired", "II-T", "2026-11-22", "No longer needed for bˣ: Lemma G gives S1 by gluing."),
}
KEYS = {c["key"]: c for c in CH}
arrivals = collections.defaultdict(list)
for c in CH:
    for g in c["groups"]:
        for it in g["items"]:
            k = (c["key"], it["id"])
            if k not in NOW: continue
            st, where, d, text = NOW[k]
            assert not where or where in KEYS, (k, where)
            it["was"] = it["s"]; it["s"] = st; it["now"] = text
            if where and where != c["key"]: it["where"] = where
            if d: it["nd"] = d
            if where and where != c["key"]:
                arrivals[where].append(dict(it, id=it["id"], src=c["key"], t=it["t"]))
missing = [k for k in NOW if not any(i["id"] == k[1] for g in KEYS[k[0]]["groups"] for i in g["items"])]
assert not missing, missing
for where, its in arrivals.items():
    KEYS[where]["groups"].append({"name": "Arrived here from earlier chapters", "arrivals": True,
                                  "note": "Cards that were stuck elsewhere and are settled, restated or bypassed here.", "items": its})
for c in CH:
    if c["key"] in ("genesis", "next"): continue
    own = [i for g in c["groups"] if not g.get("arrivals") for i in g["items"]]
    c["status"] = status_of(own)

# =====================================================================================  write
assert all(c["start"] for c in CH), [c["key"] for c in CH if not c["start"]]
CH.sort(key=lambda c: (c["start"], c["end"] or "9999"))
for c in CH:
    c["month"] = int(c["start"][5:7])
    c["counts"] = dict(collections.Counter(i["s"] for g in c["groups"] if not g.get("arrivals") for i in g["items"] if i["s"] != "sec"))
keys = [c["key"] for c in CH]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
out = os.path.join(HERE, "data.json")
js = json.dumps({"generated": "2026-11-24", "chapters": CH}, ensure_ascii=False, separators=(",", ":"))
open(out, "w").write(js)
print(len(CH), "chapters,", sum(sum(c["counts"].values()) for c in CH), "cards,", len(js) // 1024, "KB ->", out)
for c in CH:
    print(c["start"], c["status"][:3], c["key"], "|", c["short"], c["counts"])
