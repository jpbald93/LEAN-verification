# Numbers audit — Job F

Completed 2026-11-27 on john, within the 60-minute time box. This file was created before substantive inspection.

**Tree:** `/tmp/paperM_john_fresh`, HEAD `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`. The fallback workspace was not used for measurements. `PaperM/*.lean`, `PaperM.lean`, and `gate.sh` are identical to HEAD, and every hash prefix printed in §7 matches. The clone already contained second-machine receipts and modified generated checks/evidence when this audit began; the two modified Lean check files differ from HEAD only in import ordering. This audit did not edit any Lean file or the paper.

**Paper:** `john:PAPER.md`, draft v0.2, SHA-256 `86c8b1a6879fdd03e4bf548b70274ffbdaf32271958132778914ed998371ea77`. Locations below include paper line numbers to disambiguate repeated claims.

**Bottom line:** library size, named axiom checks, and the exhaustive axiom count reproduce. The root size/import claim, replay exclusion list, current definition inventory, and single-tree provenance claim do not. Raw mutation/contradiction/ablation evidence was excluded from the pin; its narrative report is not an independent re-derivation of the run.

Conventions: physical lines include comments and blanks, as `wc -l` does. “Library” means the twelve `PaperM/*.lean` files; the root and check programs are counted separately. `MATCH` on a historical receipt means its recorded result matches, not that the original job was rerun. `UNVERIFIABLE-STALE` means a numerical result is reported but raw evidence/provenance is missing or old. `NOT-IN-TREE` identifies absent evidence or external historical facts. Commands C01–C15 below are exact, runnable commands; table references are command identifiers, not omitted procedures.

## Claim audit

