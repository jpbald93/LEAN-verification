# Name gate for draft v0.3.1

Source paper: `PAPER.md`, draft v0.3.1. Declaration inventory: `DECL_ANCHORS_v031.tsv`.

## Result

- Unique declaration names checked: 36
- Resolved in the local `PaperM/` source tree: 36
- Unresolved in the local `PaperM/` source tree: 0
- Present in `checks/DECLS.tsv`: 30
- Present in the tree but absent from `checks/DECLS.tsv`: 6

The six index omissions are `intersectionMult_ne_top`, `multAt_pos_iff`, `multAt_eq_zero_iff`,
`multAt_le_intMult`, `multP_mk_eq_multAt`, and `sum_intersectionMult_eq_mul`. They are declared in
`DefsBridge.lean` or `MultBridge.lean`; `checks/build_decls.py` scans neither module, so the existing
396-row index cannot by itself gate every declaration cited by this draft.

## BLOCKING

None. Every local Lean declaration name cited by the paper exists under the cited name.

## Section 7 and Section 9 name review

No declaration-name mismatch was found. The declarations named in §7 resolve as recorded in the TSV.
In §9, `MeetInDistinctPoints` and `meetInDistinct_spec` resolve. The other §9 statements explicitly say
that no declaration is exported under the described mathematical claim, so they do not create a missing
name anchor.

External declarations and third-party names (`propext`, `Classical.choice`, `Quot.sound`,
`PrimeSpectrum.toPiLocalizationEquiv`, `Classical.l15_cb`, and `cov_CB1_a_linear`) are outside this local
`PaperM/` declaration gate. Module and file names are likewise excluded.

## Checker output

The checker does not accept the five-column anchor-table schema directly. It accepts a Markdown or TeX
document containing `\decl` and `\src`, so it was run on a temporary 36-anchor projection generated from
the table. The existing `checks/DECLS.tsv` then exposes the six known index omissions and no other
mismatch.

Self-test command and output (seeded failures, expected exit 1):

```text
$ python3 checks/namecheck.py checks/nametest.tex
namecheck: checks/nametest.tex against john:lean/paperM_john/checks/DECLS.tsv (396 declarations)
| paper                                             | expected                   | actual                                                   |
|---------------------------------------------------|----------------------------|----------------------------------------------------------|
| L16 \decl{PaperM.afbg} \src{Noether}{290}         | PaperM/Noether.lean:300    | wrong line: PaperM/Noether.lean:290 holds no declaration |
| L19 \decl{PaperM.residualBound}                   | a declaration in DECLS.tsv | unknown name                                             |
| L22 \decl{PaperM.anchor_intMult} \src{Bridge}{43} | PaperM/Anchor.lean:43      | wrong file: PaperM/Bridge.lean:43 holds no declaration   |
FAIL (3 mismatches in 5 anchors)
```

Self-test command and output (corrected anchors, exit 0):

```text
$ python3 checks/namecheck.py checks/nametest_fixed.tex
namecheck: checks/nametest_fixed.tex against john:lean/paperM_john/checks/DECLS.tsv (396 declarations)
PASS (5 anchors)
```

Self-test command and output (bare name rejected without the option, expected exit 1):

```text
$ python3 checks/namecheck.py checks/nametest_extra.md
namecheck: checks/nametest_extra.md against john:lean/paperM_john/checks/DECLS.tsv (396 declarations)
NOTE L2 \decl{PaperM.afbg} \src{Noether.lean}{301}: off by one (declaration keyword is at PaperM/Noether.lean:300); accepted
| paper                     | expected                   | actual                                                                                |
|---------------------------|----------------------------|---------------------------------------------------------------------------------------|
| L3 \decl{cayleyBacharach} | a declaration in DECLS.tsv | bare name (exists as PaperM.cayleyBacharach; write the full name or use --allow-bare) |
FAIL (1 mismatches in 3 anchors)
```

Self-test command and output (`--allow-bare`, exit 0):

```text
$ python3 checks/namecheck.py --allow-bare checks/nametest_extra.md
namecheck: checks/nametest_extra.md against john:lean/paperM_john/checks/DECLS.tsv (396 declarations) [--allow-bare]
NOTE L2 \decl{PaperM.afbg} \src{Noether.lean}{301}: off by one (declaration keyword is at PaperM/Noether.lean:300); accepted
PASS (3 anchors)
```

New-table anchor projection command and output (exit 1 because the existing index omits six bridge-module
declarations):

```text
$ python3 checks/namecheck.py /var/folders/vk/9yb26ysj48v2_xxsbxy_377w0000gn/T/opencode/DECL_ANCHORS_v031_namecheck.md
namecheck: /var/folders/vk/9yb26ysj48v2_xxsbxy_377w0000gn/T/opencode/DECL_ANCHORS_v031_namecheck.md against john:lean/paperM_john/checks/DECLS.tsv (396 declarations)
| paper                                         | expected                   | actual       |
|-----------------------------------------------|----------------------------|--------------|
| L2 \decl{PaperM.intersectionMult_ne_top}      | a declaration in DECLS.tsv | unknown name |
| L12 \decl{PaperM.multAt_pos_iff}              | a declaration in DECLS.tsv | unknown name |
| L13 \decl{PaperM.multAt_eq_zero_iff}          | a declaration in DECLS.tsv | unknown name |
| L14 \decl{PaperM.multAt_le_intMult}           | a declaration in DECLS.tsv | unknown name |
| L17 \decl{PaperM.multP_mk_eq_multAt}          | a declaration in DECLS.tsv | unknown name |
| L19 \decl{PaperM.sum_intersectionMult_eq_mul} | a declaration in DECLS.tsv | unknown name |
FAIL (6 mismatches in 36 anchors)
```

DONE
