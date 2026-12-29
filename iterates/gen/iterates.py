#!/usr/bin/env python3
"""Iterates of the truncated exponentials f_m(x) = sum_{k<m} x^k/k!  (m <= 5, up to four compositions).

One self-contained generator for the paper. From the iterates/ folder:
    python3 -I gen/iterates.py        # writes iterates.tex and iterates-exact.csv
    ./build.sh                        # the above + three pdflatex passes
Every number in the paper is computed here, and every stated fact is asserted.
"""
import os, csv, random
from fractions import Fraction as F
from math import factorial, comb, log, log10, floor
import sympy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MS, NS = (3, 4, 5), (1, 2, 3, 4)
DATE = '7 November 2026'

# =============================================================== exact algebra
def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def compose(f, g):
    """coefficients of f(g(x)), Horner"""
    r = [f[-1]]
    for c in reversed(f[:-1]):
        r = add(mul(r, g), [c])
    return r

def fpoly(m): return [F(1, factorial(k)) for k in range(m)]
def fval(m, t): return sum(F(t) ** k / factorial(k) for k in range(m))

def iterate(m, n):
    """f_m composed n times, directly in x"""
    g = [F(0), F(1)]
    for _ in range(n):
        g = compose(fpoly(m), g)
    return g

def shift_poly(m):
    """integer coefficients t_j of (m-1)! * T_m(y), where T_m(y) = f_m(y-1) + 1"""
    c = [F(0)] * m
    for k in range(m):
        for j in range(k + 1):
            c[j] += F(comb(k, j) * (-1) ** (k - j), factorial(k))
    c[0] += 1
    t = [x * factorial(m - 1) for x in c]
    assert all(x.denominator == 1 for x in t)
    return [int(x) for x in t]

def chain(m, n):
    """[(P_1, D_1), ..., (P_n, D_n)]:  f_m^n(x) = P_n(x+1)/D_n - 1, P_n integer, D_n = ((m-1)!)^e_n"""
    t, s = shift_poly(m), factorial(m - 1)
    P, D, out = [0, 1], 1, []
    for _ in range(n):
        new, Pj = [0], [1]
        for j in range(m):
            new = add(new, [t[j] * D ** (m - 1 - j) * x for x in Pj])
            Pj = mul(Pj, P)
        P, D = new, s * D ** (m - 1)
        out.append((P, D))
    return out

def to_x(P, D):
    """x-coefficients of P(x+1)/D - 1"""
    N = [sum(P[j] * comb(j, k) for j in range(k, len(P))) for k in range(len(P))]
    N[0] -= D
    return [F(x, D) for x in N]

def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p; e += 1
    return e

def two3(d):
    a, b = vp(d, 2), vp(d, 3)
    assert d == 2 ** a * 3 ** b, d
    return a, b

def expo(m, n):
    e = 1
    for _ in range(n - 1):
        e = (m - 1) * e + 1
    return e

# =============================================================== the data
IT = {(m, n): iterate(m, n) for m in (1, 2, 3, 4, 5) for n in NS}
CH = {m: chain(m, 4) for m in MS}
ORB = {}
for m in MS:
    o = [F(0)]
    for _ in range(7):
        o.append(fval(m, o[-1]))
    ORB[m] = o

def check_core():
    for n in NS:
        assert IT[(1, n)] == [F(1)] and IT[(2, n)] == [F(n), F(1)]
    for m in MS:
        s = factorial(m - 1)
        for n in NS:
            g, (P, D) = IT[(m, n)], CH[m][n - 1]
            N = (m - 1) ** n
            assert to_x(P, D) == g and len(g) == N + 1 and D == s ** expo(m, n)
            assert all(c > 0 for c in g)
            assert P[-2] == 0 and g[-1] == F(1, D) and g[-2] == N * g[-1]          # gap and top relation
            if m == 3:
                assert all(P[j] == 0 for j in range(1, len(P), 2))                    # f3: even powers only
            else:
                assert [j for j, x in enumerate(P) if x == 0] == [N - 1]              # the gap is the only zero
            assert all(D % c.denominator == 0 for c in g)
check_core()

# =============================================================== formatting
def grp(s):
    r = len(s) % 3 or 3
    return [s[:r]] + [s[i:i + 3] for i in range(r, len(s), 3)]

def G(n):
    """integer, digits grouped by thin spaces (math mode)"""
    s = str(abs(n))
    return ('-' if n < 0 else '') + (r'\,'.join(grp(s)) if len(s) > 4 else s)

def pw(p, e): return '' if e == 0 else (str(p) if e == 1 else f'{p}^{{{e}}}')

def pw23(d):
    a, b = two3(d)
    return (r'\cdot ' if a == 1 else r'\,').join(x for x in (pw(2, a), pw(3, b)) if x) or '1'

def xp(k): return '' if k == 0 else ('x' if k == 1 else f'x^{{{k}}}')
def xk(k): return xp(k) or 'x^0'

def fr(q, style=r'\frac', fac=False):
    if q.denominator == 1:
        return G(q.numerator)
    den = pw23(q.denominator) if fac else G(q.denominator)
    return f'{style}{{{G(q.numerator)}}}{{{den}}}'

def term(k, c, style=r'\frac', fac=False):
    body = (xp(k) if (c == 1 and k) else fr(c, style, fac) + xp(k))
    return rf'\D{{{k}}}{{{body}}}'

def hand(lhs, g, per, style=r'\frac', fac=False):
    t = [term(k, c, style, fac) for k, c in enumerate(g)]
    lines = [' + '.join(t[i:i + per]) for i in range(0, len(t), per)]
    return (r'\begin{align*}' + lhs + ' &= ' + lines[0]
            + ''.join('\\\\\n' + r'&\quad + ' + l for l in lines[1:]) + r'\end{align*}' + '\n')

def approx(q, sig=5):
    x = float(q)
    if x == 0:
        return '0'
    e = floor(log10(abs(x)))
    if -2 <= e < 5:
        return f'{x:.{max(sig - 1 - e, 0)}f}'
    m, ee = f'{x:.{sig - 1}e}'.split('e')
    return rf'{m}\cdot 10^{{{int(ee)}}}'

def ndec(q, places):
    v = round(q * 10 ** places)
    s = str(abs(v)).rjust(places + 1, '0')
    return ('-' if v < 0 else '') + s[:-places] + '.' + s[-places:]

def pct(q):
    if q == 1:
        return r'100\,\%'
    v = float(q) * 100
    return rf'{v:.2f}\,\%' if v < 99.995 else r'>99.99\,\%'

def name(m, n):
    return 'f_{%d}(' * n % ((m,) * n) + 'x' + ')' * n if n <= 3 else f'f_{m}^{{\\circ {n}}}(x)'

def fo(m, n): return f'f_{m}^{{\\circ {n}}}'

def longtable(cols, ncols, head, rows, size=r'\small', stretch=1.25):
    return ('{' + size + r'\renewcommand{\arraystretch}{' + str(stretch) + '}\n'
            r'\begin{longtable}{' + cols + '}\n' r'\toprule' '\n' + head + r'\\\midrule' '\n' r'\endfirsthead' '\n'
            r'\multicolumn{' + str(ncols) + r'}{l}{\footnotesize\itshape continued}\\\toprule' '\n' + head + r'\\\midrule' '\n'
            r'\endhead' '\n' r'\bottomrule' '\n' r'\endlastfoot' '\n'
            + '\n'.join(r + r'\\' for r in rows) + '\n' r'\end{longtable}}' '\n')

def tab(cols, head, rows, size=r'\small', stretch=1.25):
    return (r'\begin{center}{' + size + r'\renewcommand{\arraystretch}{' + str(stretch) + r'}\begin{tabular}{' + cols + '}'
            r'\toprule ' + head + r'\\\midrule' '\n' + '\n'.join(r + r'\\' for r in rows) + '\n'
            r'\bottomrule\end{tabular}}\end{center}' '\n')

