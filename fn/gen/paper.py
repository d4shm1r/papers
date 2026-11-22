"""paper.py -- write fn.tex (From x+1 to e^x) from the cache made by compute.py, checking every claim.

    python3 -I gen/paper.py        (build.sh runs it, then pdflatex three times)
"""
import json, math, os, sys
from fractions import Fraction
import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fnlib
from compute import CACHE, ODD_REAL, BOETT, KN_REF, KN_ONE, BRANCH, FIXED, REF_PARAMS

OUT = os.environ.get('FN_OUT', os.path.join(HERE, '..', 'fn.tex'))
DATE = '7 November 2026'
C = json.load(open(os.environ.get('FN_CACHE', CACHE)))
DRAFT = os.environ.get('FN_DRAFT') == '1'
mp.mp.dps = 40
KH = fnlib.KNESER_H
CHECKS = []


def check(cond, what):
    if DRAFT and not cond:
        print('DRAFT: failed check:', what)
        return
    assert cond, what
    CHECKS.append(what)


# =============================================================== formatting
def grp(s):
    """'0.4985632879' -> '0.498\\,563\\,287\\,9' (thin spaces every three decimals)."""
    if 'e' in s or 'E' in s:
        return s
    sign = ''
    if s[0] == '-':
        sign, s = '-', s[1:]
    if '.' not in s:
        return sign + s
    a, b = s.split('.')
    b = r'\,'.join(b[i:i + 3] for i in range(0, len(b), 3))
    return sign + a + '.' + b


def fixed(x, places):
    """x to a fixed number of decimals, exact rounding through mpmath."""
    x = mp.mpf(x)
    q = mp.nint(x * mp.mpf(10) ** places)
    s = str(int(q))
    neg = s.startswith('-')
    s = s.lstrip('-').rjust(places + 1, '0')
    out = s[:-places] + '.' + s[-places:] if places else s
    return ('-' if neg else '') + grp(out)


def sci(x, d=1):
    """1.2\\cdot10^{-5}."""
    x = float(x)
    if x == 0:
        return '0'
    e = int(math.floor(math.log10(abs(x))))
    m = x / 10 ** e
    if round(m, d) >= 10:
        m, e = m / 10, e + 1
    ms = f'{m:.{d}f}'
    if e == 0:
        return ms
    return ms + r'\cdot10^{' + str(e) + '}'


def cplx(re, im, places):
    sg = '+' if mp.mpf(im) >= 0 else '-'
    return fixed(re, places) + sg + fixed(abs(mp.mpf(im)), places) + r'\,i'


def tab(cols, head, rows, size=r'\small', stretch=1.2):
    return (r'\begin{center}{' + size + r'\renewcommand{\arraystretch}{' + str(stretch) + r'}\begin{tabular}{' + cols + '}'
            r'\toprule ' + head + r'\\\midrule' '\n' + '\n'.join(r + r'\\' for r in rows) + '\n'
            r'\bottomrule\end{tabular}}\end{center}' '\n')


def longtable(cols, ncols, head, rows, size=r'\small', stretch=1.15):
    return ('{' + size + r'\renewcommand{\arraystretch}{' + str(stretch) + '}\n'
            r'\begin{longtable}{' + cols + '}\n' r'\toprule' '\n' + head + r'\\\midrule' '\n' r'\endfirsthead' '\n'
            r'\multicolumn{' + str(ncols) + r'}{l}{\footnotesize\itshape continued}\\\toprule' '\n' + head + r'\\\midrule' '\n'
            r'\endhead' '\n' r'\bottomrule' '\n' r'\endlastfoot' '\n'
            + '\n'.join(r + r'\\' for r in rows) + '\n' r'\end{longtable}}' '\n')


def horner(n, var='x'):
    """1+x*(1+x/2*(1+x/3*(...))) for pgfplots."""
    if n == 0:
        return '1'
    s = '1'
    for k in range(n, 0, -1):
        s = f'1+{var}/{k}*({s})' if k > 1 else f'1+{var}*({s})'
    return s


# =============================================================== data from the cache
def kn(n, i=0):
    return C[f'kn:{n}:{i}']


def kn_h(n):
    return kn(n)['h']


def kn_spread(n):
    hs = [kn(n, i)['h'] for i in range(len(REF_PARAMS))]
    return max(hs) - min(hs)


def bo(n):
    return mp.mpf(C[f'boett:{n}']['h'])


def re_end(n):
    d = C[f'real:{n}']
    return {k: mp.mpf(d[k]) for k in ('p', 'd', 'lam', 'h')} | {'hcheck': d['hcheck']}


# =============================================================== exact facts
def exact_facts():
    x, z, w = sp.symbols('x z w')
    Fs = lambda n, v: sum(v ** k / sp.factorial(k) for k in range(n + 1))
    # F_2 conjugate to z^2 + 3/4 by x = 2z - 1
    check(sp.expand(Fs(2, 2 * z - 1) - (2 * (z ** 2 + sp.Rational(3, 4)) - 1)) == 0, 'F_2(2z-1) = 2(z^2+3/4)-1')
    check(sp.expand(Fs(2, x) - ((x + 1) ** 2 + 1) / 2) == 0, 'F_2 = ((x+1)^2+1)/2')
    fp2 = sp.solve(sp.Eq(Fs(2, x), x), x)
    check(set(fp2) == {sp.sqrt(2) * sp.I, -sp.sqrt(2) * sp.I}, 'fixed points of F_2 are +-i sqrt 2')
    check(sp.simplify(Fs(1, sp.sqrt(2) * sp.I) - (1 + sp.sqrt(2) * sp.I)) == 0, 'multiplier of F_2 at i sqrt2 is 1+i sqrt2')
    # inverse branch g(w) = -1 + sqrt(2w-1)
    check(sp.simplify(Fs(2, -1 + sp.sqrt(2 * w - 1)) - w) == 0, 'F_2(-1+sqrt(2w-1)) = w')
    # F_3: y = x+1, fixed points y^3 - 3y + 8 = 0
    y = sp.symbols('y')
    check(sp.expand(6 * (Fs(3, y - 1) - (y - 1)) - (y ** 3 - 3 * y + 8)) == 0, '6(F_3(x)-x) = y^3-3y+8, y = x+1')
    u = sp.cbrt(4 + sp.sqrt(15))
    yr = -(u + 1 / u)
    check(abs(sp.N(yr ** 3 - 3 * yr + 8, 60)) < 1e-50, 'Cardano root of y^3-3y+8')
    p3 = yr - 1
    lam3 = (yr ** 2 + 1) / 2
    check(abs(sp.N(lam3 - (u ** 2 + u ** -2 + 3) / 2, 50)) < 1e-45, 'lambda_3 = (u^2+u^-2+3)/2')
    a = sp.sqrt(lam3)
    b = (yr / 2) / (a * (1 + a))
    c = (sp.Rational(1, 6) - 2 * a * b ** 2) / (a * (1 + a ** 2))
    # verify the jet of g o g against F_3 at p_3 to third order numerically
    s = sp.symbols('s')
    gpoly = a * s + b * s ** 2 + c * s ** 3
    comp = sp.expand(a * gpoly + b * gpoly ** 2 + c * gpoly ** 3)
    Fjet = lam3 * s + (yr / 2) * s ** 2 + sp.Rational(1, 6) * s ** 3
    for k in (1, 2, 3):
        check(abs(sp.N(comp.coeff(s, k) - Fjet.coeff(s, k), 40)) < 1e-35, f'half-iterate jet at p_3, order {k}')
    R = re_end(3)
    check(abs(mp.mpf(str(sp.N(p3, 40))) - R['p']) < mp.mpf(10) ** -30, 'Cardano p_3 = computed p_3')
    return dict(p3=sp.N(p3, 30), lam3=sp.N(lam3, 30), a=sp.N(a, 25), b=sp.N(b, 25), c=sp.N(c, 25))


def shapes():
    """Real shape by parity, checked for n <= 40: even -> c_n, m_n; odd -> exactly one real fixed point."""
    rows = {}
    for n in range(2, 41):
        if n % 2 == 0:
            c = fnlib.bisect(lambda t: fnlib.F(n - 1, t), mp.mpf(-2 * n - 5), mp.mpf(0), 200)
            m = fnlib.F(n, c)
            check(abs(m - c ** n / mp.factorial(n)) < mp.mpf(10) ** -30, f'F_{n}(c_{n}) = c^n/n!')
            check(m > 0 and m > c, f'min of F_{n} is positive and above c_{n}')
            rows[n] = dict(c=c, m=m)
        else:
            if n > 21:
                continue
            co = [mp.mpf(1) / mp.factorial(k) for k in range(n + 1)]
            co[1] -= 1
            rts = mp.polyroots(co[::-1], maxsteps=2000, extraprec=40 * n + 400)
            real = [r for r in rts if abs(mp.im(r)) < mp.mpf(10) ** -20]
            check(len(real) == 1, f'F_{n} has exactly one real fixed point')
            if n >= 3:
                p = mp.re(real[0])
                check(fnlib.F(n - 1, p) > 1, f'lambda_{n} > 1')
                rows[n] = dict(p=p, lam=fnlib.F(n - 1, p))
    return rows


