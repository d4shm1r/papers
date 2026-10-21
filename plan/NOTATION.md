# Notation overview — the seven papers as of 2026-09-29

*Inventory only, no decisions. Built by extracting every math-mode symbol from the seven `.tex` files
(counts below are math-mode occurrences) and reading the line where each paper introduces it. Purpose: decide
one notation for the series. Scratch scripts: `notation.py`, `defs.py` (session scratchpad).*

Papers: **Ab** *Abel* (the object paper), **HE** *Half-exp*, **Hy** *Hyperoperations*, **Ba** *Bases*,
**Un** *Uniqueness*, **Li** *Linearisation*, **Fr** *Framework*.

---

## 1. The core objects and what each paper calls them

This is the main finding. The same object carries a different letter in different papers.

| object | Ab | HE | Hy | Ba | Un | Li | Fr |
|---|---|---|---|---|---|---|---|
| the map being iterated / promoted | `f` | `exp` | `H_{z}` | `H_n` | `F`, `H_n`, `\tet` | `F` | `F_z`, `f` |
| its interval | `I` | `\R` | `\Dom H_z = (d_z,∞)` | — | — | — | `I`, `J` |
| **Abel function (chart)** | `\Phi` | `A` | `\Phi_z` | — | `\Phi_K`, `A_L`, `A_K`, `A_i`, `\slog`, `h` (height) | `\Phi`, `\Phi_S` | `\Phi_z`, `\Psi` (§9) |
| **superfunction** | `F` | `F` (once) | `S`, `H_{z+1}` | — | `F`, `S`, `\pent_L`, `\pent_K`, `F_P` | `S = \Sop[F]` | `F_{z+1}` |
| rung / hyperoperation of rank `z` | — | `f_t` (fractional iterates of exp) | `H_z` | `H_n` | `H_n`, `F_z` | `H_z` | `F_z`, `F_{n,a}` |
| exponential of base `a` | — | `\exp` | `H_3`, `a^x` | `a^x`, `\operatorname{sexp}` | `E_a` | `F_a`, `\exp_a` | `E_a`, `F_{3,a}` |
| tetration | — | `\operatorname{tet}` | `\tet`, `H_4` | `\tet_a` | `\tet` | `\tet_a`, `H_4` | `\tet_a`, `F_{4,a}` |
| **seed** (initial function) | `\sigma` | no letter: `f_{1/2}` on `[a,0]` | `h`, `h_z` | `h` | `h` | "seed" (no letter) | `h` |
| **periodic freedom** | `p` (`P = \id + p`) | `\theta` (`\tau = \id+\theta`) | — | — | `p`, `g`, `\theta`, `M_4` | `\pi` (!) | `p` |
| group of `\id + p` | `\mathcal G` | — | — | — | "group of *Abel* Thm 2.4" | — | — |
| fractional iterates / flow | `f^{\circ t}`, `G_t` | `f_t`, `f_{1/2}` | — | — | — | `\Sop_t` (rank semiflow) | `G_t`, `E_a^{\circ t}` |
| **half-iterate** | `g` (Thm 3.3) | `f_{1/2}`, `f`, `g`, `g_\theta`, `g_b` | — | — | `\varphi`, `\varphi_h`, `\psi_S`, `\kappa` | — | `G_{1/2}`, `\kappa` |
| Kneser's half-iterate | — | `f_{1/2}`, `\kappa` | `\kappa` | — | `\kappa` | — | `\kappa` |
| **successor** `x ↦ x+1` | `T_1` | — | `\sigma` | `\sigma` (`H_0`) | — | `\sigma` | `\sigma` |
| translation by `t` | `T_t` | — | `T` | — | `T_1` | — | `T` |
| **fixed point (generic)** | `q` | `p` | `q_z` | `q_n` | `q`, `q_n`, `q_\pm` | `x_*` | `q_z`, `p < P` |
| complex fixed point of exp | — | `L`, `\bar L` | `L` | — | `L` | — | `L` |
| complex fixed point of tet | — | — | `P` | — | `P` | — | — |
| **multiplier** | `\mu` | — | — (its `\lambda` is a mode base, eigenvalue `m(\lambda)`) | — | `\lambda` (§2), `\mu` (§8) | `\lambda`, `\mu` (modes) | `\lambda` |
| log of multiplier | `\ell` | — | — | — | `\ell` | — | — |
| Koenigs function / inverse | `\chi` / `\Psi` | `\chi_p` / `\Psi` | — | — | `\chi_P` / `\Psi_P` | — | `\chi` |
| range floor of a chart | `c` in `(c,∞)` | — | `p_z` | — | `p` in `(p,∞)` | — | — |
| domain floor | — | — | `d_z` | `d_n` | — | `d_z` | — |
| rank / base / argument | — | — / — (`a` = seed endpoint!) / `x` | `z` / `a` / `x` | `n` / `a` / `x`,`y` | `z`,`n` / `a` / `x` | `z` / `a` / `x` | `z` / `a` / `x`, `b` |
| promotion operator | — | — | `\Sop`, `\Sop_c` | — | `\Sop`, `\mathcal C` | `\Sop` | `\Sop`, `\mathcal C` |
| class of maps | — | — | `\Kcl` | — | `\Kcl` | "admissible" | `\Kcl` |
| perturbation / response | `V` / `W` | — | `\varphi`, `\psi` | — | `V`, `\delta h` | `V` / `W`, `v`, `w` | — |
| Abel-coordinate variable | `u`, `w`, `t` | `s` | `x` | — | `w`, `z` | `x` | `u` |

