# Independent read of draft v0.3 — Job H

Reviewed on jack, 2026-11-27. Scope: §6.3's proof description, §7's verification claims, and §8's prior art. The report file was created before substantive inspection, within the first five minutes. Completed within the 60-minute limit.

**Bottom line:** the revised §6.3 proof description is correct, and the cubic prior-art correction is correct. §7 still overstates some coverage and contains a new check-file counting error. §8 still misstates the dimension of FormalCommons' AF+BG theorem.

Tree checked: `jack:paperM_jack`, HEAD `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`. All tracked Lean sources and `gate.sh` match HEAD. Draft checked: `jack:paperM_review_v03/PAPER.md`, SHA-256 `b9d33eea3e9cfa89cf090ccf1e50831d1deed679e28d6dcd327a7fe1332138df`. Draft and Lean files were read-only. Existing report/status changes in the library checkout were left intact.

Severity convention: **HIGH** and **MEDIUM** are blocking corrections; **LOW** is a nonblocking precision/editorial correction; **PASS** records a checked claim. B1–B8 are eight distinct blocking items; repeated consequences are not counted again. Paper line numbers refer to v0.3; report paths below are relative to the review directory unless explicitly prefixed by the library path.

## Findings

severity | § | sentence | evidence | what to write instead
--- | --- | --- | --- | ---
PASS | 6.3, L334–345 | “Take two distinct lines … both lie in `(F, G)` by reduced AF+BG … [Koszul] gives `E ∈ (F, G)`, hence `E(P j) = 0`”; separator existence and the displayed Hilbert identity “are not inputs” | `Reduced.lean:273–311`: `exists_two_lines` → `afbg_reduced_statement` on each product → `mem_span_of_two_linear_mul_mem` → `eval_eq_zero_of_mem_span_red`. `CBFull.lean:143–190` has the parallel chain with its own line/Koszul lemmas. Declaration quotations below. | Retain. “Not inputs” correctly refers to those two particular results in the direct CB argument; reduced AF+BG still uses Bézout, whose development uses graded counts.
PASS | 7, gate row, L395 | “65 required declarations”; “852 constants swept, 0 nonstandard” | Read `gate.sh:33–52,62–76,78–145`; fresh all-module build succeeded, and existing `checks/AxiomsGate.lean` and `checks/AxiomsSweep.lean` freshly returned 65 standard-axiom reports and `SWEEP 852 constants, 0 nonstandard`. Committed `checks/evidence/gate_last.log:72–76` agrees. | Retain. The count is named prints versus compiled constants, not 65 independent results versus 852 source theorems.
MEDIUM B1 | 7, kernel replay row, L396 | “The three modules added afterwards (`Anchor`, `DefsBridge`, `MultBridge`) … are covered by the gate's axiom print and sweep” | `gate.sh` REQUIRED list has no `Anchor` theorem and no `Layer9Bridge` theorem. `DefsBridge` contributes 8 named prints and `MultBridge` 11; all modules are swept. `NUMBERS_AUDIT.md:40,95,167` explicitly identifies this still-unfixed distinction. The separate twelve-print `checks/Layer9Axioms.lean` is real and not invoked by the gate. | “All three are covered by the all-constant sweep; `DefsBridge` and `MultBridge` additionally have 8 and 11 named gate prints respectively. `Anchor` has no named gate print. `Layer9Bridge` has a separate twelve-print check outside the gate.”
PASS | 7, kernel replay row, L396 | “9 entries, exit 0 … the eight core modules and `Layer9Bridge`” | `checks/evidence/leanchecker_per_module.txt:1–9` lists exactly `Mult`, `Graded`, `Defs`, `Bridge`, `Noether`, `CBGeneral`, `Reduced`, `CBFull`, `Layer9Bridge`, each `rc=0`. No entries for `Anchor`, `DefsBridge`, `MultBridge`. `REPORT_LAYERS_1_9.md:17,41,203–204` reports the whole-library OOM. | Retain the corrected list; preferably say “nine historical recorded zero exits.” `NUMBERS_AUDIT.md:208` documents changed `Defs`/root hashes since the battery, so these are not fresh replay receipts for the pin.
PASS | 7, tamper row, L397 | “6/6 rejected (3/3 deep)” | `tests/tamper.sh:107–108` selects six main and three deep cases; `checks/evidence/tamper_final.txt:1–21` records all nine rejections and the suite PASS. Both protected-file hash manifests are identical; fresh `sha256sum --check` verifies all 14 protected files against the current tree. | Retain the counts and reported-result framing.
LOW | 7, tamper row and pin, L397,441–443 | “real tree byte-identical”; packaging discussion mentions generated imports only | The hash scope is twelve library files, root, and `gate.sh`, not every repository file (`tests/tamper.sh:30`). `REPORT_PIN_FRESH.md:48,54` says ten tracked evidence logs were rewritten and restored; `NUMBERS_AUDIT.md:5,135,138` records import-order differences in both generated axiom helpers. | “Protected library sources, root, and gate were byte-identical; checks can rewrite generated axiom helpers and tracked evidence logs.” Keep the existing import-order caveat but include these other recorded changes.
HIGH B2 | 7, conclusion mutations, L398 | “the conclusion of every theorem in the eight core modules mutated”; later modules “are covered only by the gate and the axiom sweep” | Same row admits about 40 no-mutant theorems. `REPORT_LAYERS_1_9.md:19,195–198` gives 307 core theorems and 438 mutants, with incomplete generation. Source counts reproduce 307 core + 86 later = 393. `Layer9Bridge`, among the four later modules, also has a replay entry and separate prints; later modules also receive the semantic audits described below the table. | “Conclusion-mutation generation was attempted on a population of 307 source theorems in eight core modules, producing 438 mutants; about 40 theorems generated none. The 86 source theorems in the four later modules were outside the mutation run.” Delete the blanket “only” claim, or say explicitly “not covered by this mutation run.”
PASS | 7, conclusion-mutation results, L398 | “438 … 434 … 430 … 4 … 3 … 1 … 0 genuine survivors” | These match `REPORT_LAYERS_1_9.md:19,73–85`. The excluded `checks/evidence/harness_20261127_023253/` is absent, as the draft's opening now acknowledges. `NUMBERS_AUDIT.md:47–55,100–110` correctly labels these historical reported classifications, not independently reproduced measurements. | Retain only under that reported-result qualification. Prefer “430 elaboration failures, 4 heartbeat-limit failures; reported survivor rechecks killed 3 and classified 1 as benign.” Heartbeat failure is not proof that a mutant statement is false; “equivalent” is the report's label for changing the conclusion to already-assumed vanishing at `P 0`.
PASS | 7, contradiction probe, L399 | “no contradiction found, 215 probed, 92 with no hypotheses” | `REPORT_LAYERS_1_9.md:20,193–194`; 215 + 92 = 307 core theorems. The raw archive is absent; counts agree with the narrative and are not independently reproduced. The current §7 opening supplies the older eight-module scope. | “In the 307-theorem core population, automation reported no contradiction in 215 probed hypothesis sets; 92 theorems had no hypotheses.” This is an automation outcome, not a satisfiability certificate.
HIGH B3 | 7, ablation row and interpretation, L400,404–406 | “412 needed, 1 unused”; “The battery shows that the proofs … use their hypotheses” | `REPORT_LAYERS_1_9.md:185–194` says `NEEDED` is a regex-selected tool outcome, counts some non-Prop binders, and skips predicate hypotheses. `Noether.lean:790–795` ignores `_hs`; `Mult.lean:396–402` explicitly carries an unused coprimality hypothesis that was never ablated. `DefsBridge.lean:470–477` also has a deliberately weaker wrapper. Thus even “all hypotheses are used,” much less mathematical necessity, is not established. | Row: “Reported ablation classifications: 412 `NEEDED`, 1 `UNUSED`, 0 bad controls (413 jobs, 190 controls); predicate binders omitted and some non-Prop binders included.” Summary: “The gate checks proof acceptance and axiom dependencies. The historical battery reports failures for the tested mutations/ablations and no contradiction found by its probes; it does not establish universal hypothesis use or necessity.”
PASS | 7, linter, L401 | “0 warnings in 8 files” | Freshly ran `lake env lean -Dlinter.unusedVariables=true` on `Mult`, `Graded`, `Defs`, `Bridge`, `Noether`, `CBGeneral`, `Reduced`, `CBFull`: exit 0 throughout, no output. `NUMBERS_AUDIT.md:252–258` independently reports the same restricted run. | Retain. This does not cover all twelve modules and intentionally ignored underscore binders need not warn.
PASS | 7, definition-inventory numbers, L402 | “98 in the pinned tree; 83 when the battery ran”; “12 bridges”; “3 notion-level discrepancies”; two multiplicity gaps closed | Fresh `checks/Layer9Inventory.lean` run returns 98 entries; historical `layer9_raw.tsv` has 83 lines. Additions are 8 `DefsBridge` definitions and 7 `MultBridge` definitions. `Layer9Bridge` has 12 source theorem declarations and twelve successful fresh axiom prints. `NUMBERS_AUDIT.md:67–69,237–242` and `AUDIT_BRIDGES.md:68–75,95–98,109–115` support the remaining counts and bridge equalities. | Retain the numbers. More precise inventory label: “98 noninternal, non-instance definitions/inductives selected by the inventory helper, including three generated match definitions.” The helper excludes theorems and other constant kinds.
MEDIUM B4 | 7, inventory and first audit bullet, L402,409 | “with a bridge lemma where the notion is standard”; “a bridge for every locally defined notion” | The exact inventory lists occurrences in theorem *types*, not certificates of semantic bridges (`checks/Layer9Inventory.lean:18–29`). `REPORT_LAYERS_1_9.md:158` expressly records no bridge from `ImposesIndependentConditions` to evaluation-map surjectivity; later bridge modules do not supply one. Its L169–173 exempts internal machinery from bridge requirements. The two previously missing multiplicity bridges being closed does not prove universal bridge coverage. | “An inventory of local definitions, with explicit bridges for the principal paper-facing notions and documented interpretation caveats. Independence is defined by a dimension identity; an equivalence to evaluation-map surjectivity is not packaged as a bridge theorem.”
MEDIUM B5 | 7, bridge-audit summary, L411–413 | “an independent audit … on a second machine found 97 faithful, 2 weaker … and 3 different … (a K-rational-point quantifier, the zero-form order convention, and the residue map at `v = 0`)” | `AUDIT_BRIDGES.md` audits the jack checkout and explicitly runs `jack:.elan/bin/lake` from `jack:paperM_jack` (L217–220), not a second-machine audit receipt. The counts 97/2/3 are correct, but the classifications are misassigned: `ptRes` and `anchor_noetherConditions` are the **two WEAKER** rows (L30,113); the **three DIFFERENT** rows are all zero-form-order bridges (L96–98). The report could not compare paper quotations because the paper was missing there (L131–133,212). | “An independent source audit on jack classified 102 declarations: 97 FAITHFUL; 2 WEAKER under unrestricted readings (`ptRes` at zero and the K-rational Noether quantifier); 3 DIFFERENT from extended classical order at the zero form. These concern three distinct interpretation caveats. That audit did not have the draft available.”
PASS | 7, layer-14 counts, L414–416 | “60 rows, 44 identical, 5 different, 8 stronger in the prose, 3 weaker” | `REPORT_LAYER14_v02.md:7–16` gives exactly 60 / 44 / 5 / 8 / 3, with 8 MAJOR, 6 MINOR, 46 NOTE. Its §6.3 objections are fixed in v0.3 as verified here. | Retain these historical v0.2 audit totals. The supplied report is a findings report, not a row-by-row disposition ledger; attach such a ledger or soften “every row was dispositioned.”
LOW | 7, audit framing, L407–424 | “three layers address it” | Four bullets follow: bridges, restatement audit, blind re-formalisation, prior-art audit. | “Four further checks address interpretation and context.”
LOW | 7, numbers-audit summary, L426–430 | “A numbers audit re-derived every count … All seven are corrected here.” | `NUMBERS_AUDIT.md:9–11,100–110` explicitly says mutation/probe/ablation totals could not be independently re-derived. Its seven-item list at L92–98 includes named-print coverage and does not include the proof-ingredient issue, which is elsewhere in that audit. B1/B2 remain uncorrected in v0.3. | “The numbers audit reproduced the tree-derived counts and identified seven principal mismatches, plus a proof-description error. Historical harness outcomes were checked against the narrative report because the raw archive was absent.” Only claim all identified issues corrected after making the remaining corrections.
PASS | 7, pinned tree, L432–436 | Commit; “81 tracked files”; twelve modules, “5,903” plus “16”-line root; eleven root imports; ignored paths | Fresh `git rev-parse HEAD`, `git ls-files` count, and `wc -l`: exact match. `PaperM.lean:2–12` imports eleven project modules; no project import brings in `Layer9Bridge`; gate adds it explicitly. `.gitignore:1–5` matches the listed exclusions. | Retain.
MEDIUM B6 | 7, pinned tree, L434 | “The four checks modules add `203` lines.” | There are **five** tracked checks: `AxiomsAll` 33, `AxiomsGate` 79, `AxiomsSweep` 30, `Layer9Axioms` 15, `Layer9Inventory` 30: **187** lines. Root 16 + checks 187 = 203. Total tracked Lean: 18 files, 6,106 lines. `NUMBERS_AUDIT.md:31,148` gives the same split. | “The five check modules add 187 lines, giving 6,106 lines in all 18 tracked Lean files.”
PASS | 7, jack fresh-clone and bundle, L436–441 | “30.0 s (8,718 jobs) on jack”; bundle “`6dd04167…`” | `REPORT_PIN_FRESH.md:30–45`: 30.01 s, 8,718 jobs, gate/tamper PASS and successful AxiomsAll. Fresh hash of `/tmp/paperM_jack.bundle`: `6dd04167ea2f4285b2a6f6ac08955502aed89ea082d86bafa10471d1ce24e8c6`; `git bundle verify` succeeds and identifies the pinned HEAD. The separate full all-module build has 8,719 jobs because it explicitly includes `Layer9Bridge`. | Retain, distinguishing the reported clone timing from an all-module gate build. Full bundle hash is preferable for reproducibility.
MEDIUM B7 | 7, second fresh-clone receipt, L437–440 | “86.7 s on john, and in both clones …” citing `REPORT_PIN_FRESH_JOHN.md` | That receipt is absent from the supplied review directory and the library tree; bounded filename searches under `/home/jackagent` and `/tmp` did not locate it. None of the five supplied audit reports records the 86.7-second value. `NUMBERS_AUDIT.md:5,198–216` corroborates a john fresh checkout and gate/tamper receipts, but not that timing or the complete AxiomsAll statement attributed to both clones. | Supply `REPORT_PIN_FRESH_JOHN.md` with its timing and command outcomes, or restrict this paragraph to the verified jack receipt. Treat 86.7 s as **unverified here**, not as disproved.
HIGH B8 | 8, AF+BG prior art, L453–460 | “#315 … for the theorem in projective `n`-space in ideal-membership and degree forms” | `L15_PRIOR_ART_v02.md:47,60–80,250` explicitly corrects this: both AF+BG theorems use `MvPolynomial (Fin 3) k` and points in ℙ². The Noether-condition definition and preliminary API are general-dimensional; the actual equivalence and degree theorem are not. | “#315, merged 2026-11-19, proves the ideal-membership and degree forms for projective plane curves. Its Noether-condition definition and some preliminary infrastructure are general-dimensional.”
PASS | 8, cubic prior art, L462–472 | Any-field cubic nine-point theorem, “no independence hypothesis,” and scalar-span form in `jpbald93/cayley-bacharach` | `L15_PRIOR_ART_v02.md:108–124`: `CayleyBacharach.Classical.l15_cb` has nonzero homogeneous coprime generators and injective nine projective common points, with no extra general-position assumption; the tested cubic may be zero. `cov_CB1_a_linear` proves scalar coefficients `F = C a * F₁ + C b * F₂`. Its stated nonzero test-cubic version extends trivially to zero with `a=b=0`. Statements/proofs were read by that audit, not recompiled. | Retain. Use the full qualified name `CayleyBacharach.Classical.l15_cb` if giving a declaration anchor. The scalar equation in the prose is the usual shorthand for polynomial constants/scalar multiplication.
PASS | 8, arbitrary degrees and novelty, L474–493 | “found no formalisation”; “scoped to those searches”; “not found,” not “does not exist”; cubic statement and two-line trick not new | `L15_PRIOR_ART_v02.md:242–251,267–273` returns UNKNOWN for universal absence, EXISTS-FULL for cubic CB and both AF+BG forms, and reports 106 ledger rows. The draft's surrounding qualifications keep the arbitrary-degree claim bounded. It expressly recognizes cubic, AF+BG, Bézout and the classical two-line argument as prior art. No claim here that those known statements are new survives the corrected wording. | Retain the bounded “not found” claim. Prefer the heading “Contributions of this development (priority scoped to the search above)” to “What is new, precisely”; independence of implementations and internal bridge constructions are development contributions, not universal priority certificates.
LOW | 7–8, search evidence, L422–424,475–481 | “GitHub code and repository search”; “106 recorded queries”; “every hit quoted by file and declaration”; AFP/Mizar “public search pages” | `L15_PRIOR_ART_v02.md:17,35,163,194–205,253–265,273`: 106 **evidence rows**, including failed attempts, repeats, discovery queries and source lookups. GitHub global code search failed (missing `gh`, then HTTP 401); AFP/Mizar searches covered index/title HTML. Some accepted private benchmark solutions have no accessible exact proof path/declaration. `L15_EVIDENCE.tsv` is not in this review packet, so 106 is report-backed, not freshly recounted. The draft does already acknowledge unavailable global code search. | “106 recorded evidence entries, including repeated/failed queries and primary-source lookups. GitHub repository/issue search succeeded; authenticated global code search was unavailable. AFP/Mizar coverage was index/title text. Accessible hits have declaration citations; inaccessible submissions are documented by benchmark/acceptance metadata.” Supply the TSV alongside the dossier.

