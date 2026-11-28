# REPORT — Paper M, layer 14b (draft v0.2)

Machine: john, `john:lean/paperM_john`, 2026-11-27. Brief: `BRIEF_LAYERS_JOHN4.md`.

This pass audits draft v0.2 against the complete twelve-module tree. No Lean file was edited. The stale bridge findings in `RESTATEMENTS.tsv` are resolved: `DefsBridge.lean` now proves `intersectionMult = intMult`, and `MultBridge.lean` now proves `multP = multAt` together with the requested positivity, zero, and line-estimate declarations.

`RESTATEMENTS_v02.tsv` has 60 audit rows plus its header. Totals:

| verdict | rows |
|---|---:|
| SAME | 44 |
| DIFFERENT | 5 |
| PROSE-STRONGER | 8 |
| PROSE-WEAKER | 3 |

Severity totals are 8 MAJOR, 6 MINOR, and 46 NOTE. Two `PROSE-WEAKER` rows are faithful narrowings of the two-line lemma and are NOTE-level; the third is the MINOR understatement of the separator equivalence.

## Rows Still Wrong

### MAJOR

| paper item | verdict | declaration | problem |
|---|---|---|---|
| Definition 2.2, common local factor | PROSE-STRONGER | none | No exported declaration takes a shared local factor at `P` as hypothesis and concludes `intersectionMult F G v = ⊤`. The length machinery and equality bridge do not package that claim. |
| Theorem 3.3, Bézout companion | DIFFERENT | `sum_intersectionMult_eq_mul`, `DefsBridge.lean:502` | The declaration is an equality in `ℕ` summing `(intersectionMult ...).toNat`; the prose presents an unqualified sum immediately after describing the bridge in `ℕ∞`. |
| Theorem 3.3, `⊤` direction | PROSE-STRONGER | `intersectionMult_eq_intMult_of_homog`, `intersectionMult_ne_top` | Equality proves that the two notions are `⊤` together, and coprime forms are finite, but the stated common-local-factor implication is not an exported theorem. |
| Theorem 5.1 proof, cofactor components | DIFFERENT | `exists_homog_cofactors`, `Noether.lean:239` | Lean chooses `A := if m ≤ l then component (l-m) a else 0` and similarly for `B`. The unconditional component formulas in the paper are false in the low-degree branches because natural-number subtraction truncates. |
| Theorem 6.3, statement | PROSE-STRONGER | `cayleyBacharach_distinct`, `Reduced.lean:305` | The numbered sentence omits algebraic closure, nonzeroness, homogeneity, and coprimality. `MeetInDistinctPoints` does not contain those hypotheses. |
| Theorem 6.3, proof ingredients | DIFFERENT | `mem_span_of_vanishes_off_one`, `Reduced.lean:286` | The implementation uses two lines, reduced AF+BG, and the two-line Koszul lemma. Separator existence and the Hilbert-function identity are later results, not ingredients of this proof. |
| Theorem 6.5, statement | PROSE-STRONGER | `cayleyBacharach_cubic_full`, `CBFull.lean:249` | The numbered statement omits the algebraically closed field hypothesis inherited from the section. |
| Theorem 6.5, dependency | DIFFERENT | `cayleyBacharach_cubic_full`; `cayleyBacharach_cubic_hind` | The cubic full theorem does not use automatic independence. It is proved directly from full Cayley–Bacharach; `cayleyBacharach_cubic_hind` is declared afterward and depends on the full theorem's development. |

### MINOR