## 2. One symbol, several meanings (collisions)

Across papers, and **within one paper** where marked ◆.

| symbol | meanings |
|---|---|
| `\sigma` | seed (Ab); **successor** `x+1` (Hy, Ba, Li, Fr); involution swapping orbits (HE) |
| `\Omega` | orbit space `\Omega_f` (Ab); domain of holomorphy of the canonical half-iterate (HE, Hy, Fr hypothesis (H)) |
| `\delta` | ◆Ab: `2\pi i/\ell` **and** the operator `\delta_f W = W - W\circ f`; ◆Un: difference function in a proof, variation `\delta h`, `2\pi i/\ell`; small constants (HE, Ba); variation `\delta Y` (Li) |
| `p` | periodic function (Ab, Un, Fr); range floor `p_z` (Hy); ◆Un also range floor `(p,\infty)`; generic point (HE); lower fixed point `p < P` (Fr); an exponent `p = 2/\ln 2` (Fr) |
| `P` | group element `\id + p` (Ab, Un); fixed point of `\tet` (Hy, Un); ◆Un both; limit value (Fr) |
| `q` | fixed point (Ab, Un, Hy `q_z`); ◆Un also `q = e^{2\pi i z}`; generic point (HE) |
| `s` | ◆Ab: Koenigs coordinate `s = \chi` **and** `s = e^{2\pi i w}` |
| `h` | seed (Hy, Ba, Un, Fr); **height chart** (Un atlas); conjugacy (Ab Thm 3.3, Fr); test function (HE) |
| `g` | half-iterate (Ab, HE); Szekeres dressing periodic function (Un); multiplier function `\Msp{g}` (Li); periodic `g(w)` in a proof (Ab, Un) |
| `F` | superfunction (Ab); rung (Li, Un, Fr); ◆Un both (`F` rung in §5, `F` superfunction in §8) |
| `S` | circle (Ab); superfunction (Hy, Un, Li); Schwarzian-type quantity (HE) |
| `G` | semiflow `G_t` (Ab, Fr); ◆Ab domain in Thm 5.1; plus `\mathcal G` the group |
| `V` | ◆Ab: half-strip (§§4–6) **and** deformation direction (§8); strips `V_i` (Ab, Un) |
| `\Psi` | Poincaré function (Ab, HE, Un); profile of a transition (Li); an Abel chart `\lambda/L` (Fr) |
| `\ell` | `\log\mu` (Ab, Un); transition scale `\ell(z)` (Li); `\ln a` (Fr) |
| `\lambda` | multiplier (Un §2, Fr); mode base / spectral parameter `m(\lambda)` (Hy, Li, Fr); old Koenigs multiplier (removed from Ab) |
| `\mu` | multiplier (Ab, Un §8); Borel measure (HE); second mode base `\lambda+\mu=2` (Li) — Ab calls its measure `\nu` |
| `\chi` | Koenigs function (Ab, Un, Fr); ◆HE also cutoff functions `\chi_1, \chi_2` |
| `\theta` | periodic function (HE, Un); contraction constant `\theta < 1` (Un damping criterion) |
| `\kappa` | Kneser's half-iterate `\kappa(0)` (HE, Hy, Un, Fr); slope constant in a proof (Ab) |
| `\tau` | `\id + \theta` (HE); additive function in a proof (Ab) |
| `\pi` | projection to the orbit space (Ab); **periodic function** in `\ker D\Sop` (Li); the number (all) |
| `m` | multiplier function `m(\lambda)` (Li, Hy, Fr); integer counts (Ab, Ba); `m^{*}` shift (Un) |
| `L` | fixed point of exp (all); a square-root operator (Li) |
| `M` | transition map (Ab, Un `M_4`); Cauchy-scheme height (Un numerics); multiplication `\Msp{}` (Li) |
| `\mathcal D` | ◆Hy: domain of joint continuity **and** the diagonal operator `\mathcal D[H]` |
| `T` | translation (Ab, Fr); imaginary period `T = 2\pi i/\ln\lambda` (Un, plan) |
| `c` | range floor (Ab); constants (all); Fourier coefficients `c_k` (Un); nodes `c_k` of the tower (HE) |
| `a` | **base** (Hy, Ba, Un, Li, Fr); ◆HE: the seed endpoint `a = \log f_{1/2}(0) < 0`; left end of a strip `V` (Ab) |
| `A` | Abel function (HE, Un §8, Ab Thm 5.1); `A(z)`, `A_z` coefficients (Li); addition `A_a` (Fr) |
| `K` | Kneser (`A_K`, `\pent_K`); bracket `K_z` (Hy); class `\Kcl`; compact set `K` |
| `\mathbb H` | upper half-plane (HE); hypothesis name (H), (HI) (Hy, Fr) |

