# Layer 13 Comparison: Blind Statements vs PaperM

The comparison is extensional mathematical comparison, not proof comparison. A recurring substantive
difference is that `Blind.pointIdeal v = ker (eval v)` is the affine maximal ideal of the vector `v`,
whereas `PaperM.pointIdeal v = ker (X_i ↦ v_i t)` is the homogeneous prime of the projective point
`[v]`. Consequently `Blind.I` and `Blind.mult` are generally not PaperM's `intersectionMult` and
`multAt`; rows affected by this are not called equivalent merely because their displayed formulas match.

| blind item | blind name | real declaration | file:line | verdict | difference |
|---|---|---|---|---|---|
| 1 | `item1_chart_independence` | `intMult_chart_independent` | `PaperM/Mult.lean:303` | DIFFERENCE-REAL | Blind starts from length at `ker(eval v)` and also asserts chart-to-chart and scalar-representative conjunctions. Lean starts from the projective `intMult` and proves equality to one chart; its local ring is the affine chart local ring and representative independence is built through `Projectivization.mk`. |
| 2a | `item2_mult_mul` | `intMult_mul_left` | `PaperM/Mult.lean:819` | DIFFERENCE-REAL | The blind writer read “additivity” as order-of-vanishing additivity `mult(H₁H₂)=mult(H₁)+mult(H₂)` in `ℕ`, adding homogeneity/nonzero hypotheses. Lean's numbered result is intersection-multiplicity additivity `I(P;FG,H)=I(P;F,H)+I(P;G,H)` in `ℕ∞`, with no hypotheses. |
| 2b literal | `item2_mult_linear_literal` | `intMult_linForm` | `PaperM/Mult.lean:626` | DIFFERENCE-REAL | Blind states the false claim `L(P)≠0 → mult_P(L)=1`. Lean says two linear forms with linearly independent coefficient vectors, both through `P`, have **intersection multiplicity** one. |
| 2b corrected | `item2_mult_linear_corrected` | `intMult_linForm` | `PaperM/Mult.lean:626` | DIFFERENCE-REAL | The correction gives order one for one nonzero line through `P`; Lean concerns the intersection number of two independent lines. The corrected fact is mathematically standard but is not this real declaration. |
| 2c | `item2_mult_pos_iff` | `multAt_pos_iff` | `PaperM/MultBridge.lean:312` | DIFFERENCE-REAL | Quantifiers and nonzero hypotheses align, but Blind uses powers of `ker(eval v)`, while Lean uses powers of the homogeneous projective point ideal. For a homogeneous form the membership criteria agree only through a nontrivial bridge, not by the blind definition as presented. |
| 2d literal | `item2_mult_product_literal` | `multP_mul_multP_le_intMult` | `PaperM/Mult.lean:1069` | DIFFERENCE-REAL | The blind literal inequality is reversed: `I ≤ mult(F)mult(G)`. Lean proves the classical `mult(F)mult(G) ≤ I`, and uses `multP`/`intMult` rather than Blind's affine-vector definitions. |
| 2d corrected | `item2_mult_product_corrected` | `multP_mul_multP_le_intMult` | `PaperM/Mult.lean:1069` | DIFFERENCE-REAL | The inequality direction now matches, but the multiplicity notions do not: Blind localises the homogeneous ring at `ker(eval v)`; Lean uses chart order and chart intersection length at the projective point. Lean also needs no homogeneity hypotheses. |
| 3a | `item3_bridge` | `intersectionMult_eq_intMult_of_homog` | `PaperM/DefsBridge.lean:463` | DIFFERENCE-REAL | Lean bridges its homogeneous-prime `intersectionMult` to projective chart `intMult`. Blind instead equates its `ker(eval v)` length to its own chart construction; the extra `⊤` and `=1` clauses follow from its asserted equality but the source local ring is different. |
| 3b | `item3_distinct_sum` | `bezout_plane_distinct`; `bezout_plane_enat` | `PaperM/Bridge.lean:1151,1143` | BLIND-STRONGER | Blind's `MeetsInDistinct` assumes `I=1` using its own multiplicity and concludes exact zero-set coverage and an `ℕ∞` finsum over any field. Lean derives transversality/cardinality and Bézout only for nonzero coprime forms over an algebraically closed field. The blind assumptions omit those global hypotheses, so its conclusion is substantially stronger and generally unjustified. |
| 4a | `item4_graded_count` | `graded_finrank_large_sharp` | `PaperM/Graded.lean:280` | EQUIVALENT | Same nonzero homogeneous coprime hypotheses and same sharp range. Blind writes `m+n-2 ≤ d`; Lean writes the truncation-safe equivalent `m+n ≤ d+2`. Their quotient-piece representations are canonically equivalent, though not definitionally the same type. |
| 4b | `item4_graded_count_sharp` | `graded_finrank_boundary` | `PaperM/Graded.lean:300` | DIFFERENCE-REAL | Blind assumes only `3 ≤ m+n` and concludes at truncated `d=m+n-3`; Lean requires `1≤m`, `1≤n` and an explicit `d+3=m+n`, concluding `finrank+1=mn`. The degree and arithmetic conclusions agree in the positive-degree case, but Blind admits cases such as `m=0,n=3` that Lean excludes. |
| 5 | `item5_local_global` | `local_piece_eq_intMult`; `affQ_splits` | `PaperM/Bridge.lean:1189,1212` | BLIND-STRONGER | Blind asserts an internal direct-sum decomposition of the **graded quotient piece itself** for every `d≥m+n-2`, with existential summands indexed by projective intersections. Lean identifies each localisation's length and proves the auxiliary affine quotient's finrank is a sum of local finranks; it does not assert Blind's internal decomposition of `quotPiece d`. |
| 6 | `item6_bezout` | `bezout_plane_enat` | `PaperM/Bridge.lean:1143` | DIFFERENCE-REAL | Hypotheses and the `ℕ∞` sum shape match, and Blind adds the correct positive-degree guard to nonemptiness. But Blind sums lengths at `ker(eval P.rep)`, whereas Lean sums projective chart multiplicities; PaperM's bridge repairs its own homogeneous-prime `intersectionMult`, not Blind's affine-vector localisation. |
| 7 | `item7_max_noether` | `afbg` | `PaperM/Noether.lean:300` | EQUIVALENT | After unfolding `AFBG_Statement`, hypotheses, degree bookkeeping, zero-cofactor clauses, and conclusion coincide. `Blind.Noether` and `PaperM.NoetherConditions` have the same quantifier content, with `IsCommonZero` merely packaging the three antecedents. |
| 8 | `item8_reduced` | `afbg_reduced_statement` | `PaperM/Noether.lean:767` | BLIND-STRONGER | Lean requires algebraic closure, explicit nonzero/homogeneous/coprime hypotheses, and `MeetInDistinctPoints` (distinct common zeros). Blind assumes only its stronger-looking but differently defined `MeetsInDistinct`, which includes local `I=1` but no algebraic closure or coprimality. It therefore claims arbitrary-field ideal membership beyond the real declaration. |
| 9 | `item9_noether_local` | `noetherCondAt_iff_local`; `noetherCondAt_iff_chart` | `PaperM/Noether.lean:508,408` | DIFFERENCE-REAL | The chart-local equivalence has the same intended content, but Blind's first local ring is at `ker(eval v)`, while Lean localises at the homogeneous projective point prime. Blind conjoins both equivalences for all charts; Lean supplies separate theorems. |
| 10a | `item10_mult_bound_noether` | `noetherConditions_of_multBound` | `PaperM/Noether.lean:640` | DIFFERENCE-REAL | Quantifier scope and inequality direction match, but the two sides use different point ideals and hence different `I`/`mult`. Lean's `MultBoundOnIntersection` packages only nonzero rational common zeros exactly as Blind does. |
| 10b | `item10_converse_false` | no theorem counterpart (prose in `Defs.lean`) | `PaperM/Defs.lean:74-79,95-98` | NO-COUNTERPART | Blind promotes “not necessary” to an existential theorem specifically over `ℚ`. PaperM records the non-converse in documentation but has no declaration or witness theorem, and does not specialize the claim to rational points. |
| 11 | `item11_vanishing_distinct` | `anchor_noetherConditions_reduced`; `afbg_reduced_statement` | `PaperM/Anchor.lean:219`; `PaperM/Noether.lean:767` | DIFFERENCE-REAL | Lean proves, under algebraic closure plus nonzero/coprime forms and `MeetInDistinctPoints`, that Noether conditions are equivalent to vanishing; combined with reduced AF+BG this yields membership. Blind states membership iff `vanishing ∧ Noether` under only its alternative `MeetsInDistinct` predicate and any field. |
| 12 | `item12_cayley_bacharach` | `cayleyBacharach_GP_statement`; `cayleyBacharach_GP` | `PaperM/CBGeneral.lean:126,115` | EQUIVALENT | Same any-field, nonzero homogeneous coprime, degree, common-zero, independence, and vanishing hypotheses; the statement wrapper concludes both ideal membership and vanishing. Blind writes independence as a subtraction equality, while Lean uses `finrank + card = choose`; under `Fin (mn)` with fixed `j`, these encode the same condition. |
| 13 | `item13_cubic_general_position` | `cayleyBacharach_cubic_hind`; `cayleyBacharach_cubic` | `PaperM/CBFull.lean:264`; `PaperM/CBGeneral.lean:210` | BLIND-STRONGER | Blind claims over any field that nine distinct common zeros make independence automatic. Lean derives automatic independence only in the algebraically closed distinct-complete-intersection setting; its any-field cubic theorem assumes independence and additionally gives span membership. |
| 14a | `item14_cayley_bacharach_distinct` | `cayleyBacharach`; `cayleyBacharach_distinct` | `PaperM/CBFull.lean:184`; `PaperM/Reduced.lean:305` | BLIND-STRONGER | The conclusion and degree bound match, but real declarations require algebraic closure, nonzero homogeneous coprime forms, and `MeetInDistinctPoints`. Blind relies only on its `MeetsInDistinct`, whose local `I=1` uses the wrong point ideal and which does not state algebraic closure/coprimality. |
| 14b | `item14_no_separator` | `not_isSeparator` | `PaperM/Reduced.lean:390` | BLIND-STRONGER | Same no-separator conclusion and degree bound, but the blind separator is over a `Finset` of projective points and the blind assumptions omit Lean's algebraic-closure/coprimality package. The blind finite image also silently collapses duplicates, though its predicate asserts non-proportional representatives. |
| 15 | `item15_koszul` | `mem_span_of_two_linear_mul_mem` | `PaperM/Reduced.lean:205` | EQUIVALENT | Same homogeneous/coprime setup, linear forms, `M₁≠0`, `¬ M₁∣M₂`, degree bound, two membership hypotheses, and conclusion. Blind additionally assumes `F≠0`; Lean does not need it. This is a harmless redundant hypothesis, so the mathematical claim reconstructed is the same. |
| 16 | `item16_cubics` | `cayleyBacharach_cubic_full` | `PaperM/CBFull.lean:249` | BLIND-STRONGER | Conclusions coincide (span plus ninth-point vanishing), but Lean assumes algebraic closure and explicit nonzero homogeneous coprime forms with `MeetInDistinctPoints`. Blind gets most form data from its alternate `MeetsInDistinct`, separately adds coprimality, and claims the theorem over every field. |
| sanity | `counterexample` | no declaration counterpart | `BLIND_STATEMENTS.md:94-96` only | NO-COUNTERPART | The requested explicit counterexample is absent from PaperM. The blind theorem is also over every infinite field; depending on characteristic, the hand-listed projective zeros in its report need separate checking, although the statement itself quantifies all common zeros. |

