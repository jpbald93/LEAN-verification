# Paper M Pin and Fresh-Clone Report

## Initial Size Inspection

Command: `du -sh .lake checks tests PaperM *.log 2>/dev/null`

```text
363M .lake
1016K checks
16K tests
352K PaperM
192K run_defsbridge.log
228K run_layers_jack.log
36K run_m3b.log
216K run_m3c.log
56K run_m3.log
32K run_m4b.log
188K run_m4.log
172K run_m4r_jack.log
124K run_multbridge.log
4.0K run_pin_fresh.log
```

## Ignore Decisions

The required `.gitignore` entries were installed exactly. `.lake/` is 363 MB and is excluded as required. No other eligible single file or directory larger than 50 MB was found, so no additional exclusion was added. In particular, no `PaperM/*.lean`, `checks/*.lean`, `gate.sh`, `tests/`, or `REPORT_*.md` item was considered eligible for an extra exclusion.

## Pinned Tree

- Commit: `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`
- Tracked files (`git ls-files | wc -l`): 81
- Lean module count: 18
- Total tracked Lean line count: 6,106
- Bundle: `/tmp/paperM_jack.bundle`

## Fresh Clone Verification

- Clone: `/tmp/paperM_fresh`
- Mathlib cache retrieval: succeeded; exact final line: `Completed successfully in 5995 ms!`
- Build wall-clock time: 30.01 seconds
- Build exact final line: `Build completed successfully (8718 jobs).`
- Gate exact final line: `PASS (65 declarations, standard axioms only)`
- Tamper exact final line: `PASS (6/6 defects rejected)`
- Axioms command: exited successfully
- Axioms exact final line: `'PaperM.cayleyBacharach_cubic_full' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `FRESH_SHA256.txt` line count: 81
- Clean status immediately after build: yes; `git status --porcelain` produced no output
- Clean tracked status after all checks and restoration of generated evidence logs: yes; only the requested generated `FRESH_SHA256.txt` and subsequently completed report are uncommitted

## Deviations

The commands themselves completed without errors, so there is no verbatim error to report.

`bash tests/tamper.sh` rewrote ten tracked `checks/evidence/*_last.log` files. This made `git status --porcelain` nonempty after the checks even though the harness reported the real Lean tree untouched. To retain the newly generated evidence without changing the pinned tracked tree, those ten files were archived verbatim at `/tmp/paperM_fresh_tamper_evidence.tar`, then their committed versions were restored before the final tracked-status verification and checksum manifest generation. This restoration was an additional step not stated in the brief; no evidence was deleted.

The final report and `FRESH_SHA256.txt` are intentionally generated after the pinned commit and therefore are working-tree receipts rather than contents of commit `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`. The checksum for tracked `REPORT_PIN_FRESH.md` consequently covers the initial report embedded in the pinned commit, not this completed post-verification version.