| Claim (quoted, <15 words) | Paper location | Stated value | Measured value | Command used | Verdict | Note |
|---|---|---|---|---|---|---|
| “twelve modules” | Abstract L14; §7 pin L400 | 12 | 12 library files; 13 including root | C01, C02 | MATCH | Root is an additional Lean module, not one of the twelve. |
| “eleven further modules” | §2 L90–91 | Defs + 11 | 1 + 11 | C02 | MATCH | Counts files in `PaperM/`. |
| “about 5,900 lines” | Abstract L14 | approximately 5,900 | 5,903 library; 5,919 including root | C02 | MATCH | Both round to approximately 5,900. |
| “5,903 lines” | §7 pin L400; revision log L512–513 | 5,903 | 5,903 | C02 | MATCH | Exact sum of the twelve library files. |
| “a 15-line root” | §7 pin L400 | 15 | 16 | C02 | MISMATCH | All 16 lines are newline-terminated; library plus root is 5,919, not the implied 5,918. |
| “imports all of them” | §7 pin L400 | all 12 | 11; `Layer9Bridge` missing | C03 | MISMATCH | No library module imports `Layer9Bridge` transitively either. Gate explicitly imports/builds it. |
| “1,081 lines” | §3 `Mult.lean`, L148 | 1,081 | 1,081 | C02 | MATCH | Physical source lines. |
| “327 lines” | §4 Theorem 4.1, `Graded.lean`, L197 | 327 | 327 | C02 | MATCH | Physical source lines. |
| “1,219 lines” | §4 Theorem 4.2 and discussion, `Bridge.lean`, L211,237 | 1,219 | 1,219 | C02 | MATCH | Physical source lines. |
| “799 lines” | §5 Theorem 5.1, `Noether.lean`, L241 | 799 | 799 | C02 | MATCH | Physical source lines. |
| “237 lines” | §6 Theorem 6.1, `CBGeneral.lean`, L298 | 237 | 237 | C02 | MATCH | Physical source lines. |
| “432 lines” | §6 Theorem 6.3, `Reduced.lean`, L319 | 432 | 432 | C02 | MATCH | Physical source lines. |
| “282 lines” | §6 Theorem 6.4, `CBFull.lean`, L332 | 282 | 282 | C02 | MATCH | Physical source lines. |
| “Twelve modules, 5,903 lines” | §7 pin, other five module contributions | no individual values stated | Anchor 271; Defs 217; DefsBridge 521; Layer9Bridge 156; MultBridge 361 | C02 | MATCH | These 1,526 lines plus the seven quoted counts, 4,377, give 5,903. |
| “5,903 lines” | §7, scope clarification | library source count | 6,106 lines in all 18 tracked `.lean` files | C02 | MATCH | 5,903 is not the all-repository Lean count: add root 16 and checks 187. Dependencies excluded. |
| “sha256 of the root” | §7 pin L401–404 | 14 hash prefixes: root, 12 modules, gate | all 14 match | C02 | MATCH | Full hashes were measured, not inferred from commit name. |
| “65 named theorems” | Abstract L14–15; §1 L76–77; §7 gate | 65 | 65 distinct REQUIRED names, 65 theorem declarations and 65 axiom reports | C04, C06 | MATCH | Includes aliases/wrappers; this is the gate's operational “headline” count, not 65 independent mathematical results. |
| “all 852 constants” | Abstract L15; §1 L77; §7 gate | 852 | `SWEEP 852 constants, 0 nonstandard` | C06 | MATCH | Lean environment count by defining module; includes generated constants and definitions, not just source theorems. |
| “0 nonstandard” | §1 L77; §7 gate | 0 | 0 | C06 | MATCH | Relative to allowlist `propext`, `Classical.choice`, `Quot.sound`; not a claim of no axioms at all. |
| “only `propext`, `Classical.choice` and `Quot.sound`” | Abstract L16 | three allowed axioms | exactly those three in all 65 reports; sweep finds no other | C06 | MATCH | Directly rerun after building all twelve modules. |
| “PASS (65 declarations, standard axioms only)” | §7 gate result | PASS | committed receipt PASS; fresh build, scan, prints, sweep pass | C05, C06, C07, C08 | MATCH | `gate.sh` itself rewrites `.lean` helpers, so read-only component checks were run instead. `gate_final.txt` is an older 46-declaration receipt; HEAD's `gate_last.log` has 65/852. |
| “9/9 modules, exit 0” | §7 kernel replay | 9 successful module replays | 9 unique lines, every `rc=0` | C09 | MATCH | Historical log only; no new `leanchecker` replay. `Defs`/root hashes differ between battery baseline and pin, so this is not fresh replay evidence for the pin. |
| “the four modules added afterwards” | §7 kernel replay L373 | Anchor, DefsBridge, Layer9Bridge, MultBridge excluded | only Anchor, DefsBridge, MultBridge absent from log | C09 | MISMATCH | Ninth replay entry is `PaperM.Layer9Bridge rc=0`. Eight core + four additions = twelve, but replay covers core + Layer9Bridge. |
| “axiom print and sweep” | §7 kernel replay, coverage of four additions | print and sweep cover each | sweep covers all; REQUIRED prints cover DefsBridge/MultBridge, not Anchor/Layer9Bridge | C04, C06, C12 | MISMATCH | Separate `checks/Layer9Axioms.lean` prints twelve Layer9Bridge lemmas, but is not invoked by gate.sh. No Anchor theorem is REQUIRED. |
| “six planted defects” | §1 L78; §7 tamper | 6 | 6 configured, 6 rejected in receipt | C10 | MATCH | sorry, axiom, native, drophyp, weaken, rename. |
| “three deeper variants” | §1 L78; §7 tamper | 3 | 3 configured, 3 rejected in receipt | C10 | MATCH | deep-sorry, deep-axiom, deep-native; 9 total test executions. |
| “6/6 rejected (3/3 deep)” | §7 tamper result | main 6/6; deep 3/3 | main 6/6; deep 3/3 | C10 | MATCH | Suite PASS means each planted defect's gate invocation FAILed as intended; all nine recorded gate exits are 1. |
| “real tree byte-identical” | §7 tamper result | unchanged | before/after manifests equal and match current source/gate hashes | C10 | MATCH | Measured scope is `PaperM/*.lean`, root, gate—not every byte in repository, because evidence logs themselves change. |
| “eight core modules” | §7 mutation row | 8 | 8 in battery baseline manifest; 307 source theorem declarations | C04, C09 | MATCH | Mult, Graded, Defs, Bridge, Noether, CBGeneral, Reduced, CBFull; count includes one private theorem in Graded. Current full library has 393 source theorem declarations. |
| “every theorem's conclusion mutated” | §7 conclusion-mutation description | every theorem | report itself says about 40 generated none; 86 source theorems lie in added modules | C04, C11 | MISMATCH | Even the eight-module population was not fully mutated; the row later admits no-mutant cases. Neither coverage phrase applies to the current twelve-module tree. |
| “438 mutants generated” | §7 conclusion mutations | 438 | not independently measurable; report says 438 | C11 | UNVERIFIABLE-STALE | Need `checks/evidence/harness_20261127_023253/summary.md` and underlying mutant-result JSONL. Entire archive absent. |
| “434 rejected” | §7 conclusion mutations | 434 | not independently measurable; report says 434/438 | C11 | UNVERIFIABLE-STALE | Same missing summary/raw mutant results; arithmetic alone is not evidence. |
| “430 by elaboration” | §7 conclusion mutations | 430 | not independently measurable | C11 | UNVERIFIABLE-STALE | Need raw classifications and elaboration logs in missing harness archive. |
| “4 by heartbeat” | §7 conclusion mutations | 4 | not independently measurable | C11 | UNVERIFIABLE-STALE | Need raw heartbeat/time-limit classifications; should not silently conflate these with proved-invalid mutants. |
| “the 4 survivors individually re-checked” | §7 conclusion mutations | 4 initial survivors | narrative lists 4; archived rerun output absent | C11 | UNVERIFIABLE-STALE | Exact promised receipt: `checks/evidence/harness_20261127_023253/survivor_recheck.txt`, plus mutant Lean inputs. |
| “3 are rejected by their own proof” | §7 conclusion mutations | 3 misattributions | narrative lists 3 Graded mutants; rerun output absent | C11 | UNVERIFIABLE-STALE | `Graded_eq_ne.lean`, `Graded_lit_d3.lean`, `Graded_lit_c3.lean` and survivor receipt would settle. |
| “1 is an equivalent mutant” | §7 conclusion mutations | 1 | reported `P 8` → `P 9`; no mutant artifact | C11, C14 | UNVERIFIABLE-STALE | `Fin 9` wraps 9 to 0; that vanishing conclusion is a hypothesis. “Equivalent” here means classified benign, not an independently verified mutation experiment. |
| “0 genuine survivors” | §7 conclusion-mutation result | 0 | claimed only; reported net is 437 rejected + 1 benign | C11 | UNVERIFIABLE-STALE | Cannot upgrade the narrative to PASS without raw results and survivor rechecks. |
| “About 40 theorems” | §7 conclusion-mutation coverage | approximately 40 without mutants | exact list absent | C11 | UNVERIFIABLE-STALE | Need no-mutant list in archived harness `.md`/`summary.md` and raw theorem-to-mutant mapping. Source alone does not reproduce harness parsing. |
| “no contradiction found” | §7 contradiction-probe result | 0 contradictions | not independently measurable | C11 | UNVERIFIABLE-STALE | Missing per-theorem contradiction-probe records; this wording is weaker than “hypotheses satisfiable,” appropriately so. |
| “215 probed” | §7 contradiction probe | 215 | report says 215 | C11 | UNVERIFIABLE-STALE | Need missing harness summary and raw probe JSONL. |
| “92 with no hypotheses” | §7 contradiction probe | 92 | report says 92; 215 + 92 = 307 | C04, C11 | UNVERIFIABLE-STALE | Population arithmetic agrees with core theorem count, but individual classification cannot be checked. |
| “413 jobs, 190 controls” | §7 hypothesis ablation | 413; 190 | report says 413; 190 | C11 | UNVERIFIABLE-STALE | Need `gapcheck` per-job/control records and summary from missing archive. |
| “412 needed” | §7 hypothesis-ablation result | 412 | report says 412; not fresh measurement | C11 | UNVERIFIABLE-STALE | Tool counts some non-Prop binders and skips predicate hypotheses. “Needed” is a harness classification, not mathematical necessity. |
| “1 unused” | §7 hypothesis-ablation result | exactly 1 flagged | one named witness exists; global flagged count unavailable | C11, C14 | UNVERIFIABLE-STALE | The wrapper explicitly ignores `_hs`; source corroborates that witness, not exhaustiveness of the run. |
| “a documented wrapper of the sharp version” | §7 ablation note | named unused hypothesis | `_hs : s + 3 ≤ m + n` omitted from proof | C14 | MATCH | `Noether.lean:787–795` explicitly documents and exhibits it. |
| “0 bad controls” | §7 hypothesis-ablation result | 0 | not independently measurable | C11 | UNVERIFIABLE-STALE | Need all 190 control outcomes in missing `gapcheck` records. |
| “predicate hypotheses are not ablated” | §7 hypothesis-ablation caveat | excluded predicates; some non-Prop binders included | only narrative description present | C11 | UNVERIFIABLE-STALE | External `~/leancheck` harness implementation is not pinned; source code of `gapcheck` plus job records would settle selection rule. |
| “0 warnings in 8 files” | §7 linter result | 0; 8 | fresh run: 0 output/warnings, 8 files, exit 0 | C13 | MATCH | Reran `linter.unusedVariables` on the named eight core files. Historical `lint.json` absent; new run reproduces the result on pinned files. |
| “every locally defined non-instance constant (83)” | §7 definition-inventory result | 83, exhaustive | archived TSV 83; fresh same inventory 98 | C12 | MISMATCH | +8 in DefsBridge and +7 in MultBridge. 83 is a historical count, not the pinned-tree count. |
| “12 bridges in `Layer9Bridge.lean`” | §7 definition inventory | 12 | 12 source theorems and 12 axiom reports | C04, C12 | MATCH | All twelve use only the three standard axioms. |
| “3 notion-level discrepancies recorded” | §7 definition inventory | 3 | 3 `Discrepancy` passages in Anchor | C14 | MATCH | formsThrough vector/projective distinction; distinctness versus transversality; truncated degree subtraction. |
| “the two definitional gaps” | §7 definition inventory | 2 closed | 2 named theorem bridges present and axiom-checked | C06, C14 | MATCH | `intersectionMult_eq_intMult_of_homog` and `multP_mk_eq_multAt`; equalities are proved with stated hypotheses, not definitional reductions. |
| “Every number in this section” | §7 opening L365–366 | one pinned, built battery tree | mixture of current gate and older eight-module battery | C09, C11, C12 | MISMATCH | Historical baseline hashes differ for Defs and root; full inventory changes 83→98; run archive absent. Exact current source hashes cannot authenticate old battery outcomes. |
| “Local multiplicity” | §1 claims list L42–65 | 4 numbered claim families | 4: local multiplicity, Bézout, AF+BG, CB | C15, C14 | MATCH | These are four groups, not four Lean declarations; each has exported results. |
| “two of the three main steps” | §1 L36–37 | 3 global steps, 2 changed approaches | Bézout / AF+BG / CB; local multiplicity is setup | C14, C15 | MATCH | Consistent editorial grouping, not a declaration count; comparison with Fulton's exact proof is not certified by a source counter. |
| “Three implementation choices” | Abstract L16–21 | 3 | graded/local–global Bézout; colon/NZD AF+BG; Koszul CB | C14, C15 | MATCH | All three described constructions are represented in the sources. |
| “nine distinct points of two cubics” | §1 claim 4 L63–65; §6.5 | 9 points; 2 cubics; 8 given; ninth forced | `Fin (3*3)`, F/G, `Fin 8`, conclusion `P 8` | C14 | MATCH | Zero-based `P 8` is ninth; degree 3 and cardinalities are in `cayleyBacharach_cubic_full`. |
| “a two-line Koszul argument” | Abstract L20; §1 L72–73 | two linear forms | M₁, M₂; two product memberships | C14 | MATCH | “Two-line” means two geometric lines, not two lines of Lean: lemmas occupy Reduced 205–243 and CBFull 50–85. |
| “Three statements are proved” | §6 opening L296 | 3 main formulations | GP, arbitrary-degree distinct, cubic specialization | C14, C15 | MATCH | Reasonable formulation count; not literal count of numbered statements in §6 (7), nor distinct proof implementations. |
| “65 named theorems” | Abstract / headline-count clarification | 65 gate headlines | 65 REQUIRED; paper has 14 Theorem + 2 Lemma + 2 Corollary headings | C04, C15 | MATCH | 18 numbered result headings total; §1 has four families. Do not equate any of these with the 393 source theorem declarations. |
| “`Reduced.lean`, 432 lines” | §6 Theorem 6.3 implementation | distinct CB in Reduced | `cayleyBacharach_distinct`, line 305 | C14 | MATCH | Uses `mem_span_of_vanishes_off_one` and its own Koszul lemma. |
| “`CBFull.lean`, 282 lines” | §6 Theorem 6.4 implementation | second distinct CB in CBFull | `cayleyBacharach`, line 184 | C14 | MATCH | Calls its own membership/Koszul proof, not Reduced's theorem. |
| “the hypotheses are identical” | §6 L334–336 | same distinct-point theorem hypotheses | matching field, nonzero, homogeneous, coprime, distinctness, degree, vanishing binders | C14 | MATCH | For exported distinct CB theorems, modulo binder names; not saying the two Koszul lemmas have identical syntax. |
| “two independent implementations” | §8 L440; §6 L333–336 | 2 implementations | 2 separate proof bodies; neither imports the other | C03, C14 | MATCH | Structural independence is visible. Authorship/machine independence is not established by source contents. |
| “proved independently on the second machine” | §6 L333 | second-machine provenance | no authenticated execution/authorship receipt for this assertion | C11, C14 | UNVERIFIABLE-STALE | Requires original job/session receipt and input provenance for M5-FULL; source proves only separate implementation. |
| “in the order they are actually used” | §6 L323–330 | ideal equality → separator existence → Hilbert function | CB proof: two lines → reduced AF+BG → Koszul → evaluation | C14 | MISMATCH | Separator existence is proved later and uses the Hilbert function. Neither separator existence nor Hilbert-function lemma is an input to the direct CB proof in Reduced. |
| “carries the separator lemmas” | §6 L335–336 | Reduced owns separators | `exists_separator`, `not_isSeparator` in Reduced | C14 | MATCH | CBFull adds cubic consequences and uses IsRelPrime for its two lines. |
| “the general-position form is proved independently” | Abstract L21; §6.1 | dimension count without AF+BG | CBGeneral imports Graded/Defs; proof uses graded dimensions | C03, C14 | MATCH | No Noether/Reduced/CBFull dependency. |
| “one week earlier” | Abstract L23; §8 L416–419 | external AF+BG priority interval | not derivable from this pin | C11 | NOT-IN-TREE | Need dated external PR #315 merge receipt plus dated first implementation provenance. Paper cites Nov 19 vs Nov 27 (8 calendar days); approximate “one week” is not tree evidence. |