## Blind-Side Omissions

| blind item | blind name | real declaration | file:line | verdict | difference |
|---|---|---|---|---|---|
| omitted support | — | `intMult_ne_zero_iff` | `PaperM/Mult.lean:374` | NO-COUNTERPART | PaperM's numbered support theorem says intersection multiplicity is nonzero exactly at a common point. Blind reconstructed an order-of-vanishing positivity theorem instead. |
| omitted positivity | — | `one_le_intMult` | `PaperM/Mult.lean:390` | NO-COUNTERPART | PaperM explicitly states every common point has intersection multiplicity at least one; no blind theorem states this. |
| omitted line intersection | — | `intMult_linForm` | `PaperM/Mult.lean:626` | NO-COUNTERPART | No blind theorem gives multiplicity one for two independent lines through their common point; both blind “linear” variants concern the order of one line. |
| omitted eventual form | — | `cone_additivity` | `PaperM/Bridge.lean:1132` | NO-COUNTERPART | Blind item 5 asks for an internal decomposition, but omits PaperM's actual numerical equality between the large graded-piece dimension and the finite sum of local multiplicities. |
| omitted separator existence | — | `exists_separator` | `PaperM/Reduced.lean:362` | NO-COUNTERPART | Blind states nonexistence through degree `m+n-3`, but not the sharp companion that a separator exists in degree `m+n-2`. |
| omitted membership CB | — | `mem_span_of_cayleyBacharach` | `PaperM/CBFull.lean:164` | NO-COUNTERPART | Blind item 14 concludes only vanishing at the last point; PaperM separately proves the stronger ideal-membership form for all allowed degrees. |

