# REPORT_BLIND — blind re-formalisation of `BLIND_STATEMENTS.md`

Writer: blind. I read only `BRIEF_BLIND_JACK.md`, `BLIND_STATEMENTS.md`, Mathlib sources under
`.lake/packages/mathlib` and my own files. I did not open `PAPER_M_blind.txt`, `run_blind.log`,
`~/paperM_jack` or any other PaperM development, and I did not grep the home directory.
`Blind.lean` imports only `Mathlib` and `Blind.Statements`; `Blind/Statements.lean` imports only `Mathlib`.

## 0. Definitions (all in `Blind/Statements.lean`, namespace `Blind`)

| prose | Lean | built from |
|---|---|---|
| `S = K[X₀,X₁,X₂]`, `S_d` | `S K`, `Sd K d` | `MvPolynomial (Fin 3) K`, `homogeneousSubmodule` |
| `p_v` | `pointIdeal v := RingHom.ker (eval v)` (+ `IsPrime` instance via `RingHom.ker_isPrime`) | Mathlib |
| `S_p` | `Sloc v := Localization.AtPrime (pointIdeal v)` | Mathlib |
| `mult_P(H)` | `mult v H : ℕ := if H = 0 then 0 else sSup {r ∣ H ∈ p_v^r}` | own |
| `I(P;F,G)` | `I v F G : ℕ∞ := Module.length S_p (S_p ⧸ (F,G)S_p)` | `Module.length` (ℕ∞-valued) |
| chart `X_i ≠ 0`, dehomogenisation | `dehom i : S K →ₐ A K` (`A K = MvPolynomial (Fin 2) K`, `X_i ↦ 1`), `chartPoint i v = (v_{i.succAbove j}/v_i)_j` | own |
| chart multiplicity `mult_{[v]}(F,G)` | `chartMult i v F G : ℕ∞` = length of `A_m/(F_*,G_*)A_m` | own |
| `ℙ²`, common zeros | `P2 K := Projectivization K (Fin 3 → K)`, `commonZeros F G` (uses `P.rep`), `Ip P = I P.rep` | Mathlib |
| Noether's condition | `NoetherAt F G H v` (∃ homogeneous `C`, `C(v) ≠ 0`, `C·H ∈ (F,G)`); `Noether F G H` (at every nonzero `v` with `F(v)=G(v)=0`) | own |
| meeting in `mn` distinct points | `MeetsInDistinct m n F G v` (`F,G ≠ 0`, homogeneous of degrees `m,n`, `v i ≠ 0`, pairwise non-proportional, common zeros, `I (v i) F G = 1`) | own |
| separator | `Separates d Y P Γ` | own |
| `(S/(F,G))_d` | `quotPiece d F G := S_d ⧸ ((F,G) ∩ S_d)` | own |
| forms of degree `d` vanishing on a set | `vanishingForms d pts` | own |

## 1. Table (17 blind items; 26 theorems)

All `#check @Blind.<name>` lines were run in a scratch file (`import Blind.Statements`): 26/26 succeed, no errors.