## 3. One object, several symbols (synonyms)

- **Abel function:** `\Phi`, `A`, `\slog`, `h`, `\Psi` (Fr), "chart", "Abel coordinate". Five letters.
- **superfunction:** `F`, `S`, `H_{z+1}`, `\pent`, `F_P`. Five.
- **the rung below / the map promoted:** `f`, `F`, `H_z`, `F_z`, `E_a`, `\exp_a`, `F_a`. Seven, and `F` also means "superfunction".
- **successor / unit translation:** `\sigma`, `T_1`, `T`, `H_0`. Four.
- **half-iterate:** `g`, `f_{1/2}`, `f`, `\varphi`, `G_{1/2}`, `\kappa`. Six.
- **periodic freedom:** `p`, `g`, `\theta`, `\pi`, and its exponentiated form `\id + p`, `\tau`, `P`, `M`. Eight.
- **multiplier:** `\lambda`, `\mu`, `m`. Three.
- **exponential of base `a`:** `a^x`, `E_a`, `F_a`, `\exp_a`, `H_3`, `F_{3,a}`, `\operatorname{sexp}` (Ba, for tetration). Seven.
- **seed:** `\sigma`, `h`, `h_z`.

## 4. Alphabets in use

- **Greek:** 30 distinct letters, the heavy ones being `\Phi` (208), `\lambda` (196), `\mu` (143), `\sigma` (131), `\chi` (96),
  `\Omega` (87), `\eta` (67), `\varphi` (63), `\delta` (60), `\theta` (52).
- **Calligraphic:** `\mathcal G` (group), `\mathcal C` (condition / selection), `\mathcal P` (petals in Ab; periodic module in Li),
  `\mathcal Z` (centraliser), `\mathcal D` (two meanings in Hy), `\mathcal N` (level step), `\mathcal F` (Li), `\Sop = \mathcal S`,
  `\Kcl = \mathcal K`, `\Xsp = \mathcal X`, `\mathcal R` (proposal only). ◆`\mathcal P` means petals in Ab and a module in Li.