## §6.3: exact declaration and dependency evidence

All declarations below are in namespace `PaperM`; `S` abbreviates `MvPolynomial (Fin 3) K`. The ambient instance is `[Field K]`, with `[IsAlgClosed K]` for the CB membership and vanishing theorems, but not for the two-line Koszul lemmas.

### Reduced.lean

`PaperM/Reduced.lean:273–275` supplies the two genuinely distinct lines (nondivisibility, not merely two different coefficient vectors):

```lean
theorem exists_two_lines (v : Fin 3 → K) (hv : v ≠ 0) :
    ∃ M₁ M₂ : S, M₁.IsHomogeneous 1 ∧ M₂.IsHomogeneous 1 ∧ M₁ ≠ 0 ∧ ¬ M₁ ∣ M₂ ∧
      eval v M₁ = 0 ∧ eval v M₂ = 0 := by
```

The actual central proof is `PaperM/Reduced.lean:286–299`:

```lean
theorem mem_span_of_vanishes_off_one {F G E : S} {m n s : ℕ} (hF0 : F ≠ 0) (hG0 : G ≠ 0)
    (hF : F.IsHomogeneous m) (hG : G.IsHomogeneous n) (hFG : IsRelPrime F G)
    {P : Fin (m * n) → Fin 3 → K} (hP : MeetInDistinctPoints F G m n P) (j : Fin (m * n))
    (hE : E.IsHomogeneous s) (hs : s + 3 ≤ m + n) (hvan : ∀ i, i ≠ j → eval (P i) E = 0) :
    E ∈ Ideal.span {F, G} := by
  obtain ⟨M₁, M₂, hM₁, hM₂, hM₁0, h12, hv₁, hv₂⟩ := exists_two_lines (P j) (hP.1.1 j)
  have key : ∀ M : S, M.IsHomogeneous 1 → eval (P j) M = 0 → M * E ∈ Ideal.span {F, G} :=
    fun M hM hMv => afbg_reduced_statement F G (M * E) m n (1 + s) P hF0 hG0 hF hG hFG hP
      (hM.mul hE) fun i => by
        by_cases hij : i = j
        · subst hij; rw [map_mul, hMv, zero_mul]
        · rw [map_mul, hvan i hij, mul_zero]
  exact mem_span_of_two_linear_mul_mem hG0 hF hG hFG hM₁ hM₂ hM₁0 h12 hE hs
    (key M₁ hM₁ hv₁) (key M₂ hM₂ hv₂)
```

