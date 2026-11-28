# Layer 8B — cubic + general-position witnesses

File: `checks/SatisfiabilityB.lean` (130 lines, the only file added; library `PaperM/` unchanged,
`diff -rq PaperM ~/paperM_jack/PaperM` reports no differences).

## Witness data (all four declarations share it)

`K = ℂ`, `m = n = 3`,
- `F = X1^3 - X0^2*X1 = X1 (X1 - X0) (X1 + X0)`
- `G = X2^3 - X0^2*X2 = X2 (X2 - X0) (X2 + X0)`
- `P : Fin 9 → Fin 3 → ℂ`, the nine points `(1, α, β)`, `α, β ∈ {0, 1, -1}`, listed as `![…]`.

The discharged hypotheses are proved as theorems in the file:
- `hF`, `hG` (homogeneous of degree 3), `hF0`, `hG0` (nonzero: evaluate at `(1,2,0)` / `(1,0,2)`).
- `hFG : IsRelPrime F G`: `F` and `G` factor as products of lines `X1 - C α * X0`, `X2 - C β * X0`.
  Each pair is coprime by the library's `isRelPrime_lineThrough` at `v = (1, α, β)`, `i = 0`, `j = 1`, `k = 2`.
  The result follows from `IsRelPrime.mul_left` / `IsRelPrime.mul_right`.
- `hPv` (F and G vanish at every `P i`): `fin_cases` + `simp`/`norm_num`.
- `hPdist : DistinctProjPoints P`: every point is nonzero because its first coordinate is 1.
  If `P j = c • P i`, the first coordinate gives `c = 1`, and the second or third coordinate gives a contradiction.
- `hP : MeetInDistinctPoints F G 3 3 P`.
- `hind : ImposesIndependentConditions (fun i : {i // i ≠ 8} => P i.1) (3+3-3)`. This is proved
  for these concrete objects by applying `imposesIndependentConditions_off_one` to the data above.

## Results

| declaration | status | witness | obstruction |
|---|---|---|---|
| `cayleyBacharach_cubic_full` | CERTIFIED | data above. Two instantiations: `E = F` (`hEP` from `hPv`) and `E = F + G` | — |
| `imposesIndependentConditions_off_one` | CERTIFIED | data above, `j = 8`, `h3 : 3 ≤ 3+3` | — |
| `mem_span_of_cayleyBacharach_GP` | CERTIFIED | data above, `j = 8`, `h3`, `hP := hPv`, `hind` as above, `E = F + G` | — |
| `cayleyBacharach_GP` | CERTIFIED | same as `mem_span_of_cayleyBacharach_GP` | — |

Every instantiation has the form `example : True := by have h := <decl> (all args) ; trivial`, with
no conclusion type restated.

### Notes / caveats (for honest reading)
- The GP witnesses use `(m, n) = (3, 3)` with `d = m+n-3 = 3` rather than the `(3, 4)` grid in the
  brief. Here the target is `finrank (formsThrough Γ' 3) + 8 = C(5,2) = 10`, so `finrank = 2`
  (spanned by `F` and `G`). Nothing in the GP statements requires `m ≠ n`.
- `hind` is not checked independently, for example by computing a basis of cubics through the 8 points. It
  comes from a library theorem (`imposesIndependentConditions_off_one`). As a result, the GP certificate shows that
  the hypothesis set is inhabited by a closed, axiom-clean term. That term is only as trustworthy as
  the library itself, which is the object under audit anyway. An independent linear-algebra
  computation of `finrank = 2` was not done.
- The `E` used (`F`, `F + G`) lies in `span{F, G}` by construction. The goal here is to show the
  hypotheses are inhabited, not to give an interesting instance of the conclusion.

## Verification

```
cd ~/paperM_witB && ~/.elan/bin/lake env lean checks/SatisfiabilityB.lean ; echo $?
```
Output: empty. Exit code: **0**.

Forbidden-token scan (`sorry|admit|native_decide|axiom|set_option|#eval|run_cmd|macro|elab`) on
the file found no matches (grep rc = 1).

`#print axioms`, run from a scratch copy in `/tmp/opencode` so the deliverable has no `#print`: the four target declarations,
`SatB.hFG`, `SatB.hP`, `SatB.hind` and a named copy of the cubic instantiation each depend only on
`[propext, Classical.choice, Quot.sound]`.

sha256:
```
c0deb28a704c5dc38d95628132d4ccc23da83d1b784b102b8c4e4e7760f74dd4  checks/SatisfiabilityB.lean
```

Workspace: `~/paperM_witB` is a copy of `~/paperM_jack`. `.lake` was kept with its `packages` symlink.
The pre-existing git-dirty files (`REPORT_PIN_FRESH.md`, `STATUS_PINFRESH.md`, `AUDIT_BRIDGES.md`,
`BRIEF_AUDIT_BRIDGES.md`) are byte-identical to the source repo. They were inherited, not modified.