- **Operators:** `\tet`, `\slog`, `\pent`, `\hex`, `\operatorname{sexp}` (Ba only), `\Log`, `\Arg`, `\Fix`, `\Dom`, `\Ran`, `\Homeo`,
  `\operatorname{coker}`, `\operatorname{span}`; `\operatorname{tet}` is typed by hand 41 times in HE instead of `\tet`.
- **Blackboard:** `\R, \C, \Z, \N`, `\mathbb H` (HE).
- **Decorations:** `\bar L`, `\bar P`, `\hat\jmath`, `\bar r`, `\bar P`/`\bar W` (induced maps), stars `x_*`, `m^*`, `h_\star`.

## 5. Patterns worth deciding on

1. **Two letter-systems for the hierarchy.** Hy/Ba/Li write rungs `H_z`; Fr and Un §5 write `F_z`. Fr's central
   identity `\Phi_z = F_{z+1}^{-1}` is Li's `\Phi_z = H_{z+1}^{-1}`.
2. **`F` is overloaded at the core.** It is "the superfunction" in Ab and Un §8, and "the map" in Li and Un §5.
3. **Successor vs seed.** `\sigma` is the successor in four papers and the seed in Ab.
4. **The periodic freedom has no single name**, although the whole series is about it.
5. **Point names collide with function names.** `p, q, P` are fixed points, range floors, periodic functions and group elements.
6. **Multiplier split.** `\lambda` in Un §2 and Fr; `\mu` in Ab and Un §8; `\lambda, \mu` are also mode bases in Li.
7. **`\Omega`** now means the orbit space (Ab) but the holomorphy domain everywhere else.
8. **Local variables in proofs** (`\tau, \kappa, \delta, g, s`) reuse letters that are global elsewhere.

## 7. Proposed standard (v1, 2026-09-29) — to be tested on *Abel* first

> **Applied to *Abel* 2026-09-29** (test pass, builds clean): `\mu→\lambda`, `\delta=2\pi i/\ell → \tau`, seed
> `\sigma→s`, projection `\pi → [x]`, uniformisation `u → \bar\Phi`, group element `P → A`, semiflow `G_t → f_t`,
> domain `G → U_0`, strip `V → \Sigma`, `\Psi → \chi^{-1}`, TK charts `A_i → \Phi_i`, the TK difference `\delta → p`
> (it *is* the periodic freedom), branch index `N → k`, Koenigs coordinate `s → y`, `e^{2\pi i w}` `s → \xi`,
> discs `\Delta, D_j → \mathbb D`, transition ends `p, q → q_{\pm}`, complex variable `z → v`. Pre-pass copy in the
> session scratchpad. Other six papers not yet converted.

From the external proposal of 2026-09-29, with four corrections: the anchors of the hierarchy formula,
the base as a subscript rather than a superscript, the type of `\Phi`, and `\chi` kept apart from `\Phi`.

**Five rules.**
1. *Case marks role.* Lower case `f` is the map being iterated or promoted; capital `F` is a superfunction. In
   the hierarchy every rung carries its rank, `F_z`, because it plays both roles.
2. *Subscripts name the object and its parameters* (`\Phi_f`, `\delta_f`, `F_z`, `F_{z,a}`). Superscripts are
   reserved for iterates `f^{\circ t}`, inverses `f^{-1}` and derivatives `f'`, `f^{(k)}`.
3. *Greek is for charts, multipliers, the orbit space and named constants*, plus `\varepsilon`, `\nu` and local
   angles.
4. *Calligraphic is for groups, operators and classes*; Fraktur only for `\mathfrak g_f`.
5. *No letter carries two global meanings in the series.* Proof-local letters come from a fixed pool: `a,b,c`
   constants, `j,k,m,n` integers, `r,\rho` radii, `x,y,u,v,w,t,\zeta,\xi` coordinates, `h` conjugacies,
   `\gamma` paths.

