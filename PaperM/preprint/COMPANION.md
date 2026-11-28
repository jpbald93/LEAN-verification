# Paper M — companion: the verification record

This document is the verification record of the paper *Max Noether's AF+BG theorem and the general
Cayley–Bacharach theorem in Lean 4*. The paper carries the mathematics and a summary of what was
checked; the per-layer detail, the receipts, the review rounds and the exact commands are here, as are
the reports it cites. Nothing in this document is a claim about the mathematics beyond what the
compiled Lean development shows.

The development is at `https://github.com/jpbald93/paperm_plane_curves` (library commit `9ad60d4`,
check programs `e34b287` and `6c87bd4`); this folder is `PaperM` in
`https://github.com/jpbald93/LEAN-verification`.

## 7. Verification

The gate and the two fresh-clone receipts are from one pinned commit (end of this section). The battery
numbers — mutations, contradiction probe, hypothesis ablation, linter, definition inventory — were
produced earlier, on the eight-module population that existed when the battery ran, and are reported
results: the harness archive is not part of the pinned commit, so they are not re-derivable from it.
Where a count changed when the four later modules were added, both the historical and the pinned count
are given.

**What was run.**

| layer | what it checks | result |
|---|---|---|
| gate | rebuild the tree; forbidden-token scan (`sorry`, `admit`, `axiom`, `native_decide`, and the escapes by which an axiom report could be forged: `macro`, `elab`, `#eval`, `run_cmd`, `unsafe`, `implemented_by`, `set_option`); `#print axioms` for 65 required declarations; axiom sweep of every constant defined in a `PaperM` module | PASS (65 declarations, standard axioms only); 852 constants swept, 0 nonstandard |
| kernel replay | `leanchecker` on each module that existed when the battery was written | 9 entries, exit 0, per module (the whole-library run exceeds memory): the eight core modules and `Layer9Bridge`. These are historical recorded exits, and `Defs` and the root have changed since. `Anchor`, `DefsBridge` and `MultBridge` have no replay entry: all twelve modules are covered by the 852-constant sweep; `DefsBridge` and `MultBridge` contribute 8 and 11 named gate prints, `Anchor` none, and `Layer9Bridge` has a separate twelve-print check (`checks/Layer9Axioms.lean`) that the gate does not invoke |
| tamper | six planted defects, plus three deeper variants with the token scan disabled, applied to a copy of the tree | 6/6 rejected (3/3 deep), real tree byte-identical |
| conclusion mutations | generation attempted on the 307 source theorems of the eight core modules, producing 438 mutants; about 40 theorems, including `afbg` and `cayleyBacharach_statement`, generated none | 434 rejected (430 by elaboration, 4 by heartbeat); the 4 survivors individually re-checked: 3 are rejected by their own proof (harness misattribution) and 1 is an equivalent mutant; 0 genuine survivors. Deterministic-result wording: the 430 are elaboration failures, the 4 heartbeat failures, and the survivor rechecks are the report's labels. The 86 source theorems in the four later modules were outside this mutation run |
| contradiction probe | automation attempts to derive `False` from each theorem's hypotheses | no contradiction found, 215 probed, 92 with no hypotheses |
| hypothesis ablation | each hypothesis replaced by `True` (413 jobs, 190 controls) | reported classifications: 412 `NEEDED`, 1 `UNUSED` (a documented wrapper of the sharp version), 0 bad controls. Predicate binders are not ablated, some non-`Prop` binders are counted, and the classification is the harness's outcome, not a proof of necessity |
| satisfiability witnesses | the 29 headline declarations — the list `checks/AxiomsAll.lean` prints axioms for — instantiated with concrete objects: `F = X1`, `G = X2`; `F = X1`, `G = X2(X2 − X0)` at `[1:0:0]`, `[1:0:1]`; and the cubic pair `X1³ − X0²X1`, `X2³ − X0²X2` at the nine points `[1:α:β]`, `α, β ∈ {0, 1, −1}`. Eight are in `checks/w_easy.lean` (four of them over ℚ), the other twenty-one in `checks/Satisfiability.lean`; `checks/SatisfiabilityB.lean` re-derives four of the twenty-one by a shorter route. All three programs are committed at `e34b287`, a child of the pinned commit that adds them and changes nothing in the library (`git diff 9ad60d4 e34b287` is three files, 475 lines, all under `checks/`) | 29 of 29 compile with every hypothesis discharged, so each hypothesis set is inhabited and no cited theorem is vacuously true. All three programs were recompiled in a fresh clone of the pinned commit (`REPORT_LAYER8_FRESH.md`: exit 0, one style warning, library unchanged) and again at `e34b287`, in a tree whose `lake build` completes (8718 jobs) and whose gate prints `PASS (65 declarations, standard axioms only)`; the three programs exit 0 there. The three files define no two declarations with the same name, so they build together in one tree. Where a hypothesis is itself a library theorem the witness is only as strong as that theorem: transversality via `meetInDistinct_spec`, multiplicity one via `intersectionMult_eq_one_iff_intMult_eq_one` with `multAt_pos_iff`, and the general-position independence via `imposesIndependentConditions_of_distinct` (A) or
`imposesIndependentConditions_off_one` (B) — both themselves proved from the distinct-point
Cayley–Bacharach theorem, so that witness is certified by the theorem it is meant to complement. Every Cayley–Bacharach witness uses `E = F` or `F + G`, so its off-`P j` vanishing is discharged by vanishing everywhere: the files show inhabitation, not a witness that vanishes only off `P j`. The 29 are the headline list, not every hypothesis-bearing lemma cited in the paper |
| counterexample | the §2 example, stated in the library's vocabulary in `checks/Counterexample.lean` (committed at `6c87bd4`) | over any field `K`: `F = X1X2 − X0²`, `G = X1(X1 − X2)`, `H = (X0+X1)(X0−X2)`, the common zeros are exactly `[0:0:1]`, `[1:1:1]`, `[−1:1:1]`, `H` vanishes at each, and `H ∉ Ideal.span {F, G}`; over a field with `2 ≠ 0` the local lengths are `2, 1, 1`, proved from `intMult_mul_left` and `intMult_linForm`. The non-membership proof evaluates at the dual-number point `X0 ↦ ε`, `X1 ↦ 0`, `X2 ↦ 1` | 369 lines, `lake env lean checks/Counterexample.lean` exit 0, no `sorry`/`admit`/`axiom`/`native_decide`, axioms `[propext, Classical.choice, Quot.sound]` for all seven headline theorems; a planted error (a length changed from `2` to `3`, and `−1` to `1` at `p2`) fails to compile |
| linter | `linter.unusedVariables` | 0 warnings in 8 files |
| definition inventory | every locally defined non-instance constant (98 in the pinned tree; 83 when the battery ran on eight modules), with a bridge lemma where the notion is standard | 12 bridges in `Layer9Bridge.lean`; 3 notion-level discrepancies recorded (`Anchor.lean`); the two definitional gaps (`intersectionMult = intMult`, `multP = multAt`) closed by `DefsBridge` and `MultBridge` |

