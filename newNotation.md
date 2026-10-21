Let's continue by turning the proposed notation into a coherent system for your entire framework. The goal is to make the definitions shorter, eliminate unnecessary subscripts, and give each operator a precise mathematical role.

I suggest we establish the notation first, then rewrite the main definitions, and finally identify which parts of the theory need additional notation.

# 1\. Finalize the three principal operators

We retain the ordinary composition symbol and introduce only two new operators.

### Composition: $\circ$

For maps $F$ and $G$, define

$$
\boxed{(F\circ G)(x)=F(G(x)).}
$$

The map on the right acts first.

We use composition whenever we combine ordinary maps.

### Action: $\triangleright$

For a special mathematical operator $\mathfrak O$ and an object $X$, write

$$
\boxed{\mathfrak O\triangleright X}
$$

for the result of applying $\mathfrak O$ to $X$.

For example,

$$
\mathfrak D\triangleright G
$$

means the demotion of $G$, while

$$
\mathfrak P\triangleright F
$$

means the selected promotion of $F$.

The triangle is not composition. It denotes the action of a designated mathematical construction.

### Transport: $\square$

Define

$$
\boxed{G\square F:=G\circ F\circ G^{-1}.}
$$

This denotes the transport of $F$ through the coordinate map $G$.

The inverse transport is expressed by

$$
G^{-1}\square F
=
G^{-1}\circ F\circ G.
$$

Thus, we do not need a fourth operator for inverse transport.

**Convention:** Every expression involving $\square$ is understood on the domain where the required maps and inverses exist.

---

# 2\. Establish a compact alphabet of special objects

We now assign one Fraktur letter to each major construction.

| Symbol | Mathematical object |
| --- | --- |
| $\mathfrak A$ | Abel chart |
| $\mathfrak K$ | Koenigs function |
| $\mathfrak D$ | Demotion operator |
| $\mathfrak L$ | Lift-space operator |
| $\mathfrak S$ | Superfunction correspondence |
| $\mathfrak P$ | Promotion-selection operator |
| $\mathfrak R$ | Rank operator |
| $\mathfrak Z$ | Centralizer of the successor |
| $\mathfrak T$ | Transition operator |
| $\mathfrak H$ | Holonomy |
| $\mathfrak N$ | Depth |
| $\mathfrak C$ | Quotient operator |

This gives us 12 symbols.

Their meanings are defined once and then used consistently. We do not need to write out long German names inside equations.

There is one important distinction: an operator and its output are different mathematical objects. For example, $\mathfrak S$ denotes a correspondence, whereas $\mathfrak S\triangleright F$ denotes its value at $F$.

---

# 3\. Rewrite the basic definitions

We can now express the central constructions of your theory in the new notation.

## Definition 1. Successor, translation, and scaling

Define

$$
T_t(x)=x+t,
\qquad
M_c(x)=cx.
$$

The successor is

$$
\boxed{\suc:=T_1.}
$$

For the exponential family, retain

$$
E_a(x)=a^x,
\qquad
\Exp:=E_e.
$$

These definitions are already compact, so no new symbols are necessary.

## Definition 2. Demotion

The demotion of a superfunction $G$ is

$$
\boxed{
\mathfrak D\triangleright G
:=
G\square\suc.
}
$$

Expanding the definition of transport gives

$$
\mathfrak D\triangleright G
=
G\circ\suc\circ G^{-1}.
$$

This is exactly the original demotion construction, expressed more compactly.

The meaning is simple: conjugate the successor by $G$.

## Definition 3. Demotion at time $t$

To avoid the subscript in $\Dem_t[G]$, define a time-dependent action by

$$
\boxed{
\mathfrak D\triangleright(t,G)
:=
G\circ T_t\circ G^{-1}.
}
$$

At time $t=1$,

$$
\mathfrak D\triangleright(1,G)
=
\mathfrak D\triangleright G.
$$

The pair $(t,G)$ is an ordered input, not a new composition operator.

## Definition 4. Lift space

The lift space of $F$ is

$$
\boxed{
\mathfrak L\triangleright F
:=
\left\{
G:\mathfrak D\triangleright G=F
\right\}.
}
$$

Thus, the lift space contains all superfunctions whose demotion is $F$.

This preserves your original definition without requiring square-bracket application.

## Definition 5. Superfunction correspondence

Define

$$
\boxed{
\mathfrak S\triangleright F
:=
\mathfrak L\triangleright F.
}
$$

The result is a collection of superfunctions, not necessarily one selected map.

Therefore, $\mathfrak S$ is generally a correspondence rather than an ordinary single-valued function.

## Definition 6. Promotion selection

A promotion-selection rule chooses one member of the lift space:

$$
\boxed{
\mathfrak P\triangleright F
\in
\mathfrak S\triangleright F.
}
$$

The selection rule determines which member is chosen.

This distinction matters because the existence of a lift space does not automatically imply that a particular canonical promotion has been selected.

---

# 4\. Charts and their equations