**The table.**

| object | symbol | retired |
|---|---|---|
| map iterated / promoted | `f` (`f \colon I \to I` real, `U \to \C` complex) | `F` as map, `E_a`, `\exp_a`, `F_a`, `H_z` |
| real interval / complex domain | `I` / `U` | `\Omega` as domain, `G` as domain |
| orbit space, orbit class | `\Omega_f`, `[x]` | `\pi` as projection |
| Abel chart | `\Phi_f` (`\Phi` when `f` is fixed); `\Phi_z := \Phi_{F_z}` | `A`, `h`, `\Psi`, `\slog` as chart names |
| induced uniformisation | `\bar\Phi \colon \Omega_f \to \R/\Z` | `u` |
| superfunction | `F`, with `\Phi_f = F^{-1}` | `S` |
| translations | `T_t(u) = u + t`, `T = T_1` | `\sigma` as successor |
| seed | `s` | `\sigma`, `h`, `h_z` |
| periodic freedom | `p`, 1-periodic | `g`, `\theta`, `\pi`, `\tau` in this role |
| gauge map, group | `A = \id + p \in \mathcal G` | `P` as group element |
| its Lie algebra | `\mathfrak g_f = \ker\delta_f = \{p \circ \Phi\}` | — |
| fractional iterate, semiflow | `f^{\circ t}`, `(f_t)_{t \ge 0}` | `G_t` |
| half-iterate | `g` with `g \circ g = f`; Kneser's `\kappa` | `\varphi`, `G_{1/2}`, `f_{1/2}` as a name |
| invariant measure / differential | `\nu` / `\omega` | `\mu` as measure |
| fixed point, generic / in the hierarchy | `q`, `q_{\pm}` / `q_z` | `p` as point |
| named fixed points | `L, \bar L` (exp), `P, \bar P` (tet) | — |
| multiplier, its logarithm, torus period | `\lambda`, `\ell = \log\lambda`, `\tau = 2\pi i/\ell` | `\mu` as multiplier, `\delta = 2\pi i/\ell` |
| Koenigs coordinate and its inverse | `\chi`, `\chi^{-1}` | `\Psi` |
| Fatou coordinates | `\Phi_{\pm}` (translation model) | — |
| deformation of map / of chart / coboundary | `V` / `W` / `\delta_f W = W - W \circ f` | `V` as strip |
| half-strip, half-plane | `\Sigma`, `\Pi` | `V`, `V_i` |
| transition map between two ends | `M` (`M_n` at rank `n`) | — |
| promotion operator, class, selection condition | `\mathcal S`, `\mathcal K`, `\mathcal C` | — |
| hierarchy | `F_z` (base `e`), `F_{z,a}`; named `\exp, \tet, \pent, \hex, \slog = \Phi_3` | `H_z`, `F_z^a` |
| rank, base, argument, time | `z`, `a`, `x`, `t` | `a` as seed endpoint (HE), `b` as argument (Fr) |
| domain floor, range floor | `d_z`, `r_z` | `p_z` |
| named constants | `\eta = e^{1/e}`, `\kappa(0)`, `b^{*}`, `m^{*}`, `q_4` | — |

**The hierarchy formula, corrected.** `F_{z+1}(x) = F_z^{\circ x}(e_z)` with `e_0 = a`, `e_1 = 0`, `e_z = 1` for
`z \ge 2` (so `ab = (a+)^{\circ b}(0)`, `a^b = (a\cdot)^{\circ b}(1)`). The proposal's form with `1` throughout fails
at rank 2. Its content is Framework Prop `twoaxis`.

## 6. Questions for the decision

- One letter per core object across all seven papers (`f` the map, `\Phi` the chart, `F` the superfunction, …)?
  Which of the two hierarchy systems, `H_z` or `F_z`?
- A reserved alphabet policy? For example: Latin lower case for maps and points, Latin capitals for
  superfunctions and rungs, Greek only for charts, multipliers and named constants, calligraphic only for
  groups, operators and classes.