# =============================================================== preamble and front matter
PRE = r'''\documentclass[11pt,a4paper,fleqn]{article}
\usepackage[T1]{fontenc}\usepackage{lmodern}
\usepackage[a4paper,margin=2.2cm,top=2.7cm,bottom=2.5cm,headsep=0.9cm]{geometry}
\usepackage{amsmath,amssymb,mathtools}
\usepackage[table]{xcolor}
\usepackage{microtype,booktabs,longtable,array,enumitem}
\usepackage{pgfplots}\pgfplotsset{compat=1.18}
\usepackage[most]{tcolorbox}
\usepackage{titlesec,fancyhdr}
\usepackage[colorlinks,linkcolor=accent!85!black,urlcolor=accent!85!black]{hyperref}
\definecolor{ink}{HTML}{1F2A44}\definecolor{accent}{HTML}{1F5FBF}\definecolor{warm}{HTML}{C76A00}\definecolor{quiet}{HTML}{5A6270}
\definecolor{d0}{HTML}{4D4D4D}\definecolor{d1}{HTML}{1F5FBF}\definecolor{d2}{HTML}{1E8A3A}
\definecolor{d3}{HTML}{C76A00}\definecolor{d4}{HTML}{C0242B}\definecolor{d5}{HTML}{7B3FB5}
\definecolor{d6}{HTML}{0E8C8C}\definecolor{d7}{HTML}{8A5A2B}\definecolor{d8}{HTML}{C2257E}\definecolor{d9}{HTML}{556B00}
\newcommand{\D}[2]{{\ifnum#1>9 #2\else\color{d#1}#2\fi}}
\newcommand{\colkey}{{\small\textit{Colour = power of $x$:}\ \D0{$x^0$}\ \D1{$x^1$}\ \D2{$x^2$}\ \D3{$x^3$}\ \D4{$x^4$}\ \D5{$x^5$}\ \D6{$x^6$}\ \D7{$x^7$}\ \D8{$x^8$}\ \D9{$x^9$}\ \ (higher powers in black)}\par}
\setlength{\mathindent}{1.5em}
\setlist{itemsep=3pt,topsep=4pt}
\setlength{\LTpre}{6pt}\setlength{\LTpost}{6pt}
\titleformat{\section}{\Large\bfseries\color{ink}}{\color{accent}\thesection}{0.7em}{}
\titleformat{\subsection}{\large\bfseries\color{ink}}{\color{accent}\thesubsection}{0.6em}{}
\titlespacing*{\section}{0pt}{18pt}{8pt}\titlespacing*{\subsection}{0pt}{14pt}{6pt}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{quiet}Iterates of the truncated exponentials}\fancyhead[R]{\small\color{quiet}\nouppercase{\leftmark}}
\fancyfoot[C]{\small\color{quiet}\thepage}\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\sectionmark}[1]{\markboth{\thesection\quad #1}{}}
\newtcolorbox{keybox}[1][]{enhanced,colback=accent!4,colframe=accent!50,boxrule=0.5pt,arc=2pt,left=8pt,right=8pt,top=5pt,bottom=5pt,
  fonttitle=\bfseries,coltitle=ink,colbacktitle=accent!12,#1}
\newtcolorbox{notebox}[1][]{enhanced,colback=warm!5,colframe=warm!55,boxrule=0.5pt,arc=2pt,left=8pt,right=8pt,top=5pt,bottom=5pt,
  fonttitle=\bfseries,coltitle=ink,colbacktitle=warm!14,#1}
\begin{document}
'''

def front():
    return r'''\thispagestyle{empty}
\begin{center}
{\color{accent}\rule{\linewidth}{0.8pt}}\\[16pt]
{\LARGE\bfseries\color{ink} Iterates of the Truncated Exponentials}\\[10pt]
{\large $f_m(x) = 1 + x + \dfrac{x^2}{2!} + \dots + \dfrac{x^{m-1}}{(m-1)!}$, \quad $m = 1, \dots, 5$, \quad up to four compositions}\\[12pt]
{\color{accent}\rule{\linewidth}{0.8pt}}\\[10pt]
{\large Dashmir Mejdi}\\[2pt]
{\color{quiet}''' + DATE + r'''}
\end{center}
\vspace{10pt}
\begin{keybox}[title={What this paper is}]
Every composition $f_m(f_m(\cdots f_m(x)))$ for $m \le 5$ and up to four compositions, computed exactly and written out in
full, together with what can be read off the coefficients. The iterates are written in the hand form first
(Section~\ref{sec:iterates}); everything after that is about structure. All numbers were generated by one program
and every statement below was checked by it (Appendix~\ref{app:how}).
\end{keybox}
\begin{keybox}[title={Main observations}]
\begin{enumerate}[leftmargin=*]
\item \textbf{One denominator per iterate.} In the coordinate $y = x + 1$ every iterate is an integer polynomial over a power
of $(m-1)! = 1\cdot2\cdots(m-1)$, and its second-highest power is always missing (Section~\ref{sec:shift}).
\item \textbf{Exact facts along the orbit of $0$.} The constant term, the sum of all coefficients, the coefficient of $x$ and
the average power are given by the orbit $0 \to 1 \to f_m(1) \to \cdots$ (Section~\ref{sec:orbit}).
\item \textbf{The denominators are essentially $k!$.} After multiplying $c_k$ by $k!$ only a small power of $2$ and $3$ is
left. For $f_5$ the power of $2$ is constant on blocks of eight powers, for $f_3$ on blocks of four, and the
block levels of one iterate repeat, shifted, in the next (Section~\ref{sec:kfact}).
\item \textbf{The large numerators behave like random integers} as far as primes and small factors are concerned
(Section~\ref{sec:numerators}).
\item \textbf{At $x = 1$} the terms add up to the next point of the orbit of $0$; most of the value sits in the low
powers, and the totals grow without bound (Section~\ref{sec:sums}).
\end{enumerate}
\end{keybox}
\newpage
\tableofcontents
\newpage
'''

# =============================================================== 1  the functions
def sec_functions():
    rows = []
    for m in MS:
        cells = []
        for n in NS:
            P, D = CH[m][n - 1]
            cells.append(rf'${len(IT[(m, n)])}$ & ${pw23(D)}$')
        rows.append(rf'$f_{m}$ & ' + ' & '.join(cells))
    sizes = tab('l' + 'rl' * 4,
                r'& \multicolumn{2}{c}{$n = 1$} & \multicolumn{2}{c}{$n = 2$} & \multicolumn{2}{c}{$n = 3$} & \multicolumn{2}{c}{$n = 4$}\\'
                r'\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}'
                r'& terms & denom. & terms & denom. & terms & denom. & terms & denom.', rows)
    orows = []
    for m in MS:
        o = ORB[m]
        cells = [f'${fr(o[i], fac=(m == 5 and i >= 3))}$' if i <= 3 or m == 3 else rf'$\approx {approx(o[i], 6)}$' for i in range(1, 5)]
        orows.append(rf'$f_{m}$ & $0$ & ' + ' & '.join(cells))
    orbit = tab('lccccc', r'& $c_0$ & $c_1$ & $c_2$ & $c_3$ & $c_4$', orows, stretch=1.6)
    assert ORB[3][4] == F(3785, 128) and ORB[4][3] == F(841, 81) and ORB[5][2] == F(65, 24)
    return (r'\section{The functions}\label{sec:functions}' '\n'
            r'The five truncated exponentials are' '\n'
            r'\begin{align*}' '\n'
            r'f_1(x) &= 1, & f_2(x) &= 1 + x, & f_3(x) &= 1 + x + \frac{x^2}{2!},\\' '\n'
            r'f_4(x) &= 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!}, & f_5(x) &= 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!}.' '\n'
            r'\end{align*}' '\n'
            r'We write $f_m^{\circ n}$ for $f_m$ composed $n$ times, so $f_3^{\circ 2}(x) = f_3(f_3(x))$, and' '\n'
            r'\[f_m^{\circ n}(x) = c_0 + c_1x + c_2x^2 + \dots + c_Nx^N, \qquad N = (m-1)^n.\]' '\n'
            r'Two simple facts are used throughout.' '\n'
            r'\begin{itemize}' '\n'
            r'\item \textbf{The derivative drops the last term:} $f_m^{\prime} = f_{m-1}$.' '\n'
            r'\item \textbf{The orbit of $0$:} $c_0 = 0$ is sent to $f_m(0) = 1$, then to $f_m(1)$, and so on. We call these points'
            r' $c_0, c_1, c_2, \dots$ \emph{of the orbit} (the context always says whether $c_n$ means an orbit point or a coefficient).'
            r' Then $f_m^{\circ n}(0) = c_n$ and $f_m^{\circ n}(1) = c_{n+1}$.' '\n'
            r'\end{itemize}' '\n'
            r'\subsection*{Sizes}' '\n'
            r'Number of terms of $f_m^{\circ n}$, and the common denominator of all its coefficients (Section~\ref{sec:shift} explains'
            r' why it is a power of $(m-1)!$):' '\n' + sizes +
            r'\subsection*{The orbit of $0$}' '\n'
            r'These numbers come back in almost every section.' '\n' + orbit +
            r'In the written-out iterates the colour of a term shows its power of $x$:\par\smallskip\colkey' '\n')