The table covers every explicit experimental count in §7, all per-module line counts stated in §§3–6, and quantitative/implementation counts in the abstract and §1. Formula parameters (`m`, `n`, degrees, multiplicities) are theorem content, not empirical dataset counts; the cubic specialization and two-line interpretation are checked above. External bibliography volume/page numbers are outside this tree-number audit.

## MISMATCH — ordered by reader impact

1. **Single-tree/full-coverage impression is false (§7 opening and mutation row).** The battery was run on an older eight-module population, whereas the gate covers the current twelve. The older baseline has different Defs/root hashes. “Every theorem's conclusion mutated” conflicts even with the paper's own approximately 40 no-mutant caveat, and the current tree adds 86 source theorems outside that core population. This most directly overstates the evidence behind the verification narrative.
2. **The supposedly exhaustive definition inventory is stale: 83 → 98 (§7 inventory).** The very same checked-in inventory helper run on the pin returns 98. The fifteen additions are eight in DefsBridge and seven in MultBridge. Retain 83 only as an explicitly dated historical population.
3. **Reduced's proof architecture is misdescribed (§6.3 ingredients).** Separator existence and the Hilbert function are not inputs, in that order, to the direct distinct-point CB proof. Reduced already uses the two-line Koszul reduction. Its separator existence proof later uses the Hilbert function; separator nonexistence uses CB. This matters to the paper's main explanation of the proof.
4. **Replay exclusion list is wrong (§7 kernel replay).** `Layer9Bridge` was replayed, per the ninth log entry; only three of the twelve modules lack individual replay entries. Also identify this as historical replay, especially because Defs changed relative to the battery baseline.
5. **“Axiom print and sweep” overstates named-print coverage (§7 replay note).** The all-constant sweep covers Anchor and Layer9Bridge, but the gate's 65 named prints contain neither module's theorems. A separate Layer9Axioms program exists, with twelve prints. The zero-nonstandard result remains valid.
6. **The root does not import all twelve modules (§7 pin).** It imports eleven, with Layer9Bridge absent from the entire root import closure. The gate explicitly adds it, which explains why the 852-constant sweep still covers it.
7. **Root line count is off by one (§7 pin and revision log).** Root = 16, hence 5,903 + 16 = 5,919 library-plus-root lines. All seven individually quoted module sizes and the 5,903 subtotal match.