- One name for the periodic freedom (`p`, with `P = \id + p`?), and one for the multiplier (`\mu`, with
  `\ell = \log\mu`?).
- Keep `\sigma` for the successor (four papers) and rename the seed, or the reverse?
- Rename `\Omega` in HE/Hy/Fr (e.g. `U`), since Part I now owns `\Omega` for the orbit space?
- A fixed list of reserved named constants: `L, P, q_4, \eta, e, \kappa(0), b^{*}`?

---

## 8. Standard v2 (Fraktur), 2026-10-17. Proposal; the accepted parts are marked

v1 (§7) predates the Fraktur pass of 16 October. v2 supersedes it wherever they differ.

**Rules.**
1. *Latin* lower case is for points and the map being iterated (`f`, `g`, `q`, `x`). Latin capitals are rungs and
   superfunctions (`F`, `G`, `H`, `F_z`) and the elementary maps `T_t` (translation) and `M_c` (scaling). Named
   maps keep their names: `\tet`, `\slog`, `\pent`.
2. *Fraktur* marks objects built from a map. Upper case is used for functions attached to a map and for operators
   on maps. Lower case is used only for the successor `𝔰`.
3. *Calligraphic* is for groups, classes and correspondences: `𝒵`, `𝒦`, `𝒮`.
4. *Sans* is for the transition `𝖳`.
5. *Greek* is for scalars and named constants (`λ`, `ℓ`, `δ`, `θ_n`, `η`, `κ(0)`), sets (`Ω_v`, `Σ`, `Λ`) and bound or
   proof-local variables (a generic half-iterate `φ`, test functions `ψ`). Greek no longer names *global* functions.
   Exceptions, kept because each is a distinct object: Kneser's `κ`; *Linearisation*'s `χ`, `Ψ` and modes `φ_λ`;
   *Half-exp*'s `σ`.
6. A selection rule is named by its *label* (`⋄`, `𝔎`, `⋄_α`, `⋄_β`). The label is a subscript on what the rule
   selects.
7. These pairs are hard to tell apart in print, so only one letter of each pair may be used: `𝔄/𝔘`, `ℭ/𝔈`,
   `𝔊/𝔖`, `𝔒/𝔔`, `𝔅/𝔙`, `ℑ/𝔍`, `𝔐/𝔑/𝔚`. The real part prints as upright "Re", so it does not clash with the
   rank operator `ℜ`.

**Letters.**

