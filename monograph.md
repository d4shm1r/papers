# 1. This is a substantial improvement: the problem now has an integer structure

The most important change is not the new map node or the revised wording. It is that you have found a discrete parameter controlling where the existing construction enters its usable region.

That changes the shape of the problem. Instead of having one successful construction on a restricted interval and an unexplained gap on either side, you now have a family of cases:

\[
n(b)=
\begin{cases}
0,&b>e^{\pi/2},\\
1,&1.88394\ldots < b < e^{\pi/2},\\
\geq 2,&e^{1/e}<b<1.88394\ldots .
\end{cases}
\]

The reported values \(2,5,20,283\) are numerical evidence for the lower branch, not yet a theorem about the exact entry-index function. But the conceptual gain is real: **the old \(n=1\) construction is now a seed case in a larger indexed construction.**

I think there is a further simplification worth attempting before porting 50 Lean modules.

## The entry index may be a coordinate shift, not a new construction

Suppose \(f\) is the map, \(x_0\) is the normalized basepoint, and the first useful entry occurs at
\[
x_n=f^{\circ n}(x_0).
\]

Suppose the construction gives an Abel chart \(A_n\) around the entry point and on the necessary forward neighborhood. On the inverse-branch domain where \(f^{\circ n}\) is biholomorphic, define

\[
\boxed{A_0(z)=A_n(f^{\circ n}(z))-n.}
\]

Then the Abel equation follows immediately:

\[
\begin{aligned}
A_0(f(z))
 &=A_n(f^{\circ(n+1)}(z))-n\\
 &=A_n(f^{\circ n}(z))+1-n\\
 &=A_0(z)+1.
\end{aligned}
\]

This is more than a formal trick. It preserves several of your \(\diamond\)-conditions:

- **Holomorphy and injectivity:** inherited if \(f^{\circ n}\) is biholomorphic on the chosen pullback domain and \(A_n\) is injective.
- **The translate-covering condition:** subtracting an integer does not change whether translates of the chart image cover the plane.
- **Realness:** inherited from the real inverse branch and the entry chart.
- **The Koenigs-end bound:** inherited essentially exactly.

