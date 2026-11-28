# Paper M — review triage v0.1 (draft v0.1 → draft v0.2), 2026-11-27

Inputs: `REVIEW_gpt-6-astra.md` (Astra), `REVIEW_gemini-4-argon.md` (Argon), `REVIEW_claude-fable-5-2.md`
(Favle 5.2, see §3), and `PRIOR_ART_2026-11-27.md` (john, layer 12 search half). Reviews were run
independently on the same packet (draft v0.1, `lean/` = the ten local modules, `evidence/` = the
reports); none saw another's report.

Disposition codes: **APPLIED** (text changed in v0.2), **PARTIAL** (text corrected, underlying gap
recorded in §7/§9), **OPEN-CODE** (needs a Lean change or a new job), **REJECTED** (not accepted, with
reason), **CHECK** (still being verified).

## 1. Merged findings

| # | finding | reviewers | severity | disposition | where in v0.2 |
|---|---|---|---|---|---|
| T1 | Definition 2.1 gives the affine maximal ideal `ker(eval v)` instead of the homogeneous point ideal; the local-length definition then uses the wrong ring | Astra F1, Argon F18 | MAJOR | **APPLIED** | §2 Def 2.1 rewritten (`H ↦ H(tv) ∈ K[t]`, kernel is the homogeneous prime, forms: `H(v)=0`) |
| T2 | Introduction defines `mult_P(H)` as a *length of the local ring modulo (H)* — wrong for a single curve (infinite at smooth points) | Astra F2 | MAJOR | **APPLIED** | §1 item 1 now: largest `r` with `H ∈ p_v^r`, with the `H≠0` caveat |
| T3 | Lemma 3.2 mixes single-form and intersection facts; `mult_P(L)=1` stated for `L(P)≠0`; inequality written `mult(F)mult(G) ≥ I` | Astra F3, Argon F2/F3 | MAJOR | **PARTIAL** (2026-11-27 13:07Z: my first v0.2 rewrite still claimed additivity of single-curve multiplicity, which is **not** proved; corrected — (b) now states only the zero/positivity criteria and `multAt_le_intMult`, with product additivity and the line value recorded as open) | §3 Lemma 3.2 split into (a) intersection, (b) single-form, (c) the bridge; `L(P)=0`; inequality reversed to `≤`; `H≠0` on the single-form clauses |
| T4 | The `multAt`/`multP` bridge is missing, so (b) was not proved of the object the paper uses | Astra F4, Argon F2 | MAJOR | **APPLIED (code landed)** | jack's `MultBridge.lean` (361 lines, `multP_mk_eq_multAt`, any field) merged into the pin; §3.2(c) states it; gate 65 decls |
| T5 | "I(P;F,G) is finite iff F,G share no component through P" is not an exported theorem; only global coprimality ⇒ finite is proved | Astra F4, Argon F4 | MAJOR | **PARTIAL** | §1 item 1, §2 Def 2.2, Thm 3.3, §9 item 6: the two proved directions stated; the single iff not claimed |
| T6 | The §2 counterexample is described as a formalised lemma; it is not in the library, and "four common zeros" is wrong (three, with multiplicities 2,1,1) | Astra F5, Argon F1 | MAJOR | **PARTIAL** | §2 first remark: three points listed, "a computation, not a formalised theorem in this version"; §9 item 5. **OPEN-CODE**: formalise it or keep as prose |
| T7 | Definition 2.4 says `MeetInDistinctPoints` includes `I=1`; the Lean predicate does not (it is derived from Bézout) | Astra F6, Argon F5 | MAJOR | **APPLIED** | §2 Def 2.4 and §9 item 4 |
| T8 | Def 2.5 claims `s+3≤m+n` and `s≤m+n−3` are equivalent, and that a lemma records it; false in `ℕ` when `m+n<3` | Astra F7, Argon F17 | MAJOR | **APPLIED** | §2 Def 2.5 and §9 item 3 |
| T9 | Thm 4.1's sharpness clause omits `m,n ≥ 1` and `d+3=m+n` | Astra F8, Argon F6 | MAJOR | **APPLIED** | §4 Thm 4.1 |
| T10 | Thm 4.2 states a direct-sum decomposition of graded pieces at the sharp threshold; Lean proves the dimension identity plus the affine-slice splitting | Astra F9, Argon F7 | MAJOR | **APPLIED** | §4 Thm 4.2 restated as what is proved |
| T11 | Thm 4.3 "nonempty" false when a degree is 0; the `ℕ∞` form still assumes coprimality | Astra F10, Argon F6 | MAJOR | **APPLIED** | §4 Thm 4.3 |
| T12 | The claimed contrasts with Fulton (Bézout "from resultants", AF+BG "by induction on l") are false: Fulton §5.3 uses the graded count + avoiding line, §5.5 the local–global cancellation | Astra F11, Argon (references) | MAJOR | **APPLIED** | §4 route paragraph, §5 intro to Step B, §8 |
| T13 | The §5 proof description wrongly assumes a reduced intersection and describes cofactor assembly by components | Astra F12 | MAJOR | **APPLIED** | §5 Step A (colon ideal `J=(F,G):H`, `V(J)⊆{0}`, Nullstellensatz) and degree bookkeeping (`exists_homog_cofactors`, honest version) |
| T14 | Cor 6.2 says independence is automatic at `m=n=3`; the GP cubic theorem *assumes* it | Astra F13, Argon F9 | MAJOR | **APPLIED** | §6 Cor 6.2 (hypothesis retained) + new Cor 6.2b (`cayleyBacharach_cubic_hind`, nine distinct points, `[IsAlgClosed]`) |
| T15 | Theorems 6.3 and 6.4 are the same theorem with the same hypotheses; the paper sold 6.4 as stronger | Astra F15, Argon F16 | MAJOR | **APPLIED** | §6 Thm 6.4 restated as a second implementation; §8 (iii) |
| T16 | Lemma 6.4.1 omits `M₁≠0`, `G≠0`, homogeneity and coprimality; its proof says `M₂` divides `A,B` (it is `M₁`); edge cases `s+1<m`, `n=0` ignored | Astra F14, Argon F10 | MAJOR | **APPLIED** | §6 Lemma 6.4.1 restated with hypotheses and repaired proof text; cites `exists_homog_cofactors`, not Thm 5.1 |
| T17 | §7's numbers mix snapshots; the shipped `gate.sh` had 46 required names, the root imported 8 modules, `Layer9Bridge` absent | Astra F16, Argon F11 | MAJOR | **APPLIED (pin rebuilt)** | one tree: 12 modules + root, `Anchor` merged and imported, gate PASS 65, sweep 852; hashes in §7 |
| T18 | The paper claims a line-by-line source comparison and a blind re-formalisation as done; both reports say not run | Astra F17, Argon F11 | MAJOR | **APPLIED** | §7 last paragraph, §9 item 1; both layers now running (layer 13 blind on jack, layer 14 restatements on john) |
| T19 | The verification narrative over-reads the battery (contradiction probe ≠ consistency; ablation ≠ necessity; 40 theorems mutated none) | Astra F18 | MAJOR | **APPLIED** | §7 "what these layers mean", mutation and ablation rows |
| T20 | Novelty: AF+BG and the local–global architecture already formalised elsewhere; Mizar not searched | Astra F19, Argon (novelty) + **john's prior art** | MAJOR | **APPLIED** | §8 rewritten: `FormalCommons/plane-curves` #315 named, AF+BG priority disclaimed; Mizar limit stated |
| T21 | "Axiomatic characterisation" of intersection multiplicity overclaimed | Astra F20 | MAJOR | **APPLIED** | §8 (iv) reworded to the two bridges actually proved; §1 item 1 |
| T22 | Dangling refs: Thm 4.5/4.6, §3.2/3.3, §6.1/6.4, Cor 6.6; "ninth on the span" | Astra F22, Argon F13 | MINOR | **APPLIED** | whole paper renumbered; Cor 6.2b added |
| T23 | Co-factor "exact degrees" should be homogeneous-subspace membership | Astra F21 | MINOR | **APPLIED** | §5 Thm 5.1 (`A ∈ S_{l−m}`, zero allowed) |
| T24 | Fulton sections and the Cayley 1843 journal are wrong (Cayley: *Cambridge Math. J.* 3, 211–213) | Astra F24, Argon F12 | MAJOR | **APPLIED** | §1, §8, references 1 and 3; Noether pages added; EGH, Bacharach confirmed via Crossref |
| T25 | Prior-art repositories not in the reference list (Pksingh, jpbald93/tengoku, lean-eval submissions, now FormalCommons) | Argon (refs) | MINOR | **APPLIED** | references 7–10 |
| T26 | Tool-use paragraph asserts a hand check that sits uneasily with the errors | Astra F25 | NOTE | **APPLIED** | kept, but scoped: "checked against the development" + §7 states what is still running |
| T27 | Line/module totals inconsistent | Astra F23, Argon | MINOR | **APPLIED** | §7 pin: 5,903 module lines + 15 root; abstract updated |
| T28 | `Anchor.lean` docstring containing `sorry` fails the literal token scan | Astra F16 | MINOR | **APPLIED (code)** | docstring reworded on the pin; no declaration changed |

