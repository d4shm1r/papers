# The Canonical Selection Problem for Abel's Equation

## 1. Setting

Let $f$ be holomorphic on a domain $\Omega\subset\mathbb C$ that is symmetric under conjugation, with $f$ real on the real line: $f(\bar z)=\overline{f(z)}$. The model map is the translation $T(w)=w+1$. The Schröder model $w\mapsto\lambda w$ and the Böttcher model $w\mapsto w^d$ reduce to it after taking logarithms.

**Charts.** A *chart* of $f$ is a pair $(U,A)$ in which:

- $U\subset\Omega$ is a connected region, symmetric under conjugation, meeting $\mathbb R$ and containing a base point $x_0$;
- $A$ is holomorphic and injective on $U$;
- $A$ is real on $U\cap\mathbb R$, with $A(x_0)=0$.

It must satisfy

$$
A(f(z))=A(z)+1\qquad\text{whenever } z,\ f(z)\in U .
$$

Charts must be local. A fixed point $q$ admits no chart at $q$ itself, since $A(q)=A(q)+1$ is impossible.

**The freedom.** Write $\mathcal A(f)$ for the set of charts. On a common orbit-closed region, any two charts are related by

$$
B=A+p\circ A,\qquad p(w+1)=p(w),
$$

with $p$ holomorphic on a strip and real on $\mathbb R$. So $\mathcal A(f)$ is a torsor under the group $G=\{\mathrm{id}+p\}$ of maps that commute with $T$. Over a class $\mathcal F$, these sets form a bundle

$$
\pi:\ \mathfrak M=\{(f,A): f\in\mathcal F,\ A\in\mathcal A(f)\}\longrightarrow\mathcal F,\qquad \pi(f,A)=f,
$$

whose fibres are $G$-torsors. A **selection** is a section $\mathfrak S$ of $\pi$. Abel's equation alone never picks one.

## 2. Intrinsic data: the end

The data that can select are complex, not real.

**Ends.** An *end* of $f$ is a pair $\mathcal D(f)=(q,\ell)$, where:

- $q\notin\mathbb R$ is a repelling fixed point of $f$, taken together with $\bar q$;
- $\ell$ is a logarithm of the multiplier $f'(q)$, with $|\ell-\pi i|\le\pi$.

Let $\mathfrak K_q$ denote the Koenigs coordinate at $q$.

**End condition.** A chart $(U,A)$ with $q\in\overline U$ *has end* $\mathcal D(f)$ if

$$
A(z)-\frac{\log\mathfrak K_q(z)}{\ell}\quad\text{is bounded as } z\to q \text{ in } U. \tag{T3}
$$

It is *good* if, in addition:

- its translates $A(U)+\mathbb Z$ cover the plane;
- $U$ is orbit-closed;
- $A$ is end-proper.

**Why the end selects.** A non-constant $p$ contributes modes $e^{2\pi i nA}$. Near $q$, by (T3), these behave like $\mathfrak K_q^{\,2\pi i n/\ell}$, which are unbounded or multivalued for every $n\neq0$. So (T3) kills $p$ up to a constant, and the normalisation $A(x_0)=0$ removes the constant.

## 3. The problem

**Problem A (the selection operator).** Determine the classes $\mathcal F$, with intrinsic ends $\mathcal D$, for which there is a section $\mathfrak S: f\mapsto A^\star_f$ of $\pi$ satisfying:

- **(E) Existence.** Every $f\in\mathcal F$ has a good chart with end $\mathcal D(f)$.
- **(U) Absolute uniqueness.** Any two charts with end $\mathcal D(f)$, *on any regions*, agree on the component of their overlap that contains $x_0$.
- **(N) Naturality.** Let $h$ be a biholomorphism, real on $\mathbb R$, defined near $\overline U\cup\{q,\bar q\}$, with $g=h\circ f\circ h^{-1}\in\mathcal F$ and $h$ mapping $\mathcal D(f)$ to $\mathcal D(g)$. Then
$$
A^\star_g\circ h=A^\star_f+c,\qquad c=-A^\star_g(h(x_0)).
$$
- **(R) Regularity in families.** For a real-analytic family $f_\lambda\in\mathcal F$, the chart $A^\star_{f_\lambda}(z)$ is real-analytic in $\lambda$. It extends holomorphically in $(z,\lambda)$ near $\{(x,\lambda):x\in\mathbb R\}$, on a common domain.
- **(D) Degeneration.** When the end of $f_\lambda$ changes type at $\lambda_*$, for example when $q_\lambda,\bar q_\lambda$ merge into a real parabolic point, $A^\star_{f_\lambda}$ has a renormalised limit, and that limit is the canonical coordinate of the degenerate map.