| blind item | Lean name(s) | `#check` line | note |
|---|---|---|---|
| 1 chart independence | `item1_chart_independence` | `#check @Blind.item1_chart_independence` | `I v = chartMult i v`; chart-independent for all `j` with `v j ≠ 0`; invariant under `v ↦ c•v`, `c ≠ 0` |
| 2 additivity & linear forms | `item2_mult_mul`, `item2_mult_linear_literal`, `item2_mult_linear_corrected`, `item2_mult_pos_iff`, `item2_mult_product_literal`, `item2_mult_product_corrected` | `#check @Blind.item2_mult_mul` (etc.) | two sub-claims are FALSE as written; literal + corrected versions both stated (§2) |
| 3 bridge | `item3_bridge`, `item3_distinct_sum` | `#check @Blind.item3_bridge`, `#check @Blind.item3_distinct_sum` | equality in `ℕ∞`, any field, no coprimality; `⊤ ↔ ⊤` and `1 ↔ 1` stated explicitly; distinct case: `I = 1`, zero set = the `mn` points, `∑ᶠ I = mn` in `ℕ∞` |
| 4 graded count | `item4_graded_count`, `item4_graded_count_sharp` | `#check @Blind.item4_graded_count` | `finrank K (S/(F,G))_d = m*n` (ℕ); sharpness needs `3 ≤ m+n` |
| 5 local–global | `item5_local_global` | `#check @Blind.item5_local_global` | alg. closed; `DirectSum.IsInternal` family indexed by the finite zero set, `finrank` of summand `= Ip` in `ℕ∞` |
| 6 Bézout | `item6_bezout` | `#check @Blind.item6_bezout` | alg. closed; finite, `∑ᶠ Ip = mn` in `ℕ∞`; nonempty under `1 ≤ m, 1 ≤ n` |
| 7 Max Noether | `item7_max_noether` | `#check @Blind.item7_max_noether` | alg. closed; `A` homogeneous of degree `l-m` (ℕ-subtraction), `l<m → A=0`, same for `B` |
| 8 reduced AF+BG | `item8_reduced` | `#check @Blind.item8_reduced` | any field; `H ∈ Ideal.span {F,G}` |
| 9 Noether local form | `item9_noether_local` | `#check @Blind.item9_noether_local` | any field; `NoetherAt ↔ H ∈ (F,G)S_p`, and `↔` affine-local membership in every chart with `v i ≠ 0` |
| 10 mult bound ⇒ Noether | `item10_mult_bound_noether`, `item10_converse_false` | `#check @Blind.item10_mult_bound_noether` | bound in `ℕ∞`; converse-false stated existentially over `ℚ` |
| 11 vanishing + distinctness | `item11_vanishing_distinct` | `#check @Blind.item11_vanishing_distinct` | `H ∈ (F,G) ↔ (∀ i, H(v i)=0) ∧ Noether F G H` |
| 12 Cayley–Bacharach general position | `item12_cayley_bacharach` | `#check @Blind.item12_cayley_bacharach` | points not necessarily distinct; independence as `finrank (vanishingForms (m+n-3) …) = C(m+n-1,2) − (mn−1)`; concl. `E(v j)=0 ∧ E ∈ (F,G)` |
| 13 cubic general position | `item13_cubic_general_position` | `#check @Blind.item13_cubic_general_position` | nine distinct common zeros of coprime cubics: independence (`finrank = C(5,2)−8`) and the vanishing conclusion |
| 14 CB distinct points | `item14_cayley_bacharach_distinct`, `item14_no_separator` | `#check @Blind.item14_cayley_bacharach_distinct` | `s + 3 ≤ m + n`; separator reformulation added (uses `Separates`) |
| 15 Koszul replacement | `item15_koszul` | `#check @Blind.item15_koszul` | context hypotheses on `F,G` and `M₁ ≠ 0` made explicit |
| 16 cubics | `item16_cubics` | `#check @Blind.item16_cubics` | `E ∈ Submodule.span K {F,G} ∧ E(v j) = 0` |
| counterexample | `counterexample` | `#check @Blind.counterexample` | `[Infinite K]`; `x,y,z = X 0, X 1, X 2`; vanishing at all nonzero common zeros ∧ `H ∉ Ideal.span {F,G}` |

## 2. Divergences

- **Global conventions.** "Form" = `IsHomogeneous` of some explicit degree. Points are nonzero
  `v : Fin 3 → K`; "common zero of `F`, `G`" means a `K`-rational nonzero `v` with `F(v)=G(v)=0`
  (over a non-closed field only rational points count, which is the literal reading). `Noether` quantifies
  over vectors rather than projective classes (equivalent, since vanishing is scale-invariant for forms).
  The form `C` in Noether's condition is required to be homogeneous (prose: "a form `C`").
- **Item 1.** The prose packs three claims into one; stated as a conjunction. Representative independence is
  a real claim, since `pointIdeal (c•v) ≠ pointIdeal v` as ideals of `S` (non-homogeneous elements).
- **Item 2 — additivity / `≥ 1` criterion.** With the `mult 0 = 0` convention, `mult(0·H₂) = mult H₁ + mult H₂`
  and `mult 0 ≥ 1 ↔ 0(P)=0` are false, so I added `H₁, H₂ ≠ 0` and `H ≠ 0` (the prose's multiplicity
  definition opens with "for a nonzero form", so this is the intended scope).
- **Item 2 — linear forms (FALSE as written).** "`L(P) ≠ 0` ⇒ `mult_P(L) = 1`": if `L(P) ≠ 0` then `L ∉ p_v`,
  so `mult_P(L) = 0`. Stated literally as `item2_mult_linear_literal` (unprovable) and in the evidently
  intended form `item2_mult_linear_corrected`: `L ≠ 0`, `L(P) = 0` ⇒ `mult_P(L) = 1`.
- **Item 2 — product bound (FALSE as written).** "`mult_P(F)·mult_P(G) ≥ I(P;F,G)`" is the reverse of the
  classical inequality. Counterexample: `F = X₁`, `G = X₁X₂ − X₀²` at `[0:0:1]` gives `1·1 = 1 < 2 = I`.
  Stated literally (`item2_mult_product_literal`, `I ≤ ↑(mF*mG)` in `ℕ∞`, unprovable) and in the classical
  direction (`item2_mult_product_corrected`, `↑(mF*mG) ≤ I`). Both mean "≥" read in some direction; the reviewer
  should decide which direction the source intends.