The Koszul declaration it calls, `PaperM/Reduced.lean:205–210`, is:

```lean
theorem mem_span_of_two_linear_mul_mem {F G M₁ M₂ Y : S} {m n s : ℕ}
    (hG0 : G ≠ 0) (hF : F.IsHomogeneous m) (hG : G.IsHomogeneous n) (hFG : IsRelPrime F G)
    (hM₁ : M₁.IsHomogeneous 1) (hM₂ : M₂.IsHomogeneous 1) (hM₁0 : M₁ ≠ 0) (h12 : ¬ M₁ ∣ M₂)
    (hY : Y.IsHomogeneous s) (hs : s + 3 ≤ m + n)
    (h1 : M₁ * Y ∈ Ideal.span {F, G}) (h2 : M₂ * Y ∈ Ideal.span {F, G}) :
    Y ∈ Ideal.span {F, G} := by
```

Its proof, L211–243, handles `n=0` using the invertible constant `G`; otherwise it calls `exists_homog_cofactors` twice, forms the syzygy, applies `eq_zero_of_dvd_of_lt_red`, uses `prime_of_isHomogeneous_one` to divide the cofactors by `M₁`, and cancels `M₁`. These are the algebraic steps described in the draft. The prose's additional assumption `F ≠ 0` in Lemma 6.4.1 is a harmless narrowing of this lemma.