# =============================================================== preamble and front
PRE = r'''\documentclass[11pt,a4paper,fleqn]{article}
\usepackage[T1]{fontenc}\usepackage{lmodern}
\usepackage[a4paper,margin=2.2cm,top=2.7cm,bottom=2.5cm,headsep=0.9cm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage[table]{xcolor}
\usepackage{microtype,booktabs,longtable,array,enumitem}
\usepackage{pgfplots}\pgfplotsset{compat=1.18}\usepgfplotslibrary{groupplots}
\usepackage[most]{tcolorbox}
\usepackage{titlesec,fancyhdr,needspace}
\usepackage[colorlinks,linkcolor=accent!85!black,urlcolor=accent!85!black,citecolor=accent!85!black]{hyperref}
\definecolor{ink}{HTML}{1F2A44}\definecolor{accent}{HTML}{1F5FBF}\definecolor{warm}{HTML}{C76A00}\definecolor{quiet}{HTML}{5A6270}
\definecolor{cK}{HTML}{1F5FBF}\definecolor{cB}{HTML}{C76A00}\definecolor{cP}{HTML}{7B3FB5}\definecolor{ok}{HTML}{1E8A3A}
\newcommand{\lab}[1]{{\small\sffamily\color{quiet}[#1]}}\newcommand{\st}[1]{\lab{#1}\hspace{0.45em}\ignorespaces}
\newcommand{\PROVED}{\st{\color{ok}proved here}}
\newcommand{\CLASSICAL}{\st{classical}}
\newcommand{\NUM}{\st{\color{warm}numerical}}
\newcommand{\HEUR}{\st{\color{warm}heuristic + numerical}}
\setlength{\mathindent}{1.5em}\setlength{\headheight}{14pt}
\setlist{itemsep=3pt,topsep=4pt}
\setlength{\LTpre}{6pt}\setlength{\LTpost}{6pt}
\titleformat{\section}{\Large\bfseries\color{ink}}{\color{accent}\thesection}{0.7em}{}
\titleformat{\subsection}{\large\bfseries\color{ink}}{\color{accent}\thesubsection}{0.6em}{}
\titlespacing*{\section}{0pt}{18pt}{8pt}\titlespacing*{\subsection}{0pt}{14pt}{6pt}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{quiet}From $x+1$ to $e^x$}\fancyhead[R]{\small\color{quiet}\nouppercase{\leftmark}}
\fancyfoot[C]{\small\color{quiet}\thepage}\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\sectionmark}[1]{\markboth{\thesection\quad #1}{}}
\newtcolorbox{keybox}[1][]{enhanced,colback=accent!4,colframe=accent!50,boxrule=0.5pt,arc=2pt,left=8pt,right=8pt,top=5pt,bottom=5pt,
  fonttitle=\bfseries,coltitle=ink,colbacktitle=accent!12,#1}
\newtcolorbox{notebox}[1][]{enhanced,colback=warm!5,colframe=warm!55,boxrule=0.5pt,arc=2pt,left=8pt,right=8pt,top=5pt,bottom=5pt,
  fonttitle=\bfseries,coltitle=ink,colbacktitle=warm!14,#1}
\theoremstyle{plain}\newtheorem{theorem}{Theorem}\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}\newtheorem{conjecture}[theorem]{Conjecture}\newtheorem{observation}[theorem]{Observation}
\theoremstyle{remark}\newtheorem*{remark}{Remark}
\newcommand{\R}{\mathbb R}\newcommand{\Cx}{\mathbb C}\newcommand{\Hh}{\mathbb H}
\begin{document}
'''


def front(X):
    return r'''\thispagestyle{empty}
\begin{center}
{\color{accent}\rule{\linewidth}{0.8pt}}\\[16pt]
{\LARGE\bfseries\color{ink} From $x+1$ to $e^x$}\\[8pt]
{\Large\color{ink} Half-iterates of the truncated exponentials $F_n$}\\[12pt]
{\large $F_n(x) = \dfrac{x^0}{0!} + \dfrac{x^1}{1!} + \dots + \dfrac{x^n}{n!}$, \qquad $F_0 = 1,\ F_1 = 1+x,\ F_2 = 1 + x + \tfrac{x^2}{2},\ \dots,\ F_n \to e^x$}\\[12pt]
{\color{accent}\rule{\linewidth}{0.8pt}}\\[10pt]
{\large Dashmir Mejdi}\\[2pt]
{\color{quiet}''' + DATE + r'''}
\end{center}
\vspace{6pt}
\begin{keybox}[title={The goal, in one line}]
For every $n$, find the functions $g$ with $g(g(x)) = F_n(x)$, decide which one is the right one, and follow one number,
\[
  h_n = g(0) \quad\text{(the half-iterate of $F_n$ at $0$)},
\]
as $n\to\infty$. At the two ends the answers are known: $F_1(x) = x+1$ has $g(x) = x + \tfrac12$, so $h_1 = 0.5$, and for
$e^x$ Kneser's half-exponential gives $h_\infty = ''' + grp('0.4985632879') + r'''$ (the series' \emph{Half-exp} value). The question is
what happens in between, and which choice of $g$ carries $h_n$ from one end to the other.
\end{keybox}
\begin{keybox}[title={What comes out}]
\begin{enumerate}[leftmargin=*]
\item \textbf{The shape depends on parity.} For even $n$, $F_n$ has no real fixed point, like $e^x$. For odd $n\ge3$ it has
exactly one, $p_n<0$, and it repels (Theorem~\ref{thm:shape}).
\item \textbf{The fixed points of $F_n$ converge to those of $e^x$}, with error about $L^{n+1}/((n+1)!\,(L-1))$. Scaled by $n$,
all of them lie near three curves (Section~\ref{sec:fixed}).
\item \textbf{Odd $n$ has exactly one smooth flow.} The only $C^1$ half-iterates on $\R$ are $\sigma^{-1}(\pm\sqrt{\lambda}\,\sigma)$,
built from the real fixed point (Theorem~\ref{thm:odd}). For $F_3$ everything is in closed form, with $u = \sqrt[3]{4+\sqrt{15}}$.
\item \textbf{Only the complex fixed point survives the limit.} There are three ways to choose $g$: by the complex fixed
point $L_n$ (Kneser-type), by the real fixed point $p_n$, and by the point at infinity (B\"ottcher). The first gives
$h_n\to h_\infty$ very fast: $|h_n - h_\infty|\approx 10^{-3}/(n+1)!$, and $h_{12}$ already agrees to ''' + X['agree12'] + r''' digits.
The other two do not converge to $h_\infty$: the real end drifts down to $h_n\approx''' + X['pmin'] + r'''$, and B\"ottcher
oscillates with a growing swing, from $''' + X['bmin'] + r'''$ at $n = ''' + X['bmin_n'] + r'''$ to $''' + X['b1000'] + r'''$ at $n = 1000$.
This answers, numerically and in the negative, a question Trappmann asked in 2011 (Section~\ref{sec:bottcher}).
\item \textbf{In the series' language} the surviving choice is the end at the Denjoy--Wolff point of the inverse branch. For
$F_2$ this is exact, with $g(w) = -1+\sqrt{2w-1}$ and end $i\sqrt2$. For $n\ge3$ the branch fails only at two critical
values, which shrink to $0$, the value $e^x$ omits (Section~\ref{sec:kneser}).
\end{enumerate}
\end{keybox}
\begin{notebox}[title={How to read the labels}]
\lab{\color{ok}proved here}: a complete proof is given here. \lab{classical}: a known theorem, quoted. \lab{\color{warm}numerical}: computed and cross-checked, not proved.
\lab{\color{warm}heuristic + numerical}: a derivation that drops controlled terms, confirmed by the numbers. Every number in the paper is produced and
checked by one program (Appendix~\ref{app:how}); notation $F_n$ here is $f_{n+1}$ of the companion paper \emph{Iterates of
the Truncated Exponentials}.
\end{notebox}
\vspace{8pt}
\tableofcontents
\newpage
'''