**What these layers mean, and what they do not.** The battery shows that the proofs are accepted, use
only the standard axioms, and that the tested mutations and ablations failed as recorded; it does not
establish that every hypothesis is necessary, or that no contradiction could ever be derived. It also
does not show that the formal statements mean what the prose of this paper says; that is a separate
question, and four further checks address it:

- an inventory of the locally defined notions, with explicit bridges for the principal paper-facing
  ones (`Layer9Bridge`, `Anchor`, `DefsBridge`, `MultBridge`) and the discrepancies between the local
  and the standard phrasing recorded rather than smoothed over. Independence is defined by a dimension
  identity; an equivalence to evaluation-map surjectivity is not packaged as a bridge theorem. An
  independent source audit of all 102 bridge declarations found 97 faithful, 2 weaker than their name
  under an unrestricted reading (the residue map at `v = 0`, and the K-rational-point quantifier in the
  global Noether predicate) and 3 different from the classical extended order at the zero form — three
  interpretation caveats, recorded in `AUDIT_BRIDGES.md`;
- a statement-by-statement restatement audit of every numbered statement of this paper against the
  compiled library: 60 rows, 44 identical, 5 different, 8 stronger in the prose, 3 weaker
  (`REPORT_LAYER14_v02.md`). The rows were dispositioned; the eight major ones are applied here, and a
  re-run of the audit against this text (`REPORT_LAYER14_v03.md`) found the remaining mismatches, all
  applied. That re-run did not produce a separate disposition ledger, so the
  claim is that the findings are applied, not that every row carries a recorded disposition;
- a blind re-formalisation: a writer that had not seen the library rebuilt the statements from a
  name-stripped list. It produced 26 theorems and, without the library in view, flagged two sentences
  of the list as false as written — the same two the referee round had caught in an earlier draft.
  All 17 items were then paired with the real declarations and machine-checked where an adapter
  applies (`REPORT_BLIND.md`: 26 theorems; `L13_COMPARE.md`; `L13_RESOLUTION.md` classifies the 22
  pairs as seven real statement differences, seven prose ambiguities and eight closed adapters);
