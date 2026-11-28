# Paper M — Bézout, Max Noether's AF+BG theorem and Cayley–Bacharach, in Lean 4

Supporting material for the paper *Max Noether's AF+BG theorem and the general Cayley–Bacharach theorem
in Lean 4* (final, 28 November 2026).

**Companion:** [`preprint/COMPANION.md`](preprint/COMPANION.md) is the verification record — per-layer
results with their exact commands, the two-machine receipts, the bridge and restatement audits, the
prior-art search and the review rounds. The paper carries the mathematics and a summary of what was
checked; this folder and the companion carry the detail.

**Lean code:** <https://github.com/jpbald93/paperm_plane_curves> — the library is commit `9ad60d4`
(81 tracked files, gate 65 declarations); the three layer-8 satisfiability witness programs are commit
`e34b287` and the §2 counterexample is commit `6c87bd4`, both additive and touching only `checks/`, so
the library is byte-identical across the three commits. Every `File:line` anchor in the paper resolves
at those commits.

**Paper:** [`preprint/Max Noether AF+BG and the general Cayley-Bacharach theorem - Paper M.pdf`](preprint/)
(13 pp), typeset with the same LaTeX preamble as the other AFM papers. The source is
`preprint/paperm.tex`, generated from `preprint/PAPER.md` by `preprint/build_paperm.py` (pandoc +
xelatex); module names in the text are live links to the pinned commit.

## Contents

| path | what it is |
|---|---|
| `preprint/` | the paper: LaTeX source, PDF, markdown, the companion and the build script |
| `reports/AUDIT_BRIDGES.md` | the bridge audit: 102 bridge declarations, 97 faithful, 2 weaker than their name under an unrestricted reading, 3 different from the classical extended order at the zero form |
| `reports/NUMBERS_AUDIT.md` | re-derivation of every tree-visible count in the paper from the pinned commit; seven principal mismatches found and fixed |
| `reports/TYPESET_AUDIT.md`, `reports/NAME_GATE_v031.md`, `reports/DECL_ANCHORS_v031.tsv` | the typeset audit (pages, references, extraction) and the name/line gate: 36 cited declarations, all resolving at the pin |
| `reports/L15_PRIOR_ART_v02.md`, `reports/L15_EVIDENCE.tsv`, `reports/PRIOR_ART_2026-11-27.md` | layer 15: the prior-art verdict table and its 106 recorded evidence entries (queries, repeats and failed attempts included) |
| `reports/REPORT_LAYER14_v02.md`, `reports/REPORT_LAYER14_v03.md`, `reports/RESTATEMENTS_v02.tsv`, `reports/READ_v03.md` | layer 14: every numbered statement restated in prose and compared with the Lean statement, and the reads of the results |
| `reports/REPORT_BLIND.md`, `reports/L13_COMPARE.md`, `reports/L13_RESOLUTION.md` | layer 13: the blind re-formalisation (26 theorems from a name-stripped list) and the 22 pairs resolved |
| `reports/LAYER8_REPORT.md`, `reports/LAYER8A_REPORT.md`, `reports/LAYER8B_REPORT.md` | layer 8: the satisfiability witnesses for the 29 headline declarations |
| `reports/COUNTEREXAMPLE_REPORT.md`, `reports/VERIFY_COUNTEREXAMPLE.md` | the §2 counterexample: its formalisation, and the independent verification of it (fresh clone, hand recomputation, tamper test) |
| `reviews/` | every review round: the three-model round and its triage, the Opus 5.5 pass (31 findings), and the confirmation pass that checked the fixes |
| `layer0/` | the two-machine fresh-clone receipts for the pinned commit (`REPORT_PIN_FRESH.md`, `REPORT_PIN_FRESH_JOHN.md`, the second marked PARTIAL) |
| `check/` | the check programs: the four layer-8 and counterexample files, and `AxiomsAll.lean` (the 29-declaration list the gate prints axioms for) |
| `evidence/` | the gate and tamper output on a clone of the published repository, and the layer-8 fresh-clone receipt |

## The verification record quoted in the paper

All of it is gate, tamper or compile output; each figure is reproducible from `check/` and the reports
here.

| layer | result |
|---|---|
| gate | **PASS** — 65 required declarations present, `#print axioms` ⊆ `[propext, Classical.choice, Quot.sound]`; 852 constants swept, 0 nonstandard |
| tamper | **6/6 rejected** (3/3 of the deep variants) |
| conclusion mutations | 438 mutants on the 307 source theorems; 434 rejected; 4 survivors individually re-checked; **0 genuine** |
| contradiction probe | **no contradiction**; 215 probed, 92 with no hypotheses |
| hypothesis ablation | **412 NEEDED / 1 UNUSED** (a documented wrapper), 0 bad controls |
| satisfiability | **29 of 29** headline declarations instantiated with concrete objects and compiling, every hypothesis discharged |
| counterexample | of §2 proved in `checks/Counterexample.lean`; standard axioms only |
| restatement audit | 60 rows, 44 identical / 5 different / 8 stronger / 3 weaker in the prose; findings applied |
| blind re-formalisation | 26 theorems without the library in view; 22 pairs resolved (7 real differences, 7 prose ambiguities, 8 closed adapters) |
| definition inventory | 98 locally defined constants, 12 bridges; 3 notion-level discrepancies recorded |
| name/line anchors | **36/36** cited declarations resolve at the pin |
| fresh-clone receipts | two build machines at the pinned commit; the second PARTIAL for its automated manifest comparison |

The battery shows that the proofs are accepted and use only the standard axioms, and that the tested
mutations and ablations failed as recorded. It does not show that every hypothesis is necessary or that
no contradiction could ever be derived, and it does not by itself show that the formal statements mean
what the paper says — that is what the restatement audit, the bridge audit and the blind
re-formalisation address.

## What is not here

The Lean code is in the code repository, not in this folder. The mutation, contradiction-probe and
ablation harnesses ran earlier on the eight-module population of the library and their archive is not
part of the pinned commit: those numbers are reported results, not re-derivable from the tree, and the
paper says so. The paper's §9 lists the remaining limits.

Machine names appear as in the paper (`jack`, `john`); IP addresses and home-directory paths are removed
from the copies in this folder, and no file here contains credentials.

Licence: CC BY 4.0 for the text of this folder; the Lean code in the code repository is Apache-2.0.