# =============================================================== 1  the family
def sec_family(SH):
    curves = []
    shades = ['quiet!45', 'cK!30', 'cK!45', 'cK!62', 'cK!80', 'cK!100']
    for n in range(0, 6):
        curves.append(r'\addplot[' + shades[n] + r',thick,domain=-5.4:2.4,samples=200] {' + horner(n) + r'};'
                      + r'\addlegendentry{$F_' + str(n) + '$}')
    p3, p5 = float(SH[3]['p']), float(SH[5]['p'])
    fig = (r"""\begin{figure}[ht]\centering
\begin{tikzpicture}
\begin{axis}[width=0.9\linewidth,height=8.6cm,xmin=-5.4,xmax=2.6,ymin=-5.2,ymax=6,axis lines=middle,
  xlabel={$x$},tick label style={font=\scriptsize},grid=major,grid style={quiet!12},clip=true,
  legend style={font=\scriptsize,draw=quiet!40,fill=white,at={(0.98,0.03)},anchor=south east},legend cell align=left,legend columns=2]
""" + '\n'.join(curves) + r"""
\addplot[black,very thick,domain=-5.4:1.8,samples=160] {exp(x)};\addlegendentry{$e^x$}
\addplot[quiet,dashed,domain=-5.4:2.6] {x};\addlegendentry{$y = x$}
\addplot[only marks,mark=*,mark size=2pt,cP,forget plot] coordinates {(""" + f"{p3:.4f},{p3:.4f}) ({p5:.4f},{p5:.4f}" + r""")};
\node[font=\scriptsize,text=cP,anchor=west] at (axis cs:""" + f"{p3 + 0.12:.3f},{p3 - 0.1:.3f}" + r""") {$p_3$};
\node[font=\scriptsize,text=cP,anchor=west] at (axis cs:""" + f"{p5 + 0.12:.3f},{p5 - 0.1:.3f}" + r""") {$p_5$};
\end{axis}
\end{tikzpicture}
\caption{$F_0,\dots,F_5$ (light to dark blue) and $e^x$ (black). Even $n$: a valley above the diagonal $y = x$ (for $F_2$ at
$(-1,\tfrac12)$), no real fixed point. Odd $n\ge3$: increasing, crossing the diagonal once, at $p_n$ (purple dots).}\label{fig:family}
\end{figure}
""")
    even_rows, odd_rows = [], []
    for n in range(2, 13, 2):
        r = SH[n]
        even_rows.append(f'${n}$ & ${fixed(r["c"], 6)}$ & ${fixed(r["m"], 6)}$')
    for n in range(3, 14, 2):
        r = SH[n]
        dd = re_end(n)['d']
        odd_rows.append(f'${n}$ & ${fixed(r["p"], 6)}$ & ${fixed(dd, 6)}$ & ${fixed(r["lam"], 6)}$')
    t_even = tab('rrr', r'$n$ & $c_n$ (valley) & $m_n = F_n(c_n) = c_n^n/n!$', even_rows)
    t_odd = tab('rrrr', r'$n$ & $p_n$ (fixed point) & $d_n$ & $\lambda_n = F_n^{\prime}(p_n)$', odd_rows)
    return r'''\section{The family}\label{sec:family}

\begin{center}\renewcommand{\arraystretch}{1.35}
\begin{tabular}{lll}\toprule
$F_0(x) = 1$ & constant & every point goes to $1$ in one step\\
$F_1(x) = 1 + x$ & translation & the successor map $\mathfrak s$ of the series\\
$F_2(x) = 1 + x + \tfrac{x^2}{2} = \tfrac{(x+1)^2+1}{2}$ & a parabola & conjugate to $z^2 + \tfrac34$ (Section~\ref{sec:small})\\
$F_3(x) = 1 + x + \tfrac{x^2}{2} + \tfrac{x^3}{6}$ & cubic & one real fixed point, $p_3 = ''' + fixed(SH[3]['p'], 4) + r'''$\\
$\quad\vdots$ & & \\
$F_\infty(x) = e^x$ & & the exponential $\mathfrak E$ of the series\\\bottomrule
\end{tabular}\end{center}

\noindent Everything in this paper comes from five identities, each one line:
\begin{align}
  F_n' &= F_{n-1}, \qquad F_n(0) = 1, \qquad F_n - F_{n-1} = \frac{x^n}{n!}, \label{eq:basic}\\
  F_n'(q) &= q - \frac{q^n}{n!} \quad\text{at a fixed point } F_n(q) = q, \label{eq:mult}\\
  F_n(c) &= \frac{c^n}{n!} \quad\text{at a critical point } F_n'(c) = 0. \label{eq:critval}
\end{align}
(\ref{eq:mult}) and (\ref{eq:critval}) are (\ref{eq:basic}) read at the special point: $F_n'(q) = F_{n-1}(q) = F_n(q) - q^n/n!$.

\begin{theorem}[shape by parity]\label{thm:shape}\PROVED
\begin{enumerate}[label=(\alph*)]
\item If $n$ is even, $F_n$ is convex and positive, has exactly one critical point $c_n<0$ (the real zero of $F_{n-1}$), and
$F_n(x) > x$ for every real $x$. Its smallest value is $m_n = c_n^n/n! > 0$.
\item If $n\ge3$ is odd, $F_n$ is an increasing bijection of $\R$ with exactly one real fixed point $p_n$. It satisfies
$p_n < d_n < 0$, where $d_n$ is the negative solution of $F_{n-1}(d) = 1$, and $\lambda_n = F_n'(p_n) > 1$, so $p_n$ repels.
Points right of $p_n$ go to $+\infty$ and points left of it to $-\infty$.
\end{enumerate}
\end{theorem}
\begin{proof}
\emph{Step 1: $F_k>0$ for even $k$, and $F_k$ is increasing with one real zero for odd $k$.} By induction. $F_0 = 1$. If
$F_{k-1}>0$ ($k$ odd), then $F_k' = F_{k-1} > 0$, so $F_k$ increases from $-\infty$ to $+\infty$ and has one zero $c$, and
$c\ne0$ since $F_k(0)=1$. If $F_{k-1}$ has one zero $c$ ($k$ even), then $F_k$ decreases before $c$ and increases after,
and its minimum is $F_k(c) = c^k/k! > 0$ by (\ref{eq:critval}), $k$ being even.

(a) $F_n'' = F_{n-2} > 0$ gives convexity, and Step 1 gives the rest. For $x<0$, $F_n(x) > 0 > x$. For $x\ge0$, $F_n(x) \ge 1+x > x$.

(b) $F_n' = F_{n-1} > 0$ by Step 1. Put $\Delta(x) = F_n(x) - x$, so $\Delta' = F_{n-1} - 1$. The function $F_{n-1}$ is convex,
since $F_{n-1}'' = F_{n-3} > 0$. So $F_{n-1} = 1$ has at most two solutions. One is $x = 0$, crossed with slope
$F_{n-2}(0) = 1 > 0$. Since $F_{n-1}(x)\to+\infty$ as $x\to-\infty$, the other is some $d_n<0$. Hence $\Delta$ increases on
$(-\infty,d_n)$, decreases on $(d_n,0)$ and increases on $(0,\infty)$. Its local minimum is $\Delta(0) = 1 > 0$, so its
local maximum $\Delta(d_n)$ exceeds $1$. Since $\Delta(-\infty) = -\infty$, $\Delta$ has exactly one zero $p_n$, it lies in
$(-\infty,d_n)$, and there $\Delta' > 0$, that is $\lambda_n = F_{n-1}(p_n) > 1$. The sign of $\Delta$ on each side of $p_n$
gives the last sentence.
\end{proof}

''' + fig + r'''
\noindent The two tables give the numbers behind Theorem~\ref{thm:shape} (checked for odd $n\le21$: one real fixed
point, by computing all roots; for even $n\le40$: a positive valley above the diagonal).
\begin{center}
\begin{minipage}[t]{0.42\linewidth}\centering\textbf{even $n$}''' + t_even + r'''\end{minipage}\hfill
\begin{minipage}[t]{0.56\linewidth}\centering\textbf{odd $n$}''' + t_odd + r'''\end{minipage}
\end{center}

\begin{remark}
For even $n$ the real dynamics lives on $[c_n,\infty)$: $F_n$ maps it increasingly onto $[m_n,\infty)$ and every orbit
climbs to $+\infty$. That is exactly the situation of $e^x$ on $\R$ (with $c=-\infty$, $m = 0$). For odd $n$ the real line has
an end the exponential does not have: the repelling point $p_n$, which runs to $-\infty$ as $n$ grows (Section~\ref{sec:odd}).
\end{remark}
'''


# =============================================================== 2  fixed points
def szego_curves():
    """Coordinates of the three limit curves in the w-plane."""
    pts_s = []
    for i in range(0, 121):
        th = -math.pi / 2 + math.pi * i / 120
        lo, hi = 1e-9, 1.0
        f = lambda r: math.log(r) + 1 - r * math.cos(th)
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(mid) < 0:
                lo = mid
            else:
                hi = mid
        r = (lo + hi) / 2
        pts_s.append((r * math.cos(th), r * math.sin(th)))
    circ = [(math.cos(math.pi / 2 + math.pi * i / 60) / math.e, math.sin(math.pi / 2 + math.pi * i / 60) / math.e)
            for i in range(61)]
    co = lambda P: ' '.join(f'({a:.4f},{b:.4f})' for a, b in P)
    return co(pts_s), co(circ)


