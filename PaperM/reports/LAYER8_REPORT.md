# Layer 8 — satisfiability witnesses (Paper M)

**Result: 29 of 29 cited hypothesis-bearing declarations certified.** For each one, every hypothesis is
instantiated with concrete objects and the declaration is applied, so the hypothesis set is inhabited and
no cited theorem is vacuously true.

Run 2026-11-27 16:30–16:40Z, after the layer audit found that layer 8 had never run (the battery's
`--fast` skipped it: `REPORT_LAYERS_1_9.md:23,193`). Two parallel jobs on jack, model
`genspark-llm-proxy/claude-opus-5-5`, 120-minute boxes; then an independent recompile by me.

## Files

| file | contents | sha256 |
|---|---|---|
| `checks/Satisfiability.lean` | 21 declarations, 3 configurations (C1–C3) | `b928e510ee7caaa87544fdf8d446224e3552127b1b79dcc3c41bff3de13fa771` |
| `checks/SatisfiabilityB.lean` | cubic pair, GP trio, `cayleyBacharach_cubic_full` | `c0deb28a704c5dc38d95628132d4ccc23da83d1b784b102b8c4e4e7760f74dd4` |

Both are **additive check programs**: they import `PaperM` and do not modify it, and they are **not** in
the pinned commit `9ad60d4`. If the pin ever moves, commit them first; until then the paper describes them
as additive (§7 row, §9.5).

## Configurations (all over `ℂ`)

- **C1** — `F = X1`, `G = X2`, `H = X1` (`m = n = l = 1`); `NoetherConditions` discharged with `C = 1, k = 0`.
- **C2** — `F = X1`, `G = X2(X2 − X0)` (`m = 1`, `n = 2`), points `[1:0:0]`, `[1:0:1]`; coprimality from
  `isRelPrime_lineThrough` + `IsRelPrime.mul_right`; transversality `intMult = 1` from `meetInDistinct_spec`.
- **C3** — `F = X1³ − X0²X1`, `G = X2³ − X0²X2` (`m = n = 3`), the nine points `[1:α:β]`, `α, β ∈ {0,1,−1}`;
  every point has first coordinate 1, so distinctness reduces to `(α, β) ≠ (α', β')`.

| # | declaration | configuration |
|---|---|---|
| 1–8 | `intMult_chart_independent`, `intMult_mul_left`, `multP_mul_multP_le_intMult`, `bezout_number`, `cone_additivity`, `bezout_plane`, `bezout_plane_distinct`, `local_piece_eq_intMult` | `F = X1`, `G = X2`, `P = [1:0:0]` |
| 9–11 | `afbg`, `noether_afbg`, `mem_span_of_noether` | C1 |
| 12–14 | `afbg_reduced`, `afbg_reduced_statement`, `afbg_of_multBound` | C2, `H = X1` |
| 15 | `mem_of_vanishes_and_distinct` | C3, `H = G`, `s = 3` |
| 16–20 | `cayleyBacharach_GP`, `mem_span_of_cayleyBacharach_GP`, `cayleyBacharach_distinct`, `cayleyBacharach_statement_red`, `mem_span_of_vanishes_off_one` | C3, `E = F`, `j = 8`, `s = 3` |
| 21–22 | `exists_separator` / `not_isSeparator` | C2, `j = 0` / C3, `Y = X0`, `s = 1` |
| 23–24 | `imposesIndependentConditions_off_one` / `vanishingIdeal_eq_span` | C3, `j = 8` / C2, `d = 2` |
| 25–29 | `cayleyBacharach`, `mem_span_of_cayleyBacharach`, `cayleyBacharach_statement`, `cayleyBacharach_via_GP`, `cayleyBacharach_cubic_full` | C3, `E = F`, `j = 8` |

## Verification (independent, this box → jack)

Fresh copy of the pinned tree (`cp -a ~/paperM_jack ~/paperM_verifyL8`), both files added to `checks/`:

```text
diff -rq PaperM ~/paperM_jack/PaperM     → LIB_IDENTICAL
lake env lean checks/Satisfiability.lean  → exit 0 (no output)
lake env lean checks/SatisfiabilityB.lean → exit 0 (no output)
grep -cE 'sorry|admit|native_decide'      → 0 and 0
grep -c '^example'                        → 21 and 5
```

Axioms: the jobs ran `#print axioms` on the helper terms in scratch copies — only
`propext`, `Classical.choice`, `Quot.sound`. Tamper check: changing `j` from 8 to 7 in one example fails
to compile (exit 1), so a wrong witness is rejected.

## Honest caveats

1. **The GP independence witness is not independent.** `hind` for C3 is discharged through
   `imposesIndependentConditions_of_distinct`, a library theorem. It is a valid closed term, but it does not
   independently verify that the eight points impose independent conditions (no explicit dimension count).
   The other 28 witnesses are built from concrete polynomials only.
2. Witnesses show *inhabitation*, not that the hypotheses are mathematically necessary — that is layer 6's
   job and it is reported separately.
3. The cubic and C2 witnesses use degenerate-but-legitimate curves (products of lines); they are
   configurations, not generic ones.

Per-declaration job reports: `LAYER8A_REPORT.md`, `LAYER8B_REPORT.md`.
