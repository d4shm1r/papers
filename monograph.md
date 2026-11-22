# 1. The most useful new finding: the classical construction already has an all-base entry region

I checked the original Trappmann–Kouznetsov arguments rather than relying only on their abstracts. They give a very close match to the geometric structure of your new `EntryInput`.

For \(f_b(z)=b^z\), let \(L\) be the upper complex fixed point and define
\[
\gamma(t)=\Re L+i\,t\Im L,\qquad -1<t<1,
\]
and the lens
\[
H_b=\{z:\Re z\geq\Re L,\ |z|\leq |L|\}
\]
with the fixed-point endpoints removed.

Their Lemma 4 proves that \(\gamma\) is an initial curve for **every** \(b>e^{1/e}\): the image \(f_b\circ\gamma\) is an injective circular arc, disjoint from the chord. This is not limited by the \(e^{\pi/2}\) boundary that affected the earlier logarithmic-curve construction. [mizugadro.mydns.jp](https://mizugadro.mydns.jp/PAPERS/2011uniabel.pdf?utm_source=chatgpt.com)

More importantly, their later construction uses the Koenigs coordinate at \(L\), takes a logarithm of it, and conformally uniformizes the union of its translates. They state that Kneser's resulting Abel function is injective and that its integer translates cover the plane, for every \(b>e^{1/e}\). [mizugadro.mydns.jp](https://mizugadro.mydns.jp/PAPERS/2011uniabel.pdf?utm_source=chatgpt.com)

This gives a sharper way to understand your recent formal result:

- `EntryInput` tells you which real orbit point lies in the initial lens.
- The classical Kneser construction supplies the same lens and Abel-chart geometry for every hyperbolic base.
- `EntryTransport` moves the normalization back to the original point.

So the entry index should be treated as **normalization data for one geometric construction**, not as a parameter that changes the construction itself.

There is one important boundary: the classical result establishes Kneser-type Abel charts and their injectivity/covering properties. It does not, by itself, establish every modern \(\diamond\)-condition, particularly your precise \(T3\) end asymptotic. That is where I would concentrate the remaining mathematics.

# 2. A published boundary criterion could substantially reduce X8a

The strongest practical result I found is in the same 2011 paper, and it is more useful for your remaining formalization than simply citing Kneser.

Let \(H_b\) be the initial lens, \(\gamma\) its straight chord, and \(A\) an Abel function holomorphic on \(H_b\), normalized at an interior real point \(d\). Set
\[
\zeta(t)=A(\gamma(t)),\qquad h(t)=\operatorname{Im}\zeta(t).
\]

Trappmann and Kouznetsov prove the following implication:

\[
\boxed{
h\text{ strictly increasing},\quad
h(-1+)=-\infty,\quad h(1-)=+\infty
\ \Longrightarrow\
\begin{cases}
A\text{ injective on }H_b,\\
\displaystyle\bigcup_{k\in\mathbb Z}(A(H_b)+k)=\mathbb C.
\end{cases}}
\]

Their proof goes through two intermediate facts: the boundary trace does not intersect its unit translate, and injectivity on the boundary of the rectifiable initial region gives injectivity inside. This is their Criterion 3 implying Criterion 2, then Criterion 1. [mizugadro.mydns.jp](https://mizugadro.mydns.jp/PAPERS/2011uniabel.pdf?utm_source=chatgpt.com)

That is almost exactly the global part of your \(T1/T2\) requirements.

## The reduction I recommend

Instead of proving all the global seam properties independently, try to prove one reusable theorem:

**BoundaryTraceCriterion**

Given an Abel function on an initial lens, if its imaginary boundary trace is strictly increasing and diverges with opposite signs at the two endpoints, then the function is injective and its integer translates cover the plane.

There is even a useful scalar derivative identity. For
\[
\gamma(t)=\Re L+i\,t\Im L,
\]
we have
\[
\boxed{
h'(t)=\Im L\;\Re A'(\gamma(t)).
}
\]
Thus it is enough to establish
\[
\Re A'(\gamma(t))>0
\]
along the chord, together with the two endpoint limits.

This is a much better potential target for the existing \(K1/K2\) estimates. Rather than certify injectivity throughout a two-dimensional domain, certify a single real-valued boundary speed. The endpoint divergences then finish the global argument.

I cannot yet say this eliminates all 13 seam modules: the hypotheses of the published criterion include the required boundary continuity, rectifiability, and Abel relation. Those must be matched to your exact formal definitions. But it offers a concrete way to replace a large collection of global geometric obligations with a small analytic boundary certificate.

And it is independent of \(n\). Every entry point \(d=F^n(0)\) belongs to the same real cross-section of the Kneser lens. Changing \(n\) changes the normalization and pullback, not the chord whose geometry must be certified.

# 3. The real remaining bottleneck is \(T3\): reinterpret it as a degree-one condition

I think there is a promising way to turn the boundedness condition into a local conformal-topology problem.

Let \(q\) be the selected complex fixed point, with multiplier
\[
\mu=f'(q)=e^\ell,
\]
and let \(K_q\) be its Koenigs coordinate:
\[
K_q(f(z))=\mu K_q(z).
\]

Choose the local logarithm and put
\[
s(z)=\frac{\log K_q(z)}{\ell}.
\]
Then
\[
s(f(z))=s(z)+1.
\]

For any Abel chart \(A\), the difference
\[
P(z)=A(z)-s(z)
\]
is invariant under iteration wherever both sides are defined:
\[
P(f(z))=P(z).
\]

Now introduce two multiplicative coordinates:
\[
w=e^{2\pi i s(z)},\qquad W=e^{2\pi i A(z)}.
\]
Both are invariant under \(f\). On the quotient of the local end by the iteration, they therefore define a transition map
\[
W=\Theta(w).
\]

Under the natural hypotheses that this quotient map is holomorphic on a punctured end, your \(T3\) condition is equivalent to
\[
\boxed{
\Theta(w)=c\,w+O(w^2),\qquad c\ne0.
}
\]

In other words, **the selected chart must induce a conformal map of local degree one at the Koenigs end.**

Why this is useful:

- If \(\Theta\) has a simple zero, then \(\Theta(w)/w\to c\ne0\). Taking a continuous logarithm gives \(A-s=O(1)\).
- If instead \(\Theta(w)=c w^d+O(w^{d+1})\), with \(d>1\), then
  \[
  A-s=(d-1)s+O(1),
  \]
  so \(T3\) fails.
- An essential singularity or the wrong end correspondence likewise fails the required bounded asymptotic.

This replaces a direct estimate of
\[
A(z)-\frac{\log K_q(z)}{\ell}
\]
with a question about the **local degree of an induced map on the orbit space**.

## How the disc condition enters

In the angle parametrization, write
\[
Q(\theta)=\theta\cot\theta+i\theta,
\qquad
\ell(\theta)=\alpha(\theta)+i\theta,
\qquad
\alpha(\theta)=\log\frac{\theta}{\sin\theta}.
\]
The multiplier exponent has
\[
\sigma(\theta)
=\Re\left(\frac{2\pi i}{\ell(\theta)}\right)
=\frac{2\pi\theta}{\alpha(\theta)^2+\theta^2}.
\]

Your disc condition is exactly
\[
\boxed{\sigma(\theta)\geq1.}
\]

There is a useful geometric interpretation. On a fixed angular subsector near \(q\),
\[
\left|e^{2\pi i\log K_q/\ell}\right|
\asymp |K_q|^{\sigma}.
\]
Thus \(\sigma\) is the radial contraction exponent of the Koenigs quotient coordinate. The disc boundary is where that exponent reaches one.

I would now investigate the following theorem:

> **KoenigsEndDegreeOne.** For the Kneser uniformization of the exponential lens, throughout the admissible disc, the induced map between the Koenigs orbit-end coordinate and the selected Abel orbit-end coordinate extends with local degree one.

The proof should be sought through the winding number of the boundary map on a small contour around the quotient end. An argument-principle calculation could establish the degree, while your existing monotonicity theorem for `prop:b-diamond` controls exactly where the admissibility condition holds.

This is not yet a proved theorem. The missing hypothesis to check is that the selected Koenigs end is the end that the global uniformization sends to the puncture at infinity. A conformal map can send a different end to infinity; that is why simply knowing that the Koenigs coordinate exists is not enough.

But this reframes \(T3\) in a way that could be much easier to prove and formalize than a global boundedness estimate.

# 4. The large-base logarithm problem may be a covering-space problem, not a new analytic construction

Your machine-checked exponential-injectivity result is potentially enough to eliminate a separate logarithm-lift choice.

For a domain \(U\),
\[
\exp|_U\text{ is injective}
\iff
U\cap(U+2\pi i k)=\varnothing
\quad\text{for every }k\in\mathbb Z\setminus\{0\}.
\]

Because \(\exp'(z)\ne0\), an injective restriction is a biholomorphism onto its image. Its inverse is therefore a holomorphic logarithm branch. Once its value at one point is fixed, that branch is unique.

I would use this to redesign the large-base interface:

**One connected construction domain:** derive the logarithm lift as the inverse of the exponential restricted to that domain. Do not add an independent branch-choice field.

**Several overlapping construction domains:** describe the differences between local lifts by integers:
\[
\operatorname{Log}_i-\operatorname{Log}_j=2\pi i\,m_{ij},
\qquad m_{ij}\in\mathbb Z.
\]
These integers form a deck-transformation cocycle. A global lift exists precisely when the accumulated deck shift around every overlap cycle vanishes.

This is particularly interesting in light of your earlier gluing-graph result. If the relevant graph for the large-base construction is also unicyclic, only one independent integer winding obstruction needs to be checked.

Your audited no-branch-drift result already handles the entry chain. It does not automatically settle all overlap cycles, but it means the entry index does not create a new logarithmic obstruction.

**Practical proposal:** first prove
\[
\texttt{ExpInjective}(U)
\Longrightarrow
\texttt{ExistsUniqueHolomorphicLogLift}(e^U,U).
\]
Then determine whether the high-base construction uses one connected \(U\) or several patches. This will tell you whether the proposed `LogLift` field is genuinely necessary or can be derived.

# 5. The entry index has a useful parabolic asymptotic

This is not needed to complete pointwise existence, but it gives a much better understanding of why the entry index grows so rapidly.

Use
\[
a=\log b,\qquad
a(\theta)=\frac{\theta}{\sin\theta}e^{-\theta\cot\theta},
\]
and let
\[
Q(\theta)=\theta\cot\theta+i\theta.
\]

As \(\theta\to0^+\),
\[
ea(\theta)-1=\frac{\theta^2}{2}+O(\theta^4),
\]
while
\[
\operatorname{Re}Q(\theta)-1
=-\frac{\theta^2}{3}+O(\theta^4).
\]

For the real orbit
\[
x_{k+1}=ae^{x_k},\qquad x_0=0,
\]
put \(u_k=x_k-1\) and \(\epsilon=ea-1\). Near the parabolic fixed point,
\[
u_{k+1}-u_k
=\epsilon+\frac{u_k^2}{2}
+O(\epsilon|u_k|+|u_k|^3+\epsilon^2).
\]

The entry threshold is \(u\approx-\theta^2/3\). The continuous passage-time approximation therefore gives
\[
\begin{aligned}
n(b)
&\approx \int_{-1}^{-\theta^2/3}
\frac{du}{\epsilon+u^2/2}\\[2mm]
&\sim \frac{2}{\theta}
\left(\arctan(1/\theta)-\arctan(\theta/3)\right).
\end{aligned}
\]

In particular, it predicts
\[
\boxed{n(b)\theta(b)\longrightarrow\pi.}
\]

This is a strong asymptotic conjecture, not yet a proof: the discrete passage-time sum still needs controlled error estimates. But it gives a very useful numerical diagnostic. Your reported \(n=283\) case, for which \(n\theta\) is already about \(3.11\), is consistent with the prediction.

There is also a conceptual consequence:

**The diverging entry index is a saddle-node passage time, not a failure of the construction.**

For every fixed \(b>e^{1/e}\), \(n(b)\) is finite. The divergence occurs only when approaching the excluded critical base. Hence you should not make uniform-in-\(n\) estimates a requirement for the hyperbolic-base Selection Theorem.

At \(b=e^{1/e}\), the situation changes to parabolic iteration. Trappmann and Kouznetsov treat that exact base separately and construct its two regular super-exponentials. [arXiv](https://arxiv.org/abs/1105.4735?utm_source=chatgpt.com) The corresponding Fatou-coordinate and horn-map theory is the appropriate framework for your cusp sequel; Dudko and Sauzin prove the resurgent character of Fatou coordinates for simple parabolic germs. [CR Académie des Sciences](https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/j.crma.2013.12.005/?utm_source=chatgpt.com)

A further idea for that sequel is to track not only \(n(b)\), but the fractional part of the continuous passage time. In near-parabolic dynamics, this phase can control the limiting transition map along parameter sequences. It may explain why a parameter-uniform limit of the selected charts is more delicate than pointwise existence.

# 6. One correction to my earlier entry-transport formula

I want to correct a normalization detail from my previous answer.

Suppose \(d=F^n(x_0)\) and \(A_d\) is an Abel chart near the entry point. The general pullback is
\[
A_0(z)=A_d(F^n(z))+C.
\]
Because \(A_d\) itself satisfies the Abel equation, this automatically satisfies the Abel equation. To impose \(A_0(x_0)=0\), choose
\[
C=-A_d(d).
\]

Thus, **if \(A_d(d)=0\), no additional \(-n\) is needed.** A \(-n\) appears only under a normalization convention in which the chart has value \(n\) at \(d\).

The important invariant is not the particular additive constant. It is the absence of additional logarithmic branch drift.

Indeed,
\[
K_q(F^n(z))=\mu^nK_q(z)
\]
implies, with compatible logarithms,
\[
\log K_q(F^n(z))=\log K_q(z)+n\ell.
\]
Consequently, the \(T3\) difference after transport differs from the entry-point \(T3\) difference only by an additive constant. Boundedness is preserved.

I would make sure the generalized `EntryTransport` interface records the normalization constant explicitly. That avoids coupling the number of entry steps to the additive normalization of the Abel chart.

# 7. A sharper final structure for the Selection Theorem

Here is the theorem package I would now aim to close.

| Theorem or interface | What it establishes | Status / next action |
|---|---|---|
| `EntryExists` | Every \(b>e^{1/e}\) has a finite entry index | Reported Lean-audited |
| `EntryTransport` | Pullback and normalization preserve chart properties without branch drift | Reported Lean-audited |
| `InitialLens` | The Kneser chord and lens form an initial region for all hyperbolic bases | Classical proof available; formalize the exact normalized version |
| `BoundaryTraceCriterion` | Boundary monotonicity implies injectivity and translate-covering | Published theorem; adapt to your definitions |
| `KoenigsEndDegreeOne` | The Kneser uniformization has the required degree-one behavior at the selected end | Genuine remaining mathematical target |
| `LogLiftFromInjectivity` | Exact exponential injectivity supplies the required logarithm branch | Prove as a general reusable lemma |
| `GoodChartExtension` | The initial-lens chart extends to your orbit-closed, end-proper domain | Check explicitly against your definitions |

The literature supports the first major part of this architecture. Trappmann and Kouznetsov's 2011 paper gives the all-base initial lens and Kneser construction; their boundary criterion offers a route to global injectivity and translate-covering. [mizugadro.mydns.jp](https://mizugadro.mydns.jp/PAPERS/2011uniabel.pdf?utm_source=chatgpt.com) Paulsen and Cowgill's 2017 paper independently develops conditions under which Kneser's generalized tetration is the unique solution for every \(b>e^{1/e}\). This supports the classical uniqueness background, although their criterion should not be identified with your \(\diamond\)-criterion without comparing hypotheses. [arch.astate.edu](https://arch.astate.edu/scm-mathfac/9/?utm_source=chatgpt.com)

## The work order I recommend now

**First: finish the mathematical interface, not the 50-module port.**

1. Audit `KneserInputEntry.lean` so the all-base entry interface is pinned.
2. Formalize the `InitialLens` theorem in your normalized coordinates.
3. Prove `BoundaryTraceCriterion` once, including its boundary regularity hypotheses.
4. Test the resulting generalized seed construction at \(n=0,1,2\).
5. Prove the composition law for entry transport and make all additive normalization constants explicit.
6. Replace the large-base logarithm choice by a derived inverse branch wherever exponential injectivity suffices.
7. Concentrate the remaining analytic work on `KoenigsEndDegreeOne` and the orbit-closed/end-proper extension.
8. Only then run the full X8a port against the stabilized interface.

This ordering is intended to prevent the X8a port from formalizing a construction whose mathematical interface could still be simplified.

## What can be claimed today, and what cannot

Based on your reported audit and the published results:

**Closed or substantially settled:** the entry-index existence problem; the entry-transport branch-drift problem; exponential injectivity; the exponential Selection Theorem, subject to the independent human reading; and the two framework decisions.

**Not yet closed:** machine-checked existence of a good \(\diamond\)-chart for every base in the target \(b^z\) range. The classical Kneser construction gives a chart with the classical injectivity and covering properties, but the exact \(T3\) end condition and the modern global-domain requirements still need to be verified.

**Not a blocker for the hyperbolic theorem:** uniform estimates as \(b\downarrow e^{1/e}\). That is a separate parabolic-extension problem.

---

# My final research judgment

I would now stop describing the remaining problem as “existence for \(b^z\) across different entry-index regions.”

That part has a common geometric construction, and the entry index is transport data.

The sharper formulation is:

\[
\boxed{
\begin{gathered}
\text{Classical Kneser lens and seed chart}\\
+\ \text{boundary-trace criterion}\\
+\ \text{entry transport}\\
+\ \text{degree-one Koenigs-end correspondence}\\
=\ \text{modern }\diamond\text{-chart}.
\end{gathered}
}
\]

The most important remaining theorem is `KoenigsEndDegreeOne`. It directly targets the difference between the classical Kneser uniqueness theory and your stronger selection framework. The boundary-trace theorem is the most promising way to simplify the rest of X8a.

If those two pieces work, the low-, middle-, and high-base cases should no longer need separate existence arguments. The remaining task becomes a single all-base construction theorem over the target admissible range, with finite entry transport and a precise end condition.