def sec_fixed(X):
    L = fnlib.exp_fixed_points(1)[0]
    rows = []
    for n in [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 40]:
        d = C[f'fixed:{n}']
        q = mp.mpc(mp.mpf(d['q'][0]), mp.mpf(d['q'][1]))
        lam = mp.mpc(mp.mpf(d['lam'][0]), mp.mpf(d['lam'][1]))
        check(d['lam_check'] < 1e-30, f'multiplier identity at L_{n}')
        if n >= 5:
            check(d['pred_vec'] < 0.25, f'first-order error formula for L_{n}')
        rows.append(f'${n}$ & ${cplx(mp.re(q), mp.im(q), 10)}$ & ${sci(d["err"])}$ & ${sci(d["pred"])}$ & '
                    f'${cplx(mp.re(lam), mp.im(lam), 6)}$')
    table = tab('rcccc', r'$n$ & $L_n$ & $|L_n - L|$ & $\bigl|R_n(L)/(L-1)\bigr|$ & multiplier $\lambda_n = L_n - L_n^n/n!$', rows,
                size=r'\footnotesize')
    S, Cc = szego_curves()
    panels = []
    Lk = fnlib.exp_fixed_points(60)
    Lk = Lk + [mp.conj(l) for l in Lk]
    gap_rows = []
    for n in [20, 40, 80, 160]:
        d = C[f'scaled:{n}']
        near, far = [], []
        for a, b in d['w']:
            p = mp.mpc(a * n, b * n)
            (near if min(abs(p - l) for l in Lk) < 0.01 else far).append((a, b))
        gap_rows.append(f'${n}$ & ${d["near"]}$ & ${n / (math.pi * math.e):.1f}$ & ${d["maxgap"]:.3f}$ & ${d["meangap"]:.3f}$')
        if n in (40, 160):
            co = lambda P: ' '.join(f'({x:.4f},{y:.4f})' for x, y in P)
            panels.append(r'''\nextgroupplot[title={$n = ''' + str(n) + r'''$}]
\addplot[quiet!70,thin] coordinates {''' + S + r'''};
\addplot[quiet!70,thin] coordinates {''' + Cc + r'''};
\addplot[quiet!70,thin] coordinates {(0,-0.3679) (0,0.3679)};
\addplot[only marks,mark=*,mark size=1.1pt,cB] coordinates {''' + co(far) + r'''};
\addplot[only marks,mark=square*,mark size=1.3pt,cK] coordinates {''' + co(near) + r'''};''')
    X['near80'] = C['scaled:160']['near']
    gl = [C[f'scaled:{n}']['meangap'] for n in (20, 40, 80, 160)]
    check(all(b < a for a, b in zip(gl, gl[1:])), 'mean gap decreases with n')
    fig = r'''\begin{figure}[ht]\centering
\begin{tikzpicture}
\begin{groupplot}[group style={group size=2 by 1,horizontal sep=1.2cm},width=0.47\linewidth,height=0.47\linewidth,
  axis equal image,xmin=-0.55,xmax=1.15,ymin=-0.95,ymax=0.95,tick label style={font=\scriptsize},
  xlabel={$\operatorname{Re} w$},ylabel={$\operatorname{Im} w$},label style={font=\scriptsize},title style={font=\small}]
''' + '\n'.join(panels) + r'''
\end{groupplot}
\end{tikzpicture}
\caption{All $n$ fixed points of $F_n$, divided by $n$ ($w = q/n$). Squares: within $10^{-2}$ of a fixed point $L_k$ of $e^x$.
Dots: the rest. Grey: the three limit curves of Observation~\ref{obs:three}, namely Szeg\H{o}'s arc $|we^{1-w}| = 1$ for
$\operatorname{Re} w\ge0$, the circle arc $|w| = 1/e$ for $\operatorname{Re} w\le0$, and the segment from $-i/e$ to $i/e$.}\label{fig:fixed}
\end{figure}
'''
    gaps = tab('rrrrr', r'$n$ & near some $L_k$ & $n/(\pi e)$ & largest gap & mean gap', gap_rows)
    return r'''\section{\texorpdfstring{Fixed points: from $\pm i\sqrt2$ to $L$}{Fixed points: from ±i√2 to L}}\label{sec:fixed}

The exponential has no real fixed point, but infinitely many complex ones, $L_k = -W_k(-1)$; the principal one is
$L = L_0 = ''' + cplx(mp.re(L), mp.im(L), 10) + r'''$. Its multiplier is $e^L = L$. The polynomial $F_n$ has $n$
fixed points. Here is where they are.

\begin{proposition}\label{prop:fixed}
\begin{enumerate}[label=(\alph*)]
\item \PROVED The fixed points of $F_2$ are $\pm i\sqrt2$, with multipliers $1\pm i\sqrt2$ (modulus $\sqrt3$).
\item \CLASSICAL For every $k$, $F_n$ has a fixed point $L_{n,k}\to L_k$, and its multiplier tends to $L_k$. (Hurwitz's
theorem: $F_n(z) - z \to e^z - z$ uniformly on compact sets.)
\item \HEUR With the tail $R_n(z) = \sum_{j>n} z^j/j!$,
\[
  L_{n,k} - L_k \approx \frac{R_n(L_k)}{L_k - 1} \approx \frac{L_k^{\,n+1}}{(n+1)!\,(L_k-1)} .
\]
\end{enumerate}
\end{proposition}
\begin{proof}[Proof of (a) and derivation of (c)]
(a) $F_2(x) = x$ means $1 + x^2/2 = 0$, and $F_2'(x) = 1 + x$. (c) $F_n = e^z - R_n$. Put $q = L_k + \varepsilon$ in
$F_n(q) = q$ and keep first order: $L_k + L_k\varepsilon - R_n(L_k) = L_k + \varepsilon$, so $\varepsilon(L_k - 1) = R_n(L_k)$.
The table checks this against the true fixed point (the two columns agree to the digits shown from $n = 5$ on).
\end{proof}
''' + table + r'''
So $F_2$'s pair $\pm i\sqrt2$ already sits near $L,\bar L$, and from then on the error falls like $1/(n+1)!$.

\begin{observation}[where all $n$ fixed points go]\label{obs:three}\HEUR
Write a fixed point as $q = nw$. On the scale $e^{n(\cdot)}$, the three parts of $F_n(nw) - nw$ have sizes
$|e^{nw}| = e^{n\operatorname{Re} w}$, $\bigl|\tfrac{(nw)^{n+1}}{(n+1)!}\bigr| \approx e^{n\log|ew|}$ (the first missing term) and
$|nw| = e^{o(n)}$. A zero needs the two largest to balance. That gives three curves, meeting at $\pm i/e$:
\begin{enumerate}[label=(\roman*)]
\item $\operatorname{Re} w = \log|ew| \ge 0$: the right half of \emph{Szeg\H{o}'s curve} $|we^{1-w}| = 1$, where the zeros of
$F_n(nw)$ lie (Szeg\H{o}, 1924);
\item $\log|ew| = 0 \ge \operatorname{Re} w$: the left half of the circle $|w| = 1/e$;
\item $\operatorname{Re} w = 0 \ge \log|ew|$: the segment $|{\operatorname{Im} w}|\le 1/e$. Here $e^{nw} = nw$, so these are the
fixed points $L_k$ of $e^x$ themselves, about $n/(\pi e)$ of them.
\end{enumerate}
\end{observation}
''' + fig + gaps + r'''
\noindent The ``gap'' is the distance of $w$ from balance (the difference of the two largest exponents). It shrinks
roughly like $(\log n)/n$, so the convergence is slow but steady. The fixed points of $e^x$ that $F_n$ already knows lie on the
imaginary segment, and the segment grows with $n$: $F_{160}$ has ''' + str(X['near80']) + r''' of them to within $10^{-3}$.
'''


# =============================================================== 3  F_0, F_1, F_2
def sec_small(X):
    return r'''\needspace{14\baselineskip}\section{The first three members, exactly}\label{sec:small}

\subsection{\texorpdfstring{$F_0 = 1$}{F0 = 1}: no smooth way in}
\begin{proposition}\PROVED\label{prop:F0}
The only real-analytic $g$ with $g(g(x)) = 1$ for all $x$ is $g = 1$. There is no real-analytic flow $(g_t)$ with $g_0 = \mathrm{id}$
and $g_1 = F_0$. There is a continuous one:
\[
  g_t(x) = 1 + \operatorname{artanh}\bigl(\operatorname{sgn}(u)\max(|u| - t,\,0)\bigr), \qquad u = \tanh(x - 1).
\]
\end{proposition}
\begin{proof}
If $g$ is analytic and not constant, its image contains an interval on which $g = 1$, so $g\equiv1$, a contradiction. Hence
$g = $ const $= c$ with $c = g(c) = 1$. For a flow, $g_{1/2}$ is analytic with $g_{1/2}\circ g_{1/2} = F_0$, so $g_{1/2} = 1$;
then $g_{1/4} = 1$, and so on, so $g_{2^{-k}} = 1$ for all $k$, which contradicts $g_t\to\mathrm{id}$. The formula: in the
coordinate $u\in(-1,1)$ the flow moves $u$ toward $0$ at unit speed and stops there, so $g_s\circ g_t = g_{s+t}$, and at
$t = 1$ every $u$ has reached $0$, that is, $x = 1$.
\end{proof}

\subsection{\texorpdfstring{$F_1 = x+1$}{F1 = x+1}: the model}
Here $g(x) = x + \tfrac12$ and the flow is $x + t$; the Abel function is $\alpha(x) = x$. It is not the only half-iterate. Any
$g$ with $g\circ g = F_1$ commutes with $F_1$ (as $g\circ F_1 = g\circ g\circ g = F_1\circ g$), so $g(x) - x$ has period $1$.
For instance, $\alpha(x) = x + \varepsilon\sin 2\pi x$ with small $\varepsilon$ gives a different analytic one,
$\alpha^{-1}(\alpha(x) + \tfrac12)$. \PROVED \emph{$x + \tfrac12$ is the only half-iterate with $g(x) - x$ convergent as $x\to\infty$},
since a periodic function with a limit is constant. This freedom, ``one periodic function'', is the series' torsor
(\emph{Abel}, Thm~3.1), and the whole selection problem lives in it.

Heuristically, as $n$ goes from $1$ to $2$ the fixed point of $x+1$, which sits at infinity (parabolic), splits. A pair $\pm i\sqrt2$
comes in from infinity, and infinity itself becomes superattracting. These are the two kinds of end that compete from
now on.

\subsection{\texorpdfstring{$F_2$}{F2}: a quadratic in disguise}
\begin{proposition}\PROVED\label{prop:F2}
\begin{enumerate}[label=(\alph*)]
\item $F_2(2z - 1) = 2Q(z) - 1$ with $Q(z) = z^2 + \tfrac34$. Since $\tfrac34 > \tfrac14$, the parameter lies outside the
Mandelbrot set; the Julia set is a Cantor set and every real orbit escapes~\lab{classical}.
\item The branch $g(w) = -1 + \sqrt{2w - 1}$ (principal root) satisfies $F_2\circ g = \mathrm{id}$, maps the upper half-plane
$\Hh$ into itself, and agrees with the real inverse on $(\tfrac12,\infty)$.
\item $g$ fixes $i\sqrt2$ with $|g'(i\sqrt2)| = 1/\sqrt3 < 1$. So $i\sqrt2$ is the Denjoy--Wolff point of $g$: every backward
orbit $g^{k}(w)$, $w\in\Hh$, converges to it.
\end{enumerate}
\end{proposition}
\begin{proof}
(a) $F_2(2z-1) = \tfrac{(2z)^2 + 1}{2} = 2z^2 + \tfrac12$. (b) For $w\in\Hh$, $2w - 1\in\Hh$, and the principal root of a point of
$\Hh$ lies in the open first quadrant, so $g(w)$ has positive imaginary part; $F_2(g(w)) = \tfrac{(2w-1) + 1}{2} = w$.
(c) $g'(w) = 1/F_2'(g(w)) = 1/(1 + g(w))$, and $1 + i\sqrt2$ has modulus $\sqrt3$. A holomorphic self-map of $\Hh$ with an
attracting fixed point has it as Denjoy--Wolff point.
\end{proof}
So $F_2$ (on $[-1,\infty)$) has exactly the structure the series' selection theorem is built on (the class
$\mathcal K_{DW}$ of \texttt{selection-dw.pdf}): an inverse branch $\Hh\to\Hh$ with an interior Denjoy--Wolff point. Strictly, $F_2$ is not in that
class, since it is not monotone on all of $\R$; on $[-1,\infty)$ it behaves as if it were. The rule then says: take the Abel
chart whose end is $i\sqrt2$. Computed in Section~\ref{sec:kneser}, it gives
\begin{align*}
  h_2 = F_2^{\circ1/2}(0) &= ''' + grp(f"{kn_h(2):.12f}") + r''' && \text{(complex end, Kneser-type)},\\
  h_2 &= ''' + grp(mp.nstr(bo(2), 12)) + r''' && \text{(end at $\infty$, B\"ottcher, Section~\ref{sec:bottcher})}.
\end{align*}
The two answers differ by $''' + sci(abs(bo(2) - kn_h(2))) + r'''$: small, but far above the numerical error
(below $10^{-13}$). Already at $n = 2$, the end you choose matters.
'''