# =============================================================== 2  the iterates
def common_table(m, ns):
    Ds = [CH[m][n - 1][1] for n in ns]
    L = max(len(IT[(m, n)]) for n in ns)
    rows = []
    for k in range(L):
        cells = []
        for n, D in zip(ns, Ds):
            g = IT[(m, n)]
            cells.append(rf'\D{{{k}}}{{${G(int(g[k] * D))}$}}' if k < len(g) else '')
        rows.append(rf'\D{{{k}}}{{${xk(k)}$}} & ' + ' & '.join(cells))
    head = r'power & ' + ' & '.join(rf'${fo(m, n)} \cdot {pw23(D)}$' for n, D in zip(ns, Ds))
    return tab('c' + 'r' * len(ns), head, rows, stretch=1.15)

def coeff_rows(g, extra=None, shade=None):
    rows = []
    for k, c in enumerate(g):
        row = rf'${xk(k)}$ & ${G(c.numerator)}$ & ${pw23(c.denominator)}$ & ${approx(c, 5)}$'
        if extra:
            row += ' & ' + extra(k, c)
        if shade and shade(k):
            row = r'\rowcolor{accent!7}' + row
        rows.append(row)
    return rows

def approx_grid(g, blocks=5):
    per = -(-len(g) // blocks)
    rows = []
    for r in range(per):
        cells = []
        for b in range(blocks):
            k = b * per + r
            cells.append(rf'${xk(k)}$ & ${approx(g[k], 5)}$' if k < len(g) else '&')
        rows.append(' & '.join(cells))
    head = ' & '.join([r'power & \multicolumn{1}{c}{$\approx c_k$}'] * blocks)
    cols = '@{}' + '|'.join(['rl'] * blocks) + '@{}'
    return (r'\begin{center}{\footnotesize\renewcommand{\arraystretch}{1.08}\setlength{\tabcolsep}{3.2pt}\begin{tabular}{'
            + cols + '}' + head + r'\\\hline' '\n' + '\\\\\n'.join(rows) + r'\end{tabular}}\end{center}' '\n')

def kfact_den(g):
    return [two3((c * factorial(k)).denominator) for k, c in enumerate(g)]

def sec_iterates():
    o = [r'\newpage\section{The iterates written out}\label{sec:iterates}' '\n'
         r'Each iterate is written the way it is done by hand: one fraction in lowest terms per power of $x$. Below each'
         r' small iterate the same coefficients are shown over one common denominator, where they become whole numbers.' '\n']
    # f1, f2
    o.append(r'\subsection{\texorpdfstring{$f_1$ and $f_2$}{f1 and f2}}' '\n'
             r'$f_1$ is the constant $1$, so every composition is $1$ again. $f_2$ adds $1$, so composing it $n$ times adds $n$:' '\n'
             r'\[f_1^{\circ n}(x) = 1, \qquad f_2(f_2(x)) = 2 + x, \qquad f_2(f_2(f_2(x))) = 3 + x, \qquad f_2^{\circ n}(x) = n + x.\]' '\n')
    # f3
    o.append(r'\subsection{\texorpdfstring{$f_3$}{f3}}' '\n')
    o.append(hand(name(3, 2), IT[(3, 2)], 5) + hand(name(3, 3), IT[(3, 3)], 5) + hand(fo(3, 4) + '(x)', IT[(3, 4)], 5))
    o.append(r'Over one common denominator (a power of $2$) the coefficients are whole numbers:' '\n' + common_table(3, (2, 3, 4)))
    # f4
    o.append(r'\newpage\subsection{\texorpdfstring{$f_4$}{f4}}' '\n')
    o.append(hand(name(4, 2), IT[(4, 2)], 5) + hand(name(4, 3), IT[(4, 3)], 4))
    o.append(r'Over one common denominator (a power of $6$):' '\n' + common_table(4, (2, 3)))
    g = IT[(4, 4)]
    o.append(r'\subsubsection*{$f_4^{\circ 4}$: 82 terms}' '\n'
             r'From here on the numerators are too long for the hand form on one line, so each coefficient gets a row:'
             r' numerator, denominator (always $2^a3^b$), and the value to five digits.' '\n'
             + longtable('crll', 4, r'power & \multicolumn{1}{c}{numerator} & denominator & \multicolumn{1}{c}{$\approx c_k$}',
                         coeff_rows(g), stretch=1.12))
    # f5
    o.append(r'\newpage\subsection{\texorpdfstring{$f_5$}{f5}}' '\n')
    o.append(hand(name(5, 2), IT[(5, 2)], 4, fac=False))
    g3 = IT[(5, 3)]
    kd = kfact_den(g3)
    o.append(r'\subsubsection*{$f_5^{\circ 3} = f_5(f_5(f_5(x)))$: 65 terms}' '\n'
             r'The last column is what is left of the denominator after multiplying $c_k$ by $k! = 1\cdot2\cdots k$; it is'
             r' discussed in Section~\ref{sec:kfact}. Shaded rows are the powers $x^{8i+1}$. The whole polynomial written out'
             r' in the hand form is in Appendix~\ref{app:f53}.' '\n'
             + longtable('crlll', 5, r'power & \multicolumn{1}{c}{numerator} & denominator & \multicolumn{1}{c}{$\approx c_k$} & den.\ of $k!\,c_k$',
                         coeff_rows(g3, lambda k, c: f'${pw23(2 ** kd[k][0] * 3 ** kd[k][1])}$', lambda k: k % 8 == 1),
                         stretch=1.12))
    o.append(r'\subsubsection*{$f_5^{\circ 4}$: 257 terms}' '\n'
             r'The numerators now have up to ' + str(max(len(str(c.numerator)) for c in IT[(5, 4)])) +
             r' digits, so here the coefficients are shown to five significant digits; the exact values are in'
             r' Appendix~\ref{app:f54}.' '\n' + approx_grid(IT[(5, 4)]))
    return ''.join(o)

# =============================================================== 3  the coordinate y = x + 1
def poly_tex(P, var='y', den=None):
    t = []
    for j in range(len(P) - 1, -1, -1):
        c = P[j]
        if c == 0:
            continue
        v = '' if j == 0 else (var if j == 1 else f'{var}^{{{j}}}')
        t.append((G(c) if (c != 1 or j == 0) else '') + v)
    s = ' + '.join(t)
    return s if den is None else rf'\frac{{{s}}}{{{den}}}'

def sec_shift():
    T = {m: shift_poly(m) for m in MS}
    assert T[3] == [3, 0, 1] and T[4] == [8, 3, 0, 1] and T[5] == [33, 8, 6, 0, 1]
    trows = [rf'$f_{m}$ & $T_{m}(y) = \displaystyle {poly_tex(T[m], den=factorial(m - 1))}$ & '
             rf'${factorial(m - 1)} = {"\\cdot".join(str(i) for i in range(1, m))}$' for m in MS]
    erows = [rf'$f_{m}$ & ' + ' & '.join(rf'${expo(m, n)}$' for n in NS) + rf' & $e_{{n+1}} = {m - 1}\,e_n + 1$' for m in MS]
    # worked example: f4 o 2
    P, D = CH[4][0]
    assert (P, D) == ([8, 3, 0, 1], 6)
    P2, P3 = mul(P, P), mul(mul(P, P), P)
    P2n, D2 = CH[4][1]
    assert add(add(P3, [108 * x for x in P]), [1728]) == P2n and D2 == 1296
    wrows = []
    for j in range(len(P3)):
        cell = lambda L: f'${G(L[j])}$' if j < len(L) and L[j] else ('$0$' if j < len(L) else '')
        wrows.append(rf'$y^{{{j}}}$ & ' + ' & '.join([cell(P), cell(P2), cell(P3), cell([108 * x for x in P]), cell([1728]),
                                                     rf'$\mathbf{{{G(P2n[j])}}}$']))
    work = tab('c|rrrrr|r', r'power & $P$ & $P^2$ & $P^3$ & $108\,P$ & $1728$ & $P_2 = P^3 + 108P + 1728$', wrows, stretch=1.15)
    # back to x
    n9 = len(P2n)
    brows = []
    for j in range(n9):
        brows.append(rf'$y^{{{j}}}$: \ ${G(P2n[j])}$ & ' + ' & '.join(f'${G(P2n[j] * comb(j, k))}$' if k <= j and P2n[j] else ''
                                                                        for k in range(n9)))
    Nx = [sum(P2n[j] * comb(j, k) for j in range(k, n9)) for k in range(n9)]
    brows.append(r'\midrule sum & ' + ' & '.join(f'${G(v)}$' for v in Nx))
    Nx2 = Nx[:]; Nx2[0] -= 1296
    assert [F(v, 1296) for v in Nx2] == IT[(4, 2)]
    brows.append(r'$-\,1296$ at $x^0$ & ' + ' & '.join(rf'\D{{{k}}}{{$\mathbf{{{G(v)}}}$}}' for k, v in enumerate(Nx2)))
    back = (r'\begin{center}{\small\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|' + 'r' * n9 + r'}\toprule '
            + 'from & ' + ' & '.join(rf'\D{{{k}}}{{${xk(k)}$}}' for k in range(n9)) + r'\\\midrule' '\n'
            + '\\\\\n'.join(brows) + r'\\\bottomrule\end{tabular}}\end{center}' '\n')
    # f3 in s = y^2
    srows = []
    for n in NS:
        Pn, Dn = CH[3][n - 1]
        Ps = Pn[0::2]
        srows.append(rf'${fo(3, n)}$ & $\displaystyle {poly_tex(Ps, "s")}$ & $2^{{{expo(3, n)}}}$')
    return (r'\newpage\section{A better coordinate: \texorpdfstring{$y = x + 1$}{y = x + 1}}\label{sec:shift}' '\n'
            r'Put $y = x + 1$ and write $f_m$ in this coordinate: $T_m(y) = f_m(y - 1) + 1$. Then' '\n'
            r'\[f_m^{\circ n}(x) = T_m^{\circ n}(x + 1) - 1,\]' '\n'
            r'and the $T_m$ are much simpler than the $f_m$: integer polynomials over $(m-1)!$.' '\n'
            + tab('lll', r'& in the coordinate $y = x+1$ & $(m-1)!$', trows, stretch=1.9) +
            r'Notice that $T_m$ has no $y^{m-2}$ term (the second-highest power), and $T_3$ has only even powers.' '\n'
            r'\subsection{One denominator per iterate}' '\n'
            r'Write $T_m^{\circ n}(y) = P_n(y)/D_n$. Substituting $y = P/D$ into $T_m$ gives the recurrences' '\n'
            r'\begin{align*}' '\n'
            r'f_3:&\quad P^{\prime} = P^2 + 3D^2, & D^{\prime} &= 2D^2,\\' '\n'
            r'f_4:&\quad P^{\prime} = P^3 + 3D^2P + 8D^3, & D^{\prime} &= 6D^3,\\' '\n'
            r'f_5:&\quad P^{\prime} = P^4 + 6D^2P^2 + 8D^3P + 33D^4, & D^{\prime} &= 24D^4,' '\n'
            r'\end{align*}' '\n'
            r'starting from $P = y$, $D = 1$. So $P_n$ always has integer coefficients and' '\n'
            r'\[D_n = \bigl((m-1)!\bigr)^{e_n} = \bigl(1 \cdot 2 \cdots (m-1)\bigr)^{e_n} = 1^{e_n}\,2^{e_n}\cdots(m-1)^{e_n},\]' '\n'
            r'with the exponents' '\n'
            + tab('lccccl', r'& $e_1$ & $e_2$ & $e_3$ & $e_4$ & rule', erows) +
            r'\begin{keybox}[title={Consequences}]' '\n'
            r'\begin{enumerate}[leftmargin=*]' '\n'
            r'\item Every coefficient of $f_m^{\circ n}$ is a whole number divided by $D_n$: $c_k = N_k/D_n$, where $N_k$ is the'
            r' coefficient of $x^k$ in $P_n(x+1) - D_n$. All the denominators $2^a3^b$ of Section~\ref{sec:iterates} divide $D_n$,'
            r' and the top coefficient is exactly $c_N = 1/D_n$.' '\n'
            r'\item The second-highest power is missing in every $P_n$: $P_n$ has no $y^{N-1}$ term (for $f_4$ and $f_5$ it is the only'
            r' missing power; $f_3$ keeps only the even powers). The reason: $P$ has no $y^{N-1}$ term, so neither does the leading'
            r' piece $P^{m-1}$, and the other pieces have lower degree.' '\n'
            r'\item Going back to $x$, the missing power gives $N_{N-1} = N \cdot N_N$, i.e.\ $c_{N-1} = N\,c_N$: the last two'
            r' coefficients are always $\tfrac{N}{D_n}$ and $\tfrac1{D_n}$.' '\n'
            r'\end{enumerate}' '\n'
            r'\end{keybox}' '\n'
            r'\subsection{\texorpdfstring{Worked example: $f_4(f_4(x))$ in columns}{Worked example: f4(f4(x)) in columns}}' '\n'
            r'Start from $P = y^3 + 3y + 8$ and $D = 6$. Then $P_2 = P^3 + 3\cdot 36\,P + 8 \cdot 216 = P^3 + 108\,P + 1728$ and'
            r' $D_2 = 6 \cdot 6^3 = 1296$. Each column is one polynomial, each row one power of $y$; the last column is the sum.' '\n'
            + work +
            r'Back to $x$: $y^j = (x+1)^j$ spreads the coefficient of $y^j$ over $x^0, \dots, x^j$ with the binomial numbers'
            r' $\binom{j}{k}$ (Pascal'"'"r's triangle). Adding each column and taking $1296$ away at $x^0$ gives the numerators of'
            r' $f_4(f_4(x))$ over $1296$, the same as in Section~\ref{sec:iterates}:' '\n'
            + back +
            r'\subsection{\texorpdfstring{$f_3$ in $s = y^2$}{f3 in s = y\^{}2}}' '\n'
            r'Because $T_3(y) = (y^2 + 3)/2$ has only even powers, the iterates of $f_3$ are polynomials in $s = y^2 = (x+1)^2$:' '\n'
            + tab('lll', r'& $P_n$ & $D_n$', srows, stretch=1.5))

# =============================================================== 4  structure along the orbit
def mean_power(g):
    return sum(k * c for k, c in enumerate(g)) / sum(g)

def sec_orbit():
    rows = []
    for m in MS:
        o = ORB[m]
        for n in (2, 3, 4):
            g = IT[(m, n)]
            assert g[0] == o[n] and sum(g) == o[n + 1]
            prodc1 = F(1)
            for i in range(n):
                prodc1 *= fval(m - 1, o[i])
            assert g[1] == prodc1
            # second coefficient recursion
            gp = IT[(m, n - 1)]
            assert g[2] == fval(m - 1, o[n - 1]) * gp[2] + F(1, 2) * fval(m - 2, o[n - 1]) * gp[1] ** 2 or n == 1
            assert all(g[k] ** 2 > g[k - 1] * g[k + 1] for k in range(1, len(g) - 1))
            mu = mean_power(g)
            mu_orbit = F(1)
            for i in range(1, n + 1):
                mu_orbit *= fval(m - 1, o[i])
            assert mu == mu_orbit / o[n + 1]
            kst = max(range(len(g)), key=lambda k: g[k])
            if n >= 3:
                assert kst in (round(mu), round(mu) - 1)
            rows.append(rf'${fo(m, n)}$ & ${len(g) - 1}$ & ${approx(g[0], 5)}$ & ${approx(sum(g), 5)}$ & ${approx(g[1], 5)}$ & '
                        rf'${float(mu):.2f}$ & ${kst}$ & ${approx(g[kst], 4)}$')
    table = tab('lrrrrrrr', r'iterate & $N$ & $c_0$ & $\sum c_k$ & $c_1$ & $\mu$ & peak at & largest $c_k$', rows, stretch=1.2)
    # charts
    panels = []
    for m, n in ((3, 4), (4, 4), (5, 4)):
        g = IT[(m, n)]
        mu = float(mean_power(g)); kst = max(range(len(g)), key=lambda k: g[k])
        pts = ' '.join(f'({k},{log10(float(c)):.4f})' for k, c in enumerate(g))
        lo = floor(min(log10(float(c)) for c in g) / 10) * 10
        hi = log10(float(g[kst])); top = hi + 0.16 * (hi - lo); lab = lo + 0.05 * (hi - lo)
        panels.append(
            r'\begin{tikzpicture}\begin{axis}[width=5.5cm,height=5.0cm,xmin=0,xmax=' + str(len(g) - 1) + ',ymin=' + str(lo) +
            r',ymax=' + f'{top:.1f}' + r',axis lines=left,tick label style={font=\scriptsize},label style={font=\small},'
            r'xlabel={power $k$},ylabel={$\log_{10} c_k$},title={\small $' + fo(m, n) + r'$},grid=major,grid style={gray!15},'
            r'axis line style={gray!60}]'
            r'\addplot[accent,thick] coordinates {' + pts + '};'
            + rf'\addplot[warm,dashed,thick] coordinates {{({mu:.3f},{lo}) ({mu:.3f},{top:.1f})}};'
            + rf'\addplot[only marks,mark=*,mark size=2pt,ink] coordinates {{({kst},{log10(float(g[kst])):.4f})}};'
            + rf'\node[anchor=south west,font=\scriptsize,text=warm!80!black] at (axis cs:{mu:.3f},{lab:.1f}) {{\,$\mu = {mu:.2f}$}};'
            r'\end{axis}\end{tikzpicture}')
    return (r'\newpage\section{Structure along the orbit of 0}\label{sec:orbit}' '\n'
            r'Because $f_m^{\prime} = f_{m-1}$, $f_{m-1}^{\prime} = f_{m-2}$, \dots, Taylor'"'"r's formula around any point $c$ is short:' '\n'
            r'\[f_m(c + u) = f_m(c) + f_{m-1}(c)\,u + f_{m-2}(c)\,\frac{u^2}{2!} + \dots + f_1(c)\,\frac{u^{m-1}}{(m-1)!}.\]' '\n'
            r'Taking $c$ to be the orbit points $c_0 = 0, c_1 = 1, c_2, \dots$ gives exact facts about the coefficients of every iterate'
            r' $f_m^{\circ n}(x) = \sum_k c_k x^k$:' '\n'
            r'\begin{keybox}[title={Exact facts (checked for every iterate)}]' '\n'
            r'\begin{enumerate}[label=(\alph*),leftmargin=*]' '\n'
            r'\item \textbf{Constant term:} $c_0 = f_m^{\circ n}(0)$ is the orbit point $c_n$.' '\n'
            r'\item \textbf{Check-sum:} $c_0 + c_1 + \dots + c_N = f_m^{\circ n}(1)$ is the next orbit point $c_{n+1}$.' '\n'
            r'\item \textbf{Coefficient of $x$} (chain rule at $0$): $c_1 = f_{m-1}(c_0)\,f_{m-1}(c_1)\cdots f_{m-1}(c_{n-1})$, a product along the orbit.' '\n'
            r'\item \textbf{Coefficient of $x^2$} from the previous iterate: $c_2^{\text{new}} = f_{m-1}(c_{n-1})\,c_2^{\text{old}} + \tfrac12 f_{m-2}(c_{n-1})\,\bigl(c_1^{\text{old}}\bigr)^2$.' '\n'
            r'\item \textbf{Top:} $c_N = 1/D_n$ and $c_{N-1} = N\,c_N$ (Section~\ref{sec:shift}).' '\n'
            r'\item \textbf{Shape:} the coefficients are log-concave, $c_k^2 > c_{k-1}c_{k+1}$: they rise to one peak and then fall.' '\n'
            r'\item \textbf{Average power:} weighting each power $k$ by $c_k$, the average is exactly' '\n'
            r'\[\mu = \frac{\sum k\,c_k}{\sum c_k} = \frac{(f_m^{\circ n})^{\prime}(1)}{f_m^{\circ n}(1)} = \frac{f_{m-1}(c_1)\,f_{m-1}(c_2)\cdots f_{m-1}(c_n)}{c_{n+1}},\]' '\n'
            r'and from the third composition on the largest coefficient is at the power nearest to $\mu$ or one below it.' '\n'
            r'\end{enumerate}' '\n'
            r'\end{keybox}' '\n'
            r'\subsection*{The facts in numbers}' '\n' + table +
            r'\subsection*{The shape of the coefficients}' '\n'
            r'On a log scale each iterate is a single smooth hill; the dashed line is $\mu$, the dot the largest coefficient.' '\n'
            r'\begin{center}' + r'\hfill'.join(panels) + r'\end{center}' '\n')

# =============================================================== 5  arithmetic: k! and the numerators
def levels(m, n, q):
    """2-adic level of den(k! c_k) on the blocks k = q i + 2 .. q i + q (asserted constant)"""
    g = IT[(m, n)]
    kd = kfact_den(g)
    N = len(g) - 1
    out = []
    for i in range(N // q):
        vals = {kd[k][0] for k in range(q * i + 2, q * i + q + 1)}
        assert len(vals) == 1, (m, n, i)
        out.append(vals.pop())
    return out

def sec_kfact():
    L5 = {n: levels(5, n, 8) for n in (2, 3, 4)}
    L3 = {n: levels(3, n, 4) for n in (2, 3, 4)}
    assert L5[2] == [1, 0] and L5[3] == [11, 10, 8, 7, 4, 3, 1, 0]
    assert L3[2] == [0] and L3[3] == [1, 0] and L3[4] == [4, 3, 1, 0]
    sh5 = {3: (10, 7, 3, 0), 4: (46, 31, 15, 0)}
    for n in (3, 4):
        q = len(L5[n]) // 4
        assert L5[n] == [x + s for s in sh5[n] for x in L5[n - 1]] and q == len(L5[n - 1])
    for n, s in ((3, 3), (4, 15)):
        assert sh5[n] == (3 * s + 1, 2 * s + 1, s, 0)
    sh3 = {3: (1, 0), 4: (3, 0)}
    for n in (3, 4):
        assert L3[n] == [x + s for s in sh3[n] for x in L3[n - 1]]
    # integers at the top, 3s gone
    for (m, n), (first_int, no3) in {(5, 2): (9, None), (5, 3): (57, 32), (5, 4): (249, 135)}.items():
        kd = kfact_den(IT[(m, n)])
        N = len(kd) - 1
        assert first_int == N - 7 and all(kd[k] == (0, 0) for k in range(first_int, N + 1)) and kd[first_int - 1] != (0, 0)
        if no3:
            assert all(kd[k][1] == 0 for k in range(no3, N + 1)) and kd[no3 - 1][1] > 0
    g3 = IT[(5, 3)]
    da = [two3(c.denominator)[0] for c in g3]
    t5 = (r'\begin{center}{\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{l|' + 'c' * 8 + r'|l}\toprule'
          r' blocks of 8 powers & \multicolumn{8}{c|}{level (power of 2 left in $k!\,c_k$)} & \\\midrule' '\n'
          + r'$f_5^{\circ 2}$, $k = 2..16$ & ' + ' & '.join(f'${x}$' for x in L5[2]) + r' & & & & & & & \\' '\n'
          + r'$f_5^{\circ 3}$, $k = 2..64$ & ' + ' & '.join(f'${x}$' for x in L5[3]) + r' & $= (1,0) + 10,\ 7,\ 3,\ 0$\\' '\n')
    for qd in range(4):
        part = L5[4][8 * qd: 8 * qd + 8]
        lab = rf'$f_5^{{\circ 4}}$, $k = {64 * qd + 2}..{64 * qd + 64}$'
        t5 += lab + ' & ' + ' & '.join(f'${x}$' for x in part) + rf' & $= f_5^{{\circ 3}}\text{{ levels}} + {sh5[4][qd]}$\\' '\n'
    t5 += r'\bottomrule\end{tabular}}\end{center}' '\n'
    t3 = tab('lcccc', r'blocks of 4 powers & \multicolumn{4}{c}{level}',
             [r'$f_3^{\circ 2}$, $k = 2..4$ & $0$ & & &', r'$f_3^{\circ 3}$, $k = 2..8$ & $1$ & $0$ & &',
              r'$f_3^{\circ 4}$, $k = 2..16$ & $4$ & $3$ & $1$ & $0$'])
    return (r'\section{The denominators are essentially \texorpdfstring{$k!$}{k!}}\label{sec:kfact}' '\n'
            r'In lowest terms every coefficient has a denominator $2^a3^b$, and these grow quickly with the power: in $f_5^{\circ 3}$'
            r' the power of $2$ runs ' + ', '.join(str(x) for x in da[:9]) + r', \dots\ up to $63$. Most of that growth is'
            r' just $k! = 1\cdot2\cdots k$. Multiply $c_k$ by $k!$ (this is the $k$-th derivative of the iterate at $0$) and look'
            r' at what is left of the denominator; for $f_5^{\circ 3}$ it is the last column of the table in Section~\ref{sec:iterates}.' '\n'
            r'\begin{keybox}[title={What is left in $k!\,c_k$}]' '\n'
            r'\begin{itemize}[leftmargin=*]' '\n'
            r'\item \textbf{Blocks.} For $f_5$ the power of $2$ left in $k!\,c_k$ is the same for all seven powers'
            r' $k = 8i+2, \dots, 8i+8$; only the single power $k = 8i+1$ in between differs. For $f_3$ the same holds with blocks'
            r' of four ($k = 4i+2, 4i+3, 4i+4$).' '\n'
            r'\item \textbf{Self-similar levels.} The block levels of the next composition are the levels of the previous one,'
            r' repeated with shifts: $(11, 10, 8, 7, 4, 3, 1, 0)$ for $f_5^{\circ 3}$ is $(1, 0)$ shifted by $10, 7, 3, 0$; and the'
            r' 32 levels of $f_5^{\circ 4}$ are those eight shifted by $46, 31, 15, 0$. Both shift lists have the form'
            r' $(3s+1,\ 2s+1,\ s,\ 0)$, with $s = 3$ and $s = 15$. For $f_3$: $(1, 0) = (0) + 1, 0$ and $(4, 3, 1, 0) = (1, 0) + 3, 0$.' '\n'
            r'\item \textbf{The top is whole.} The last eight values $k!\,c_k$ ($k = N-7, \dots, N$) are whole numbers in every'
            r' $f_5^{\circ n}$: from $x^9$ in $f_5^{\circ 2}$, $x^{57}$ in $f_5^{\circ 3}$, $x^{249}$ in $f_5^{\circ 4}$.' '\n'
            r'\item \textbf{The 3s go first.} No power of $3$ is left from $x^{32}$ on in $f_5^{\circ 3}$ and from $x^{135}$ on in $f_5^{\circ 4}$.' '\n'
            r'\end{itemize}' '\n'
            r'\end{keybox}' '\n'
            r'\subsection*{\texorpdfstring{The block levels for $f_5$}{The block levels for f5}}' '\n' + t5 +
            r'\subsection*{\texorpdfstring{The block levels for $f_3$}{The block levels for f3}}' '\n' + t3 +
            r'\begin{notebox}[title={Status}]' '\n'
            r'All of this is checked exactly for every iterate in this paper. Why the blocks have length $8$ for $f_5$'
            r' and $4$ for $f_3$, and where the shifts come from, is not proved here. For $f_4$ and for the prime $3$ the'
            r' leftover denominators have a similar but less regular structure.' '\n'
            r'\end{notebox}' '\n')

def sec_numerators():
    g = IT[(5, 4)]
    nums = [c.numerator for c in g]
    rnd = random.Random(20261107)
    ctrl = [n + 6 * rnd.randrange(10 ** (len(str(n)) - 2), 10 ** (len(str(n)) - 1)) if n > 10 ** 6 else None for n in nums]
    big = [i for i, n in enumerate(nums) if n > 10 ** 6]
    # 1 primes
    is_p = [sympy.isprime(nums[i]) for i in big]
    cop6 = [i for i in big if nums[i] % 2 and nums[i] % 3]
    expect = sum(3 / log(nums[i]) for i in cop6)
    ctrl_p = sum(sympy.isprime(ctrl[i]) for i in big)
    # 2 previous prime
    def gaps(lst):
        out = []
        for n in lst:
            out.append((n - sympy.prevprime(n)) / log(n))
        out.sort()
        return out[len(out) // 2]
    med_num = gaps([nums[i] for i in big])
    med_ctrl = gaps([ctrl[i] for i in big])
    ex = 156470736390634402031070015007105
    assert ex in nums
    exp_prev = sympy.prevprime(ex)
    assert ex - exp_prev == 12
    # 3 small primes
    div = {p: sum(nums[i] % p == 0 for i in big) / len(big) for p in (5, 7, 11, 13)}
    gam = [vp(nums[i], 5) for i in big]
    # 4 removing small primes
    primes = list(sympy.primerange(2, 10 ** 5))
    def smooth_digits(n):
        r = n
        for p in primes:
            if r % p == 0:
                while r % p == 0:
                    r //= p
        return log10(n) - log10(r)
    sv_num = sum(smooth_digits(nums[i]) for i in big) / len(big)
    sv_ctrl = sum(smooth_digits(ctrl[i]) for i in big) / len(big)
    maxd = max(len(str(n)) for n in nums)
    assert abs(sum(is_p) - expect) < 3 * expect ** 0.5 + 1          # consistent with random
    assert abs(med_num - med_ctrl) < 0.35
    assert all(abs(div[p] - 1 / p) < 3 * (1 / p / len(big)) ** 0.5 for p in div)
    assert abs(sv_num - sv_ctrl) < 1.5
    rows = [rf'numerators that are prime & ${sum(is_p)}$ of ${len(big)}$ & expected for random integers: $\approx {expect:.1f}$; controls: ${ctrl_p}$',
            rf'distance down to the previous prime, $\div \ln N$ (median) & ${med_num:.2f}$ & controls: ${med_ctrl:.2f}$',
            rf'divisible by $5$ / $7$ / $11$ / $13$ & ${div[5] * 100:.0f}\,\%$ / ${div[7] * 100:.0f}\,\%$ / ${div[11] * 100:.0f}\,\%$ / ${div[13] * 100:.0f}\,\%$'
            rf' & random: $20$ / $14$ / $9$ / $8\,\%$',
            rf'largest power of $5$ in a numerator & $5^{{{max(gam)}}}$ & ',
            rf'digits removed by taking out all primes $< 10^5$ (average) & ${sv_num:.1f}$ & controls: ${sv_ctrl:.1f}$']
    return (r'\newpage\section{The numerators}\label{sec:numerators}' '\n'
            r'The numerators are the long part: in $f_5^{\circ 4}$ they have up to ' + str(maxd) + r' digits. Several ideas for'
            r' shortening them or finding structure in them were tested on the ' + str(len(big)) + r' numerators of $f_5^{\circ 4}$'
            r' with more than six digits, each against \emph{controls}: integers of the same size and the same remainder'
            r' after division by $6$, chosen at random.' '\n'
            + tab('p{6.2cm}lp{5.4cm}', r'test & numerators & comparison', rows, size=r'\small', stretch=1.3) +
            r'\begin{itemize}' '\n'
            r'\item \textbf{Close to a prime?} Every integer is a prime plus a small correction: the typical distance down to the'
            r' previous prime is about $\ln N$ (about $2.3$ times the number of digits). For example' '\n'
            rf'\[{G(ex)} = {G(exp_prev)} + 12,\]' '\n'
            r'a correction of $12$ for a $33$-digit number ($\ln N \approx ' + f'{log(ex):.0f}' + r'$), which is typical, not special.'
            r' The numerators behave exactly like the controls.' '\n'
            r'\item \textbf{Splitting off $2$, $3$, $5$, $7$, \dots} Writing a coefficient as $u \cdot 2^\alpha 3^\beta 5^\gamma$:'
            r' $\alpha$ and $\beta$ are the (negative) powers in the denominator, $\gamma \ge 0$ always (a $5$ never appears in a'
            r' denominator, so it can only sit in the numerator). Taking out every prime below $10^5$ shortens a numerator by'
            r' only about as many digits as it does for random integers.' '\n'
            r'\end{itemize}' '\n'
            r'\begin{notebox}[title={Conclusion}]' '\n'
            r'The digits of the numerators are real information: there is no hidden prime structure and no factor that'
            r' shortens them. The compact exact description of an iterate is the recurrence of Section~\ref{sec:shift} and the'
            r' $k!$ structure of Section~\ref{sec:kfact}, not the digits.' '\n'
            r'\end{notebox}' '\n')

# =============================================================== 6  adding the terms at x = 1
def slash(q):
    return G(q.numerator) if q.denominator == 1 else f'{G(q.numerator)}/{G(q.denominator)}'

def sum_table(g, D, Dtex, places, size=r'\small'):
    T = sum(g); s = F(0); rows = []
    for k, c in enumerate(g):
        s += c
        miss = T - s
        rows.append(rf'\D{{{k}}}{{${xk(k)}$}} & \D{{{k}}}{{${slash(c)}$}} & \D{{{k}}}{{${G(int(c * D))}$}} & ${G(int(s * D))}$ & '
                    rf'${ndec(s, places)}$ & ${approx(miss, 3) if miss else "0"}$ & ${pct(s / T)}$')
    head = (rf'power & term & $\times {Dtex}$ & running sum $\times {Dtex}$ & running sum & still missing & reached')
    return tab('c|r|r|r|l|l|r', head, rows, size=size, stretch=1.38)

def sec_sums():
    T = {(m, n): sum(IT[(m, n)]) for m in MS for n in NS}
    for m in MS:
        for n in NS:
            assert T[(m, n)] == ORB[m][n + 1]
    # denominators of totals
    for n in range(1, 6):
        assert ORB[3][n + 1].denominator == 2 ** expo(3, n)
        assert ORB[4][n + 1].denominator == 3 ** expo(4, n)
        assert ORB[5][n + 1].denominator == 24 ** expo(5, n)
    # f3: sums of two squares
    sq = []
    for n in range(1, 5):
        p, d = ORB[3][n].numerator, ORB[3][n].denominator
        nxt = ORB[3][n + 1]
        assert nxt.numerator == (p + d) ** 2 + d ** 2 and nxt.denominator == 2 * d * d
        sq.append(rf'{G(nxt.numerator)} = {G(p + d)}^2 + {G(d)}^2')
    # fixed points
    r4 = [r for r in sympy.Poly([1, 3, 0, 6], sympy.Symbol('x')).nroots() if abs(sympy.im(r)) < 1e-12]
    assert len(r4) == 1
    x4 = float(r4[0]); slope4 = 1 + x4 + x4 * x4 / 2
    assert -3.4921 < x4 < -3.4919 and 3.60 < slope4 < 3.61
    # summary rows
    srows = []
    for m in MS:
        dnm = {3: r'2^{e_n}', 4: r'3^{e_n}', 5: r'24^{e_n}'}[m]
        for n in (2, 3, 4):
            g = IT[(m, n)]; tot = T[(m, n)]; N = len(g) - 1
            run, k50, k99 = F(0), None, None
            for k, c in enumerate(g):
                run += c
                if k50 is None and run / tot >= F(1, 2): k50 = k + 1
                if k99 is None and run / tot >= F(99, 100): k99 = k + 1
            upper = sum(g[k] for k in range(N // 2 + 1, N + 1)) / tot
            srows.append(rf'${fo(m, n)}$ & ${N + 1}$ & ${approx(tot, 6)}$ & ${pw23(tot.denominator) if tot.denominator > 1 else 1}$ & ${k50}$ & ${k99}$ & ${approx(upper * 100, 2)}\,\%$')
    summary = tab('lrrlrrr', r'iterate & terms & total $\approx$ & den.\ of total & terms for $50\,\%$ & for $99\,\%$ & upper half of powers', srows, stretch=1.2)
    # charts for f4 o 3
    g = IT[(4, 3)]; tot = T[(4, 3)]; s = F(0); a, b = [], []
    for k, c in enumerate(g):
        s += c; a.append(f'({k},{float(s):.6f})')
        if s != tot: b.append(f'({k},{float(tot - s):.6e})')
    common = (r'width=7.6cm,height=5.8cm,xmin=-0.6,xmax=27.6,xtick={0,3,...,27},xlabel={terms added, up to $x^k$},'
              r'axis lines=left,tick label style={font=\scriptsize},label style={font=\small},grid=major,grid style={gray!15},axis line style={gray!60}')
    left = (r'\begin{tikzpicture}\begin{axis}[' + common + r',ymin=0,ymax=290,ytick distance=50,ylabel={running sum},title={\small running sum}]'
            + rf'\addplot[gray,dashed,thick,domain=-0.6:27.6] {{{float(tot)}}};'
            + rf'\node[anchor=south east,font=\scriptsize,text=quiet,fill=white,inner sep=1.5pt] at (axis cs:27.4,{float(tot) + 4}) {{limit $\approx {ndec(tot, 4)}$}};'
            + r'\addplot[accent,thick,mark=*,mark size=1.5pt] coordinates {' + ' '.join(a) + r'};\end{axis}\end{tikzpicture}')
    right = (r'\begin{tikzpicture}\begin{semilogyaxis}[' + common + r',ymin=1e-11,ymax=1e3,ytick={1e-10,1e-8,1e-6,1e-4,1e-2,1,1e2},'
             r'ylabel={still missing (log scale)},title={\small what is still missing}]'
             r'\addplot[warm,thick,mark=*,mark size=1.5pt] coordinates {' + ' '.join(b) + r'};\end{semilogyaxis}\end{tikzpicture}')
    # share chart for the fourth compositions
    series = []
    styles = {3: 'accent,thick,mark=*,mark size=1.3pt', 4: 'warm,thick,dashed', 5: 'ink,thick,dotted'}
    for m in MS:
        g = IT[(m, 4)]; tot = T[(m, 4)]; N = len(g) - 1; s = F(0); pts = ['(0,0)']
        for k, c in enumerate(g):
            s += c; pts.append(f'({(k + 1) / (N + 1):.4f},{float(s / tot) * 100:.3f})')
        series.append(r'\addplot[' + styles[m] + '] coordinates {' + ' '.join(pts) + '};' + r'\addlegendentry{$' + fo(m, 4) + r'$ (' + str(N + 1) + ' terms)}')
    share = (r'\begin{center}\begin{tikzpicture}\begin{axis}[width=11cm,height=6.2cm,xmin=0,xmax=1,ymin=0,ymax=102,'
             r'xlabel={share of the terms added, lowest powers first},ylabel={share of the total (\%)},axis lines=left,'
             r'tick label style={font=\scriptsize},label style={font=\small},grid=major,grid style={gray!15},axis line style={gray!60},'
             r'legend pos=south east,legend style={font=\small,draw=gray!40},xtick={0,0.25,0.5,0.75,1},xticklabels={0,25\,\%,50\,\%,75\,\%,100\,\%}]'
             + ''.join(series) + r'\end{axis}\end{tikzpicture}\end{center}' '\n')
    # f4 o 3 numbers used in text
    g43 = IT[(4, 3)]; T43 = T[(4, 3)]
    assert T43 == F(401494028, 1594323) and T43 * 6 ** 13 == 2 ** 13 * 401494028
    tail43 = sum(g43[14:])
    o = ORB
    return (r'\newpage\section{Adding the terms at \texorpdfstring{$x = 1$}{x = 1}}\label{sec:sums}' '\n'
            r'\begin{keybox}[title={Assumption: $x = 1$}]' '\n'
            r'Every power $x^k$ equals $1$, so each iterate becomes a plain sum of its coefficients. The terms are added one at a'
            r' time, lowest power first, to see what the sum approaches. By fact (b) of Section~\ref{sec:orbit} the answer is'
            r' always the next point of the orbit of $0$: $f_m^{\circ n}(1) = c_{n+1}$.' '\n'
            r'\end{keybox}' '\n'
            r'\subsection{\texorpdfstring{$f_3(f_3(x))$ and $f_3(f_3(f_3(x)))$}{f3(f3(x)) and f3(f3(f3(x)))}}' '\n'
            + sum_table(IT[(3, 2)], 8, '8', 6) +
            r'The sum approaches $\frac{53}{8} = 6.625$. With $9$ terms:' '\n'
            + sum_table(IT[(3, 3)], 128, '128', 7) +
            r'The sum approaches $\frac{3785}{128} = 29.5703125$. Every running sum is a finite decimal, because all'
            r' denominators are powers of $2$.' '\n'
            r'\newpage\subsection{\texorpdfstring{$f_4(f_4(f_4(x)))$: 28 terms}{f4(f4(f4(x))): 28 terms}}' '\n'
            + sum_table(g43, 6 ** 13, '6^{13}', 6, size=r'\footnotesize') +
            r'The sum is $\dfrac{' + G(int(T43 * 6 ** 13)) + r'}{6^{13}} = \dfrac{2^{13}\cdot' + G(T43.numerator) + r'}{2^{13}\cdot 3^{13}} = \dfrac{'
            + G(T43.numerator) + r'}{' + G(T43.denominator) + r'} \approx ' + ndec(T43, 7) + r'$: all the $2$s cancel.'
            r' The upper fourteen powers $x^{14}, \dots, x^{27}$ together add only $\approx ' + ndec(tail43, 3) + r'$.' '\n'
            r'\begin{center}' + left + r'\hfill' + right + r'\end{center}' '\n'
            r'What is still missing shrinks faster and faster: each new term divides it by a growing factor, so the right-hand'
            r' curve bends down on the log scale instead of being a straight line.' '\n'
            r'\subsection{All iterates}' '\n'
            + summary +
            r'The same picture for the three fourth compositions: the low powers carry almost everything.' '\n' + share +
            r'\subsection{What the totals approach}' '\n'
            r'\begin{enumerate}[leftmargin=*]' '\n'
            r'\item \textbf{The total is the next orbit point,} and each total is $f_m$ of the one before, e.g.' '\n'
            r'\[f_3(\tfrac{53}{8}) = 1 + \tfrac{53}{8} + \tfrac12\bigl(\tfrac{53}{8}\bigr)^2 = \tfrac{3785}{128}, \qquad'
            r' f_4(\tfrac{841}{81}) = 1 + \tfrac{841}{81} + \tfrac12\bigl(\tfrac{841}{81}\bigr)^2 + \tfrac16\bigl(\tfrac{841}{81}\bigr)^3 = \tfrac{'
            + G(T43.numerator) + '}{' + G(T43.denominator) + r'}.\]' '\n'
            r'\item \textbf{Denominators of the totals.} For $f_3$ they are $2^{e_n}$, the full $D_n$. For $f_4$ all the $2$s cancel'
            r' and only $3^{e_n}$ is left ($3, 3^4, 3^{13}, 3^{40}$): if a total is $p/d$, the next numerator'
            r' $p^3 + 3p^2d + 6pd^2 + 6d^3$ is always even. For $f_5$ nothing cancels: the totals have the full $24^{e_n}$.' '\n'
            r'\item \textbf{$f_3$ totals are sums of two squares.} If a total is $p/d$, the next is $\bigl((p+d)^2 + d^2\bigr)/(2d^2)$:' '\n'
            r'\[' + r',\quad '.join(sq) + r'.\]' '\n'
            r'\item \textbf{No finite limit as the compositions continue.} A limit would be a fixed point $f_m(x) = x$.'
            r' For $f_3$ this is $\tfrac12x^2 + 1 = 0$ and for $f_5$ it is $x^4 + 4x^3 + 12x^2 + 24 = 0$; neither has a real solution'
            r' (the second because $x^4 + 4x^3 + 12x^2 = x^2\bigl((x+2)^2 + 8\bigr) \ge 0$). For $f_4$, $x^3 + 3x^2 + 6 = 0$ has the'
            rf' real solution $x \approx {x4:.4f}$, but it is negative and repelling (slope $f_3(x) \approx {slope4:.2f}$), and every'
            r' orbit point lies above it. So the totals grow without bound:' '\n'
            r'\begin{center}{\small\renewcommand{\arraystretch}{1.3}\begin{tabular}{lllllll}\toprule'
            r' & $c_1$ & $c_2$ & $c_3$ & $c_4$ & $c_5$ & $c_6$\\\midrule' '\n'
            + '\\\\\n'.join(rf'$f_{m}$ & ' + ' & '.join(f'${approx(o[m][i], 5)}$' for i in range(1, 7)) for m in MS) +
            r'\\\bottomrule\end{tabular}}\end{center}' '\n'
            r'Roughly, each total is $\tfrac12$ (for $f_3$), $\tfrac16$ (for $f_4$) or $\tfrac1{24}$ (for $f_5$) of a power of the one before.' '\n'
            r'\end{enumerate}' '\n')

# =============================================================== appendices
def app_f53():
    g = IT[(5, 3)]
    return (r'\newpage\appendix' '\n'
            r'\section{\texorpdfstring{$f_5(f_5(f_5(x)))$ written out}{f5(f5(f5(x))) written out}}\label{app:f53}' '\n'
            r'All 65 terms in the hand form; denominators as powers of $2$ and $3$.' '\n'
            r'{\small' + hand(name(5, 3), g, 3, fac=True) + '}')

def app_f54():
    g = IT[(5, 4)]
    rows = [rf'${xk(k)}$ & ${G(c.numerator)}$ & ${pw23(c.denominator)}$' for k, c in enumerate(g)]
    return (r'\newpage\section{\texorpdfstring{$f_5^{\circ 4}$ exactly}{f5 o 4 exactly}}\label{app:f54}' '\n'
            r'All 257 coefficients of $f_5(f_5(f_5(f_5(x))))$ in lowest terms, $c_k = \text{numerator}/\text{denominator}$.' '\n'
            + longtable('rrl', 3, r'power & \multicolumn{1}{c}{numerator} & denominator', rows, size=r'\scriptsize', stretch=1.05))

def app_how():
    return (r'\section{How this paper was computed}\label{app:how}' '\n'
            r'Everything is produced by one program, \texttt{gen/iterates.py}, using exact fractions only (no rounding except'
            r' in the columns marked $\approx$). It' '\n'
            r'\begin{itemize}' '\n'
            r'\item composes $f_m$ with itself directly in $x$, and separately through the recurrences of Section~\ref{sec:shift},'
            r' and checks that both give the same coefficients;' '\n'
            r'\item asserts every fact stated in the text: the facts (a)--(g), the missing power, the block structure and its'
            r' shifts, the denominators of the totals, the fixed points, and the statistics of Section~\ref{sec:numerators}'
            r' (controls are drawn with a fixed seed, so the numbers are reproducible);' '\n'
            r'\item writes all exact coefficients, in both coordinates, to \texttt{iterates-exact.csv}'
            r' (columns: \texttt{m, n, form, power, numerator, denominator}).' '\n'
            r'\end{itemize}' '\n'
            r'To rebuild: \texttt{./build.sh} in the folder \texttt{papers/iterates}.' '\n')

# =============================================================== main
def write_csv(path):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['m', 'n', 'form', 'power', 'numerator', 'denominator'])
        for m in MS:
            for n in NS:
                for k, c in enumerate(IT[(m, n)]):
                    w.writerow([m, n, 'x', k, c.numerator, c.denominator])
                P, D = CH[m][n - 1]
                for j, p in enumerate(P):
                    w.writerow([m, n, 'y=x+1', j, p, D])

def main():
    doc = (PRE + front() + sec_functions() + sec_iterates() + sec_shift() + sec_orbit() + sec_kfact() + sec_numerators()
           + sec_sums() + app_f53() + app_f54() + app_how() + r'\input{../aiuse}\AIuse' + '\n\n' + r'\end{document}' + '\n')
    with open(os.path.join(ROOT, 'iterates.tex'), 'w') as fh:
        fh.write(doc)
    write_csv(os.path.join(ROOT, 'iterates-exact.csv'))
    print('ok: iterates.tex, iterates-exact.csv')

if __name__ == '__main__':
    main()