## 2. Where the two reviews disagreed

Nothing material. On the seven statement-level defects (T1, T3, T6, T7, T8, T14, T16) Astra and Argon
agree in substance and in location, which is why those rows were applied without further checking. The
one place where Astra went further is T12/T17: it read the 2008 edition of Fulton directly and found
that the AF+BG proof there is not an induction, which killed three sentences of the draft.

## 3. Favle 5.2 (claude-fable-5-2)

MAJOR REVISION; 24 findings, 11 of severity A. The first run (90-min box) went down the prior-art
repositories and never wrote a file — killed at 66 minutes and re-briefed narrow (statements and
numbers only, no web), which produced the report in 20 minutes. It agrees with Astra and Argon on
every statement defect and adds four that they missed, all applied to v0.2:

- **A10**: the abstract claimed the general-position Cayley–Bacharach follows from AF+BG; it does not —
  `CBGeneral.lean` imports no AF+BG and is a dimension count. Fixed.
- **A13**: the §5 sketch had Steps A and B in the wrong order relative to the code, and described the
  degree bookkeeping as taking components of `H` instead of components of the cofactors. Fixed.
- **C24**: the flatness sentence belonged to the chart-to-`S_p` map, not to the change of chart. Fixed.
- **A5**: "generated by the two independent linear forms" is a docstring, not a theorem. Now labelled
  as such.

Two of its rows are v0.1-only artefacts of the packet it saw (root module not importing `DefsBridge`,
gate with 46 names); both are resolved in the pin. Its finding B18 (no lemma relating `multAt` and
`multP`) was already closed by `MultBridge`; C23 (module count) by the pin. A standing-hypotheses
sentence at the head of §5/§6 (B12) is not a separate edit: every theorem now carries its own.

## 4. Code jobs this triage created or confirmed

- `MultBridge.lean` (jack): `multP = multAt` bridge, 11 new REQUIRED declarations — **done**, in the
  pin. The promised chain `multAt = I(P; L, H)` for a line **not** through `P` is false and jack
  reported it instead of forcing it; the true form (line through `P`, not tangent) is proved in one
  direction only (`multAt_le_intMult`) and is recorded as open in `REPORT_MULT_BRIDGE.md`.
- `Anchor.lean` merged into the build tree on jack + docstring de-`sorry`'d; gate PASS 65 / 852.
- Layer 13 (blind re-formalisation, jack) and layer 14 (restatement audit, john) dispatched.