### Missing evidence, not numerical disproof

The mutation totals (438/434/430/4), survivor reclassification (3 killed, 1 benign, 0 genuine), approximately 40 no-mutant theorems, contradiction outcomes (215/92/0), and ablation totals (413/190/412/1/0) are **not independently re-derived**. `REPORT_LAYERS_1_9.md` repeats them, but its promised archive `checks/evidence/harness_20261127_023253/` does not exist in this clone or HEAD. `.gitignore:5` excludes `checks/evidence/harness_*/`. A missing archive is not evidence these numerical results are false.

Exact evidence locations that would settle them, as far as the in-tree report specifies filenames:

- `jack:paperM_jack/checks/evidence/harness_20261127_023253/summary.md`: per-layer population and result summary. Need the accompanying raw JSONL to independently aggregate mutant/probe/ablation/control classifications and map each to a theorem and source hash. **The in-tree report never gives the raw JSONL basenames**, so an exact existing filename cannot honestly be invented; restore the whole archive and its manifest.
- `jack:paperM_jack/checks/evidence/harness_20261127_023253/survivor_recheck.txt`: promised survivor rerun results. Also restore `Graded_eq_ne.lean`, `Graded_lit_d3.lean`, `Graded_lit_c3.lean`, and the actual CBFull mutant input and run output; the report does not give the fourth input's filename.
- `jack:paperM_jack/checks/evidence/harness_20261127_023253/lint.json`: historical linter receipt. Absent, but this audit independently reproduced zero warnings over the eight files.
- `jack:paperM_jack/checks/evidence/harness_20261127_023253/inventory.md`: old heuristic inventory (80 notions/10 “has-bridge” per report), not the exact 83-constant count; the exact historical `layer9_raw.tsv` **is present** and has 83 rows. Fresh Lean output has 98.
- Original external harness: `jack:leancheck/runall.sh` and the `lc_audit`/`gapcheck` implementation/version it invokes. `tests/run_harness.sh` points there; those programs are not pinned. Need these plus source manifests to reproduce selection, not merely arithmetic.
- External priority: dated `FormalCommons/plane-curves` PR #315 merge evidence and the author's first AF+BG implementation receipt. No such authenticated historical evidence is supplied by the mathematical source tree.

