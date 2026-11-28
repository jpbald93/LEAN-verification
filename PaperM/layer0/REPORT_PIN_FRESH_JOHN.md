# Job D: Second-Machine Receipt on john

- Started: 2026-11-27
- Bundle: `/tmp/paperM_jack.bundle`
- Bundle size: `156810` bytes
- Bundle SHA-256: `6dd04167ea2f4285b2a6f6ac08955502aed89ea082d86bafa10471d1ce24e8c6`
- Commit: `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`
- Tracked-file count: `81`

## Results

- Cache and build wall-clock time: `86.67` seconds
- Build last line: `Build completed successfully (8718 jobs).`
- Gate exit status: `0`
- Gate last line: `PASS (65 declarations, standard axioms only)`
- Tamper exit status: `0`
- Tamper last line: `PASS (6/6 defects rejected)`
- Axioms exit status: `0`
- Axioms last line: `'PaperM.cayleyBacharach_cubic_full' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `FRESH_SHA256_john.txt` line count: `81`
- Hash verdict: comparison unavailable; the pinned commit does not contain `FRESH_SHA256.txt`.

## Deviations

1. The required committed checksum manifest is absent from commit `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`. The comparison error was:

   ```text
   cmp: FRESH_SHA256.txt: No such file or directory
   ```

   Therefore no differing manifest files or lines can be reported. `FRESH_SHA256_john.txt` was generated successfully with one SHA-256 record for each of the 81 paths returned by `git ls-files`.

2. Running the required `bash gate.sh` command changed tracked `.lean` files, contrary to the job's no-`.lean`-edit constraint. No manual `.lean` edit was made and these changes were not reverted because that would be another `.lean` edit. The exact diff is:

   ```diff
   diff --git a/checks/AxiomsGate.lean b/checks/AxiomsGate.lean
   index 397ba37..1ea6486 100644
   --- a/checks/AxiomsGate.lean
   +++ b/checks/AxiomsGate.lean
   @@ -4,12 +4,12 @@ import PaperM.Anchor
    import PaperM.Bridge
    import PaperM.CBFull
    import PaperM.CBGeneral
   -import PaperM.DefsBridge
    import PaperM.Defs
   +import PaperM.DefsBridge
    import PaperM.Graded
    import PaperM.Layer9Bridge
   -import PaperM.MultBridge
    import PaperM.Mult
   +import PaperM.MultBridge
    import PaperM.Noether
    import PaperM.Reduced
    #print axioms PaperM.intMult_chart_independent
   diff --git a/checks/AxiomsSweep.lean b/checks/AxiomsSweep.lean
   index bc7af3e..9280f68 100644
   --- a/checks/AxiomsSweep.lean
   +++ b/checks/AxiomsSweep.lean
   @@ -4,12 +4,12 @@ import PaperM.Anchor
    import PaperM.Bridge
    import PaperM.CBFull
    import PaperM.CBGeneral
   -import PaperM.DefsBridge
    import PaperM.Defs
   +import PaperM.DefsBridge
    import PaperM.Graded
    import PaperM.Layer9Bridge
   -import PaperM.MultBridge
    import PaperM.Mult
   +import PaperM.MultBridge
    import PaperM.Noether
    import PaperM.Reduced
    open Lean Elab Command in
   ```

3. The first gate-output wrapper used the reserved zsh variable `status`; the gate command completed, but recording its status failed with:

   ```text
   zsh:1: read-only variable: status
   ```

   The gate was rerun with a non-reserved variable and exited `0`, producing the gate line recorded above.

## Verdict

`PARTIAL`: build and all three validation commands passed, but the required committed checksum manifest is absent and the required gate command changed two tracked `.lean` files.