# =============================================================== 4  odd n
def sec_odd(EX, SH, X):
    rows = []
    for n in ODD_REAL:
        R = re_end(n)
        check(R['hcheck'] < 1e-14, f'real-end h_{n} stable under +10 digits')
        check(R['lam'] > n, f'lambda_{n} > n')
        beta = -R['p'] / n
        pred = (mp.factorial(n + 1) * (1 + beta)) ** (mp.mpf(1) / n)
        if n >= 21:
            check(abs(pred + R['p']) / abs(R['p']) < 2e-3, f'|p_{n}| ~ ((n+1)!(1+beta))^(1/n)')
        kh = f'${grp(f"{kn_h(n):.10f}")}$' if f'kn:{n}:0' in C else ''
        if n in (3, 5, 7, 9, 11):
            check(abs(R['h'] - kn_h(n)) > 0.02, f'odd n={n}: real end and complex end differ')
        if n <= 59 and (n <= 21 or n % 6 == 5) or n > 59:
            rows.append(f'${n}$ & ${fixed(R["p"], 6)}$ & ${fixed(-R["p"] / n, 4)}$ & ${fixed(R["lam"], 6)}$ & '
                        f'${fixed(R["lam"] - n, 4)}$ & ${fixed(R["h"], 8)}$ & {kh}')
    lam_minus = [re_end(n)['lam'] - n for n in ODD_REAL]
    check(all(b > a for a, b in zip(lam_minus, lam_minus[1:])), 'lambda_n - n increasing in n')
    check(lam_minus[-1] < math.e / (math.e + 1), 'lambda_n - n below e/(e+1)')
    hs = [(n, re_end(n)['h']) for n in ODD_REAL]
    nmin, hmin = min(hs, key=lambda t: t[1])
    X['pmin'] = fixed(hmin, 3)
    X['pmin_n'] = str(nmin)
    table = tab('rrrrrrr', r'$n$ & $p_n$ & $|p_n|/n$ & $\lambda_n$ & $\lambda_n - n$ & $h_n$, real end & $h_n$, complex end', rows,
                size=r'\footnotesize')
    return r'''\section{\texorpdfstring{Odd $n$}{Odd n}: the real end decides smoothness}\label{sec:odd}

For odd $n\ge3$, $F_n$ is an analytic increasing bijection of $\R$ with one repelling fixed point $p_n$
(Theorem~\ref{thm:shape}). Its \emph{Koenigs function} is
\[
  \sigma(x) = \lim_{k\to\infty} \lambda_n^{\,k}\,\bigl(F_n^{-k}(x) - p_n\bigr), \qquad \sigma(F_n(x)) = \lambda_n\,\sigma(x),\quad \sigma(p_n) = 0,\ \sigma'(p_n) = 1 .
\]
It is real-analytic and increasing on all of $\R$ (every backward orbit converges to $p_n$), and it maps $\R$ onto $\R$. Its
inverse extends to an entire function $\Psi$ with $\Psi(\lambda_n w) = F_n(\Psi(w))$ (Poincar\'e).

\begin{theorem}[odd $n$]\label{thm:odd}\PROVED
Let $n\ge3$ be odd. The $C^1$ functions $g\colon\R\to\R$ with $g\circ g = F_n$ are exactly
\[
  g_+ = \sigma^{-1}\bigl(\sqrt{\lambda_n}\,\sigma\bigr) \quad(\text{increasing}) \qquad\text{and}\qquad g_- = \sigma^{-1}\bigl(-\sqrt{\lambda_n}\,\sigma\bigr) \quad(\text{decreasing}),
\]
and both are real-analytic. $F_n$ lies in exactly one $C^1$ flow, $F_n^{\circ t} = \sigma^{-1}(\lambda_n^{\,t}\sigma)$. More
generally, the $C^1$ roots of order $N$ are $\sigma^{-1}(\omega\sigma)$ with $\omega$ real and $\omega^N = \lambda_n$.
\end{theorem}
\begin{proof}
Let $g$ be $C^1$ with $g\circ g = F = F_n$. Then $g\circ F = F\circ g$, so $F(g(p)) = g(F(p)) = g(p)$: the point $g(p)$ is fixed by
$F$, hence $g(p) = p$, and $g'(p)^2 = \lambda$, so $g'(p) = \pm\sqrt\lambda$. Put $\eta = \sigma\circ g\circ\sigma^{-1}$, a $C^1$
map of $\R$ with $\eta(0) = 0$ and $\eta'(0) = g'(p)$. It satisfies $\eta(\lambda u) = \sigma g F\sigma^{-1}(u) = \sigma F g\sigma^{-1}(u) =
\lambda\eta(u)$, hence $\eta(u) = \lambda^k\eta(\lambda^{-k}u)$ for all $k$. As $k\to\infty$, $\lambda^{-k}u\to0$ and
$\eta(\lambda^{-k}u) = \eta'(0)\lambda^{-k}u + o(\lambda^{-k})$, so $\eta(u) = \eta'(0)\,u$. That is, $g = \sigma^{-1}(\pm\sqrt\lambda\,\sigma)$.
Conversely both maps square to $\sigma^{-1}(\lambda\sigma) = F$. The order-$N$ statement is the same computation: a $C^1$ root $g$ of order $N$ commutes with $F$, fixes $p$, and has
$\eta'(0)^N = \lambda$. For a flow $(F^{\circ t})$ with every $F^{\circ t}$ of class $C^1$ and $t\mapsto F^{\circ t}(x)$ continuous, each
$F^{\circ t}$ is increasing (a homeomorphism joined to the identity), so $F^{\circ 1/N} = \sigma^{-1}(\lambda^{1/N}\sigma)$, hence
$F^{\circ m/N} = \sigma^{-1}(\lambda^{m/N}\sigma)$, and continuity in $t$ gives $F^{\circ t} = \sigma^{-1}(\lambda^{t}\sigma)$.
\end{proof}
This is the mechanism the series calls \emph{monodromy at a real fixed point} (\texttt{plan/SELECTION.md}, P2): the
periodic freedom $\theta$ of Section~\ref{sec:small} becomes $\chi^{2\pi i k/\log\lambda}$ near $p_n$, which is not even $C^1$ unless $k = 0$.
Unlike for $e^x$, here real smoothness alone selects.

\subsection{\texorpdfstring{$F_3$}{F3} in closed form}
In the coordinate $y = x + 1$ of the companion paper, $6\,(F_3(x) - x) = y^3 - 3y + 8$. Cardano's formula, with
$(4+\sqrt{15})(4-\sqrt{15}) = 1$, gives
\[
  p_3 = -1 - \Bigl(u + \frac1u\Bigr), \quad u = \sqrt[3]{4 + \sqrt{15}}, \qquad
  \lambda_3 = \frac{u^2 + u^{-2} + 3}{2} = ''' + grp(mp.nstr(mp.mpf(str(EX['lam3'])), 16)) + r''',
\]
$p_3 = ''' + grp(mp.nstr(mp.mpf(str(EX['p3'])), 16)) + r'''$. The smooth half-iterate starts, with $s = x - p_3$,
\[
  g_+(x) = p_3 + a\,s + b\,s^2 + c\,s^3 + \cdots,\qquad a = \sqrt{\lambda_3},\quad b = \frac{1 + p_3}{2a(1+a)},\quad c = \frac{\tfrac16 - 2ab^2}{a(1 + a^2)},
\]
$a = ''' + grp(mp.nstr(mp.mpf(str(EX['a'])), 13)) + r'''$, $b = ''' + grp(mp.nstr(mp.mpf(str(EX['b'])), 13)) + r'''$,
$c = ''' + grp(mp.nstr(mp.mpf(str(EX['c'])), 13)) + r'''$. These come from matching $g(g(x))$ with
$F_3(p_3 + s) = p_3 + \lambda_3 s + \tfrac{1+p_3}{2}s^2 + \tfrac16 s^3$, and the program checks the match to third order.
Far from $p_3$ the series is replaced by $g_+ = \Psi(\sqrt{\lambda_3}\,\Psi^{-1})$; at $x = 0$ it gives
$h_3 = ''' + fixed(re_end(3)['h'], 10) + r'''$.

\subsection{\texorpdfstring{All odd $n$}{All odd n}}
''' + table + r'''
\noindent Two things stand out.

\begin{observation}[the real end runs away]\label{obs:pn}\HEUR
$|p_n| \approx \bigl((n+1)!\,(1+\beta_n)\bigr)^{1/n}$ with $\beta_n = |p_n|/n\to 1/e$ (to $0.2\%$ from $n = 21$ on), and
\[
  \lambda_n - n \;\longrightarrow\; \frac{e}{e+1} = ''' + grp(mp.nstr(mp.e / (mp.e + 1), 10)) + r''' .
\]
\end{observation}
\noindent\emph{Derivation.} At $x = p$, $e^p$ is negligible, so $F_n(p) = p$ reads $-R_n(p) = p$ with
$R_n(p) = \frac{p^{n+1}}{(n+1)!}S$ and $S = \sum_{j\ge0}\frac{p^j}{(n+2)\cdots(n+1+j)}$. For $p = -\beta n$ this gives
$S = \frac1{1+\beta} + \frac{\delta}{n} + \dots$ with $\delta = -\sum_j(-\beta)^j\frac{j(j+3)}2$. Then (\ref{eq:mult}) gives
$\lambda = p + (n+1)/S = n + (1+\beta) - (1+\beta)^2\delta + O(1/n)$, and summing the series turns this into
$1/(1+\beta)$, which is $e/(e+1)$ at $\beta = 1/e$. The table approaches this limit slowly, because
$\beta_n - 1/e$ falls only like $(\log n)/n$; the values $n + 1/(1+\beta_n)$ match $\lambda_n$ to $O(1/n)$.

\begin{observation}[the smooth answer does not go to $e^x$]\label{obs:hp}\NUM
The $C^1$ half-iterate at $0$ falls from $h_3 = ''' + fixed(re_end(3)['h'], 4) + r'''$ to a minimum of about
$''' + X['pmin'] + r'''$ near $n = ''' + X['pmin_n'] + r'''$ and then climbs slowly ($''' + fixed(re_end(119)['h'], 3) + r'''$ at $n = 119$).
It stays far from $h_\infty = ''' + grp('0.4986') + r'''$. Meanwhile the complex end (last column, Section~\ref{sec:kneser}) gives
$''' + grp('0.4986') + r'''$ from $n = 5$ on.
\end{observation}
So for odd $n$ there are two good answers, and they disagree. The \emph{real end} gives the only $C^1$ flow on $\R$. The
\emph{complex end} gives a flow that is real-analytic on $(p_n,\infty)$ but, by Theorem~\ref{thm:odd}, cannot be $C^1$ at $p_n$:
its derivative oscillates there. Only the second one follows $e^x$.
'''