The final vanishing statement is exactly `PaperM/Reduced.lean:305–311`:

```lean
theorem cayleyBacharach_distinct {F G E : S} {m n s : ℕ} (hF0 : F ≠ 0) (hG0 : G ≠ 0)
    (hF : F.IsHomogeneous m) (hG : G.IsHomogeneous n) (hFG : IsRelPrime F G)
    {P : Fin (m * n) → Fin 3 → K} (hP : MeetInDistinctPoints F G m n P) (j : Fin (m * n))
    (hE : E.IsHomogeneous s) (hs : s + 3 ≤ m + n) (hvan : ∀ i, i ≠ j → eval (P i) E = 0) :
    eval (P j) E = 0 :=
  eval_eq_zero_of_mem_span_red (hP.2 j).1 (hP.2 j).2
    (mem_span_of_vanishes_off_one hF0 hG0 hF hG hFG hP j hE hs hvan)
```

`eval_eq_zero_of_mem_span_red` (L123–126) expands ideal membership as `a*F+b*G` and evaluates using the two common-zero hypotheses. The statement wrapper is `cayleyBacharach_statement_red` (L314–316).

The AF+BG input is `PaperM/Noether.lean:767–777`:

```lean
theorem afbg_reduced_statement : AFBG_Reduced_Statement K := by
```

