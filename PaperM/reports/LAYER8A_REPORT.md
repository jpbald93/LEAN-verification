# Layer 8 — satisfiability witnesses, Paper M

Tree: `~/paperM_witA` (copy of the pinned tree; `diff -rq ~/paperM_jack/PaperM PaperM` shows no differences;
`lake build --no-build` → "All targets up-to-date", exit 0). Library not edited; the only new files are
`checks/Satisfiability.lean` and this report.

## Configurations (all over `ℂ`)

* **C1** `F = X 1`, `G = X 2`, `H = X 1`, `m = n = l = 1`. `NoetherConditions` holds with `C = 1, k = 0`.
* **C2** `F = X 1`, `G = X 2 * (X 2 - X 0)` (`m = 1`, `n = 2`), `P = ([1:0:0], [1:0:1])`.
  Coprimality comes from `isRelPrime_lineThrough` plus `IsRelPrime.mul_right`. Transversality
  (`∀ Q ∈ isectSet, intMult Q F G = 1`) is `(meetInDistinct_spec …).1`.
* **C3** `F = X1³ − X0²X1`, `G = X2³ − X0²X2` (`m = n = 3`), all nine points `[1:α:β]` with
  `α, β ∈ {0, 1, −1}`. Coprimality: `F` and `G` factor into lines `X_k − c·X0`, the factor pairs are
  coprime by `isRelPrime_lineThrough` at `[1:a:b]`, and `IsRelPrime.mul_left/mul_right` combines them.
  Distinctness: first coordinate 1 forces `c = 1`; injectivity of `(α, β)` is checked by `decide`. Here `j = 8`.

The GP hypothesis `ImposesIndependentConditions (P restricted to i ≠ 8) (3+3−3)` for C3 is **derived**
from the library (`imposesIndependentConditions_of_distinct`), not assumed. So the GP statements are
inhabited with `(m, n) = (3, 3)`. The brief said only `(3, 4)` leaves room, but that is wrong for this case:
at `d = 3` we get `finrank = 10 − 8 = 2 = dim span{F, G}`, which is consistent.

## Table

| # | declaration | status | witness | compile evidence |
|---|---|---|---|---|
| 1–8 | (`w_easy.lean`: intMult_chart_independent, intMult_mul_left, multP_mul_multP_le_intMult, bezout_number, cone_additivity, bezout_plane, bezout_plane_distinct, local_piece_eq_intMult) | CERTIFIED (earlier) | `X1, X2, [1:0:0]` | `lake env lean checks/w_easy.lean` exit 0 (re-run here) |
| 9 | afbg | CERTIFIED | C1, `noether1` | Satisfiability.lean exit 0 |
| 10 | noether_afbg | CERTIFIED | C1, `noether1` | ″ |
| 11 | mem_span_of_noether | CERTIFIED | C1, `noether1` | ″ |
| 12 | afbg_reduced | CERTIFIED | C2, `H = X1`, `htr2` from `meetInDistinct_spec` | ″ |
| 13 | afbg_reduced_statement | CERTIFIED | C2, `H = X1`, `l = 1` | ″ |
| 14 | afbg_of_multBound | CERTIFIED | C2, `H = X1`; `I = 1 ≤ mult_P(X1)` via `intersectionMult_eq_one_iff_intMult_eq_one` + `multAt_pos_iff` | ″ |
| 15 | mem_of_vanishes_and_distinct | CERTIFIED | C3, `H = G`, `s = 3` | ″ |
| 16 | cayleyBacharach_GP | CERTIFIED | C3, `E = F`, `j = 8`, `hind3` derived | ″ |
| 17 | mem_span_of_cayleyBacharach_GP | CERTIFIED | C3, `E = F`, `j = 8`, `hind3` derived | ″ |
| 18 | cayleyBacharach_distinct | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 19 | cayleyBacharach_statement_red | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 20 | mem_span_of_vanishes_off_one | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 21 | exists_separator | CERTIFIED | C2, `j = 0` | ″ |
| 22 | not_isSeparator | CERTIFIED | C3, `Y = X0`, `s = 1`, `j = 8` | ″ |
| 23 | imposesIndependentConditions_off_one | CERTIFIED | C3, `j = 8` | ″ |
| 24 | vanishingIdeal_eq_span | CERTIFIED | C2, `d = 2` | ″ |
| 25 | cayleyBacharach | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 26 | mem_span_of_cayleyBacharach | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 27 | cayleyBacharach_statement | CERTIFIED | C3, `E = F`, `s = 3`, `j = 8` | ″ |
| 28 | cayleyBacharach_via_GP | CERTIFIED | C3, `E = F`, `j = 8` | ″ |
| 29 | cayleyBacharach_cubic_full | CERTIFIED | C3, `E = F` | ″ |

**Certified: 29 / 29** (8 earlier + 21 here). Nothing is NOT CERTIFIED.

## Evidence

```
$ cd ~/paperM_witA && ~/.elan/bin/lake env lean checks/Satisfiability.lean ; echo $?
0                      (no output, no warnings)
$ grep -cE 'sorry|admit|native_decide' checks/Satisfiability.lean
0
$ grep -cE 'axiom|set_option|#eval|run_cmd|macro|elab' checks/Satisfiability.lean
0
$ grep -c '^example' checks/Satisfiability.lean
21
$ sha256sum checks/Satisfiability.lean
b928e510ee7caaa87544fdf8d446224e3552127b1b79dcc3c41bff3de13fa771  checks/Satisfiability.lean
```

Extra checks (done in scratch files under `/tmp/opencode`, not in the deliverable):
* `#print axioms` on the helper lemmas (`hind3`, `htr2`, `multBound2`, `meet3`, `FG3_rel`) shows only
  `propext, Classical.choice, Quot.sound`.
* Tamper test: changing `j` from `8` to `7` in the `cayleyBacharach_GP` example makes compilation fail
  (exit 1, type mismatch on `hind3`). The checker really does reject a wrong witness.