- **Item 3.** The "right-hand side is the chart multiplicity of item 1" is formalised as `chartMult i v` for
  any `i` with `v i ≠ 0` (such an `i` always exists for `v ≠ 0`). The `⊤ ↔ ⊤` clause follows from the equality
  but is kept because the prose states it. In the distinct-points clause I also stated that the common-zero set
  equals the `mn` given points and is finite, which is needed for `∑_P` to make sense as a `finsum`
  (`∑ᶠ` over an infinite set would silently be `0`). This is slightly stronger than the prose.
- **Item 4.** Sharpness (`d = m+n−3`) gets the extra hypothesis `3 ≤ m+n` to avoid ℕ truncation of `m+n−3`;
  `m*n − 1` is ℕ-subtraction (harmless: `mn ≥ 1` in the meaningful cases). Dimensions are `Module.finrank`
  (ℕ), as the prose has no `ℕ∞` here. The prose's "coprime" is `IsRelPrime F G`.
- **Item 5.** "One summand per intersection point" is an internal direct sum `DirectSum.IsInternal W` with `W`
  indexed by a `Finset` `Z` equal to `commonZeros F G` (finiteness is thus asserted too). The dimension claim
  compares `(finrank : ℕ∞)` with `Ip`. Nothing pins down *which* summand (e.g. kernel of the localisation
  map); the prose doesn't specify one, so the statement is existential. It is weaker than a canonical
  decomposition.
- **Item 6.** "Nonempty" is false when `m = 0` (nonzero constant `F` has no zeros), so it is stated under
  `1 ≤ m ∧ 1 ≤ n`. The other claims are unconditional.
- **Item 7.** `deg A = l − m` uses ℕ-subtraction, together with the explicit `l < m → A = 0` (same for `B`), as
  in the prose.
- **Items 8, 11, 14, 16.** `MeetsInDistinct` doesn't include coprimality (the prose's definition doesn't
  either). Item 16 adds `IsRelPrime F G` because the prose says "coprime cubic forms".
- **Item 10.** The "converse is false" remark is stated existentially over `ℚ` (one witness field), not for
  every field.
- **Item 12.** Independence is `finrank K (vanishingForms (m+n−3) (v '' {i | i ≠ j})) = C(m+n−1,2) − (mn−1)`
  (ℕ-subtraction). Since the points may repeat, "vanishing on those points" means vanishing on the image set.
- **Item 13.** The prose is informal ("nine points eight of which lie on two coprime cubics"). I read it as:
  nine **pairwise distinct** common zeros `v : Fin 9 → _` of two coprime cubics. Fix `j`; then (a) the other
  eight impose independent conditions on cubics (`finrank = C(5,2) − 8 = 2`), and (b) every cubic through
  them vanishes at `v j`. Distinctness is added because independence fails for repeated points. The ninth point
  being a common zero is also explicit (literally "nine points eight of which lie on…" might suggest the ninth
  need not be, but then the claim is false).
- **Item 14.** Added `item14_no_separator` (the same content via `Separates`, using the setting's separator
  definition), in addition to the literal statement.
- **Item 15.** The prose leaves `F, G, m, n` implicit. I assume the standing context: `F, G` nonzero, coprime,
  homogeneous of degrees `m, n`. Without coprimality the claim fails (e.g. `F = G`). I also added `M₁ ≠ 0`:
  `IsHomogeneous 1` admits `0`, and `M₁ = 0`, `M₂ ≠ 0` satisfies "`M₁ ∤ M₂`" while making the hypothesis
  `M₁Y ∈ (F,G)` vacuous, which makes the claim false.
- **Counterexample.** Stated with `[Infinite K]` as instructed. (Hand check: the common zeros are `[0:0:1]`, `[1:1:1]`,
  `[−1:1:1]` and `H` vanishes there; `H ∉ (F,G)` because in degree 2 the ideal is `span_K{F,G}`, and `H` has an
  `xy` term while `F` and `G` don't. So the statement looks true. I did not attempt a Lean proof.)

## 3. Items that could not be stated

None. Every item is stated. Two sub-claims of item 2 are literally false; each is stated literally and in corrected form.

## 4. Build facts

- `wc -l Blind/Statements.lean` → `389 Blind/Statements.lean`
- `~/.elan/bin/lake build` → `Build completed successfully (8708 jobs).` Only warnings, all "declaration uses `sorry`".
- `grep -c sorry Blind/Statements.lean` → `27` (26 theorem proofs + one occurrence of the word in the module docstring).
  There are 26 `theorem`s and no `sorry` inside any definition.