| paper item | verdict | declaration | problem |
|---|---|---|---|
| Definition 2.6, equivalence | PROSE-WEAKER | `anchor_cayleyBacharach_statement`, `Anchor.lean:241` | The paper says one direction is proved; Lean proves the full equivalence under the complete hypotheses. |
| Theorem 4.3, nonemptiness | PROSE-STRONGER | `isectSet_finite`; `bezout_plane` | Positive-degree nonemptiness follows from Bézout, but no exported declaration states it. |
| Theorem 5.3, failure without homogeneity | PROSE-STRONGER | none | The formal equivalences require homogeneity, but the tree does not formalize the claimed failure without it. |
| Theorem 5.4, converse failure | PROSE-STRONGER | none | Only the forward multiplicity-bound implication is formalized; no theorem or counterexample establishes failure of the converse. |
| Theorem 6.1, “points” | PROSE-STRONGER | `cayleyBacharach_GP`, `CBGeneral.lean:115` | The declaration does not require `P i ≠ 0`, so its indexed common zeros need not all represent projective points. |
| Lemma 6.4.1, `n=0` proof branch | DIFFERENT | `mem_span_of_two_linear_mul_mem`, `Reduced.lean:211` | The paper says `n=0` gives `A=C=0`; Reduced instead proves that nonzero homogeneous `G` is an invertible constant, making every `Y` a member of `(F,G)`. |

### NOTE

| paper item | verdict | declaration | problem |
|---|---|---|---|
| Lemma 6.4.1, Reduced statement | PROSE-WEAKER | `mem_span_of_two_linear_mul_mem`, `Reduced.lean:205` | The paper assumes both `F` and `G` nonzero; the declaration only needs `G ≠ 0`. This is a harmless narrowing. |
| Lemma 6.4.1, CBFull statement | PROSE-WEAKER | `mem_of_linear_mul_mem`, `CBFull.lean:50` | This declaration likewise needs `G ≠ 0` but not `F ≠ 0`, and obtains nonzeroness of `M₂` from its other line hypotheses. This is a harmless narrowing. |

## Ten Most Significant Findings

1. **The formerly missing central bridge now exists.** `intersectionMult_eq_intMult_of_homog` proves the sharp equality for nonzero representatives and homogeneous forms over any field, with no nonzero or coprimality assumptions. `intersectionMult_eq_intMult` is the requested wrapper, and the value-one and distinct-point companions are present. Every stale `NONE` bridge verdict from the prior audit is obsolete.

2. **The single-form bridge also exists in full.** `multP_mk_eq_multAt`, `multAt_pos_iff`, `multAt_eq_zero_iff`, `multAt_le_intMult`, and `multAt_le_intMult_linForm` support all corrected clauses of Lemma 3.2. The positivity/zero equivalences carry the necessary `H ≠ 0`; the line estimate correctly uses a line through the point.

3. **The common-local-factor `⇒ ⊤` assertion remains unsupported as an exported statement.** The main equality means a top theorem for either notion would transport to the other, but no declaration expresses the paper's local-factor hypothesis and top conclusion. This affects Definition 2.2 and the explanatory paragraph after Theorem 3.3.

4. **The transported Bézout companion has a codomain mismatch.** `sum_intersectionMult_eq_mul` sums `.toNat` in `ℕ`. The actual `ℕ∞` sum is `bezout_plane_enat` for `intMult`; no named `intersectionMult` companion states that `ℕ∞` sum directly.

5. **The homogeneous-cofactor description needs conditionals.** The development does take homogeneous components of the original cofactors `a,b`, not components of `H`, which confirms the main correction. But it takes those components only when `m ≤ l` and `n ≤ l`; otherwise it explicitly chooses zero. The paper's unconditional equalities lose this essential truncated-subtraction branch.

6. **Theorem 6.3's proof sketch describes the wrong proof.** `mem_span_of_vanishes_off_one` chooses two lines through `P_j`, applies reduced AF+BG to `M₁E` and `M₂E`, and invokes `mem_span_of_two_linear_mul_mem`. The separator and Hilbert-function declarations occur later and serve other results.

7. **The two implementations of Cayley–Bacharach really do have the same hypotheses.** `cayleyBacharach_distinct` and `cayleyBacharach` both require an algebraically closed field, nonzero homogeneous coprime forms, `MeetInDistinctPoints`, the bound, and off-one vanishing. v0.2 correctly retracts the earlier claim that one implementation is stronger, but the numbered statement of Theorem 6.3 still suppresses those ambient hypotheses.

8. **The two-line hypotheses are correctly repaired.** Reduced explicitly assumes `M₁ ≠ 0` and `¬ M₁ ∣ M₂`; CBFull uses `M₁ ≠ 0` and `IsRelPrime M₁ M₂`. Nondivisibility does not imply nonzeroness, and the proof uses the two assumptions for different purposes: primality/cancellation and choosing the correct divisibility branch.