| symbol | object | status |
|---|---|---|
| `𝔰` | successor `x ↦ x+1` (`= T_1`) | accepted 2026-10-16 |
| `𝔈` | the exponential `E_e` | accepted |
| `𝔄`, `𝔄_z` | an Abel chart, `𝔄∘f = 𝔄 + 1`; the chart of `F_z` | accepted |
| `𝔎` | Koenigs function, `𝔎∘f = λ𝔎` | accepted |
| `𝔇`, `𝔏`, `𝔓`, `ℜ`, `𝔒` | demotion; lift space; selected promotion; rank operator; holonomy | accepted (*Framework* §10) |
| `𝒵`, `𝖳`, `▷` | centraliser of `𝔰`; transition between rules; transport | accepted |
| **`𝔉_t`** | the flow of a chart: `𝔉_t = 𝔄⁻¹∘T_t∘𝔄` (v1's `f_t`; *Framework*'s `G_t`) | **accepted 2026-10-17** (letter) |
| **`𝔊`** | its generator, `𝔊 = 1/𝔄'`. It satisfies `∂_t 𝔉_t = 𝔊∘𝔉_t` and Julia's equation `𝔊∘f = f'·𝔊` | **accepted 2026-10-17** (letter) |
| `𝔄_⋄`, `𝔓_⋄ = 𝔄_⋄⁻¹`, `𝔉^⋄_t`, `𝔊_⋄` | the objects selected by `⋄` (were `A_⋄`, `T_⋄`, `F_{⋄,t}`, `v_⋄`) | proposed (diamond sheet converted) |
| `𝔄_𝔎 = log𝔎/ℓ` | the regular chart (rule label `𝔎`) | proposed |
| `𝒦_TK ⊂ 𝒦_end` | the classes where (T3), resp. (T3_end), can be stated (were `𝒞_TK`, `𝒞_end`) | proposed |
| `p`, `id + p ∈ 𝒵` | periodic freedom (v1). Near `L`, `𝔄_⋄ = (id + p)∘𝔄_𝔎 + c`, with `p = Σ θ_n e^{2πinu}`; this replaces `Θ` | proposed |
| `U_⋄`, `Ω_⋄ = 𝔄_⋄(U_⋄)` | domain and image of a ⋄-datum (`D_⋄ → U_⋄`) | proposed |
| `Σ`, `Λ` | strip, tract (proof-local) | proposed |

**Crosswalk: the "operators beside ⋄" proposal (external, 2026-10-17).**

| proposal | series object | comment |
|---|---|---|
| `𝒜(f)`, the set of charts | inverses of the lift space `𝔏(f)` (a `𝒵`-torsor) | — |
| `ℛ`, regular iteration | rule `𝔎`: `𝔄_𝔎 = log𝔎/ℓ`, `𝔉^𝔎_t` | `λ^t` hides the branch choice `ℓ`. At `L` the regular half-iterates are not real (`certify_regular_nonreal.py`). At a real point it is the P2 rule (pentation at `q₄`) |
| `𝒞`, another selection | any rule, i.e. a section of `𝔇` (`⋄_α`, `⋄_β` at rank 5) | — |
| `𝒢`, generator | `𝔊` | already proved: `𝔊 = 1/𝔄'`, Julia's equation (G2, Lean). `𝔊` is not a selection, since `𝔊[(id + p)∘𝔄] = 𝔊/(1 + p'∘𝔄)`. New corollary: `𝔊_⋄[f_t] = t·𝔊_⋄[𝔈]` for `0 < t ≤ 4` |
| `𝒩`, normalisation | (T4); the translations `T_c ⊂ 𝒵` | it removes only the constant part of `𝒵` |
| `𝒮`, symmetry transport | `▷` | `𝒮` is taken (superfunction correspondence). The naturality `𝔄_⋄[h⁻¹fh] = 𝔄_⋄[f]∘h − const` is LEAN for `h ∈ Aff⁺(ℝ)` (O2). It fails for general real-analytic `h` (*Abel* no-go). The largest group is open (O3) |
| `𝔓`, the operator that chooses the rule | clash: `𝔓` is the selected promotion | A rule chosen case by case is again a section of `𝔇`, so it is not a new level. The content is the case criterion: the series' rule fields over parameters, with `𝖳` and `𝔒` (B.2), R8, and the rank-5 split. The proposal's two cases are disjoint by *Abel* Cor 6.3: a real end with `λ > 0` never satisfies (T2)+(T3) |

**Applied so far (2026-10-17).**
- *Framework*: three notation rows, in green. The pending App. B block is converted (`𝔄`, `p`, `𝒦_TK`, `𝒦_end`, `Σ`, `Λ`).
- The diamond sheet's macros; strategy-tree2 chapter I and the map labels.
- `preamble.tex` gains `\Flow` = `𝔉` and `\Gen` = `𝔊`.

**Not yet:** *Framework* `G_t → 𝔉_t` (§5, accepted text: needs its own red/green pass), and the other six papers.

**Applied, 2026-10-17 (the author said yes to 𝔉 and 𝔊, to the Framework `G_t` pass, and to the rollout).** Accepted and folded 2026-10-17 (LEDGER §86); backups are in `<paper>/archive/<paper>-pre-v2-2026-10-17.tex`.