## Ranked Real Differences

1. **Wrong projective point ideal (items 1, 2c, 2d, 3, 6, 9, 10).** Blind uses
   `ker(eval v)`, the maximal ideal of one affine vector in `A³`; PaperM uses the homogeneous prime
   `ker(X_i ↦ v_i t)` and separately the affine chart local ring. This changes both multiplicity
   definitions and destroys projective scaling invariance at the definition level. It is the most
   misleading divergence because many later formulas look identical while denoting different lengths.
2. **Additivity and lines misidentified (item 2).** The paper's real declarations concern additivity
   of **intersection multiplicity** and the intersection of two independent lines. Blind instead states
   additivity of the order of a product and two variants about the order of one line, including the
   explicitly false `L(P) ≠ 0 → mult_P(L)=1` reading.
3. **Reversed Fulton inequality (item 2d literal).** The literal blind row says `I ≤ mult(F)mult(G)`;
   PaperM proves `mult(F)mult(G) ≤ I`. The corrected blind theorem fixes the direction but still uses
   the wrong local notions.
4. **Algebraic closure silently dropped (items 3b, 8, 13, 14, 16).** Blind repeatedly upgrades
   algebraically closed complete-intersection results to arbitrary fields. Quantifying only rational
   points does not permit those global Bézout, reduced AF+BG, automatic-independence, and general
   Cayley–Bacharach conclusions.
