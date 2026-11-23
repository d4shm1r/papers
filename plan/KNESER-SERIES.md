# Kneser's half-exponential: explicit convergent representations (2026-11-22)

Prompt: "find an explicit convergent representation of the normalised glued Abel chart at `b = e`, then invert its half-translation".
Script: `plan/kneser_series.py`, with its tables in `kneser_series.npz`. Inputs: the glued chart only (`glued_chart_bases.Glued`, `x* = |L|`).
Status: NUM, not certified, except §1, which is proved given book Ch. 6.

## 1. Structure: φ is the half-turn of Kneser's quotient domain (proved, given Ch. 6)

Notation:
- `χ` is the Koenigs function at `L`, and `P = χ⁻¹`. `P` is the Poincaré function: entire, with `P(Lζ) = e^{P(ζ)}`, `P(0) = L`, `P′(0) = 1`, and its Taylor coefficients are given by a recursion.
- `h = χ^{2πi/L} = e^{2πiΨ}` is the quotient map, `V = h(D) ∪ {0}` the quotient domain, and `Φ : V → 𝔻` the Riemann map with `Φ(0) = 0`.

The book's normalised chart satisfies `e^{2πiA} = Φ∘h` (Prop. normalised-chart). Hence `A(φz) = A(z) + ½` gives `Φ(h(φz)) = −Φ(h(z))`:

  **`h∘φ = R∘h`, where `R = Φ⁻¹(−Φ)` is the unique conformal involution of `V` fixing 0 (the half-turn of V about 0).**

  **`φ(z) = P(exp((L/2πi)·log R(h(z))))`**, with the branch of `log` that continues `2πi(Ψ(z) + ½)`.

More generally, `E_t` lifts the rotation `Φ⁻¹(e^{2πit}Φ)`, so Kneser's flow is the lift of the circle group `Aut(V, 0)`. No normalisation is involved, since `R` is intrinsic to `(V, 0)`.

Two consequences:
- `tet(w) = P(e^{Lw} Π(e^{2πiw}))` with `Π(q) = (Φ⁻¹(q)/q)^{L/2πi}`, and `Π(0) = κ = 1.71765 − 2.38451i`. This is kneser_theta1's form.
- `χ(φz) = e^{L/2} χ(z) · Π(−q)/Π(q)` with `q = Φ(h z)`. Only the odd part of `log Π` enters `φ`.

**Closed form.** A closed form for Kneser's `φ` is equivalent to a closed form for the half-turn of the explicit domain bounded by
`J = {χ(x)^{2πi/L} : x ∈ [Re L, |L|)}`. That is a Riemann-map problem, and none is expected. Moreover `J` is wild at one point (the
puncture class; `thm:no-limit-puncture`), so any series in `q` converges on `ℝ` only algebraically. The geometrically convergent
representations below therefore use coordinates in which `ℝ` is interior, which is what the glued chart provides.

## 2. Convergent power series (NUM)

| series | centre | radius (why) | first coefficients | use |
|---|---|---|---|---|
| `tet(w) = Σ tₙ wⁿ` | 0 | 2 (`log(w+2)` at −2; `tₙ2ⁿ → (−1)^{n+1}/n`) | 1, 1.091767351258309, 0.2714832129016919, 0.2124532481762533 | inverse; ratio ≤ ¼ on `[−½, ½]` |
| `tet − log(w+2)` | 0 | 3 (next singularity at −3) | | faster |
| `slog(x) = −1 + Σ sₙ xⁿ` | 0 | `\|L\|` = 1.3746 (branch points `L, L̄`) | 0.9159460564995, 0.2493545986722, −0.1104647597964 | the chart |
| `φ(x) = Σ φₙ xⁿ` | 0 | `\|L\|` (singular term `χ^{1+2πi/L}`: `φ` is `C⁵`, not `C⁶`, at `L`) | 0.4985632879411, 0.8763361322248, 0.2475521873109, 0.0245718116969, −9.52136e−4 | the half-exponential |

- **On `[0, 1]`:** `φ` from 30 terms matches the chart to 1.5·10⁻¹² (10 terms: 1.7·10⁻⁶; 20 terms: 4.3·10⁻¹⁰). Elsewhere on `ℝ`, use `φ(eˣ) = e^{φ(x)}` and `φ(log x) = log φ(x)`.
- **The inverse:** `φ = tet(slog + ½)`, with both series geometrically convergent on the fundamental interval.
- **φₙ for n ≤ 24** are listed in the script output and stored in `kneser_series.npz`.

## 3. An explicit scheme: the Walker–Robbins matrix slog (NUM)

`slog(x) ≈ −1 + Σ_{k=1}^{N} s_k x^k`, where `Σ_k s_k (kⁿ/n! − [k = n]) = [n = 0]` for `n = 0, …, N−1`. The entries are in closed form.

| N | 30 | 60 | 120 | 180 | 240 | 300 |
|---|---|---|---|---|---|---|
| max difference from the glued chart | 2.3·10⁻⁶ | 1.6·10⁻⁷ | 9.6·10⁻⁹ | 3.5·10⁻⁹ | 1.5·10⁻⁹ | 7.6·10⁻¹⁰ |

The difference falls about like `N⁻³`, with no floor down to 10⁻⁹. This is consistent with the matrix slog converging to Kneser's.
- **Not proved.** Its convergence would be a closed-form-entry representation of Kneser's slog.
- **Literature not checked.** I believe the question "is the intuitive slog Kneser's?" has been raised on the tetration forum. Grade it only after a search (novelty rule).

## Owed

- A literature check of §3.
- Certified enclosures of `tₙ` and `φₙ` (Arb; the chart inversion is the only non-explicit step).
- The odd part of `log Π` as the "half-exponential data": its first coefficient is `θ₁ = −0.0038 + 0.0906i` (kneser_theta1).
- A proof or refutation of convergence for the matrix slog. Its rate `N⁻³` may be tied to the `C⁵` regularity at `L`.