Its type is defined at `Defs.lean:158–163` with algebraic closure, nonzero homogeneous coprime generators, `MeetInDistinctPoints`, homogeneous `H`, and vanishing at every indexed point, concluding `H ∈ Ideal.span {F, G}`. Its proof calls `meetInDistinct_spec` and `afbg_reduced`. `meetInDistinct_spec` (Noether L729–764) derives exhaustion and transversality from Bézout; `afbg_reduced` (L716–725) applies AF+BG via `noetherCondAt_of_transversal`. The homogeneous-cofactor helper is `exists_homog_cofactors` (Noether L239–259), a homogeneous-projection proof with low-degree zero branches.

The two results excluded from the direct CB proof are present, with the claimed dependency direction:

- `finrank_formsThrough_add` (`Reduced.lean:149–155`) concludes
  `finrank K (formsThrough (Set.range P) d) + finrank K (quotPiece (Ideal.span {F, G}) d) = (d + 2).choose 2`.
  Its body uses `vanishingIdeal_eq_span` and `finrank_quotPiece_add`.
- `exists_separator` (L362–387) concludes `∃ Y : S, IsSeparator P j (m + n - 2) Y`; its body uses `finrank_formsThrough_add` and `graded_finrank_large_sharp` (L372–373).
- `not_isSeparator` (L390–394) concludes `¬ IsSeparator P j s Y` and **calls** `cayleyBacharach_distinct`, not conversely.