5. **Local-global decomposition overstated (item 5).** PaperM proves numerical additivity via an
   auxiliary affine quotient and identifies local lengths. Blind asserts an internal direct sum of the
   graded quotient itself, with unspecified existential subspaces; this is not the real declaration.
6. **Boundary hypotheses weakened (item 4b).** Blind's `3 ≤ m+n` does not imply both degrees are
   positive. PaperM requires `1≤m`, `1≤n` and exact degree bookkeeping `d+3=m+n`.
7. **Unproved non-converse specialized to `ℚ` (item 10b).** PaperM documents that the multiplicity
   bound is sufficient but not necessary; Blind invents a separate existential theorem over `ℚ` with
   no real declaration or supplied witness.

## Prose Misreadings

- The setting's phrase “kernel of evaluation sending `X_i` to `v_i`” is not a projective homogeneous
  point ideal. Read literally, it led directly to the wrong localisation. The prose should say
  `X_i ↦ v_i t`, or define the chart local ring first.
- “Additivity and linear forms” was ambiguous enough that the blind writer formalised order-of-vanishing
  additivity rather than `I(P;FG,H)=I(P;F,H)+I(P;G,H)`.
- “For a linear form `L` with `L(P) ≠ 0`, `mult_P(L)=1`” is simply false and conflicts with PaperM's
  actual two-independent-lines theorem. A line not through `P` has order zero.
- “Consequently `mult_P(F)·mult_P(G) ≥ I(P;F,G)`” uses the inequality symbol in the wrong direction
  relative to the real Fulton estimate.
- “For `m=n=3` the independence hypothesis is automatic” omits the distinct complete-intersection and
  algebraic-closure context needed by PaperM's automatic-independence theorem. The following phrase
  “nine points eight of which lie on” is also too weak to identify the ninth as a common zero.
- Items 8, 14, and 16 use “meet in `mn` distinct points” as though it supplied all global complete-
  intersection hypotheses over any field. PaperM keeps nonzero, homogeneous, coprime, and algebraically
  closed assumptions explicit where they are used.

## Omission Summary

The six omission rows above are the material blind-side omissions. Most important are
`intMult_ne_zero_iff`, `one_le_intMult`, and `intMult_linForm`: together they show that item 2 in the
blind prose did not describe PaperM's actual support/positivity/line-intersection package. The sharp
separator-existence result and the membership form of general Cayley–Bacharach were also not reconstructed.

## Compilation

- Copied `jack:paperM_jack/PaperM/*.lean` and `PaperM.lean` into the blind project only;
  `jack:paperM_jack` was not edited. `PaperM/Defs.lean` in the blind copy was not edited.
- Added a `PaperM` library stanza to `lakefile.toml`, then built the copied sources with
  `~/.elan/bin/lake build PaperM`; exit code `0`.
- The exact requested command `lake env lean L13_Equiv.lean` was attempted first; exit code `127`
  because `lake` is not on this shell's `PATH`.
- Equivalent executable command `~/.elan/bin/lake env lean L13_Equiv.lean` was run five times before
  the final audit: exit codes `1` (module not yet built), `0` (baseline), `1` (two proof obligations),
  `0`, and `0` after adding row 13. A final sixth run after the report audit also exited `0`.
- `L13_Equiv.lean` contains ten closed declarations: two predicate equivalences and one-way checks for
  rows 4a, 4b, 7, 9, 10a, 12, 13, and 15. Rows whose local rings genuinely differ, whose hypotheses
  are stronger than PaperM's, or which have no real declaration are marked `NOT CLOSED` in the file.