**Problem B (maximality).** Find the largest class $\mathcal F_{\max}$ on which (E), (U) and (N) hold. Then prove that no operator satisfying them extends to any strictly larger class.

**What the problem cannot ask.**

1. *Uniqueness in the whole set $\mathcal A(f)$* is always false, because $\mathcal A(f)$ is a torsor. Uniqueness is only meaningful among charts satisfying (T3); that is (U).
2. *Global coordinates $A:X\to Y$* do not exist when $f$ has fixed points.
3. *Naturality under all real-analytic conjugacies of $\mathbb R$* is impossible (*Abel* Thm 3.3). Every $\mathrm{id}+p$ commutes with $T$, and the only maps commuting with all of them are integer translations, none of which is a half-iterate. Conjugacies must therefore reach the end, as in (N).
4. *(N) is not an extra axiom.* $A^\star_g\circ h$ is a chart of $f$ with end $\mathcal D(f)$, so (N) follows from (U).
5. *Continuity in the parameter cannot cross every boundary.* For $b^x$, the continuation of the selected chart below $\eta=e^{1/e}$ is not real: $\operatorname{Im}K^W_{\sqrt2}(1/2)\neq0$ (Li 2026). The crossing is a degeneration, and belongs under (D), not (R).

## 4. The model case

Let $\mathcal K_b=\{b^x:\eta<b\le b_\diamond\}$, together with its real affine conjugates. Here $b_\diamond$ is the base past which the forced end's exponent leaves the disc. Its value is numerical:

$$
\ln b_\diamond\approx1.99551\ln x,\qquad \ln x=10^{11},
$$

that is, $b_\diamond\approx x^{1.99551}=e^{1.99551\cdot10^{11}}\approx10^{8.6664\cdot10^{10}}$.

On this class, (E), (U) and (N) are the **Selection Theorem** S1–S4.

- **$e^x$.**
  - (E) is checked in Lean.
  - (U) is a hand proof with three machine readings; a human reading is still owed.
  - The end is forced (Lean for the accessible pair).
- **$b^x$, $b\in[1.9,4.75]$.** (E) is proved in Lean, with an Arb certificate for one explicit hypothesis.
- **$b^x$, every $b>\eta$: (U).** Proved by hand on 2026-11-21 and not yet read; it needs no existence result.
  - A *fundamental arc* is a Jordan arc $\Gamma\subset g(\mathbb H)$ from $\mathbb R$ to $q$ with $\Gamma\cap g(\Gamma)=\{q\}$. One such arc forces every good chart to agree.
  - For $b^x$ the straight segment $[x^*,L_b]$ is one (`plan/LEMMA-P-GATE.md` §9).
- **Maximality on the base axis.** For $\ln b>e^{\pi+e^{\pi}}$, no fixed point of $b^x$ carries an admissible exponent; this is checked in Lean. The threshold at the forced end, $b_\diamond$, is numerical.
- **Regularity.** (R) along $b$ is known for Kneser's chart (Li 2026, joint holomorphy).
- **Open.** (E) on the rest of $(\eta,b_\diamond]$. The hard piece is the parabolic edge $b\downarrow\eta$.
  - At that edge the near-parabolic Fatou coordinate is itself a good chart, given its existence for complex rotation number (non-effective).

## 5. Conjectures

### Conjecture 1 (selection on the inverse-branch class)

Let $\mathcal K_{DW}$ be the class of entire maps $f$, not affine, real on $\mathbb R$, with $f'>0$ and $f(x)>x$ on $\mathbb R$, having an inverse branch $g:\mathbb H\to\mathbb H$ continuous up to $f(\mathbb R)$. Let $q$ be the Denjoy–Wolff point of $g$, and $\ell_R(f)$ the logarithm of $f'(q)$ selected by the winding of the real axis. Then:

1. **Exact domain.** $f$ has a good chart with end $(q,\ell_R(f))$ *if and only if* $|\ell_R(f)-\pi i|\le\pi$.
2. **Uniqueness.** On that subclass, (U) holds.
   - This follows from the *Fundamental Arc Conjecture*: every $f\in\mathcal K_{DW}$ has a fundamental arc.
   - The conjecture is true for $b^x$.
   - The straight segment works numerically for $e^z+\varepsilon e^{2z}$.