We retain $\mathfrak A$ for an Abel chart.

The Abel equation becomes

$$
\boxed{
\mathfrak A\circ F
=
\mathfrak A+1.
}
$$

Here, $\mathfrak A+1$ denotes pointwise addition:

$$
(\mathfrak A+1)(x)=\mathfrak A(x)+1.
$$

We should retain this familiar notation because replacing pointwise addition with another operator would add complexity without improving clarity.

The flow generated by a chart is

$$
\boxed{
\Flow_t
=
\mathfrak A^{-1}\circ T_t\circ\mathfrak A.
}
$$

The corresponding generator is

$$
\boxed{
\Gen(x)=\frac{1}{\mathfrak A'(x)}.
}
$$

We retain $F^{-1}$ for the inverse function and $F'$ for differentiation. These are already clear and standard.

---

# 5\. The centralizer and the rank operator

## Definition 7. Centralizer

The centralizer of the successor is

$$
\boxed{
\mathfrak Z
:=
\left\{
G:G\circ\suc=\suc\circ G
\right\}.
}
$$

It consists of maps commuting with the successor.

Under the relevant assumptions, its elements can be written

$$
G(x)=x+p(x),
\qquad
p(x+1)=p(x).
$$

The centralizer is a collection of maps, not itself a map acting on an input. Therefore, we do not need to force it into the action notation.

## Definition 8. Rank

Suppose a ladder consists of maps

$$
\ldots,F_{z-1},F_z,F_{z+1},\ldots.
$$

The rank operation advances the ladder by one step.

We can express this without giving the rank operator a parameter subscript:

$$
\boxed{
\mathfrak R\triangleright F=G,
}
$$

where $G$ is the next rung after $F$.

Equivalently, when the ladder is already specified,

$$
G=F_{z+1}
\quad\text{if}\quad
F=F_z.
$$

The parameter $z$ need not appear in the operator's name.

---

# 6\. Transitions and holonomy

These constructions need slightly more care because they involve choices and paths.

## Definition 9. Transition

Suppose $\mathfrak P$ and $\mathfrak P'$ are two promotion-selection rules.

Their selected promotions of $F$ are

$$
G=\mathfrak P\triangleright F,
\qquad
H=\mathfrak P'\triangleright F.
$$

Define the left quotient of two maps by

$$
\boxed{
\mathfrak C\triangleright(G,H)
:=
G^{-1}\circ H.
}
$$

The transition from the selection $\mathfrak P$ to the selection $\mathfrak P'$ is then

$$
\boxed{
\mathfrak T\triangleright(\mathfrak P,\mathfrak P',F)
:=
\mathfrak C\triangleright(G,H).
}
$$

This preserves the order of your original quotient convention.

If the selections are reversed, the transition generally changes. The order must therefore remain explicit.

## Definition 10. Holonomy

For a loop $\gamma$ in the relevant space of maps or lifts, write

$$
\boxed{\mathfrak H\triangleright\gamma}
$$

for its holonomy.

This notation identifies the operation, but the actual definition must specify how transport along the loop is constructed and how the final object is compared with the initial one.

The notation alone does not establish any holonomy theorem.

---

# 7\. Depth

The depth of a map is the least number of demotions needed to reach the successor.

We can define it by

$$
\boxed{
\mathfrak N\triangleright G=n
}
$$

if $n$ is the least nonnegative integer for which

$$
\mathfrak D^{\,n}\triangleright G=\suc.
$$

Here, $\mathfrak D^{\,n}$ means $n$-fold iteration of demotion.

If no such integer exists, the depth is undefined or infinite, depending on the convention adopted.

This eliminates the separate depth notation $\dep G$.

---

# 8\. The notation rules we have established

Our system now follows these principles:

1. **Composition:** $F\circ G$.
2. **Special operator action:** $\mathfrak O\triangleright X$.
3. **Coordinate transport:** $G\square F$.
4. **Inverse:** $F^{-1}$.
5. **Derivative:** $F'$.
6. **Parameters:** retained when useful, as in $T_t$ and $E_a$.
7. **Special objects:** represented by single Fraktur letters.
8. **Collections:** written as sets or correspondences, rather than being forced into map notation.

We have not introduced $\star$, because no fourth operation has yet been shown to need it.

## One mathematical issue to settle before adopting this notation

There is a subtle distinction between the operator $\mathfrak D$ and the map produced by demotion.

The expression

$$
\mathfrak D\triangleright G
$$

is a map, while $\mathfrak D$ itself is an operator on a space of maps.

That distinction is consistent with the proposed notation, but the domains and codomains should be stated in the formal definitions.

Similarly, $\mathfrak S\triangleright F$ is a collection, whereas $\mathfrak P\triangleright F$ is one selected map. These outputs should not be treated as interchangeable.

**My recommendation for the next step:** finalize the three operators and rewrite your original notation table in LaTeX using exactly these conventions. Then check each definition against the original theory before replacing the old notation throughout the paper.
