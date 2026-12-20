# Asymptotics of the Taylor coefficients φₙ of Kneser's half-exponential (2026-12-14)

Status: **NUM**, not certified. Not yet in REGISTER or hexp.

## Claim

    φₙ = Σ_j Re(K_j L^{−n} n^{−α−j}),   α = 2 + 2πi/L = 6.44695 + 1.05794 i,

or, to leading order, φₙ ~ 2 Re(C L^{−n} n^{−α}). The values:
- C = 26.3153849 − 24.2502303 i (derived, see below; |C| = 35.785097, arg C = −0.744580). The free fit gave 26.37 − 24.19 i.
- K₁/K₀ = 8.35 + 12.35 i and K₂/K₀ ≈ −46 + 175 i.

In real form: φₙ ≈ 71.6 |L|^{−n} n^{−6.447} cos(n·arg L + 1.0579 log n − 0.742) · (1 + O(15/n)).

## Why α = 2 + 2πi/L (theory, from KNESER-SERIES §1)

`χ(φz) = e^{L/2} χ(z) Π(−q)/Π(q)`, with `q = Φ(χ^{2πi/L})`. The first non-analytic term of φ at L is
`s (1 − z/L)^γ` with `γ = 1 + 2πi/L` (Re γ = 5.447, which is why φ is C⁵ and not C⁶ at L), and its conjugate at L̄.
Darboux's method gives `[zⁿ](1 − z/L)^γ ~ L^{−n} n^{−γ−1}/Γ(−γ)`, so `α = γ + 1`. From the fit,
s = C·Γ(−γ) ≈ −0.0320 − 0.0113 i.

The large 1/n correction is expected: the Darboux factor alone contributes `γ(γ+1)/2 ≈ 17 + 6.3 i`. So the leading term
by itself is only good to about 20 % even at n = 100. Four terms give 3·10⁻⁵ there.

## Evidence

- `solver.py`: Kouznetsov Cauchy scheme, independent of the glued chart (copied from hexp/code/cauchy_check.py, residual 2.8e-15, 50 s).
  Writes fsol.npz.
- `coeffs.py r M`: φ = F(slog + ½) on |x| = r, FFT. At r = 1 it reproduces the certified κ₀…κ₁₂.
  At r = 1.32 vs 1.35 (|L| = 1.3746) the values agree to 3e-6 (n = 60), 6e-4 (n = 100) and 4e-3 (n = 120); trust n ≤ 110.
- `fit2.py`, free α fitted with ≥ 3 correction terms over windows in [30, 110]: α = 6.43–6.46 + 1.02–1.08 i, against theory
  6.4470 + 1.0579 i. The model-free local-recurrence estimate is too noisy to decide on its own.
- `fit.py`, `fit3.py`, α fixed at theory: K₀ is stable between windows to 0.3 %, and the residual is at the data noise.

## C derived (2026-12-14, `deriveC.py`)

    C = 2 L e^{L/2} θ₁ (−L/π₀)^{2πi/L} / Γ(−1 − 2πi/L)     (principal logs; θ₁ = π₁/π₀)

Here tet(w) = P(e^{Lw} Π(e^{2πiw})), with Π = π₀ + π₁q + … and P the Poincaré function at L.
- Derivation: χ(φz) = e^{L/2}ζ·Π(−q)/Π(q) with ζ = χ(z) and q = (ζ/π₀)^β(1 + O(q)), so φ_sing = −2e^{L/2}θ₁π₀^{−β}ζ^{1+β}.
- The branch of ζ^{1+β} fixed by w = slog z is (−L)^γ(1 − z/L)^γ with Log(−L) principal (checked at 4 points; the offset is 0·2πi).
- θ₁π₀^{−β} = −3.65992e-4 + 9.88713e-5 i does not depend on the normalisation of tet.
- With tet(0) = 1: π₀ = 1.717640195943 − 2.384443011730 i and π₁ = 0.153703550460 − 0.332334271495 i, from the Fourier
  modes of χ(F(x+iy))e^{−L(x+iy)} at y = 0.8, 1.0, 1.3 (they agree to 1e-11; the negative modes are ≤ 3e-15).
- A = −0.0320032880 − 0.0112440505 i is the coefficient of (1 − z/L)^γ.
- Check against the data: with C fixed at this value, the corrections fit φₙ (n ∈ [40, 110]) to 4–9e-5 relative, against
  1e-3 when C is fitted freely. K₁/K₀ = 8.33 + 12.9 i.
- Inputs are NUM (π₀, π₁ from the Cauchy solver, about 11 digits). The formula is exact for the leading term, given the
  structure in KNESER-SERIES §1.

## Owed

- Larger n needs multiprecision (the double-precision floor is reached near n ≈ 110).
- **Final form (2026-12-15), `darboux.tex`/`.pdf`:** proved given (I1) Ω_v, (I2) Fourier form of tet, (I3) end condition (T3);
  the branch hypothesis I4 is GONE. C = 2L e^{L/2} θ₁ τ / Γ(−1−2πi/L) with the intrinsic limit
  τ = lim_{z→L, z∈D} e^{2πiA(z)}(1−z/L)^{−2πi/L} (normalisation-free together with θ₁). Two-term theorem with
  k₁ = γ(γ+1)/2 − (γ+1)L(γ/2 − e^{L/2})/(L−1) = 8.3686 + 12.8751 i; real form 2|C| e^{−n Re L} n^{−6.447}[cos Θₙ + (|k₁|/n) cos(Θₙ − ε)].
  τ = −0.0079171 + 0.0840940 i, checked two ways: = (−L/π₀)^β (principal), and directly from the limit (`tau.py`, 6e-4 from
  three directions; m = ±1 would give |τ| = 1.1e-4 or 65, against 0.0845).
- **Certified 2026-12-15 (`cert_pi.py`, Arb, 8 min, output `cert_pi.out`/`.json`):** π₀ = 1.7176401959 − 2.3844430117i (±7e-11),
  π₁ = 0.15370355 − 0.33233427i (±3e-9), m = 0 ± 1.2e-11, τ = −0.00791708943 + 0.08409395332i (±1e-11),
  **C = 26.315385 − 24.250230i (±6e-7)**. Input: the record's CE at H = 2 (C0-SPEC §§19–20) via its own modules, plus the Lean
  sign lemma kneserChart_im_sign (branch) and I2. The new arguments in cert_pi.py's docstring are unread.
- **Literature check 2026-12-20 (LITERATURE §19): the leading term and its constant are KNOWN** (tetration-graph, public 11–12 Oct 2026,
  `kn.satz.halbexp_singularitaet_L`, envelope 71.57 k^{−6.447}|L|^{−k}). Ours: written proof with error term, closed k₁, certified constants.
- Owed: a human reading (CE provisos plus cert_pi's arguments).
- Folded into hexp (2026-12-15): Theorem 11.3 `thm:coeff-asym` + Corollary 11.4; numbers via hexp/code/darboux_numbers.py (reads cert_pi.json).