| paper | v2 changes |
|---|---|
| *Framework* | semiflow `G_t → 𝔉_t` (§5, 26 marks); notation rows `𝔉_t`, `𝔊`, `𝔄_⋄`/`𝔓_⋄`/`𝔄_𝔎`, `𝒦_TK ⊂ 𝒦_end`. The `G_s` of the loop in §10/B is another object and is kept |
| *Abel* | semiflow through `f`: `f_t → 𝔉_t` (10) |
| *Half-exp* | Kneser's chart `A → 𝔄` (67, shown in green only); flow `f_t → 𝔉_t` |
| *Hyperoperations* | flow `f_t → 𝔉_t` (3). The rank semiflow `𝒮_t` is kept, being another object |
| *Uniqueness* | charts `A`, `A_i`, `A_L`, `A_K → 𝔄` (21, green only); transition `M_4 → 𝖳_4`; its periodic part `θ → p` |
| *Bases*, *Linearisation* | nothing (their `A_n` is a set; `A_z` is a second derivative; documented exceptions) |

Before these diffs, *Half-exp* and *Hyperoperations* still carried the accepted 16 October pointer line as green markup. It was
folded; the text was verified identical by `pdftotext`.

## 9. Standard v3 — how a map is written (2026-10-17, as diffs; LEDGER §88)

Lab sheet: `~/book/lab/item1-operators.pdf`. Authoritative text: *Framework* §10, block "Conventions" and
"The defining equations as transports".

1. Round brackets take a point, square brackets take a map: `f(x)`, `𝔇[G]`, `𝔏[F]`, `𝔓[F]`, `𝒮[F]`, `ℜ[H_z]`, `𝔄_⋄[f]`.
2. `∘` for every composition (no juxtaposition); arithmetic on maps is pointwise (`𝔄+1`, `λ𝔎`, `1/𝔄'`).
3. On a map a superscript is only `f^{∘t}`, `f^{-1}` or `f'`; a number may carry a power.
4. A subscript is a parameter (`A_t`, `M_c`, `E_a`, `𝔉_t`, `𝔇_t`) or a selection rule (`𝔄_⋄`, `𝔓_⋄`, `𝔄_±`); the map a
   chart belongs to goes in brackets, `𝔄[H_z] = H_{z+1}^{-1}`.
5. Name elementary maps: `𝔰` (never `T_1`), `A_c` (addition), `M_c` (multiplication), `E_a` (exponential), `𝔈∘M_t` (not `x ↦ e^{tx}`).
6. Rungs `H_z` (base `a`: `H_{0,a}=𝔰`, `H_{1,a}=A_a`, `H_{2,a}=M_a`, `H_{3,a}=E_a`, `H_{4,a}=tet_a`).

Transport `G ▷ F := G∘F∘G⁻¹` (◁ dropped; back is `G⁻¹▷F`; `∘` binds tighter). The defining equations:
`𝔄▷f = 𝔰`, `𝔎▷f = M_λ`, `𝔄▷𝔉_t = A_t`, `𝔎▷f^{∘t} = M_{λ^t}`, `H_{z+1}▷𝔰 = H_z`, `𝒵 = {Z : Z▷𝔰 = 𝔰}`,
`𝔏[F] = {G : G▷𝔰 = F}`. These need injectivity, so the definitions stay `𝔄∘f = 𝔰∘𝔄` and `𝔎∘f = M_λ∘𝔎`.
Rejected from `newNotation.md`: ▷ as "apply an operator", □ as transport, `𝔇▷(t,G)`, and the letters
𝔑, ℭ, 𝔖, 𝔗, 𝔋 (look-alike rule).

**2026-10-18, the author:** `T` for addition "makes no sense" and `T_t` reads as a double t. Addition is `A_c`
(*Framework* already had `A_a(x) = x+a` in the hierarchy formulas), giving the triple `A_c`, `M_c`, `E_a`. Applied in
the pending diffs (Fr, Ba, Un). Clashes cleared: the Hardy-field proof's `A`, `A_*` are now `𝔄`, `𝔄_*`; the chain rule's affine `A(x)=tx+c` is
now `A_c∘M_t`. Kept: `T_F`, `T_exp` (first-order theories), the sans `𝖳` (transition), and *Linearisation*'s `A_z = ∂²H_z`
(a documented exception). *Bases*' sets `A_n(ℱ)` sit beside `H_1 = A_a`: flagged.