# =============================================================== 5  complex end
def sec_kneser(X):
    HN = mp.mpf(kn_h(20))                       # the solver's own limit (F_20 - exp ~ 1/21!)
    rows = []
    facs = []
    allns = KN_REF + KN_ONE
    for n in allns:
        k = kn(n)
        check(k['res'] < 1e-12 and k['fe'] < 1e-12, f'Kneser-type n={n}: residual and FE off the data lines')
        check(k['imag'] == 0.0, f'Kneser-type n={n}: real on R')
        check(k['top'] < 1e-7, f'Kneser-type n={n}: S -> L_n high up')
        sp_ = kn_spread(n) if n in KN_REF else None
        if sp_ is not None:
            check(sp_ < 2e-11, f'Kneser-type n={n}: four discretisations agree')
        diff = mp.mpf(k['h']) - HN
        fac = diff * mp.factorial(n + 1)
        if abs(diff) > 5e-13:
            facs.append((n, abs(float(fac)) * 1e3))
        rows.append(f'${n}$ & ${grp(f"{k["h"]:.12f}")}$ & ' + (f'${sci(max(sp_, 1e-14))}$' if sp_ is not None else '--')
                    + f' & ${sci(diff) if abs(diff) > 5e-13 else r"<5\cdot10^{-13}"}$ & '
                    + (f'${float(fac) * 1e3:.2f}$' if abs(diff) > 5e-13 else '--')
                    + f' & ${grp(f"{k["S_half"]:.10f}")}$')
    for n in [12, 14, 16]:
        check(abs(kn_h(n) - HN) < 5e-13, f'Kneser-type h_{n} = h_20 to 5e-13')
    check(abs(HN - KH) < 1e-12, 'Kneser-type h_20 = Half-exp h_inf to 1e-12')
    X['hn_kh'] = sci(abs(HN - KH))
    X['kf_lo'] = f"{min(f for _, f in facs):.1f}"
    X['kf_hi'] = f"{max(f for _, f in facs):.1f}"
    X['kf_n'] = str(max(n for n, _ in facs))
    X['agree12'] = str(int(-math.floor(math.log10(max(abs(kn_h(12) - float(KH)), 1e-13)))) - 1)
    table = tab('rrrrrr', r'$n$ & $h_n = F_n^{\circ1/2}(0)$ & spread & $h_n - h_\infty$ & $10^3(n+1)!\,(h_n - h_\infty)$ & $F_n^{\circ3/2}(0)$',
                rows, size=r'\footnotesize')
    # convergence figure
    pts = ' '.join(f'({n},{math.log10(abs(kn_h(n) - float(HN))):.4f})' for n in KN_REF if abs(kn_h(n) - float(HN)) > 5e-13)
    guide = ' '.join(f'({n},{math.log10(1e-3 / math.factorial(n + 1)):.4f})' for n in range(2, 13))
    fig = r'''\begin{figure}[ht]\centering
\begin{tikzpicture}
\begin{axis}[width=0.72\linewidth,height=6cm,xmin=1.5,xmax=12.5,ymin=-13.5,ymax=-1.5,xlabel={$n$},
  ylabel={$\log_{10}|h_n - h_\infty|$},tick label style={font=\scriptsize},label style={font=\small},grid=major,grid style={quiet!12},
  legend style={font=\scriptsize,draw=none,fill=none,at={(0.97,0.97)},anchor=north east},legend cell align=left]
\addplot[cK,thick,mark=*,mark size=1.6pt] coordinates {''' + pts + r'''};\addlegendentry{complex end (Kneser-type)}
\addplot[quiet,dashed] coordinates {''' + guide + r'''};\addlegendentry{$10^{-3}/(n+1)!$}
\addplot[quiet!50,thin,domain=1.5:12.5,forget plot] {-12.3};
\node[font=\scriptsize,text=quiet,anchor=south west] at (axis cs:1.6,-12.3) {solver accuracy};
\end{axis}
\end{tikzpicture}
\caption{The complex-end half-iterate of $F_n$ converges to Kneser's at the factorial rate of the Taylor remainder.}\label{fig:conv}
\end{figure}
'''
    # the curve t -> F_n^t(0)
    crow = []
    cols = [2, 3, 4, 6, 12]
    for i in range(11):
        t = i / 10
        cells = [f'{t:.1f}', f'{t:.1f}'] + [f'{abs(v) if abs(v) < 5e-9 else v:.8f}' for v in (kn(n)['curve'][i] for n in cols)]
        crow.append(' & '.join('$' + grp(c) + '$' for c in cells))
    for n in cols:
        check(abs(kn(n)['curve'][0]) < 1e-12 and abs(kn(n)['curve'][10] - 1) < 1e-12, f'curve endpoints for n={n}')
    ctab = tab('r' + 'r' * (1 + len(cols)), r'$t$ & $F_1^{\circ t}(0)$ & ' + ' & '.join(f'$F_{{{n}}}^{{\\circ t}}(0)$' for n in cols), crow,
               size=r'\footnotesize')
    # branch test
    brow = []
    for n in BRANCH:
        b = C[f'branch:{n}']
        if n == 2:
            check(len(b['inB0']) == 0, 'F_2: no critical point in B0')
        else:
            check(len(b['inB0']) >= 1, f'F_{n}: B0 contains a critical point')
        vmax = max((math.hypot(*c['v']) for c in b['inB0']), default=0)
        if n in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 30, 40):
            brow.append(f'${n}$ & ${b["upper"]}$ & ${len(b["inB0"])}$ & ' + (f'${sci(vmax)}$' if vmax else '--'))
    v40 = max(math.hypot(*c['v']) for c in C['branch:40']['inB0'])
    v20 = max(math.hypot(*c['v']) for c in C['branch:20']['inB0'])
    check(v40 < v20, 'critical values in B0 shrink from n=20 to n=40')
    check(all(max(math.hypot(*c['v']) for c in C[f'branch:{n}']['inB0']) < 1.5 for n in BRANCH if n > 2), 'critical values in B0 below 1.5')
    btab = tab('rrrr', r'$n$ & critical points in $\Hh$ & of them in $B_0$ & largest $|$critical value$|$ in $B_0$', brow)
    return r'''\section{The complex end: Kneser-type half-iterates}\label{sec:kneser}

\subsection{The construction}
Kneser's tetration is the superfunction $S$ of $e^x$ ($S(z+1) = e^{S(z)}$) that is real on $\R$ and tends to the fixed
point $L$ as $\operatorname{Im} z\to+\infty$; these properties determine it up to a shift (Paulsen--Cowgill). The same
recipe makes sense for every $F_n$, with $L$ replaced by its fixed point $L_n$:
\[
  S_n(z+1) = F_n(S_n(z)),\qquad S_n \text{ real on } \R,\qquad S_n(z)\to L_n \ (\operatorname{Im} z\to+\infty),\qquad S_n(0) = 1 .
\]
Then $S_n(-1) = 0$, and the half-iterate is $g_n = S_n\bigl(S_n^{-1} + \tfrac12\bigr)$, so $h_n = S_n(-\tfrac12)$. The flow is
$F_n^{\circ t}(0) = S_n(t - 1)$.

\emph{How it is computed}~\lab{\color{warm}numerical}. This is the Cauchy-integral scheme of the series' \emph{Half-exp} code
(\texttt{halfexp/code/kneser\_value\_at\_zero.py}), which reproduces Kneser's $h_\infty$ from scratch, with $e^x$ replaced by
$F_n$ and $\operatorname{Log}$ by the inverse branch of $F_n$ ($-1+\sqrt{2w-1}$ for $n = 2$; otherwise the preimage nearest
$\operatorname{Log} w$). The unknowns are $S_n$ on the line $\operatorname{Re} z = 0$; the residual includes the functional
equation \emph{off} the data lines, which is what pins the true solution. Each value was computed with four
discretisations (``spread''). The solution is checked to be real on $\R$, to satisfy the functional equation at interior
points to $10^{-13}$, and to approach $L_n$ high up.

\subsection{The result}
''' + table + fig + r'''
\begin{observation}\label{obs:kneser}\NUM
For every $n\ge2$, odd or even, the complex-end superfunction exists, and
\[
  h_n \to h_\infty = ''' + grp('0.4985632879') + r''',\qquad (n+1)!\,|h_n - h_\infty| \in \bigl[''' + X['kf_lo'] + r''',\ ''' + X['kf_hi'] + r'''\bigr]\cdot10^{-3}
  \quad(2\le n\le''' + X['kf_n'] + r''').
\]
Here $h_n - h_\infty$ is measured against the solver's own $h_{20}$ (for $F_{20}$ the Taylor remainder is below $10^{-19}$), which
agrees with the \emph{Half-exp} value of $h_\infty$ to $''' + X['hn_kh'] + r'''$. From $n = 12$ on, $h_n = h_{20}$ to the solver's
accuracy, $5\cdot10^{-13}$.
\end{observation}
The whole curve $t\mapsto F_n^{\circ t}(0)$ converges, not just its midpoint. From $F_1$ to $e^x$ it hardly moves, but it is
not the straight line:
''' + ctab + r'''
\subsection{Why the complex end is the natural one: the inverse branch}
The series' selection theorem (\texttt{selection-dw.pdf}, Thm~A) says: if a map has a holomorphic inverse branch
$g\colon\Hh\to\Hh$ that agrees with the real inverse, then every good Abel chart ends at the Denjoy--Wolff point of $g$. For
$F_2$ this branch exists and its Denjoy--Wolff point is $i\sqrt2$ (Proposition~\ref{prop:F2}). For larger $n$ we tested it.

By Riemann--Hurwitz, such a branch exists exactly when the component $B_0$ of $\{\operatorname{Im}F_n > 0\}$ lying just above the
real axis contains no critical point of $F_n$. Labelling the components of $\{\operatorname{Im}F_n>0\}$ on a grid gives the following.
''' + btab + r'''
\begin{observation}\label{obs:branch}\NUM
Only $F_2$ has a global branch $\Hh\to\Hh$. For $n\ge3$, $B_0$ contains one or two critical points, the ones next to the left
end of the real dynamics. Their critical values $c^n/n!$, by (\ref{eq:critval}), shrink with $n$: from about $1$ for $n\le6$ to
$''' + sci(v40) + r'''$ at $n = 40$.
\end{observation}
So the obstruction is local and disappears in the limit: the two critical values merge into $0$, the value $e^x$ omits,
which is exactly where $\operatorname{Log}$, the branch for $e^x$, has its one singularity. The Kneser-type computation uses the branch
only along the curve $S_n(i\R_{>0})$, and it converges for every $n$ tested, which fits an obstruction confined near $0$.
For odd $n$ the branch that agrees with the real inverse on all of $\R$ has a second defect: near the real axis it fixes
$p_n$ with $g'(p_n) = 1/\lambda_n < 1$, so backward orbits close to $\R$ are drawn to the \emph{real} end, as to a boundary
Denjoy--Wolff point. The branch nearest $\operatorname{Log}$ is the one that leads to $L_n$; it differs from the real inverse on the
negative axis $w<0$, where $\operatorname{Log}$ has no real value either.
'''