### Result wording by layer

- **Gate:** PASS is reproduced by the read-only components and supported by committed `gate_last.log`; old `gate_final.txt` says 46 and should not be used as the current receipt.
- **Kernel replay:** “nine recorded zero exits” is supported; “all current modules replayed” is not claimed or established. Fix the exclusion list.
- **Tamper:** suite PASS / individual planted gates FAIL is the correct polarity. Six main plus three deep rejections are recorded, with matching protected-source hash lists.
- **Conclusion mutations:** reported classification only; no independently established PASS or “zero genuine survivors” without the omitted archive.
- **Contradiction probe:** “none found” is a reported automation outcome, not a satisfiability theorem; raw counts unavailable.
- **Hypothesis ablation:** reported tool outcomes, with one source-confirmed ignored wrapper hypothesis. Do not turn “412 needed” into universal mathematical necessity.
- **Linter:** fresh PASS in the narrow sense of zero unused-variable warnings in eight core files.
- **Definition inventory:** mixed result: current count FAILs the stated 83; twelve bridges, three recorded discrepancies, and the two multiplicity bridge theorems are present.

## Exact commands used

All following commands run with working directory **`/tmp/paperM_john_fresh`**, unless an absolute pathname is given. Python is used for structured aggregation and reading selected evidence; no command below writes source files. The full gate/tamper scripts were inspected but not executed by this audit because they generate/edit Lean files. Builds write only ordinary Lake build artifacts.

