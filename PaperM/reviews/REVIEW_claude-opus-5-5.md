# Review — Paper M draft v0.3.2 (reviewer: claude-opus-5-5)

## Verdict (3 sentences) + recommendation: Major revision

The mathematics and the Lean library hold up: every numbered theorem I checked has a declaration in `lean/` with matching hypotheses and conclusion (or a documented, harmless difference), there is no `sorry`/`axiom`/`native_decide`, and the 4.1 → 4.3 → 5.1 → 5.2 → 6.4.1 → 6.3 chain is real. But the v0.3.2 change itself is wrong in three separate ways. The "29 of 29 in `Satisfiability*.lean`" claim is false: those two files cover 21 declarations, the other 8 sit in the unnamed `w_easy.lean`, partly over ℚ. The "every hypothesis-bearing declaration cited in this paper" claim is false too: the 29 are the `AxiomsAll` list, not the cited ones. And the independence caveat names one of the two library theorems actually used. Add the john receipt's hash comparison (described as done when the receipt says it was unavailable), the omission of the closest prior art for the paper's one novelty claim (FormalCommons' arbitrary-degree residual-intersection theorem), and an authorship note that contradicts §7/§9 on whether the hand check has happened. With those, the draft still overstates its evidence in places a referee will check first.

## Findings

| # | severity | location (paper / Lean file:line) | finding | concrete fix |
|---|---|---|---|---|
| F1 | MAJOR | PAPER:401 (§7 row), 536–539 (§9.5), 605–610 (rev log); `checks/Satisfiability.lean`, `checks/SatisfiabilityB.lean`, `checks/w_easy.lean` | **The 29 witnesses are not in the two files named.** `Satisfiability.lean` has 21 `example`s covering 21 distinct declarations (`afbg` … `cayleyBacharach_cubic_full` = #9–#29 of `LAYER8A_REPORT`). `SatisfiabilityB.lean` has 5 `example`s on 4 declarations (`cayleyBacharach_cubic_full`, `imposesIndependentConditions_off_one`, `mem_span_of_cayleyBacharach_GP`, `cayleyBacharach_GP`), and all 4 are already in A. Together the named files cover **21**. Declarations #1–#8 (`intMult_chart_independent`, `intMult_mul_left`, `multP_mul_multP_le_intMult`, `bezout_number`, `cone_additivity`, `bezout_plane`, `bezout_plane_distinct`, `local_piece_eq_intMult`) are only in `w_easy.lean`, which the paper never names. `LAYER8_REPORT.md` gives no hash for it, and its "independent recompile" compiled only the two named files (`grep -c '^example' → 21 and 5`). | Name `w_easy.lean` in §7, §9.5 and the log, give its sha256, and recompile all three files against a clone of `9ad60d4`. Otherwise say "21 of 29 independently recompiled; 8 from an earlier job". |
| F2 | MAJOR | PAPER:3–5, 401, 536–537, 606–607 | **"Every hypothesis-bearing declaration that the paper cites" is false.** The 29 are exactly the `#print axioms` list in `checks/AxiomsAll.lean`. Only 12 of them are named in the paper; 17 are never cited. Conversely, about 19 hypothesis-bearing declarations the paper does cite are not witnessed as targets: `graded_finrank_boundary` (Graded:300), `intMult_linForm` (Mult:626), `exists_homog_cofactors` (Noether:239), `cayleyBacharach_cubic_hind` (CBFull:264), `imposesIndependentConditions_of_distinct`, `multAt_le_intMult`, `sum_intersectionMult_eq_mul`, `bezout_plane_enat`, `intersectionMult_ne_top`, `anchor_meetInDistinctPoints`, `anchor_noetherConditions_reduced`, `finrank_affQ_eq_sum_intMult`, `affQ_splits`, `multP_mk_eq_multAt`, `intMult_ne_zero_iff`, `one_le_intMult`, `multAt_*_iff`, `meetInDistinct_spec` (some of these are applied inside witnesses as helper steps). Numbered statements whose declarations are not witnessed: Cor 6.2 = `cayleyBacharach_cubic` (CBGeneral:210, GP cubic with `hind`), Thm 5.3 `noetherCondAt_iff_local`, Lemma 6.4.1 `mem_span_of_two_linear_mul_mem` / `mem_of_linear_mul_mem`, Thm 3.3 `intersectionMult_eq_intMult_of_homog`, Thm 5.4 `noetherConditions_of_multBound`. | Say "the 29 headline declarations of `AxiomsAll`". Either witness the numbered statements that are missing, or list them as not witnessed. |
| F3 | MAJOR | PAPER:401 last sentence, 609–610; Satisfiability.lean `hind3`; SatisfiabilityB.lean `hind` | **The independence caveat names the wrong set.** A's `hind3` uses `imposesIndependentConditions_of_distinct` (CBFull:223). B's `hind` uses a different theorem, `imposesIndependentConditions_off_one` (Reduced:398). Both are proved *from the distinct-point Cayley–Bacharach theorem itself* (`mem_span_of_cayleyBacharach` and `cayleyBacharach_distinct`). So the GP witness inhabits the GP hypothesis by means of the theorem the GP form is meant to complement. That is logically valid but circular as evidence. "That one witness" also understates: `afbg_reduced` is witnessed through `htr2 := meetInDistinct_spec …` (Bézout), `afbg_of_multBound` through `intersectionMult_eq_one_iff_intMult_eq_one` and `multAt_pos_iff`, and every coprimality through `isRelPrime_lineThrough` (CBFull:114). `LAYER8_REPORT`'s claim that "the other 28 are built from concrete polynomials only" is false. | Name both theorems. Say the witnesses for `afbg_reduced`, `afbg_of_multBound` and the GP pair go through library theorems. Ideally give an explicit dimension count for the 8 grid points: the finrank of cubics through them is 2. |
| F4 | MINOR | PAPER:401 ("over ℂ"); w_easy.lean:27–55 | Four of the 29 (`intMult_chart_independent`, `intMult_mul_left`, `multP_mul_multP_le_intMult`, `bezout_number`) are instantiated over **ℚ**. | Say "over ℚ or ℂ". |
| F5 | MINOR | PAPER:401, 538–539 ("additive to the pinned commit") | Not established against the commit. Both jobs and the recompile used `cp -a ~/paperM_jack`, a working copy (NUMBERS_AUDIT: dirty generated files). "LIB_IDENTICAL" compared `PaperM/` with the directory it was copied from, not with `9ad60d4`. The "j = 8 → 7" tamper test fails only because `hind3` is fixed at 8, so it says nothing about witness quality. `w_easy.lean` and `Satisfiability.lean` both define `PaperM.relPrime_X1_X2_C`; committing them together into one module would clash. | Recompile in a fresh clone of `9ad60d4` and record the hash. Drop or replace the tamper sentence. |
| F6 | MINOR | witnesses #16–#20, #25–#29 | Every CB witness uses `E = F` (or `F + G`). The "vanishes off `P j`" hypothesis is then discharged by "vanishes everywhere", so no witness exercises the case the theorem is about. Legitimate for inhabitation, but "no cited theorem is vacuously true" is the most the files show. | Say so, or add one witness whose `E` is not visibly zero at `P j`. |
| F7 | MAJOR | PAPER:452–455 | **"The two clones agree on all 81 tracked paths; the only 14 files whose hashes differ…" is unsupported, and self-contradictory.** `REPORT_PIN_FRESH_JOHN.md`: "Hash verdict: comparison unavailable; the pinned commit does not contain `FRESH_SHA256.txt`". Its verdict is **PARTIAL**, and `STATUS_PINFRESH_JOHN.md` says PARTIAL. No file in `evidence/` records an 81-vs-14 comparison. The sentence says both "agree on all 81" and "14 differ". The jack receipt says tamper rewrote **ten** tracked logs, not twelve. | Report john as PARTIAL with its two deviations. Drop the hash sentence unless the comparison is run and filed. |
| F8 | MAJOR | PAPER:549–552 vs 440, 516–517, 612 | **The authorship note says the hand check is complete** ("he has hand-checked it: every statement, every step … every number"). §7 and §9.1 say "Josh's hand check" "is"/"remains the final gate", and the revision log lists "hand check of this delta" as **open**. The note cannot be true while F1, F2 and F7 stand. Naming "Josh" in the body also clashes with the third-person "the author". | Make the note match the state of the check. Use one name convention. |
| F9 | MAJOR | §8 PAPER:477–496; abstract 27–28; §1 74–78 | **The closest prior art to the sole novelty claim is omitted.** `L15_PRIOR_ART_v02.md:98` and row (a), and `PRIOR_ART_2026-11-27.md:233`, record FormalCommons' `PlaneCurves.Projective.exists_isHomogeneous_intersectionCycle_eq_sub_of_card_eq_mul` (`Noether/Conditions.lean`). It is arbitrary-degree residual intersection for `de` distinct points, i.e. arbitrary-degree reduced AF+BG: this paper's Thm 5.2, the input to Thm 6.3. From it, CB follows by the two-line lemma that §8 itself calls "classical" (PAPER:508). §8 mentions only `Cubic/Residual.lean`. "Not found" survives, but a reader cannot judge the margin. | Cite that declaration in §8 and say plainly that what separates it from Thm 6.3 is Lemma 6.4.1. |
| F10 | MINOR | PAPER:474–475 | "Different definitions (… rather than the ChartApi/local-ring phrasing) and a different proof of Step A": "ChartApi" appears nowhere in `evidence/`. The evidence says FormalCommons' local ring is `HomogeneousLocalization.AtPrime` of **`pointIdeal P`** (L15:89), so it too builds on a homogeneous point ideal (degree-0 localisation vs. this paper's full `S_p`). Its AF+BG proof was not read (statements only, L15:80, 250), so "different proof of Step A" is unsupported. | State the difference exactly. Drop or substantiate the proof claim. |
| F11 | MINOR | §8(ii) PAPER:501–504; Thm 6.5, Cor 6.2b | "A new proof of a known theorem" understates the gap. The authors' own `l15_cb` / `cov_CB1_a_linear` hold **over any field**. Thm 6.5 and Cor 6.2b need `IsAlgClosed` (CBFull:203, section variable). This is a proof of a *special case* of the known cubic theorem. | Say so. |
| F12 | MINOR | §1 PAPER:77 vs §8 473 | §1 claims as new "the **axiomatic** bridge between the two definitions of multiplicity", while §8 disclaims priority for "the axiomatic characterisation of multiplicity" (FormalCommons #275). The bridge (`intersectionMult_eq_intMult_of_homog`, DefsBridge:463) is a flat base-change length comparison, not axiomatic. A novelty claim about two *internal* definitions also cannot have been tested by any search. | Drop "axiomatic". Present the bridge as a feature, not a novelty. |
| F13 | MINOR | Lemma 3.2(a) PAPER:173–174 | "Equality exactly at transversal intersections" is unproved and false under the paper's own usage of "transversal" (= `I = 1`, PAPER:61, 527). `mult·mult = I` also holds where `I > 1`, e.g. two nodes with distinct tangents (4 = 4). Fulton's condition is "no common tangents". | "Equality iff no common tangent (Fulton §3.3), not proved here." |
| F14 | MINOR | Lemma 3.2(a) PAPER:168–169; Mult:819 | "`I(P; FG, H) = I(P; F, H) + I(P; G, H)` … with no hypotheses" is proved for the chart `intMult`, not `I` = `intersectionMult`. The bridge to `I` (DefsBridge:463) needs homogeneous `F`, `G`, so (c)'s "read as one object" holds only for forms. | Write `intMult`, or add "for forms". |
| F15 | MINOR | Thm 3.3 PAPER:188–192; DefsBridge:513 | The paragraph opens "over any field, with no coprimality hypothesis" and then lists "`I(P_j) = 1` for curves meeting in `mn` distinct points" as a companion. That declaration needs `IsAlgClosed`, `F, G ≠ 0` and coprimality. | Attach the hypotheses to the companion. |
| F16 | MINOR | Thm 4.2 proof PAPER:224–226; Bridge:1132–1136 | "The graded piece agrees with the slice in high degree (`finrank_affQ_eq_sum_intMult`, `cone_additivity`)": `cone_additivity` is literally `rw [bezout_plane, graded_finrank_large_sharp]`, a **corollary** of Bézout, not a comparison step. The comparison is `exists_saturation` / `finrank_affPiece_eq` / `finrank_affQ_eq` (Bridge:875–911), which the paper does not cite. §1 item 2 presents Thm 4.2 as an ingredient of Thm 4.3; in Lean, 4.2 is derived from 4.3. | Cite the saturation lemmas. Present Thm 4.2 as a consequence. |
| F17 | MINOR | Thm 4.1 PAPER:204–216; Graded:280, 322 | The sharp Thm 4.1 is `graded_finrank_large_sharp` (Graded:280), which is uncited. The cited `bezout_number` (`∃ D, ∀ d ≥ D`) is weaker. "Records the threshold as an existential … because the sharpness is used later" is a non sequitur: the existential discards the threshold. | Cite :280. |
| F18 | MINOR | Thm 5.4 PAPER:290–293; Noether:640 vs 647 | Thm 5.4 (bound ⇒ Noether's condition, homogeneous, any field) is `noetherConditions_of_multBound` (:640). The paper cites `afbg_of_multBound` (:647), which adds `IsAlgClosed`, nonzero and coprime, and concludes AF+BG. | Cite :640. |
| F19 | MINOR | Thm 5.5 PAPER:298–299; Noether:790 | The cited `mem_of_vanishes_and_distinct` carries `_hs : s + 3 ≤ m + n`, so it gives "vanishing ⇒ `H ∈ (F, G)`" only for `deg H ≤ m+n−3`. The unrestricted form is `mem_of_vanishes_and_distinct'` (:781) or `afbg_reduced_statement`. | Cite the primed one. |
| F20 | MINOR | §6 PAPER:342–344; Reduced:149–155; Def 2.6 PAPER:148–149 | "The Hilbert function identity … from Theorem 4.1": `finrank_formsThrough_add` is proved from `vanishingIdeal_eq_span` (reduced AF+BG) plus `finrank_quotPiece_add`; Thm 4.1 is not used. Def 2.6 says the separator form is used "for the degree bookkeeping", while §6 says separators are not inputs to the proof. | Fix the attribution. Reconcile Def 2.6 with §6. |
| F21 | MINOR | Thm 6.1 PAPER:308–310 | "Not necessarily distinct and not required to be nonzero" is true of the binder but misleading. Since `ImposesIndependentConditions` counts `Fintype.card ι` (Defs:134), the hypothesis forces the `mn − 1` vectors other than `v j` to be pairwise non-proportional, and nonzero when `m+n−3 ≥ 1`. Only `v j` is free. | Say so. |
| F22 | NOTE | Step B PAPER:264–266; Noether:262; Bridge:714–729 | Line avoidance needs only `[Infinite K]` plus finiteness. Algebraic closure enters Step B through the projective Nullstellensatz `exists_idealOfVars_pow_le` (`(X)^N ⊆ (F, G, L)`). Step B also needs `m ≥ 1` (Noether:142), with the `m = 0` branch handled separately (:283). | One sentence each. |
| F23 | MINOR | §7 PAPER:419–421 | "Every row was dispositioned" is unchanged, although `READ_v03.md:29` found no disposition ledger. `REPORT_LAYER14_v03.md` (with STILL-WRONG and NEW-PROBLEM rows) is not cited. | Attach the ledger or soften. Cite v03. |
| F24 | MINOR | §7 PAPER:422–426 | The blind-pass numbers (26 theorems, 17 items, "the same two") cite `REPORT_BLIND.md` and `L13_COMPARE.md`, neither in `evidence/`. `L13_RESOLUTION.md` has 22 rows (14 item numbers + sanity) and 7 `REAL-DIFFERENCE` verdicts. | Supply the files, or restate from `L13_RESOLUTION`. |
| F25 | MINOR | §8 PAPER:492 vs §7 427–428 | §7 correctly says "106 recorded evidence entries — … repeats and failed attempts included". §8 says "106 recorded queries". Many TSV rows are file reads of already-found repos (19 FormalCommons, 9 jpbald93, 8 Pksingh) or failed reads. | Use §7's wording. |
| F26 | MINOR | §7 PAPER:455–457 | The packaging defect names only `AxiomsGate.lean`. The gate also regenerates `AxiomsSweep.lean` (john diff), and tamper rewrites ten tracked logs. `READ_v03` already flagged this. | Name all three. |
| F27 | NOTE | Def 2.1 PAPER:101–102 | "For `v ≠ 0` the ideal is homogeneous": no declaration says so. Only one direction of the component criterion is proved (DefsBridge:209), plus the form case (Noether:484). | Mark it "docstring, not a theorem", as is already done for the generators. |
| F28 | NOTE | Def 2.4 PAPER:132; Defs:109 | The predicate does not tie `m`, `n` to the degrees of `F`, `G`; they only size `Fin (m*n)`. | One clause. |
| F29 | NOTE | Lemma 3.2(b) PAPER:177, 179 | Citation order reversed. `multAt_le_intMult` holds for any nonzero form through `P`, not only lines. | Cosmetic. |
| F30 | NOTE | Rev log PAPER:580, 588 | "Favle 5.2" should be "Fable 5.2". The v0.2 entry's "5,903 + 15" is stale (16). | Fix. |
| F31 | NOTE | refs 6–10 | No commit hashes or dates, though the evidence has them: Mathlib `v4.33.1`; FormalCommons merge commits `eca8c2d`/`8330a40`; jpbald93 `d9c674c`; Pksingh `1babfc4`. | Add them. |

## Statement-by-statement audit

| paper stmt | Lean decl (file:line) | same? | discrepancy |
|---|---|---|---|
| Def 2.1 `p_v` | `pointIdeal` Defs:39; prime Defs:42 | yes | Homogeneity asserted, not proved (F27). |
| Def 2.2 `mult_P`, `I` | `multAt` Defs:51 (ℕ, sSup); `intersectionMult` Defs:69 (ℕ∞) | yes | Codomains and `H ≠ 0` caveat correct; finiteness needs `v ≠ 0` (DefsBridge:492). |
| Def 2.3 | `NoetherCondAt` Defs:80; `NoetherConditions` Defs:88 | yes | K-rational quantifier (fine under `IsAlgClosed`). |
| Def 2.4 | `MeetInDistinctPoints` Defs:109 | yes | F28. |
| Def 2.5 | `CayleyBacharach_Statement` Defs:169 | yes | ℕ discussion correct. |
| Def 2.6 | `IsSeparator` Defs:138; `not_isSeparator` Reduced:390 | yes | Contradicts §6 on use (F20). |
| Thm 3.1 | `intMult_chart_independent` Mult:303 | yes | Homogeneity stated. |
| Lem 3.2(a) | Mult:819, :626, :374, :390, :1069 | Lean weaker than the prose | About `intMult`, not `I` (F14); equality clause unproved and wrong (F13). |
| Lem 3.2(b) | MultBridge:312, :318, :334 | yes / Lean stronger | — |
| Lem 3.2(c) | `multP_mk_eq_multAt` MultBridge:272 | yes | `v ≠ 0`, homogeneous `H`. |
| Thm 3.3 | DefsBridge:463; companions :485, :502, :513 | yes / companion needs more | F15. |
| Thm 4.1 | `graded_finrank_large_sharp` Graded:280 (uncited); `graded_finrank_boundary` :300; `bezout_number` :322 | yes via :280 | Cited decl weaker (F17). |
| Thm 4.2 | `cone_additivity` Bridge:1132 | yes | Proof description wrong (F16). |
| Thm 4.3 | `bezout_plane` Bridge:1124; `bezout_plane_enat` :1143 | yes (for `intMult`) | Stated as such. |
| Thm 5.1 | `afbg : AFBG_Statement` Noether:300; Defs:148 | yes | Exact, including the zero branches. |
| Thm 5.2 | `afbg_reduced_statement` Noether:767 | yes | — |
| Thm 5.3 | `noetherCondAt_iff_local` Noether:508; `_iff_chart` :408 | yes | Not cited by name. |
| Thm 5.4 | `noetherConditions_of_multBound` Noether:640 | yes; paper cites :647 | F18. |
| Thm 5.5 | Noether:790; Reduced:132; Anchor:219 | cited decl weaker | F19. |
| Thm 6.1 | `cayleyBacharach_GP` CBGeneral:115; `mem_span_…_GP` :97 | yes | F21. |
| Cor 6.2 | `cayleyBacharach_cubic` CBGeneral:210 | yes | Unnamed in the paper; not witnessed. |
| Cor 6.2b | `cayleyBacharach_cubic_hind` CBFull:264 | yes | — |
| Thm 6.3 | `cayleyBacharach_distinct` Reduced:305; `_statement_red` :314 | yes | — |
| Thm 6.4 | `cayleyBacharach` CBFull:184; `_statement` :193 | yes | Shares the whole AF+BG layer with 6.3 (Objection 3). |
| Lem 6.4.1 | Reduced:205; CBFull:50 | Lean stronger | Lean needs only `G ≠ 0`; the sketch and the `n = 0` branch match. |
| Thm 6.5 | `cayleyBacharach_cubic_full` CBFull:249 | yes | — |

The Step A/B descriptions match Noether:205–232 and :142–188. The other proof-ingredient sentences name existing declarations except where F16–F20 say otherwise.

## Numbers in §7 re-derived from evidence/

| claim | paper says | evidence says | verdict |
|---|---|---|---|
| gate prints / sweep | 65 / 852 / 0 | `AxiomsGate.lean` has 65 prints; NUMBERS C06 and READ_v03:16 give 852/0 | ✓ (65 includes aliases) |
| DefsBridge / MultBridge / Anchor / Layer9 prints | 8 / 11 / 0 / 12 | my count matches | ✓ |
| kernel replay | 9 entries, historical | REPORT_LAYERS_1_9:17, 41; NUMBERS C09 | ✓ historical |
| tamper | 6/6, 3/3 | report; C10 | ✓ (scope = 14 protected files) |
| mutations | 307 / 438 / 434 (430+4) / 4 → 3+1 / ~40 none / 86 later | report:19, 73–85, 196; my grep: 305 + 2 Defs = 307; 41+24+9+12 = 86 | ✓ as reported; archive absent |
| contradiction probe | 215 / 92 | report:20 | ✓ reported only |
| ablation | 413 / 190 / 412 / 1 | report:21, 186–192 | ✓ reported; 412 overstates |
| linter | 0 in 8 files | report:22 | ✓ historical |
| satisfiability | 29/29 in the two files, over ℂ | 21 in the named files; 8 in `w_easy`; 4 over ℚ | ✗ (F1, F2, F4) |
| inventory | 98 (83) / 12 / 3 | NUMBERS:66–67; Anchor has 3 discrepancies | ✓ |
| bridge audit | 102: 97/2/3 | READ_v03:28 | ✓ |
| restatement | 60/44/5/8/3, "every row dispositioned" | LAYER14_v02 counts ✓; no ledger | counts ✓, wording ✗ (F23) |
| blind pass | 26 / 17 / "same two" | cited files absent; L13_RESOLUTION 22 rows, 7 REAL-DIFFERENCE | ? (F24) |
| prior-art entries | 106 | TSV 107 lines − header = 106 | ✓ count; §8 wording ✗ (F25) |
| pin sizes | 81; 5,903 + 16; 187; 6,106 | REPORT_PIN_FRESH:30–34; my `wc` 5,919; checks 33+79+30+15+30 = 187 | ✓ |
| jack clone | 30.0 s, 8,718 jobs | REPORT_PIN_FRESH:40–41 | ✓ |
| john clone | 86.7 s, PASS ×3 | REPORT_PIN_FRESH_JOHN | ✓ but verdict **PARTIAL** omitted |
| john hash comparison | 81 agree, 14 differ, 12 logs | "comparison unavailable"; jack: 10 logs | ✗ (F7) |

## References and novelty claims

| item | verdict | note |
|---|---|---|
| Fulton 1969, §3.3, §5.1, §5.3, §5.5, §5.6 | ✓ | Matches the Benjamin edition's sections as far as I know; no page numbers given. |
| EGH, Bull. AMS 33 (1996) 295–324 | ✓ | |
| Cayley, Camb. Math. J. 3 (1843) 211–213 | ✓ | |
| Bacharach, Math. Ann. 26 (1886) 275–299 | ✓ | |
| Noether, Math. Ann. 6 (1873) 351–359 | ✓ | |
| Mathlib "pinned with Lean 4.33.1" | ? | Give the manifest rev. |
| lean-eval `bezout_projective_multiplicity`, accepted solutions | ✓ | It is ℙⁿ (L15:148); "for the projective plane" in §1 is loose. |
| Pksingh1992, graded count + Artinian slice | ✓ | L15:171–175. |
| FormalCommons #315/#306/#275, dates, ℙ² scope | ✓ | L15:53–54. |
| FormalCommons "ChartApi", "different Step A" | ✗ | F10. |
| FormalCommons arbitrary-degree residual intersection | ✗ omitted | F9. |
| jpbald93 `l15_cb` (any field, no independence hypothesis), `cov_CB1_a_linear` | ✓ | L15:108–122; committed 2026-10-22. |
| AF+BG priority withdrawn | ✓ | No residual sentence claims it. |
| "Arbitrary-degree CB not found" | ✓ at search strength | Should sit next to F9. |
| §8(ii) "new proof of a known theorem" | ✗ (understated gap) | F11. |
| §1 "axiomatic bridge" as new | ✗ | F12. |

## The three strongest remaining objections

1. **The novelty margin is thin and the title overstates.** What is proved is the reduced, K-rational, algebraically closed, planar case of EGH CB4 for `mn` distinct points. FormalCommons already has arbitrary-degree reduced AF+BG for `de` distinct points (F9), and the step from it to CB is the two-line lemma the paper itself calls classical. Not covered: the non-reduced or residual form (Noether conditions in place of distinctness; EGH CB5/CB6), non-closed fields, and non-rational points. The cubic corollary is weaker than the authors' own any-field theorem (F11). "The general Cayley–Bacharach theorem" in the title should say "for `mn` distinct points".
2. **The verification numbers flatter the evidence.** The 65 prints include aliases (`noether_afbg := afbg`). Every battery count is historical, on a tree whose `Defs` and root have changed, with the archive gone. "412 NEEDED" counts non-Prop binders and never ablates predicate hypotheses. "29/29 satisfiable" is 21 in the named files; the CB witnesses use `E = F`, and the GP hypothesis is discharged by the theorem it complements. A PARTIAL second-machine receipt is reported as clean (F7).
3. **The cross-check and the hand check are weaker than presented.** The "two independent implementations" (§8(iii)) share `Noether.lean` (`afbg_reduced_statement` / `mem_of_vanishes_and_distinct'`), `Graded.lean` and the cofactor lemma. They differ only in the Koszul phrasing and the line choice, so they cross-check about 60 lines, not the reduction. The authorship note claims a completed hand check that the rest of the paper calls pending (F8), and four rounds still leave citation mismatches (F14–F20) that a hand check against the source would catch.

## What I could not check, and why

- **No compilation.** Lean v4.33.1 is installed, but no built Mathlib exists on this machine and no network was used, so there was no cache fetch. All Lean claims, including whether the three layer-8 files compile, come from reading the source.
- **No web access.** The FormalCommons, jpbald93, Pksingh and lean-eval claims were checked only against `evidence/`. Bibliographic data for refs 1–5 comes from my own knowledge, with no page numbers added.
- **Harness outcomes** (mutation, probe, ablation, linter) cannot be re-derived: the archive is absent.
- **Blind-pass inputs** `REPORT_BLIND.md` and `L13_COMPARE.md` are absent.
- I did not audit `Bridge.lean`'s local-isomorphism proofs or `DefsBridge` flatness beyond their statements.
DONE