# =============================================================== 6  Boettcher
def sec_bottcher(X):
    bmin_n, bmin = min(((n, bo(n)) for n in BOETT), key=lambda t: t[1])
    X['bmin'] = fixed(bmin, 3)
    X['bmin_n'] = str(bmin_n)
    X['b1000'] = fixed(bo(1000), 3)
    bmax_n, bmax = max(((n, bo(n)) for n in BOETT if n <= 40), key=lambda t: t[1])
    X['bmax'] = fixed(bmax - KH, 4)
    X['bmax_n'] = str(bmax_n)
    check(bo(1000) - KH > 0.05, 'Boettcher h_1000 above h_inf by > 0.05')
    check(KH - bmin > 0.05, 'Boettcher minimum below h_inf by > 0.05')
    rows = []
    sel = [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 30, 40, 57, 70, 90, 100, 140, 200, 300, 400, 600, 800, 1000]
    for n in sel:
        h = bo(n)
        env = math.exp(-math.pi ** 2 / math.log(n))
        cmp_ = ''
        if f'kn:{n}:0' in C:
            dk = abs(h - kn_h(n))
            cmp_ = f'${sci(dk)}$'
        rows.append(f'${n}$ & ${fixed(h, 9)}$ & ${fixed(h - KH, 5)}$ & {cmp_} & ${sci(env)}$')
    table = tab('rrrrr', r'$n$ & $h_n$ (B\"ottcher) & $h_n - h_\infty$ & $|h_n^{\rm B} - h_n^{\rm K}|$ & $e^{-\pi^2/\ln n}$', rows,
                size=r'\footnotesize')
    # main figure: all three methods
    kpts = '(1,0.5) ' + ' '.join(f'({n},{kn_h(n):.6f})' for n in sorted(KN_REF + KN_ONE))
    bpts = '(1,0.5) ' + ' '.join(f'({n},{float(bo(n)):.6f})' for n in BOETT)
    ppts = ' '.join(f'({n},{float(re_end(n)["h"]):.6f})' for n in ODD_REAL)
    fig = r'''\begin{figure}[ht]\centering
\begin{tikzpicture}
\begin{semilogxaxis}[width=0.92\linewidth,height=8.6cm,xmin=0.9,xmax=1300,ymin=0.15,ymax=0.7,xlabel={$n$ (log scale)},
  ylabel={$h_n = F_n^{\circ 1/2}(0)$},tick label style={font=\scriptsize},label style={font=\small},grid=major,grid style={quiet!12},
  legend style={font=\scriptsize,draw=quiet!40,fill=white,at={(0.02,0.97)},anchor=north west},legend cell align=left,legend columns=2]
\addplot[black,dashed,domain=0.9:1300] {0.4985632879};\addlegendentry{$h_\infty$ (Kneser, $e^x$)}
\addplot[cK,thick,mark=*,mark size=1.5pt] coordinates {''' + kpts + r'''};\addlegendentry{complex end $L_n$ (Kneser-type)}
\addplot[cB,thick,mark=square*,mark size=1.1pt,mark repeat=1] coordinates {''' + bpts + r'''};\addlegendentry{end at $\infty$ (B\"ottcher)}
\addplot[cP,thick,densely dotted,mark=triangle*,mark size=1.6pt] coordinates {''' + ppts + r'''};\addlegendentry{real end $p_n$ (odd $n$, the $C^1$ one)}
\node[font=\scriptsize,text=cP,anchor=north] at (axis cs:30,0.19) {real end};
\node[font=\scriptsize,text=cB,anchor=south] at (axis cs:600,0.545) {B\"ottcher};
\node[font=\scriptsize,text=cK,anchor=south] at (axis cs:8,0.505) {complex end};
\end{semilogxaxis}
\end{tikzpicture}
\caption{The half-iterate at $0$ chosen by each of the three ends. Only the complex end converges to $h_\infty$. All three
start at $h_1 = \tfrac12$ (the translation).}\label{fig:main}
\end{figure}
'''
    return r'''\section{The end at infinity: B\"ottcher}\label{sec:bottcher}

For $n\ge2$, infinity is a superattracting fixed point of $F_n$ of local degree $n$. Make $F_n$ monic, $P(y) = aF_n(y/a)$
with $a = (1/n!)^{1/(n-1)}$. B\"ottcher's function $\varphi(P(y)) = \varphi(y)^n$ then gives a real Abel function on the whole
real dynamics,
\[
  \alpha(x) = \log_n\log\varphi(ax) = \lim_{k\to\infty}\Bigl(\log_n\log\bigl(aF_n^{\circ k}(x)\bigr) - k\Bigr),\qquad \alpha(F_n(x)) = \alpha(x) + 1,
\]
and with it a closed-form flow, $F_n^{\circ t} = \frac1a\varphi^{-1}\bigl(\varphi(a\,\cdot)^{n^t}\bigr)$. The half-iterate raises
$\varphi$ to the power $\sqrt n$. The limit converges doubly exponentially, so the values are easy to get to 25 digits.

\emph{The question.} In 2011, H.~Trappmann (\emph{bo198214}) proposed exactly this on the Tetration Forum: approximate
$e^x$ by $\sum_{k\le n}x^k/k!$, iterate those at infinity by B\"ottcher, and let $n\to\infty$ (``Fractional iteration of
$x^2+1$ at infinity and fractional iteration of exp'', 8 June 2011). Whether the limit is Kneser's was left open (``needs to
be investigated'', ``possible to terribly fail''). The answer below is no.
''' + fig + table + r'''
\begin{observation}\label{obs:bottcher}\NUM
The B\"ottcher half-iterate does not converge to $h_\infty$ for $n\le1000$. Its distance from $h_\infty$ oscillates with a
growing swing: $+''' + X['bmax'] + r'''$ near $n = ''' + X['bmax_n'] + r'''$, then $''' + fixed(bmin - KH, 3) + r'''$ at $n = ''' + str(bmin_n) + r'''$, then $+''' + fixed(bo(1000) - KH, 3) + r'''$ at
$n = 1000$, still rising.
\end{observation}
\noindent\emph{Why}~\lab{\color{warm}heuristic + numerical}. The B\"ottcher superfunction $S^{\rm B}(z) = \frac1a\varphi^{-1}(\exp(C n^z))$ is periodic in the
imaginary direction with period $2\pi i/\ln n$, and (far to the right) holomorphic only in the strip $|\operatorname{Im} z| < \pi/(2\ln n)$,
where $\operatorname{Re}(Cn^z) > 0$. The two
Abel functions differ by a 1-periodic $\theta$, and the strip bounds its Fourier coefficients by about $e^{-2\pi\cdot\pi/(2\ln n)} =
e^{-\pi^2/\ln n}$. That predicts $''' + sci(math.exp(-math.pi ** 2 / math.log(2))) + r'''$ at $n = 2$ (observed $''' + sci(abs(bo(2) - kn_h(2))) + r'''$) and a size that \emph{grows}
towards $1$ as $n\to\infty$, which is what the table shows. The end at infinity of a polynomial is a different kind of end
from the essential singularity of $e^x$; making it ``look more like $e^x$'' by raising $n$ makes the strip thinner, not wider.
'''