For the last point, let \(K_q\) be the Koenigs coordinate at the selected fixed point, with multiplier \(\mu=f'(q)\) and \(\ell=\log\mu\). Since
\[
K_q(f^{\circ n}(z))=\mu^nK_q(z),
\]
a compatible logarithm gives
\[
\log K_q(f^{\circ n}(z))
=\log K_q(z)+n\ell.
\]
Consequently,
\[
\boxed{
A_0(z)-\frac{\log K_q(z)}{\ell}
=
A_n(f^{\circ n}(z))
-\frac{\log K_q(f^{\circ n}(z))}{\ell}.
}
\]

So the bounded \(T3\) difference is unchanged by entry transport.

This suggests a theorem that could eliminate much of the repeated work:

> **Entry-transport theorem.** A good chart can be pulled back through a finite chain of univalent inverse branches, with the Abel normalization corrected by the corresponding integer. The local \(\diamond\)-conditions are preserved, and the global conditions are preserved when the pullback maps the relevant orbit domains and ends properly.

There are genuine hypotheses here. In particular, the formula does **not** automatically prove orbit-closedness, end-properness, or all the global domain conditions. Those need to be included explicitly in the transport theorem. But if your 13 seam modules mostly verify properties of the chart rather than genuinely new geometry, this could reduce them to one reusable theorem plus a small number of entry-specific lemmas.

**My recommendation is to test this theorem in Lean before porting the full \(n=1\) construction.** It is potentially the highest-leverage change available now.

# 2. The parabolic edge may not require uniform estimates in \(n\)

There is a distinction in your remaining-work list that I would make explicit:

**Is the theorem supposed to hold separately for every \(b>e^{1/e}\), or uniformly as \(b\downarrow e^{1/e}\)?**

Those are different problems.

If S1 says
\[
\forall b\in(e^{1/e},b_\diamond]\quad
\exists\text{ a good }\diamond\text{-chart for }b^z,
\]
then you do not need a uniform bound on \(n(b)\). You need only establish that, for each fixed \(b>e^{1/e}\), the relevant entry index is finite and the entry-transport theorem applies.

The fact that \(n(b)\to\infty\) at the excluded endpoint does not obstruct a pointwise theorem. It obstructs a uniform construction with a parameter-independent number of steps, and it may obstruct continuity or uniform estimates for the family of charts.

This distinction could substantially reduce item 7.

## A candidate asymptotic for the entry index

The same angle parameter used in the previous analysis gives a useful way to understand your numerical values. Put \(a=\log b\), and write the primary upper-half-plane fixed point of \(F_a(z)=ae^z\) as
\[
Q(\theta)=\theta\cot\theta+i\theta,
\qquad
a(\theta)=\frac{\theta}{\sin\theta}e^{-\theta\cot\theta}.
\]

Near the critical base, expansion gives
\[
\log(ea)
=\frac{\theta^2}{2}+\frac{\theta^4}{36}
+O(\theta^6).
\]
Thus
\[
\theta\sim\sqrt{2(e\log b-1)}
=\sqrt{2e\left(\log b-\frac1e\right)}.
\]

Now look at the real dynamics near the coalescing fixed point \(x=1\). With \(u=x-1\) and \(\varepsilon=e\log b-1\), the map has the local form
\[
u_{k+1}-u_k
=\varepsilon+\frac{u_k^2}{2}
+O(\varepsilon |u_k|+|u_k|^3).
\]

The corresponding passage-time integral from a fixed negative \(u\) to the central bottleneck is
\[
\int_{-\delta}^{0}
\frac{du}{\varepsilon+u^2/2}
\sim\frac{\pi}{\sqrt{2\varepsilon}}
\sim\frac{\pi}{\theta}.
\]

That leads to the specific conjecture

\[
\boxed{n(b)\,\theta(b)\longrightarrow\pi}
\]

provided your entry index measures this half-passage through the bottleneck. If it measures a passage from one fixed side of the bottleneck to the other, the leading constant would instead be \(2\pi\). The exact entry definition decides which one is correct.

Your supplied numerical data are consistent with the \(\pi/\theta\) prediction:

| \(b\) | Reported \(n\) | Approximate \(\theta\) | \(n\theta\) |
|---:|---:|---:|---:|
| 1.7 | 2 | 0.83862 | 1.677 |
| 1.5 | 5 | 0.43871 | 2.194 |
| 1.45 | 20 | 0.14109 | 2.822 |
| 1.4447 | 283 | 0.010997 | 3.112 |

The last value is already close to \(\pi\). This is numerical evidence for an asymptotic mechanism, not a proof of the entry-index formula.

It gives you a useful secondary theorem to aim for:
\[
n(b)\sim
\frac{\pi}{\sqrt{2e(\log b-1/e)}}.
\]
I would treat this as an asymptotic theorem to derive after the existence proof, not as a prerequisite for S1.

## The exact critical base should be a separate theorem

At \(b=e^{1/e}\), the two hyperbolic fixed points coalesce and the multiplier becomes \(1\). The logarithmic Koenigs normalization based on \(\ell=\log\mu\) degenerates. That is not just the case \(n=\infty\) of your current construction.

There is classical work treating this critical base separately: Trappmann and Kouznetsov construct the two regular super-exponentials at \(b=e^{1/e}\), and explicitly distinguish the neutral fixed-point case from the hyperbolic cases. That gives you a relevant parabolic theory to compare against, but it does not automatically establish your \(\diamond\)-conditions at the boundary. [mizugadro.mydns.jp](https://mizugadro.mydns.jp/PAPERS/2011e1e.pdf?utm_source=chatgpt.com)

My recommendation:

- For the open interval \(b>e^{1/e}\), aim for a pointwise entry theorem. Do not make uniform-in-\(n\) estimates a prerequisite.
- Treat \(b=e^{1/e}\) separately using parabolic/regular-iteration coordinates.
- Only demand uniformity in \(n\) if you want a parameter-uniform theorem, a continuous extension to the critical base, or quantitative control of the selected chart as \(b\) approaches the boundary.

That is a meaningful reduction of the stated obstacle.

# 3. Separate the low-base entry problem from the high-base tile problem

Your update reveals two different issues that should not be put under one heading.

For low bases, the problem is that \(n\geq2\). For high bases, \(n=0\), but the condition
\[
|\operatorname{Im}z|<\pi
\]
fails beyond the reported \(\log b\approx26.3\).

These are structurally different:

| Regime | Problem | Likely mathematical treatment |
|---|---|---|
| \(n\geq2\) | Several entry steps | Iterated entry transport |
| \(n=1\) | Existing construction | Seed case |
| \(n=0\) | No entry shift needed | Direct seed construction |
| Very large \(b\) | Single-strip/logarithm restriction | Generalize the tile or logarithm-branch condition |

The last row is particularly important. The inequality \(|\operatorname{Im}z|<\pi\) is a convenient sufficient condition for injectivity of the exponential, not the exact condition.

The exact condition is
\[
\boxed{
e^z\text{ is injective on }U
\iff
z-w\notin2\pi i\mathbb Z\setminus\{0\}
\quad\text{for all }z,w\in U.
}
\]

Equivalently,
\[
U\cap(U+2\pi i k)=\varnothing
\qquad(k\in\mathbb Z\setminus\{0\}).
\]

A domain contained in \(\{|\operatorname{Im}z|<\pi\}\) automatically satisfies this. But it is stronger than necessary. A slanted or curved domain can have total imaginary range greater than \(2\pi\) and still avoid all of its nontrivial \(2\pi i\)-translates.

I would therefore consider replacing the fixed-strip hypothesis in the interface with a property such as

\[
\operatorname{ExpInjective}(U):
\quad
\forall z,w\in U,\ 
e^z=e^w\Longrightarrow z=w.
\]

This gives you an exact, geometrically meaningful condition. It also directly supplies the inverse logarithm branch on \(e^U\), since an injective holomorphic exponential restriction is biholomorphic onto its image.

For Lean, it should be possible to prove a general equivalence between `ExpInjective U` and disjointness from all nonzero deck translates. Then the existing \(|\operatorname{Im}z|<\pi\) lemma becomes just one sufficient way of establishing it.

The more general covering-space version is also worth considering. The exponential is a covering map with deck group
\[
z\longmapsto z+2\pi i k,\qquad k\in\mathbb Z.
\]
Instead of forcing every construction into one principal logarithm strip, carry the lift and its deck index as data. This may be the cleanest route for the very large bases, where the current tile condition fails.

**Important:** changing the entry index does not fix the high-base branch problem. I would introduce separate fields for `entry` and the logarithm/lift data. Otherwise the interface risks hiding two independent obstructions inside one natural-number parameter.

# 4. The classical literature supports your new direction, with one important distinction

There is an important point for how you describe the remaining problem.

Trappmann and Kouznetsov explicitly state that Kneser's construction for the exponential can be generalized to \(b^z\) for every \(b>e^{1/e}\). Their work also gives the complex fixed-point-pair uniqueness criterion that motivates this approach. [arXiv](https://arxiv.org/abs/1006.3981?utm_source=chatgpt.com)

That means the existence of a classical Kneser-type construction over the full hyperbolic-base range is not itself the unknown. What remains to establish is that the construction satisfies **your precise modern definition of a good \(\diamond\)-chart**, with all the required domain, end, properness, and normalization conditions.

I would make that distinction explicit in the book and register:

- **Classical construction:** available across \(b>e^{1/e}\).
- **Modern \(\diamond\)-compatibility:** to be established using the entry-index interface and the global-domain conditions.
- **Formal verification:** a separate task, with its own verification status.

This is a stronger and more accurate account than saying that the off-window range has no known construction route. Your new entry-index result explains why the existing formal route only handles one part of the full range.

# 5. I would not port all 13 seam modules independently for every index

The most expensive part of your current plan is item 6: repeating the seam work for \(n=0\) and \(n\geq2\).

I would first classify the 13 modules into three groups:

| Group | What it verifies | How to handle it |
|---|---|---|
| A | Abel equation, normalization, \(T3\), local injectivity | Prove once in the entry-transport theorem |
| B | Orbit-domain geometry, boundary separation, covering | Prove a generic transport lemma where possible |
| C | Logarithm branches, deck transformations, entry-specific boundaries | Keep as genuine seam obligations |

This may reveal that only a small fraction of the 13 modules require genuinely new mathematics.

There is also a formal-design improvement: represent an entry not merely by `entry : ℕ`, but by an **entry certificate** containing the relevant finite itinerary and the branch information needed to transport the chart.

Conceptually:

\[
\texttt{EntryData}(n)
=
(x_0,x_1,\ldots,x_n;\ \text{branch and domain witnesses}).
\]

Then the formal theorem has the form

\[
\texttt{EntryData}(n)
\land
\texttt{SeedChart}
\Longrightarrow
\texttt{GoodDiamondChart}.
\]

The seed chart and the transport theorem are separate components. Once this is in place, the formalization should not need a different mathematical theorem for each natural number.

I would prototype this with \(n=0,1,2\) before attempting the full induction. If the same transport statement works in all three cases, you have evidence that the abstraction is right.

# 6. My recommendations on the decisions

### D-END-2: rank 5

I agree with your recommendation: **keep it as a remark**.

The reported value
\[
|c_1|=9.44\cdot10^{-6}
\]
is numerical evidence. Unless the nonzero coefficient has an independent analytical proof or a rigorous interval certificate, it should not be promoted to a theorem. The distinction matters because the rank-5 comparison is part of the story of where the two selection descriptions diverge, but the numerical observation does not yet prove a general separation result.

### D-END-3: keep the disc for now

I would retain the disc in Definition (I) for the framework freeze, but clarify its role.

Your exponent-forced theorem says that on \(K_{\mathrm{DW}}\), the exponent is determined without using the disc. That makes the disc unnecessary for determining which exponent is selected on that class.

It does **not** automatically prove that the disc is unnecessary for existence, the construction domain, or the boundedness condition \(T3\).

So separate two ideas:

1. The **selection mechanism** determines the end and exponent.
2. The **admissibility hypotheses** specify where your current construction theorem applies.

The disc can remain an admissibility condition while being explicitly described as unnecessary for exponent selection on \(K_{\mathrm{DW}}\). Once the high-base construction is resolved, you can decide whether to enlarge the input class.

This also prevents the framework from making a stronger claim than the current existence results justify.

# 7. I would slightly change your remaining-work order

Your order is sensible from a project-management perspective, but I would make one adjustment: **prove the general entry transport before committing to the full X8a port.**

My recommended sequence:

| Priority | Task | Desired outcome |
|---|---|---|
| 1 | Define `EntryData n` precisely, including boundary cases | No ambiguity about the index or its witnesses |
| 2 | Prove `EntryTransport` | One theorem handles \(n=0,1,\geq2\) |
| 3 | Replace the fixed strip condition with `ExpInjective` or equivalent lift data | A possible route beyond \(\log b\approx26.3\) |
| 4 | Prove the entry-index existence result for each \(b>e^{1/e}\) | No uniform-in-\(n\) assumption |
| 5 | Port the \(n=1\) seed construction and its certificates | Formally verified seed |
| 6 | Extend the entry theorem to the large-base branch | Reach the remaining part of the declared base range |
| 7 | Handle the exact parabolic base separately, if desired | A boundary theorem rather than a limiting hyperbolic theorem |

The \(n=1\) numerical gap \((1.88394,2.1073)\) should be revisited after the new parameterized entry criterion is written down. The gap may be a weakness of the current estimate rather than a genuinely separate obstruction. Your monotonicity result for `prop:b-diamond` is a useful foundation for proving the entry thresholds in the angle parameter.

The human reading, the S3 assembly, and the framework cross-reference cleanup can proceed independently. They do not need to wait for the full \(b^z\) existence result.

# 8. One thing I would do before any more Lean work

You said nothing is committed. I agree that this is the right moment to create a stable checkpoint.

I would keep the current work in three coherent commits:

1. **Mathematics:** the new monotonicity proof, entry-index interpretation, and revised existence argument.
2. **Research record:** `KNESER-INPUT.md`, register, maps, and the updated progress report.
3. **Framework:** definitions, theorem statements, and cross-reference changes.

Then build the book, regenerate the maps, check that the register and progress report agree, and start the Lean port on a separate branch.

This is particularly important because the next stage is expensive and sequential. You do not want to discover halfway through the X8a port that the interface itself needs to change.

---

## Overall assessment

I think your latest change brings the full \(b^z\) problem materially closer to resolution.

The most important conceptual shift is:

\[
\boxed{
\text{one seed construction}
+
\text{finite entry transport}
+
\text{a general covering/branch condition}.
}
\]

That is a much cleaner architecture than three independently developed constructions for low, middle, and high bases.

The parabolic edge is also less intimidating than it first appears. For the open range \(b>e^{1/e}\), an unbounded entry index is not an obstacle if the theorem is pointwise. The exact critical base is a different analytic regime and should be treated separately.

**My strongest recommendation:** before proceeding with the 50-module port, prove the entry-transport theorem and test it at \(n=0,1,2\). That is the step most likely to turn your new maps and register from a classification of unfinished cases into a genuinely unified existence proof.