3. **Characterisation.** The resulting operator is the only selection that is real, natural under real affine conjugacy, and has an end at a fixed point.

That the end is forced to be $q$ is proved by hand. The open content is existence (E). A proof must not pass through a limit at the puncture, since that limit does not exist: (P∞) is false already for $e^x$.

### Conjecture 2 (Kneser's chart is the near-parabolic Fatou coordinate)

Let $f_b(x)=b^x$ and $\sigma=\ln b-1/e>0$. For $b=\eta$, the point $e$ is a real parabolic fixed point. As $b\downarrow\eta$ it splits into the conjugate pair $L_b,\bar L_b$, with multipliers $1\pm2i\sqrt{\sigma e/2}\,(1+o(1))$. This is exactly the regime of parabolic implosion.

**Conjecture.** There is $\delta>0$ such that for every $b\in(\eta,\eta+\delta)$, Kneser's chart $A_b$ (normalised by $A_b(1)=0$) coincides, up to an additive constant, with the near-parabolic Fatou coordinate of $f_b$ (Douady–Lavaurs–Shishikura) on their common domain.

**Consequences.** Let $\Phi_{\mathrm{att}}$ be the attracting Fatou coordinate of $f_\eta$ on its basin, normalised by $\Phi_{\mathrm{att}}(1)=0$. Let $\Phi_{\mathrm{rep}}$ be a repelling Fatou coordinate of $f_\eta$ on $(e,\infty)$, with a fixed normalisation.

1. $A_b\to\Phi_{\mathrm{att}}$ locally uniformly on the attracting basin of $f_\eta$, in particular on $(-\infty,e)$.
2. There are real constants $T_b$ with $A_b-T_b\to\Phi_{\mathrm{rep}}$ locally uniformly on $(e,\infty)$, and
$$
T_b=\pi\sqrt{\frac{2}{e\,\sigma}}+\theta+o(1)\qquad(b\downarrow\eta).
$$
   Here the leading term is the transit time through the gate, and $\theta$ is a limiting Lavaurs phase that depends only on the normalisation of $\Phi_{\mathrm{rep}}$.
3. (E) holds near the parabolic edge (Lemma P). The near-parabolic coordinate exists with uniform control (Shishikura), and (T3) holds at $L_b$ because it behaves like $\log(z-L_b)/\ell_b$ there. Uniqueness (U), now proved by hand for every base, then identifies it with $A_b$ wherever $A_b$ is a good chart.

Item 1 says that, on the attracting side, the canonical half-exponentials of $b^x$ tend to the regular (Écalle–Fatou) iteration of $\eta^x$. Item 2 says that the selection crosses the gate with an explicit, quantified phase.

The literature has not been checked for this identification.

### Conjecture 3 (the selection does not continue below $\eta$)

Let $1<b<\eta$, so that $b^x$ has two real fixed points $p<q$. Three facts are already in the record:

- **Two different real charts.** Each fixed point selects a regular (Koenigs) chart on $(p,q)$, and the two differ: no $C^1$ root of $b^x$ is regular at both ends (*Two ends*, proved for every $1<b<\eta$). So the Mather invariant of $b^x$ on $[p,q]$ is non-trivial.
- **Real ends cannot be ⋄-ends.** A real fixed point never satisfies the end conditions (*Abel* Cor 6.3).
- **One numerical value.** At $b=\sqrt2$, the analytic continuation $K^W_b$ of Kneser's chart in $b$ is not real: $\operatorname{Im}K^W_{\sqrt2}(1/2)=-1.189\cdot10^{-48}$ (Li 2026). This is a single numerical value.

**Conjecture.** For every $b\in(1,\eta)$, the continuation $K^W_b$ is non-real on $(p,q)$.

So no operator satisfying (E), (U), (N) and (D) on $\{b^x:b>\eta\}$ extends to any $b<\eta$ with a chart real on $(p,q)$.

Together with the base-axis end at $b_\diamond$, this would make $(\eta,b_\diamond]$ the **exact** domain of canonical selection on the base axis. That is a complete answer to Problem B for $b^x$.

## 6. In one line

Abel's equation leaves one free periodic function. The end at the complex fixed point pair removes it.

The conjectures assert three things:

1. **Inverse-branch class.** This works on the whole of $\mathcal K_{DW}$ exactly when the forced exponent lies in the disc.
2. **Degeneration at $\eta$.** Kneser's selection degenerates at $\eta$ into the parabolic-implosion coordinates.
3. **Exact domain.** Nothing real continues it below $\eta$ or above $b_\diamond$.
