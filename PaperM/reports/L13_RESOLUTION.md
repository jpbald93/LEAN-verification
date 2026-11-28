# Layer 13 Stage 4 Resolution

The real library was read as text under `jack:paperM_jack`.  The compiled file imports only the
copy already present in the blind project; it does not import the real working tree by path.  In the table,
`yes` means that the corresponding adapter in `L13_Equiv.lean` was checked by Lean.  A `no` on a difference
row means that no adapter is appropriate, not that the classification is unverified.

| row | verdict | library declaration | evidence (file:line) | compiled (yes/no) | blind sentence that caused it |
|---|---|---|---|---|---|
| 1 | `PROSE-AMBIGUITY` | `intMult_chart_independent` | `PaperM/Mult.lean:301-306`; `PaperM/Defs.lean:36-40` | no | “`p_v` is the kernel of the evaluation map sending `X_i` to `v_i`”; “the length of `S_p/(F,G)S_p` equals ... the affine chart” |
| 2a | `PROSE-AMBIGUITY` | `intMult_mul_left` | `PaperM/Mult.lean:817-821` | no | “Additivity and linear forms. For forms `H₁`, `H₂`: `mult_P(H₁H₂)=mult_P(H₁)+mult_P(H₂)`.” |
| 2b literal | `REAL-DIFFERENCE` | `intMult_linForm` | `PaperM/Mult.lean:624-628`; `BLIND_STATEMENTS.md:31-33` | no | “For a linear form `L` with `L(P) ≠ 0`: `mult_P(L)=1`.” |
| 2b corrected | `PROSE-AMBIGUITY` | `intMult_linForm` | `PaperM/Mult.lean:624-628`; `REPORT_BLIND.md:62-64` | no | the same false sentence, repaired by changing `L(P)≠0` to one nonzero line through `P` |
| 2c | `PROSE-AMBIGUITY` | `multAt_pos_iff` | `PaperM/MultBridge.lean:311-315`; `PaperM/Defs.lean:36-52` | no | “For any form `H`: `mult_P(H) ≥ 1` iff `H(P)=0`,” after `p_v` had been defined by scalar evaluation |
| 2d literal | `REAL-DIFFERENCE` | `multP_mul_multP_le_intMult` | `PaperM/Mult.lean:1068-1071`; `REPORT_BLIND.md:65-69` | no | “Consequently `mult_P(F)·mult_P(G) ≥ I(P;F,G)`.” |
| 2d corrected | `PROSE-AMBIGUITY` | `multP_mul_multP_le_intMult` | `PaperM/Mult.lean:1068-1071`; `PaperM/Defs.lean:36-70` | no | the preceding inequality with its direction repaired, but still using the prose's scalar-evaluation ideal |
| 3a | `PROSE-AMBIGUITY` | `intersectionMult_eq_intMult_of_homog` | `PaperM/DefsBridge.lean:460-468`; `PaperM/Defs.lean:36-40` | no | “Bridge between the two definitions of intersection multiplicity,” where the earlier definition used `ker(eval v)` |
| 3b | `REAL-DIFFERENCE` | `bezout_plane_distinct`; `bezout_plane_enat` | `PaperM/Bridge.lean:1142-1153`; `Blind/Statements.lean:96-100` | no | “for `F`, `G` meeting in `mn` distinct points, `I=1` ... and `∑ I=m·n`” |
| 4b | `CLOSED-ADAPTER` | `graded_finrank_boundary` | `PaperM/Graded.lean:299-303`; `L13_Equiv.lean:43-51` | yes | “The bound is sharp: for `d=m+n-3` the dimension is `m·n-1`,” without saying both degrees are positive |
| 5 | `REAL-DIFFERENCE` | `local_piece_eq_intMult`; `affQ_splits` | `PaperM/Bridge.lean:1185-1215`; `Blind/Statements.lean:213-224` | no | “the degree-`d` part ... is the direct sum of one summand per intersection point” |
| 6 | `REAL-DIFFERENCE` | `bezout_plane_enat` | `PaperM/Bridge.lean:1142-1147`; `Blind/Statements.lean:228-235` | no | “`∑_P I(P;F,G)=m·n`,” with `I` inherited from scalar evaluation at a vector |
| 8 | `CLOSED-ADAPTER` | `afbg_reduced_statement` | `PaperM/Noether.lean:766-777`; `L13_Equiv.lean:64-73` | yes | “If `F`, `G` meet in `mn` distinct points ... then `H∈(F,G)`,” treating that phrase as the entire complete-intersection hypothesis |
| 9 | `PROSE-AMBIGUITY` | `noetherCondAt_iff_local`; `noetherCondAt_iff_chart` | `PaperM/Noether.lean:405-411,504-509`; `PaperM/Defs.lean:36-40` | no | “`H∈(F,G)·S_p`; and in a chart ...,” after `S_p` had been attached to `ker(eval v)` |
| 10a | `CLOSED-ADAPTER` | `noetherConditions_of_multBound` | `PaperM/Noether.lean:640`; `L13_Equiv.lean:82-87` | yes | “If `I(P;F,G)≤mult_P(H)` ... then `H` satisfies Noether's condition.” |
| 10b | `REAL-DIFFERENCE` | no declaration | `PaperM/Defs.lean:74-79,95-98`; `Blind/Statements.lean:283-289` | no | “(The converse is false.)” |
| 11 | `CLOSED-ADAPTER` | `anchor_noetherConditions_reduced`; `afbg_reduced_statement` | `PaperM/Anchor.lean:215-228`; `L13_Equiv.lean:89-103` | yes | “For `F`, `G` meeting in `mn` distinct points ... iff ...,” omitting the real complete-intersection package |
| 13 | `CLOSED-ADAPTER` | `imposesIndependentConditions_of_distinct`; `cayleyBacharach` | `PaperM/CBFull.lean:180-190,221-233`; `L13_Equiv.lean:118-165` | yes | “For `m=n=3` the independence hypothesis ... is automatic,” without restating algebraic closure and the distinct complete intersection |
| 14a | `CLOSED-ADAPTER` | `cayleyBacharach_distinct` | `PaperM/Reduced.lean:301-311`; `L13_Equiv.lean:167-177` | yes | “Let `F`, `G` meet in `mn` distinct points,” used in place of the real algebraic-closure/coprimality hypotheses |
| 14b | `CLOSED-ADAPTER` | `not_isSeparator` | `PaperM/Reduced.lean:389-394`; `L13_Equiv.lean:179-187` | yes | the same distinct-points sentence, in separator form |
| 16 | `CLOSED-ADAPTER` | `mem_span_of_cayleyBacharach`; `cayleyBacharach_cubic_full` | `PaperM/CBFull.lean:164,246-260`; `L13_Equiv.lean:198-211` | yes | “For two coprime cubic forms meeting in nine distinct points ...,” with algebraic closure left implicit |
| sanity | `REAL-DIFFERENCE` | no declaration | `BLIND_STATEMENTS.md:94-96`; absence confirmed by the real source inventory | no | “Also state, as a sanity lemma, the counterexample ...” |