### C01 — tree identity

```sh
git rev-parse HEAD
git status --short
git log -1 --format='%H %s'
git diff --exit-code HEAD -- PaperM PaperM.lean gate.sh
git diff HEAD -- checks/AxiomsGate.lean checks/AxiomsSweep.lean
```

HEAD is `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`. Protected library/gate diff is empty. Initial generated-check differences are only Defs/DefsBridge and Mult/MultBridge import ordering. Initial status also includes existing modified evidence and untracked Job D receipts.

### C02 — physical lines, file count, hashes

```sh
wc -l PaperM/*.lean PaperM.lean
shasum -a 256 PaperM/*.lean PaperM.lean gate.sh
python3 -c 'import pathlib,subprocess; ps=subprocess.check_output(["git","ls-files","*.lean"],text=True).splitlines(); counts={p:pathlib.Path(p).read_bytes().count(b"\n") for p in ps}; print("tracked Lean files",len(ps),"lines",sum(counts.values())); print("library files",sum(p.startswith("PaperM/") for p in ps),"lines",sum(n for p,n in counts.items() if p.startswith("PaperM/"))); print(counts)'
```

Result: 12 library files / 5,903 lines; root 16; 18 tracked Lean files / 6,106 lines including five check programs. Counts: Anchor 271, Bridge 1219, CBFull 282, CBGeneral 237, Defs 217, DefsBridge 521, Graded 327, Layer9Bridge 156, Mult 1081, MultBridge 361, Noether 799, Reduced 432. The full hash output matches all printed §7 prefixes.

### C03 — import population and source roles

```sh
python3 -c 'import pathlib,re; root=pathlib.Path("PaperM.lean").read_text(); print(root); mods=list(pathlib.Path("PaperM").glob("*.lean")); imports={p.stem:re.findall(r"^import PaperM\.(\w+)",p.read_text(),re.M) for p in mods}; print("library imports",imports); print("root PaperM imports",len(re.findall(r"^import PaperM\.",root,re.M))); print("Layer9Bridge imported by",[m for m,x in imports.items() if "Layer9Bridge" in x])'
```

Result: eleven root PaperM imports; no module imports Layer9Bridge. Reduced and CBFull do not import one another; CBGeneral imports only Graded and Defs from the project.

### C04 — REQUIRED, source theorem, bridge, and headline counts

```sh
python3 -c 'import pathlib,re,collections; g=pathlib.Path("gate.sh").read_text(); req=re.search(r"REQUIRED=\"(.*?)\"",g,re.S).group(1).split(); counts={}; decls={}; core={"Mult","Graded","Defs","Bridge","Noether","CBGeneral","Reduced","CBFull"};
for p in pathlib.Path("PaperM").glob("*.lean"):
 ns=re.findall(r"^(?:private )?theorem ([^\s{(:]+)",p.read_text(),re.M); counts[p.stem]=len(ns); decls.update({n:p.stem for n in ns})
print("REQUIRED",len(req),"unique",len(set(req))); print("missing source theorem names",set(req)-set(decls)); print("required modules",dict(collections.Counter(decls[n] for n in req))); print("theorems",sorted(counts.items())); print("all",sum(counts.values()),"core",sum(n for m,n in counts.items() if m in core)); print("print axioms",len(re.findall(r"^#print axioms",pathlib.Path("checks/AxiomsGate.lean").read_text(),re.M)))'
```

Result: 65 distinct REQUIRED theorems/prints; 393 source theorem declarations, including one private theorem; eight-core total 307; four additions 86. Required module counts: Bridge 9, CBFull 8, CBGeneral 5, Defs 1, DefsBridge 8, Graded 1, Mult 6, MultBridge 11, Noether 8, Reduced 8. No REQUIRED names from Anchor or Layer9Bridge. Source theorem count is a lexical audit of the actual declaration style, not the compiled-constant sweep.

### C05 — all-module build

```sh
lake build PaperM PaperM.Anchor PaperM.Bridge PaperM.CBFull PaperM.CBGeneral PaperM.Defs PaperM.DefsBridge PaperM.Graded PaperM.Layer9Bridge PaperM.Mult PaperM.MultBridge PaperM.Noether PaperM.Reduced
```

Exit 0: `Build completed successfully (8719 jobs).`

### C06 — named axioms and exhaustive compiled-constant sweep

```sh
lake env lean checks/AxiomsGate.lean && lake env lean checks/AxiomsSweep.lean
```

Exit 0. All 65 named reports list `[propext, Classical.choice, Quot.sound]`; final output `SWEEP 852 constants, 0 nonstandard`. Read `gate.sh:118–132` for enumeration by defining module, including private/generated constants. These are the existing generated helpers; this command does not regenerate them.