9. **Theorem 6.5's dependency description is reversed.** `cayleyBacharach_cubic_full` calls the full no-independence membership theorem. Automatic independence is proved later using results that already depend on full Cayley–Bacharach, so Corollary 6.2b can compare formulations retrospectively but cannot supply an input to Theorem 6.5's actual proof.

10. **The new infrastructure claims are otherwise accurate.** `pointIdeal_isPrime` has no `v ≠ 0` hypothesis; `flat_phiP` proves flatness from the localized chart ring to `LocalAt v`; `chgEquiv` is an explicit chart-change algebra equivalence; and `mem_of_vanishes_and_distinct` visibly ignores `_hs : s + 3 ≤ m + n` and calls the sharper theorem without it.

## Six New Claims

| claim | status | declaration | audit |
|---|---|---|---|
| Primality is proved for every `v`, including `v=0`. | SUPPORTED | `pointIdeal_isPrime`, `Defs.lean:42` | The instance is universally quantified and has no nonzero hypothesis. |
| Flatness is proved from the chart ring to `S_p`. | SUPPORTED | `flat_phiP`, `DefsBridge.lean:377` | The map is `phiP v hi : Loc i (affPt v i) →ₐ[K] LocalAt v`, with `v_i ≠ 0`. |
| The chart change itself is an isomorphism. | SUPPORTED | `chgEquiv`, `Mult.lean:245` | Lean constructs an explicit `K`-algebra equivalence between the two chart local rings. |
| `A` and `B` are the indicated components of the cofactors. | OVERSTATED | `exists_homog_cofactors`, `Noether.lean:239` | Correct only in the `m ≤ l` and `n ≤ l` branches; below those degrees Lean chooses zero. “Components of the cofactors, not of `H`” is supported. |
| The two-line lemma needs `M₁ ≠ 0` and `¬ M₁ ∣ M₂`. | SUPPORTED | `mem_span_of_two_linear_mul_mem`, `Reduced.lean:205` | Both are explicit and used; CBFull replaces nondivisibility with `IsRelPrime M₁ M₂`. |
| `mem_of_vanishes_and_distinct` carries an unused hypothesis. | SUPPORTED | `mem_of_vanishes_and_distinct`, `Noether.lean:790` | The unused hypothesis is exactly `_hs : s + 3 ≤ m + n`; the proof calls `mem_of_vanishes_and_distinct'`, which omits it. |

## Bridge Re-audit

All declarations requested by the brief are present:

| requested declaration | location | result |
|---|---|---|
| `multP_mk_eq_multAt` | `MultBridge.lean:272` | Matches v0.2. |
| `multAt_pos_iff` | `MultBridge.lean:312` | Matches, including `H ≠ 0`. |
| `multAt_eq_zero_iff` | `MultBridge.lean:318` | Matches, including `H ≠ 0`. |
| `multAt_le_intMult` | `MultBridge.lean:334` | Matches and is more general than the line case. |
| `multAt_le_intMult_linForm` | `MultBridge.lean:344` | Exact nonzero-line-through-`P` specialization. |
| `intersectionMult_eq_intMult` | `DefsBridge.lean:473` | Present; wrapper carries unused classical hypotheses. |
| `intersectionMult_eq_intMult_of_homog` | `DefsBridge.lean:463` | Sharp no-coprimality theorem. |
| `intersectionMult_eq_one_iff_intMult_eq_one` | `DefsBridge.lean:480` | Exact match. |
| `sum_intersectionMult_eq_mul` | `DefsBridge.lean:502` | Present, but uses `.toNat` and equality in `ℕ`. |
| `intersectionMult_eq_one_of_meetInDistinctPoints` | `DefsBridge.lean:511` | Exact match under the full hypotheses. |

## Verdict

Draft v0.2 is substantially but not fully statement-faithful to the complete tree: the missing bridges and most v0.1 defects are repaired, but eight MAJOR rows remain, chiefly the unexported common-factor/top claim, the transported-sum codomain, the unconditional cofactor-component formulas, and the §6 hypothesis/proof/dependency descriptions.