### CBFull.lean

This module has its own proof chain and does not import `Reduced`. The two-line existence declaration is `exists_two_lines_through` (L143–145), replacing `¬ M₁ ∣ M₂` by `IsRelPrime M₁ M₂`. Its Koszul declaration, L50–55, is:

```lean
theorem mem_of_linear_mul_mem {F G M₁ M₂ Y : S} {m n s : ℕ} (hG0 : G ≠ 0)
    (hF : F.IsHomogeneous m) (hG : G.IsHomogeneous n) (hFG : IsRelPrime F G)
    (hM₁ : M₁.IsHomogeneous 1) (hM₂ : M₂.IsHomogeneous 1) (hM₁0 : M₁ ≠ 0)
    (hM : IsRelPrime M₁ M₂) (hY : Y.IsHomogeneous s) (hs : s + 3 ≤ m + n)
    (h₁ : M₁ * Y ∈ Ideal.span {F, G}) (h₂ : M₂ * Y ∈ Ideal.span {F, G}) :
    Y ∈ Ideal.span {F, G} := by
```

`mem_span_of_cayleyBacharach` (L164–178) has the same geometric hypotheses as Reduced's membership theorem. Its key lines are:

```lean
  obtain ⟨M₁, M₂, hM₁, hM₂, hM₁0, hM, hv₁, hv₂⟩ := exists_two_lines_through (hP.1.1 j)
```