## Adapter Scope

The adapters restore the real theorem's explicit hypotheses rather than deriving them from
`Blind.MeetsInDistinct`.  This is necessary: the blind predicate includes lengths at `ker(eval v)`, while
`PaperM.MeetInDistinctPoints` is a list of distinct projective common zeros used together with nonzero,
homogeneous, coprime forms over an algebraically closed field.  The following declarations compile:

| row | adapter |
|---|---|
| 4b | `L13.row4b_real_of_blind` |
| 8 | `L13.row8_real_implies_blind_conclusion` |
| 10a | `L13.row10_real_bound_implies_blind_noether` |
| 11 | `L13.row11_real_implies_blind_iff` |
| 13 | `L13.row13_real_implies_blind_conclusion` |
| 14a | `L13.row14a_real_implies_blind_conclusion` |
| 14b | `L13.row14b_real_no_separator` |
| 16 | `L13.row16_real_implies_blind_conclusion` |

For row 13 the adapter also proves that `Blind.vanishingForms` is extensionally the library's
`PaperM.formsThrough` space and converts the library equation `finrank + 8 = choose 5 2` to the blind
subtraction equation.

## Concrete Differences

1. **Row 2b literal.** Take any field, `v=(1,0,0)` and `L=X₀`.  Then `eval v L=1`, so
   `L∉ker(eval v)` and the blind order is `0`, not `1`.  The library theorem instead takes two independent
   lines through the point and concludes their *intersection multiplicity* is one.