### C07 — exact gate forbidden-token expression, read-only

```sh
python3 -c 'import pathlib,re,subprocess; g=pathlib.Path("gate.sh").read_text(); pattern=re.search(r"^FORBID=(.*)$",g,re.M).group(1); scan="FORBID="+pattern+"\ngrep -nE \"$FORBID\" PaperM.lean PaperM/*.lean | grep -vE '\''^[^:]+:[0-9]+:local notation \"S\" => MvPolynomial \\(Fin 3\\) K$'\''"; p=subprocess.run(["bash","-c",scan],text=True,capture_output=True); print("TOKEN_SCAN_OUTPUT",repr(p.stdout),"rc",p.returncode); print(p.stderr)'
```

Result: empty stdout/stderr, final grep rc 1 (no forbidden-token hits after the permitted local-notation exception). This deliberately uses the gate's own grep semantics rather than a different Python regex engine.

### C08 — committed versus overwritten gate receipts

```sh
git show HEAD:checks/evidence/gate_last.log
python3 -c 'import pathlib; ps=["checks/evidence/gate_final.txt","checks/evidence/gate_last.log","GATE_JOHN.log","GATE_JOHN.status"]; [(print(p),print(pathlib.Path(p).read_text())) for p in ps]'
```

Committed receipt: 2026-11-27 13:03:01 UTC on jack, PASS 65, SWEEP 852/0. Working receipt: second-machine run on john, also PASS 65, SWEEP 852/0. Old `gate_final.txt`: PASS 46. This distinction prevents treating a rewritten working log as a committed artifact.

### C09 — replay, historical population, source drift

```sh
python3 -c 'import pathlib,re,hashlib; p=pathlib.Path("checks/evidence/leanchecker_per_module.txt"); s=p.read_text(); print(s); seen=re.findall(r"PaperM\.(\w+) rc=(\d+)",s); print("replays",len(seen),"zero exits",sum(rc=="0" for _,rc in seen)); print("not replayed",sorted({p.stem for p in pathlib.Path("PaperM").glob("*.lean")}-{m for m,_ in seen})); print("baseline manifest"); old=pathlib.Path("checks/evidence/sha256_before.txt").read_text(); print(old); print("changed baseline files",[(p,h,hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()) for row in old.splitlines() for h,p in [row.split()] if h!=hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()])'
```

Result: 9/9 rc 0, including Layer9Bridge. Missing Anchor/DefsBridge/MultBridge. Baseline has eight library files plus root. Defs changed `3db3a163…`→`57389e32…`; root changed `a250b3e3…`→`361d4f95…`; other eight-core source hashes match. The report's “one Anchor docstring changed in this pin” does not mean the earlier battery baseline was otherwise identical to the pin.

### C10 — tamper cases, outcomes, protected-byte identity

```sh
python3 -c 'import pathlib,re,hashlib; s=pathlib.Path("tests/tamper.sh").read_text(); print("test selection",[x for x in s.splitlines() if x.startswith("TESTS=") or x.startswith("[ \"$DEEP\"")]); log=pathlib.Path("checks/evidence/tamper_final.txt").read_text(); print(log); print("main",len(re.findall(r"^\d/6 .*REJECTED",log,re.M)),"deep",len(re.findall(r"^deep .*REJECTED",log,re.M))); a=pathlib.Path("checks/evidence/tamper_sha256_before.txt").read_bytes(); b=pathlib.Path("checks/evidence/tamper_sha256_after.txt").read_bytes(); print("before==after",a==b); print("matches current",all(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h for row in a.decode().splitlines() for h,p in [row.split()])); print("john receipt",pathlib.Path("TAMPER_JOHN.log").read_text()); [(print(p.name),print(p.read_text())) for p in sorted(pathlib.Path("checks/evidence").glob("tamper_*_gate.out"))]'
```

Result: six main + three deep rejections, nine FAIL outputs, PASS suite; before/after manifests identical and all 14 protected hashes current. Existing second-machine receipt agrees. No new tamper mutations were planted.

### C11 — missing battery evidence and preserved narrative

```sh
git ls-files checks/evidence
git ls-files 'checks/evidence/harness_*'
git check-ignore checks/evidence/harness_20261127_023253/summary.md
python3 -c 'import pathlib; d=pathlib.Path("checks/evidence/harness_20261127_023253"); print("archive exists",d.exists()); print("matching archives",list(pathlib.Path("checks/evidence").glob("harness_*"))); print(pathlib.Path(".gitignore").read_text()); print(pathlib.Path("tests/run_harness.sh").read_text()); print(pathlib.Path("REPORT_LAYERS_1_9.md").read_text())'
```

No tracked archive paths; directory absent; ignore rule matches. Report §§1,4,8 supplies all quoted historical mutation/probe/ablation counts and acknowledges incomplete mutation coverage, untested predicate hypotheses, and non-Prop selection. Narrated totals are not measured values. This archive absence also prevents verification of the original external run implementation.

### C12 — historical and fresh inventory, twelve bridge axioms