```lean
    refine mem_of_vanishes_and_distinct' hF0 hG0 hF hG hFG hP (hM.mul hE) fun i => ?_
```

```lean
  exact mem_of_linear_mul_mem hG0 hF hG hFG hM₁ hM₂ hM₁0 hM hE hs (key M₁ hM₁ hv₁)
    (key M₂ hM₂ hv₂)
```

`mem_of_vanishes_and_distinct'` is the direct wrapper around `afbg_reduced_statement` at `Noether.lean:781–785`. Finally `cayleyBacharach` (CBFull L184–190) concludes:

```lean
    eval (P j) E = 0 :=
  eval_eq_zero_of_mem_span (hP.2 j).1 (hP.2 j).2
    (mem_span_of_cayleyBacharach hF0 hG0 hF hG hFG hP j hE hs hEP)
```

Thus the two implementations agree on the direct proof architecture and theorem hypotheses. Source separation establishes two proof bodies; it does not itself authenticate author/machine independence.

## Checks performed for this read

- Read the draft and all five requested reports, the complete `Reduced.lean` and `CBFull.lean`, their relevant Noether/Defs dependencies, the gate and tamper implementations, and in-tree battery/replay/tamper receipts.
- Ran `git rev-parse HEAD`, `git status --short`, tracked-file counting, source theorem counting, physical line counts, protected-source manifest verification, and `git diff --exit-code HEAD -- '*.lean' gate.sh`.
- Ran the all-module build explicitly: `lake build PaperM PaperM.Anchor PaperM.Bridge PaperM.CBFull PaperM.CBGeneral PaperM.Defs PaperM.DefsBridge PaperM.Graded PaperM.Layer9Bridge PaperM.Mult PaperM.MultBridge PaperM.Noether PaperM.Reduced` — exit 0, 8,719 jobs.
- Ran the **existing**, unmodified `checks/AxiomsGate.lean`, `checks/AxiomsSweep.lean`, `checks/Layer9Inventory.lean`, and `checks/Layer9Axioms.lean` with `lake env lean`. Results: 65 named standard-axiom reports; 852 constants/0 nonstandard; 98 inventory entries; twelve separate standard-axiom bridge reports. Repeated inventory once with an in-memory aggregator to obtain the exact total and per-module counts.
- Reran the unused-variable linter on the eight core source files: exit 0, no warnings.
- Verified the bundle's full SHA-256 and `git bundle verify` result. Clone timings, mutation/probe/ablation outcomes, and replay outcomes remain historical receipts, not new runs. Full gate and tamper scripts were read rather than executed because they write Lean helper/mutant files.
- Third-party prior-art conclusions here are checked against the supplied declaration-level audit; this read did not compile third-party libraries or rerun the search. Missing john timing receipt and missing search TSV are explicitly distinguished from contrary evidence.

FIX-FIRST — 8 blocking items (B1–B8).

DONE