# =============================================================== 7  verdict
def sec_verdict(X):
    return r'''\section{Verdict, and what it means for the series}\label{sec:verdict}

\begin{center}\renewcommand{\arraystretch}{1.3}\small
\begin{tabular}{p{2.6cm}p{3.4cm}p{3.3cm}p{5.2cm}}\toprule
end & data it uses & which $n$ & as $n\to\infty$\\\midrule
complex $L_n$ & $\Hh$ and the inverse branch & all $n\ge2$ & $L_n\to L$; $h_n\to h_\infty$ at rate $1/(n+1)!$\\
real $p_n$ & real line, $C^1$ & odd $n\ge3$ (the only $C^1$ choice) & $p_n\approx -n/e\to-\infty$; $h_n$ falls to $\approx''' + X['pmin'] + r'''$, then rises slowly; not $h_\infty$\\
infinity & B\"ottcher, superattracting & all $n\ge2$ & strip $\to0$; $h_n$ oscillates, not $h_\infty$\\\bottomrule
\end{tabular}\end{center}

\begin{keybox}[title={The result in one sentence}]
Kneser's half-exponential is the limit of the half-iterates of the Taylor polynomials $F_n$ that end at the complex fixed
point, and \emph{only} of those. The other two natural choices, the unique smooth one (for odd $n$) and B\"ottcher's, both
fail to converge, each for a reason that can be seen: its end runs to $-\infty$, or changes type.
\end{keybox}

\noindent This is independent evidence for clause (S3) of the series' Selection Theorem (\texttt{plan/REGISTER.md}, END): the
canonical end is the Denjoy--Wolff point of the inverse branch. That rule was chosen by looking at $e^x$ alone. The family
$F_n$ tests it from outside, since each $F_n$ offers three ends to choose from. The rule is the one choice that is
continuous at $n = \infty$. In the language of \texttt{plan/SELECTION.md}, the family shows all three mechanisms side by side: ends
($L_n$), monodromy ($p_n$), and an end the exponential does not have (B\"ottcher).

\subsection*{Open problems}
\begin{enumerate}[label=\textbf{F\arabic*.},leftmargin=*]
\item \emph{Existence.} Prove that the complex-end superfunction $S_n$ exists for every $n\ge2$ (numerical here). Even for
$n = 2$, where the branch structure is exactly that of the class $\mathcal K_{DW}$, this is the class problem (E), open outside
the exponential family.
\item \emph{Convergence.} Prove $h_n\to h_\infty$, ideally with the rate $|h_n - h_\infty| = O(1/(n+1)!)$.
\item \emph{Non-convergence.} Prove that the B\"ottcher half-iterates do not converge, for example via the strip width $\pi/(2\ln n)$.
\item \emph{The real end.} Does $h_n^{\rm real}$ converge, and to what? It turns around near $n = ''' + X['pmin_n'] + r'''$.
\item \emph{Constants.} Prove $\lambda_n - n\to e/(e+1)$, and the three-curve law (Observation~\ref{obs:three}) for the fixed points.
\end{enumerate}

\subsection*{Novelty (series grading rule: \emph{new} only if no prior found)}
\begin{itemize}[leftmargin=*]
\item Theorem~\ref{thm:shape}: positivity of even partial sums is classical; the fixed-point count and $\lambda_n > 1$ are elementary,
and no source was searched for them. Theorem~\ref{thm:odd}: the method is classical (Koenigs, Kuczma's $C^1$ uniqueness).
\item Proposition~\ref{prop:fixed}(b) is Hurwitz. Szeg\H{o}'s curve for the zeros is classical (Szeg\H{o} 1924; Varga--Carpenter);
the three-curve law for the \emph{fixed} points: no prior found.
\item The Kneser-type half-iterates of $F_n$ and their convergence; the B\"ottcher non-convergence (Trappmann's 2011 question,
left open there); $\lambda_n - n\to e/(e+1)$: no prior found in a search on 7 November 2026 (Tetration Forum, arXiv, Szeg\H{o}-curve
literature). Recent related work: Nesargi--Roudenko, arXiv:2509.24049 (real-axis series for the half-exponential, not truncations).
\end{itemize}
'''


# =============================================================== appendices
def app_how():
    return r'''\appendix
\section{How everything was computed}\label{app:how}
Two programs in \texttt{\textasciitilde/papers/fn/gen}. \texttt{compute.py} runs every numerical task once (in parallel) and stores
the results in \texttt{data/cache.json}. \texttt{paper.py} reads the cache, recomputes the exact facts with \texttt{sympy}, checks
every claim, and writes this file. \texttt{./build.sh} rebuilds the PDF.
\begin{itemize}[leftmargin=*]
\item \textbf{Real end} (\texttt{fnlib.half\_real\_end}). $p_n$ and $d_n$ by bisection; Koenigs function by backward iteration to
$|z - p_n| < 10^{-\mathrm{dps}/3}$ with a second-order local correction; half-iterate by bisection on $\alpha = \log_\lambda\sigma$.
Precision $40 + n/2$ digits, repeated at $50 + n/2$ digits, and the two must agree to $10^{-14}$. (At $30$ digits the value for
$n = 119$ came out wrong by $0.06$: the alternating terms of $F_n$ near $p_n$ cancel about $|p_n|/\ln 10$ digits.)
\item \textbf{B\"ottcher} (\texttt{fnlib.half\_boettcher}). Forward orbit until $F_n^{\circ k}(x) > 10^{200}$, then one more step;
the two estimates must agree to $10^{-25}$. All terms are positive on $[0,1]$, so there is no cancellation. 30 digits.
\item \textbf{Complex end} (\texttt{fnlib.kneser\_type}). Double precision, Gauss--Newton on the Cauchy-integral residual,
$|R|<10^{-12}$; four discretisations $(Y_0,M,$ panel width, Gauss order$)$ must agree to $2\cdot10^{-11}$.
\item \textbf{Fixed points}: \texttt{mpmath.polyroots} at 60 digits (scaled picture), Newton from $L$ (table).
\item \textbf{Inverse branch}: connected components of $\{\operatorname{Im} F_n>0\}$ on a grid of step $0.04$ over
$[-1.4n-6,\,1.4n+6]\times(0,\,1.4n+6]$ (\texttt{scipy.ndimage.label}).
\end{itemize}
Checks performed by \texttt{paper.py} on this build: ''' + str(len(CHECKS)) + r''', all passed.
'''


def app_data():
    rows = []
    for n in BOETT:
        rows.append(f'${n}$ & ${grp(mp.nstr(bo(n), 15))}$ & ${fixed(bo(n) - KH, 6)}$')
    half = (len(rows) + 1) // 2
    rows2 = []
    for i in range(half):
        a = rows[i]
        b = rows[i + half] if i + half < len(rows) else '& &'
        rows2.append(a + ' & ' + b)
    t1 = longtable('rrr@{\\hspace{1.4cm}}rrr', 6, r'$n$ & $h_n$ (B\"ottcher) & $h_n - h_\infty$ & $n$ & $h_n$ & $h_n - h_\infty$', rows2,
                   size=r'\footnotesize')
    rows = []
    for n in ODD_REAL:
        R = re_end(n)
        rows.append(f'${n}$ & ${grp(mp.nstr(R["p"], 16))}$ & ${grp(mp.nstr(R["d"], 12))}$ & ${grp(mp.nstr(R["lam"], 16))}$ & '
                    f'${grp(mp.nstr(R["h"], 14))}$')
    t2 = longtable('rrrrr', 5, r'$n$ & $p_n$ & $d_n$ & $\lambda_n$ & $h_n$ (real end)', rows, size=r'\footnotesize')
    return r'''\section{Data}\label{app:data}
\subsection*{B\"ottcher half-iterates at 0, all computed $n$}
''' + t1 + r'''
\subsection*{The real end, odd $n$}
''' + t2


def main():
    X = {}
    EX = exact_facts()
    SH = shapes()
    # order matters: sections fill X used by the front page
    body_odd = sec_odd(EX, SH, X)
    body_kn = sec_kneser(X)
    body_bo = sec_bottcher(X)
    parts = [PRE, front(X), sec_family(SH), sec_fixed(X), sec_small(X), body_odd, body_kn, body_bo, sec_verdict(X),
             app_how(), app_data(), r'\end{document}' '\n']
    open(OUT, 'w').write(''.join(parts))
    print(f'wrote {OUT}; {len(CHECKS)} checks passed')


if __name__ == '__main__':
    main()