- a prior-art verdict table (layer 15) built from 106 recorded evidence entries — queries, repeats and
  failed attempts included — across Lean, GitHub, the Lean Zulip, the AFP, the Mizar MML, HOL Light,
  Rocq and Metamath, with every accessible hit quoted by file and declaration and the inaccessible ones
  documented by benchmark metadata (`L15_PRIOR_ART_v02.md`, `L15_EVIDENCE.tsv`).

A numbers audit re-derived the tree-visible counts of this section from the pinned tree and found
seven principal mismatches — a stale inventory total (83 versus 98), a root line count off by one, a
root that does not import `Layer9Bridge`, a wrong replay exclusion list, an overstated “every theorem
mutated”, a stale single-tree claim, and the proof-ingredient list of Theorem 6.3 — plus the note that
the historical harness outcomes cannot be re-derived because their archive is absent. The tree-derived
counts are corrected here; the harness outcomes are reported as the battery recorded them. The audit
files cited in this section are kept in the paper's folder with the formalisation, not in the pinned
code commit, which carries the code, the gate and the tamper suite. None of these layers replaces
the author's hand check, which is the final gate.

**Pinned tree.** The development is public at `https://github.com/jpbald93/paperm_plane_curves`.
Commit `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`, 81 tracked files: twelve library
modules, `5,903` lines, plus a `16`-line root that imports eleven of them — `Layer9Bridge` is built by
the gate explicitly and is not in the root's import closure. The five check programs add `187` lines,
so all eighteen tracked Lean files total `6,106` lines.
`.gitignore` excludes the build directory, backup files and the harness archive (`.lake/`, `*.prebak`,
`*.bak`, `run_*.log`, `checks/evidence/harness_*/`). A clean clone of that commit builds in **30.0 s**
(8,718 jobs) on jack and **86.7 s** on john, and in both clones the gate prints
`PASS (65 declarations, standard axioms only)`, the tamper suite `PASS (6/6 defects rejected)`, and
`checks/AxiomsAll.lean` exits 0 with `cayleyBacharach_cubic_full` on
`propext`, `Classical.choice`, `Quot.sound` (`AFM/PaperM/REPORT_PIN_FRESH.md` for jack, written into the
repository after the commit; `AFM/PaperM/REPORT_PIN_FRESH_JOHN.md` for john; bundle sha256
`6dd04167…`). Both receipts are for the same commit and the same 81 tracked paths; the gate and the
tamper suite rewrite tracked files — `checks/AxiomsGate.lean`, `checks/AxiomsSweep.lean`, the ten
`checks/evidence/*_last.log` files, and the two checksum lists, which the tamper suite also rewrites —
so a checksum taken after the checks is not the commit's. The john receipt is marked **PARTIAL**: its build, gate, tamper and axiom runs all pass,
but the automated manifest comparison could not run because commit `9ad60d4` does not carry the
`FRESH_SHA256.txt` the brief expected, and its gate run rewrote `checks/AxiomsGate.lean` and
`checks/AxiomsSweep.lean` (the same import-order effect recorded below); the receipt files its 81-line
manifest without a comparison. One
packaging defect is recorded: `gate.sh` regenerates the tracked `checks/AxiomsGate.lean` and
`checks/AxiomsSweep.lean` and can reorder their import lines, and the tamper suite rewrites ten tracked
logs, so `git status` is not clean after a gate run; the committed files are the gate's own output, and
no declaration changes. The three layer-8 witness programs are additive rather than tracked: 475 lines
in `checks/w_easy.lean`, `checks/Satisfiability.lean` and `checks/SatisfiabilityB.lean`, recompiled in
a fresh clone of the commit (`REPORT_LAYER8_FRESH.md`).

## 9. Review rounds and their dispositions

Three independent review rounds were run on the text, each as a separate model pass with its findings
recorded before any edit:

- a three-model round (Astra 6.2, Fable 5.2, Argon) on the first full draft, which is where the prior
  art that removes the AF+BG priority claim was found (`reviews/REVIEW_gemini-4-argon.md`,
  `reviews/REVIEW_claude-fable-5-2.md`, `reviews/REVIEW_TRIAGE_v01.md`);
- an Opus 5.5 pass on the next draft, 31 findings (`reviews/REVIEW_claude-opus-5-5.md`);
- a narrow confirmation pass on the fixes, which caught one wrong fix and four leftovers
  (`reviews/RECHECK_claude-opus-5-5.md`).

Every finding is dispositioned in `reviews/REVIEW_TRIAGE_v01.md` and the reports files; none is left
open without a sentence in the paper saying so.