```sh
wc -l checks/evidence/layer9_raw.tsv
lake env lean checks/Layer9Inventory.lean | python3 -c 'import sys,collections; s=sys.stdin.read(); rows=[x.split("\t") for x in s.splitlines() if x.startswith("INV\t")]; print("current inventory",len(rows)); print("by module",dict(sorted(collections.Counter(x[2] for x in rows).items()))); print("names", " ".join(sorted(x[1] for x in rows)))'
lake env lean checks/Layer9Axioms.lean
```

Archived TSV: 83. Fresh inventory: 98 (Bridge 23, CBFull 2, CBGeneral 1, Defs 22, DefsBridge 8, Graded 2, Mult 28, MultBridge 7, Noether 3, Reduced 2). Added names:

- DefsBridge: `KtField`, `phiP`, `phiP0`, `ptRes`, `sigmaP`, `thetaP`, `tvMap`, `wP`.
- MultBridge: `BRing`, `cP`, `etaP`, `mapC`, `tauP`, `xiP`, `xiVar`.

The inventory excludes internal names and instances according to `checks/Layer9Inventory.lean:18–24`, but includes the three named compiler-generated match definitions already counted in the historical 83. Twelve Layer9Axioms reports pass with the standard three axioms.

Exact additional command used to compare the current inventory's names to the archived TSV:

```sh
python3 -c 'import pathlib,subprocess; p=subprocess.run(["lake","env","lean","checks/Layer9Inventory.lean"],text=True,capture_output=True); assert p.returncode==0,p.stderr; old={x.split("\t")[0] for x in pathlib.Path("checks/evidence/layer9_raw.tsv").read_text().splitlines()}; new=[x.split("\t") for x in p.stdout.splitlines() if x.startswith("INV\t")]; print("ADDED",sorted((x[2],x[1]) for x in new if x[1] not in old)); print("REMOVED",old-{x[1] for x in new})'
```

Result: the fifteen additions listed above, no removals.

### C13 — fresh linter reproduction on eight core files

```sh
for m in Mult Graded Defs Bridge Noether CBGeneral Reduced CBFull; do lake env lean -Dlinter.unusedVariables=true "PaperM/$m.lean" || exit; done
```

Exit 0; no output, no warnings. Leading-underscore ignored binders can be intentionally unused without generating this linter's warning.

### C14 — exact source excerpts for implementation and numeric specialization checks

```sh
python3 -c 'import pathlib; spans={"Reduced": [(159,245),(282,316),(360,428)], "CBFull": [(48,85),(160,195),(246,278)], "CBGeneral": [(1,13),(75,150)], "Noether": [(142,154),(208,262),(279,305),(779,795)], "Defs": [(148,191)], "DefsBridge": [(449,477)], "MultBridge": [(268,286)], "Anchor": [(79,86),(104,112),(232,240)]};
for name,ranges in spans.items():
 lines=pathlib.Path("PaperM",name+".lean").read_text().splitlines()
 for a,b in ranges:
  print("\n"+name+".lean:"+str(a)+"-"+str(b)); print("\n".join(str(i)+": "+lines[i-1] for i in range(a,b+1)))'
```

These are the exact proof bodies/signatures underlying the source-role verdicts. Reduced's direct CB membership proof invokes `afbg_reduced_statement` and `mem_span_of_two_linear_mul_mem`; CBFull's invokes `mem_of_vanishes_and_distinct'` and `mem_of_linear_mul_mem`. Both end in ideal-membership evaluation. The separator proof at Reduced 362 uses `finrank_formsThrough_add`, and nonexistence at 390 uses `cayleyBacharach_distinct`.

### C15 — paper claim/headline counts and immutable paper identity

```sh
python3 -c 'import pathlib,re,collections,hashlib; p=pathlib.Path("john:PAPER.md"); s=p.read_text(); print("SHA256",hashlib.sha256(p.read_bytes()).hexdigest()); hs=re.findall(r"^\*\*(Theorem|Lemma|Corollary) ([\d.ab]+)",s,re.M); print("numbered results",hs); print("counts",dict(collections.Counter(k for k,_ in hs))); intro=s.split("## 1. Introduction")[1].split("## 2.")[0]; print("intro claims",re.findall(r"^[1-4]\. \*\*(.*?)\*\*",intro,re.M)); print("abstract",s.split("## Abstract")[1].split("## 1.")[0])'
```

14 Theorem + 2 Lemma + 2 Corollary = 18 numbered results. Four numbered introduction families. §6 has seven numbered result headings, but three main formulations when the duplicate arbitrary-degree proof and corollaries are grouped as the prose intends.

### Operational notes

The audit began with `pwd` and `ls -ld` of the chosen tree, output workspace, and paper. File reads also inspected `gate.sh`, `tests/tamper.sh`, generated inventory, reports, and the full paper. An attempted `rg` counting command failed immediately (`rg: command not found`) and produced no measurements; Python aggregation above replaced it. No claim depends on that failed command. No subagents were used.

DONE
