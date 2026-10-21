"""One-shot migration: the collection renamed to the series 'Fractional Iteration and Hyperoperations'.
2026-09-28.  Backup: ~/papers-backup-2026-09-28.tar.gz."""
import os, re, glob, shutil
ROOT = '/home/dashmir/papers'
FOLD = dict(composition='framework', abel='abel', construction='halfexp', rank='hyperops',
            base='bases', selection='uniqueness', transport='linearisation')
KEY = dict(compositionfm='framework', abel='abel', construction='halfexp', rank='hyperops',
           base='bases', selection='uniqueness', transport='linearisation')
SHORT = dict(Composition='Framework', Abel='Abel', Construction='Half-exp', Rank='Hyperoperations',
             Base='Bases', Selection='Uniqueness', Transport='Linearisation')
SERIES = 'Fractional Iteration and Hyperoperations'
TITLE = dict(
 framework=r"""\title{\bfseries Fractional Iteration and the Hyperoperation Hierarchy\\[2pt]
       \large\normalfont\itshape a framework\\[2pt]
       \normalsize Abel equation $\cdot$ superfunction operator $\cdot$ real rank $\cdot$ uniqueness}""",
 abel=r"""\title{\bfseries The Abel Equation for Real Maps without Fixed Points\\[2pt]
       \large\normalfont\itshape Abel functions, their torsor, and what a uniqueness criterion must supply}""",
 halfexp=r"""\title{\bfseries Iterative Square Roots of the Exponential Function\\[2pt]
       \large\normalfont\itshape the real solutions of $f \circ f = \exp$, in order of increasing hypothesis}""",
 hyperops=r"""\title{\bfseries Hyperoperations of Real Rank\\[2pt]
       \large\normalfont\itshape domains, real fixed points and obstructions along the hierarchy}""",
 bases=r"""\title{\bfseries Fixed Points of Continuous Hyperoperation Hierarchies of Base $a$\\[2pt]
       \large\normalfont\itshape the thresholds $a = 2$ and $a^{a^{a}} = 3$}""",
 uniqueness=r"""\title{\bfseries Uniqueness Criteria for Superfunctions\\[2pt]
       \large\normalfont\itshape regular iteration, Kneser--Trappmann--Kouznetsov, and pentation}""",
 linearisation=r"""\title{\bfseries The Derivative of the Superfunction Operator\\[2pt]
       \large\normalfont\itshape transport of the rank tangent along a hyperoperation hierarchy}""")
BIB = dict(
 framework=("Fractional iteration and the hyperoperation hierarchy: a framework", "Front matter of the series \\emph{%s}" % SERIES),
 abel=("The {A}bel equation for real maps without fixed points", "Part I of the series \\emph{%s}" % SERIES),
 halfexp=("Iterative square roots of the exponential function", "Part II of the series \\emph{%s}" % SERIES),
 hyperops=("Hyperoperations of real rank", "Part III of the series \\emph{%s}" % SERIES),
 bases=("Fixed points of continuous hyperoperation hierarchies of base $a$", "Part IV of the series \\emph{%s}" % SERIES),
 uniqueness=("Uniqueness criteria for superfunctions", "Part V of the series \\emph{%s}" % SERIES),
 linearisation=("The derivative of the superfunction operator", "Research paper of the series \\emph{%s}" % SERIES))

# 1. move folders and main files
for old, new in FOLD.items():
    if old != new and os.path.isdir(f"{ROOT}/{old}"):
        shutil.move(f"{ROOT}/{old}", f"{ROOT}/{new}")
    for ext in ('tex', 'pdf'):
        p = f"{ROOT}/{new}/{old}.{ext}"
        if os.path.exists(p) and old != new: os.rename(p, f"{ROOT}/{new}/{new}.{ext}")

cite_re = re.compile(r'(\\(?:no)?cite[tp]?\*?(?:\[[^\]]*\])*\{)([^}]*)(\})')
def fix_cites(s):
    return cite_re.sub(lambda m: m.group(1) + ",".join(KEY.get(k.strip(), k.strip()) for k in m.group(2).split(",")) + m.group(3), s)

# 2. tex sources
for new in FOLD.values():
    p = f"{ROOT}/{new}/{new}.tex"; s = open(p).read()
    s = re.sub(r"\\title\{.*?\}\s*\n(?=\\|\s*\n|%)", lambda m: TITLE[new] + "\n", s, count=1, flags=re.S) if new in TITLE else s
    s = s.replace(r"of \emph{Composition}~\cite{compositionfm}", r"of the series \emph{%s}~\cite{compositionfm}" % SERIES)
    s = fix_cites(s)
    for o, n in SHORT.items(): s = s.replace(r"\emph{%s}" % o, r"\emph{%s}" % n)
    s = s.replace(r"\emph{Framework}~\cite{framework}", r"\emph{Framework}~\cite{framework}")
    open(p, 'w').write(s)

# 3. refs.bib
b = open(f"{ROOT}/refs.bib").read()
for old, new in KEY.items():
    title, note = BIB[new]
    entry = "@misc{%s,\n  title = {%s},\n  year  = {2026},\n  note  = {%s; \\texttt{%s/%s.tex}},\n}" % (new, title, note, new, new)
    b = re.sub(r"@misc\{%s,.*?\n\}" % re.escape(old), lambda m: entry, b, count=1, flags=re.S)
open(f"{ROOT}/refs.bib", 'w').write(b)

# 4. build.sh
s = open(f"{ROOT}/build.sh").read()
s = s.replace("PAPERS=(abel construction rank base selection transport composition)",
              "PAPERS=(abel halfexp hyperops bases uniqueness linearisation framework)")
s = s.replace("./build.sh rank", "./build.sh hyperops")
open(f"{ROOT}/build.sh", 'w').write(s)

# 5. markdown (papers) and memory
MD = glob.glob(f"{ROOT}/*.md") + glob.glob(f"{ROOT}/plan/*.md") + glob.glob(f"{ROOT}/fundamental/*.md") \
     + glob.glob("/home/dashmir/.claude/projects/-home-dashmir-papers/memory/*.md")
ref_re = re.compile(r"\b(Composition|Construction|Rank|Base|Selection|Transport)(?= (§|Thm|Prop|App|Rem|Cor|Conj|Problem|Lemma|Lem|Def|Part|Fig)\b|’s|'s)")
for p in MD:
    s = open(p).read(); o = s
    for old, new in SHORT.items(): s = s.replace(f"*{old}*", f"*{new}*")
    s = ref_re.sub(lambda m: SHORT[m.group(1)], s)
    s = re.sub(r"(?<=`)(composition|construction|rank|base|selection|transport)(?=[/.`])", lambda m: FOLD[m.group(1)], s)
    s = re.sub(r"\b(composition|construction|rank|base|selection|transport)\.tex\b", lambda m: FOLD[m.group(1)] + ".tex", s)
    if s != o: open(p, 'w').write(s)
print("done")