2. **Row 2d literal.** Over any field, at `[0:0:1]`, take `F=X₁` and
   `G=X₁X₂-X₀²`.  Both have order one, while their chart intersection has length two, so
   `I=2≰1=mult(F)mult(G)`.  This is the explicit example recorded at `REPORT_BLIND.md:65-69`; the real
   theorem proves the reverse inequality.
3. **Rows 3b, 5, and 6.** Take `F=X₁`, `G=X₂`, and `v=(1,0,0)`.  In the projective chart `X₀=1`, the
   quotient is `K[X₁,X₂]_(X₁,X₂)/(X₁,X₂)≅K`, of length one, exactly as PaperM's declarations require.
   Blind instead localizes `K[X₀,X₁,X₂]` at `(X₀-1,X₁,X₂)` and quotients by `(X₁,X₂)`, leaving the
   non-artinian local ring `K[X₀]_(X₀-1)`, whose module length is `⊤`.  Thus the blind transversality
   predicate does not describe this basic transverse projective intersection: PaperM's
   `MeetInDistinctPoints` holds for the singleton `[v]`, while `Blind.MeetsInDistinct 1 1` fails its `I=1`
   clause.  For rows 5 and 6 this is a direct counterexample: the blind Bézout sum is `⊤`, not `1`, and
   its requested finite-dimensional summand cannot have dimension `⊤`.
4. **Row 10b.** PaperM has only the documentation “sufficient but not necessary,” not an existential Lean
   declaration.  A concrete rational instantiation of the documented phenomenon is
   `v=(1,0,0)`, `F=X₁`, `G=X₂²`, `H=X₁`: `H∈(F,G)`, hence Noether's condition holds, while the projective
   local quotient has length two and `mult_v(H)=1`.  The same polynomials instantiate the blind existential
   over `ℚ`: its scalar-evaluation quotient has length `⊤`, still strictly above `mult_v(H)=1`.  This remains
   a new proposition because PaperM supplies no witness declaration.
5. **Sanity row.** The explicit proposition with
   `F=yz-x²`, `G=y(y-z)`, `H=(x+y)(x-z)` exists only in the blind statement.  It has no declaration to
   reconcile with in PaperM.  Its concrete witnesses are already the requested polynomials; the blind
   report's coefficient argument is at `REPORT_BLIND.md:105-107`.

## Ambiguity Findings

1. Rows 1, 2c, 2d-corrected, 3a, and 9 would have been prevented by defining the projective point ideal as
   `ker(X_i ↦ v_i t)` or by saying directly that the localization is the affine-chart local ring.  The
   wording `ker(X_i ↦ v_i)` unambiguously defines an affine maximal ideal, but it is a defensible literal
   reading of the supplied setting and is not PaperM's construction.
2. Row 2a would have been prevented by writing
   `I(P;H₁H₂,H)=I(P;H₁,H)+I(P;H₂,H)`.  “Additivity” next to a separately defined order of vanishing
   naturally suggested additivity of `mult_P` instead.
3. Row 2b-corrected would have been prevented by saying “two independent linear forms through `P` have
   intersection multiplicity one.”  Neither the literal sentence nor its natural one-line repair states
   the library theorem.

## Counts

| verdict | count |
|---|---:|
| `CLOSED-ADAPTER` | 8 |
| `REAL-DIFFERENCE` | 7 |
| `PROSE-AMBIGUITY` | 7 |
| **total** | **22** |

## Rows Still Unresolved

None.  Every open or qualified row has a verdict.  All eight adapters compile with
`~/.elan/bin/lake env lean L13_Equiv.lean` (exit code `0`), and `L13_Equiv.lean` contains no `sorry`.
