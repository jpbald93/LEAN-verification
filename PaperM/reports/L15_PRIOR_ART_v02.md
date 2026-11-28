# Layer 15 — independent prior-art audit of Paper M v0.2

Date: 2026-11-27. Host: john. Working directory: `john:lean/paperM_john`.
Status: complete. The header and planned query list were created at the start; results were appended during the audit.
Scope: read-only on all Lean sources and `PAPER.md`; external statements will be distinguished from locally compiled proofs. Earlier reports are leads, not independently verified evidence.

**Bottom line:** (a) **UNKNOWN** as a universal absence claim: no arbitrary-degree Cayley–Bacharach proof was found under the recorded queries; (b) **EXISTS-FULL** for the standalone cubic/nine-distinct-point statement, with the specific derivation from an arbitrary-degree theorem not found; (c) **EXISTS-FULL**, both AF+BG forms in ℙ²; (d) **EXISTS-FULL**, with the public plane-curve library and general-dimensional benchmark solutions distinguished below. `NOVEL` is not used as a synonym for “search returned no hit.”

## Planned queries (results appended below as run)

1. Local Mathlib: the requested `grep -rin "cayley\|bacharach\|noether" ... --include=*.lean | head -50`, `bezout`, and theorem-list YAML entries.
2. GitHub code: `cayley bacharach language:Lean`; repository search: `plane curves Lean`, `cayley-bacharach`, `noether af+bg`.
3. Primary sources: FormalCommons/plane-curves PRs #315 and #306 and their declarations; cubic Cayley–Bacharach; lean-eval and Pksingh1992/lean-bezout-multiplicity statements and proof-status evidence.
4. Lean Zulip: Cayley–Bacharach, AF+BG/Max Noether, Bézout.
5. AFP, Mizar MML, HOL Light, Rocq/Coq mathcomp, Metamath: one Cayley–Bacharach and one plane-curve AF+BG/Noether query per source.

Ledger convention: `L15_EVIDENCE.tsv` records executed discovery queries, failed attempts, primary-source lookups, and repeated searches. `hit(yes/no)` means relevant evidence for the target claim (including a statement-only benchmark or status metadata when explicitly labeled), not merely any textual match. Thus unrelated keyword matches and access refusals are `no`, with the distinction spelled out in the final columns. No `no` row alone is a universal absence claim. `Grep` entries denote the dedicated regex-search tool; network regex searches were performed in memory with Python, without writing source files. The scratch root used below is `/var/folders/vk/9yb26ysj48v2_xxsbxy_377w0000gn/T/opencode/pa/`; directory names replace repository slashes with underscores, except the separately named benchmark directories noted in tool paths.

## Initial inputs

Read `PAPER.md` (v0.2), `PRIOR_ART_2026-11-27.md`, and `REPORT_LAYER14.md`. `SCOUT.md` was requested at the project root but does not exist there; a bounded filename search will follow. Layer 14 discusses an earlier draft and is not evidence that its objections still apply to v0.2.

## Executed searches and primary-source evidence

### 1. Local Mathlib

Checkout: `leanprover-community/mathlib4` at `0df444a360eaa60ab8c11dca51a86af692955474` (`git rev-parse HEAD`). The literal requested grep commands failed under zsh because `--include=*.lean` was unquoted. Both were rerun with `--include='*.lean'`. Exact commands and failures are retained in the TSV.

The first 50 broad `cayley|bacharach|noether` results concern Noetherian spaces/modules, so that truncated query provides **no useful absence evidence**. A full-source focused query `(?i)cayley.?bacharach|max noether|AF\s*\+\s*BG` returned no hit. The untruncated `bezout` query found gcd identities and Bézout rings, not the intersection theorem; e.g. `leanprover-community/mathlib4 + Mathlib/RingTheory/PrincipalIdealDomain.lean : IsBezout` is an unrelated declaration. YAML search and contextual inspection are recorded separately below.

Read YAML context: `docs/100.yaml` entry 60 points to `Nat.gcd_eq_gcd_ab`, the **gcd identity**, despite its “Bezout’s Theorem” title. In `docs/1000.yaml`, `Q1434805` (Max Noether), `Q1542114` (Bézout), `Q3526969` (AF+BG), and `Q4455043` (Cayley–Bacharach) have **no `decl` field**. These are catalogue blanks, not proofs of absence from Mathlib. The user’s `Mathlib/docs/...` paths resolve here to `.lake/packages/mathlib/docs/...`, alongside the `Mathlib/` source directory.

### 2. GitHub discovery and access limits

`gh api -X GET search/code -f q='cayley bacharach language:Lean'` failed because `gh` is not installed. The unauthenticated REST equivalent returned **401 Requires authentication**. This is an unavailable search, not a no-hit result.

Repository queries (all `per_page=100`, complete responses):

| exact `q` | result |
|---|---|
| `plane curves Lean` | 4 repositories: FormalCommons/plane-curves, FormalCommons/plane-curves-atlas (blueprint), carlok/sharp-symmetry-bounds-lean (real symmetry bounds), teresanricet/improved-engine (irrelevant) |
| `cayley-bacharach` | 2: jpbald93/cayley-bacharach (Lean, inspected below), RohanNair17/cayley-bacharach (Python) |
| `noether af+bg` | no hit, `total_count=0` |

### 3. FormalCommons/plane-curves — AF+BG and Bézout

**Important correction to v0.2 §8, lines 417–418: the AF+BG theorem is for the projective plane, not arbitrary projective n-space.** The definition of Noether's condition and some preliminary lemmas are n-dimensional; the actual converse and degree-form theorem reset the polynomial variables to `Fin 3`.

Live GitHub PR metadata independently confirms:

| PR | merged at (UTC) | merge commit |
|---|---|---|
| #315, AF+BG | 2026-11-19T06:32:35Z | `eca8c2d67264c79ef77e38f6625e033d7fb6d7f6` |
| #306, Bézout | 2026-11-19T05:14:39Z | `8330a4082b7b6c1da68df0240d9669cf0fb5b76a` |

Statements read in the existing scratch checkout; merge-version inspection and checkout provenance follow. No local Lean compilation has been run in this audit. PR descriptions report `lake build --wfail` and standard-axiom checks; these are **author-reported checks**, not checks run here.

#### Exact AF+BG statement

`FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/Noether/Basic.lean : PlaneCurves.Projective.mem_span_pair_iff_forall_noetherConditionsAt` (lines 154, 172–175):

* `[Field k] [IsAlgClosed k]`; `F G H : MvPolynomial (Fin 3) k`; `m e r : ℕ`.
* Hypotheses: `F.IsHomogeneous m`, `G.IsHomogeneous e`, `H.IsHomogeneous r`, `IsRelPrime F G`.
* Conclusion: `H ∈ Ideal.span {F,G} ↔ ∀ P : ℙ k (Fin 3 → k), eval P.rep F = 0 → eval P.rep G = 0 → NoetherConditionsAt P F G H`.
* No separate nonzero or positive-degree hypotheses; constants are allowed. Homogeneity is not an assertion of nonzero exact total degree.
* `.../Noether/Basic.lean : PlaneCurves.Projective.NoetherConditionsAt` (lines 76–87) is defined in arbitrary dimension as `localEquation P H ∈ localIdeal P (Ideal.span {F,G})`. For homogeneous F,G, `noetherConditionsAt_iff` identifies this with membership in the ideal generated by their local equations. It is **local ideal membership**, not mere vanishing at the point.

`FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/Noether/Basic.lean : PlaneCurves.Projective.exists_isHomogeneous_mul_add_mul_eq_iff_forall_noetherConditionsAt` (lines 204–210) has exactly the same field, dimension, and homogeneity/coprimality hypotheses, and conclusion:

```lean
(∃ A B : MvPolynomial (Fin 3) k,
  A.IsHomogeneous (r - m) ∧ B.IsHomogeneous (r - e) ∧
  (r < m → A = 0) ∧ (r < e → B = 0) ∧ A * F + B * G = H) ↔
  ∀ P : ℙ k (Fin 3 → k), eval P.rep F = 0 → eval P.rep G = 0 →
    NoetherConditionsAt P F G H
```

Thus **both** ideal-membership and degree forms exist, with natural-subtraction edge cases handled explicitly, in **ℙ²**.

Read the raw `Noether/Basic.lean` at the **merge commit** `eca8c2d...` as well: both main declarations already have the statements above. Thus these were not inferred retroactively from later work. The later `noetherConditionsAt_spec` bundle also includes intersection cycles and Problem 5.30; the merge-version bundle only packaged the automatic local condition and the two AF+BG equivalences. Those later additions should not be attributed wholesale to #315.

#### Exact Bézout statement

`FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/Bezout/Basic.lean : PlaneCurves.Projective.finsum_intersectionNumber_eq_mul` (lines 58, 104, 142–143): `[Field k] [IsAlgClosed k]`, `F G : MvPolynomial (Fin 3) k`, `m n : ℕ`, `F.IsHomogeneous m`, `G.IsHomogeneous n`, `IsRelPrime F G` imply `∑ᶠ P, intersectionNumber P F G = ↑(m * n)` in `ℕ∞`. No positivity or separate nonzero hypotheses. `finite_support_intersectionNumber` proves finite support; `sum_intersectionNumber_eq_mul` is the finite-set version. Scope: two plane curves, arbitrary degrees including constants, no common component. This is not an arbitrary-dimensional n-hypersurface theorem.

Read the same theorem at merge commit `8330a408...`: identical hypotheses/conclusion. The multiplicity is explicitly:

* `FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/IntersectionNumber/Basic.lean : PlaneCurves.Projective.intersectionNumber` (67–68): `Module.length (localRing P) (localRing P ⧸ localIdeal P (Ideal.span {F,G}))`.
* `FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/ProjectiveSpace/FunctionField.lean : PlaneCurves.ProjectiveSpace.localRing` (136–137): `HomogeneousLocalization.AtPrime ... (pointIdeal P).toIdeal`, the **degree-zero projective local ring** (fractions of equal-degree forms). This is distinct from the full three-variable localization used in Paper M's definition.
* `.../Projective/IntersectionNumber/Basic.lean : PlaneCurves.Projective.intersectionNumber_eq_affine` identifies it with the affine chart multiplicity for homogeneous F,G.

#### Cubic and residual-intersection results in this library

`FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Cubic/Residual.lean : PlaneCurves.Projective.eq_of_intersectionCycle_eq_add_single` (94–98) assumes an algebraically closed field; homogeneous cubics F,G,H; F irreducible; `¬ F ∣ G`, `¬ F ∣ H`; a cycle D supported on simple points of F; P simple on F; and
`intersectionCycle G F = D + single P 1`, `intersectionCycle H F = D + single Q 1`.
It concludes `Q = P`. D has degree eight by Bézout; the points need not all be distinct. This is a **restricted cubic Cayley–Bacharach/residual-point result**, proved using AF+BG, not the arbitrary-degree theorem. Correct path: `PlaneCurve/Cubic/Residual.lean`, **without** a `Projective/` component before `Cubic`.

`FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/Noether/Conditions.lean : PlaneCurves.Projective.exists_isHomogeneous_intersectionCycle_eq_sub_of_card_eq_mul` (307–313) is arbitrary-degree **residual intersection**: homogeneous F,G,H of degrees d,e,r, `0<d`, F prime to H, a finite set s exactly equal to `V(F)∩V(G)`, `s.card=d*e`, and H vanishing at **all** points of s imply `e≤r` and a nonzero homogeneous B of degree `r-e`, prime to F, with `B•F=H•F-G•F`. It does not conclude vanishing at an omitted point, so it is not a full hit for (a).

Full `*.lean` name/comment search `(?i)cayley|bacharach` returned no hit in this checkout, **despite** the cubic theorem just identified. This demonstrates why keyword no-hits alone are weak evidence.

#### Provenance / proof status

The reused scratch checkout is clean (`git status --short` empty) at `6294d7c8c43cced56ae4f4f1fef686480d52588f`; live `commits/main` returned that same SHA. Live check-runs show `build: success` and `cache: success` (build job `https://github.com/FormalCommons/plane-curves/actions/runs/44757290961/job/136360265261`). A source scan for `(?i)\bsorry\b|\badmit\b|^\s*axiom\s` in `PlaneCurves/**/*.lean` returned one **docstring** line in `Cubic/Weierstrass.lean` (“axiom is proved again”), no placeholder/axiom declaration hit. This is a lexical scan, not a transitive axiom audit. **Statements and proof scripts read; no build or axiom-print run here.**

### 4. jpbald93/cayley-bacharach — full standalone cubic hit

Clean checkout and live `commits/master` agree on `d9c674c68c0a1b475a284f9bd33ec5f7e6d52689`, committed 2026-10-22T22:07:10Z. This is stronger counter-evidence to (b) than the general-position theorem alone.

| repo + file : declared name | statement read / scope |
|---|---|
| `jpbald93/cayley-bacharach + CayleyBacharach/L15Classical.lean : CayleyBacharach.Classical.l15_cb` (448–455) | Any field k; nonzero homogeneous cubics F₁,F₂ (`IsCubic`); `IsRelPrime F₁ F₂`; injective `P : Fin 9 → ℙ k (Fin 3 → k)` of common zeros; homogeneous cubic F (zero allowed) vanishing at every Pᵢ except i=8 ⇒ F(P₈)=0. **No extra general-position hypothesis.** |
| same file : `CayleyBacharach.Classical.cov_CB1_a` (459–461) | Proves `classical_CB1_a`, the above statement with F also nonzero. The `def ... : Prop` alone is not the proof; this `cov_` theorem is. |
| same file : `CayleyBacharach.Classical.cov_CB1_a_linear` (463–487) | Proves `classical_CB1_a_linear`: under the same nonzero cubic, coprimality, nine-distinct-point hypotheses, `∃ a b : k, F = C a * F₁ + C b * F₂`. Thus scalar-span membership also already exists. |
| `jpbald93/cayley-bacharach + CayleyBacharach/Classical.lean : PlaneCubic.cayley_bacharach_classical` (242–255) | Infinite field; pairwise nonproportional nine points; linearly independent cubics whose common zeros are **exactly** these nine (`ExactlyMeetIn`) ⇒ any cubic through the first eight passes through the ninth. |
| `jpbald93/cayley-bacharach + CayleyBacharach/FiniteField.lean : PlaneCubic.cayley_bacharach_any` (103–114) | Any field, nine pairwise nonproportional common zeros, linearly independent cubics; no five of the first eight collinear and no nonzero conic through all eight ⇒ ninth-point vanishing. |
| same file : `PlaneCubic.cayley_bacharach_of_no_common_factor_any` (117–127) | Any field; replaces the general-position conditions with no common line/conic factor. |
| `jpbald93/cayley-bacharach + CayleyBacharach/Theorem.lean : PlaneCubic.mem_span_of_eight`, `PlaneCubic.cayley_bacharach` | General-position scalar-span / vanishing forms with `[AtLeastThree K]`. |

Read the definitions: `IsCubic F = F.IsHomogeneous 3 ∧ F≠0`, `Vanishes F P = MvPolynomial.eval P.rep F = 0`. The library also uses coefficient-vector cubics `Fin 10 → K`; the `L14`/`L15Classical` results bridge to Mathlib homogeneous polynomials. Its `classical_CB4_*` names are local labels for other cubic-library applications, not evidence of EGH's arbitrary-degree CB4.

**Derivation distinction:** this is a standalone cubic development; `l15_cb` calls the cubic no-common-factor result. No derivation from a theorem quantified over arbitrary m,n was found. Under the user's rule that standalone nine-point proofs count, (b) is **EXISTS-FULL**. The narrower claim “our cubic theorem is obtained as a corollary of our arbitrary-degree theorem” describes the proof organization; it does not make the cubic mathematical statement new. The draft's §8 characterization as requiring a general-position hypothesis understates the existing `l15_cb` and `cov_CB1_a_linear` results.

Proof-status evidence: statements and proofs above read; focused `sorry/admit/axiom` scan of `CayleyBacharach/**/*.lean` returned no hit. README reports gate success for 168 declarations and standard axioms. GitHub `competemath/tengoku` #979 independently describes a translated intake of 370 theorems in 23 modules with statement/axiom checks; it is a **repackaging**, not an additional independent cubic proof. These checks were not rerun here.

### 5. leanprover/lean-eval and submitted solutions — general-dimensional Bézout

Clean local benchmark checkout: `f03b744959aac50ab1dd8ee2d4dd4397df5d4e6f` (2026-11-26). Read:

`leanprover/lean-eval + generated/bezout_projective_multiplicity/Challenge.lean : bezout_multiplicity`:

```lean
theorem bezout_multiplicity [IsAlgClosed K] {n : ℕ}
    (f : Fin n → MvPolynomial (Fin (n + 1)) K)
    (d : Fin n → ℕ) (_hd : ∀ k, (f k).IsHomogeneous (d k))
    (_hdeg : ∀ k, (f k).totalDegree = d k)
    (_hd_pos : ∀ k, 1 ≤ d k)
    (_hfin : (⋂ k, vanishingSet (f k)).Finite) :
    ∑ᶠ p ∈ (⋂ k, vanishingSet (f k)), intersectionMultiplicity f p
      = (∏ k, d k : ℕ∞) := by
  sorry
```

`[Field K]` is inherited. **The challenge itself is a statement with a hole, not a completed proof.** Completed-proof evidence comes from submissions below.

`leanprover/lean-eval + generated/bezout_projective_multiplicity/ChallengeDeps.lean : LeanEval.AlgebraicGeometry.intersectionMultiplicity` (86–94) chooses a nonzero coordinate i of p, normalizes its representative to qᵢ=1, localizes `K[X₀,…,Xₙ]` at the evaluation maximal ideal of q, and takes **`Module.length K`** of the quotient by `(f₁,…,fₙ,Xᵢ−1)`. This is a cone-slice / vector-space-length definition, not FormalCommons' degree-zero-local-ring length definition.

Scope: **n hypersurfaces in ℙⁿ**, positive exact degrees, algebraically closed field, finite common projective zero set. Includes n=2 plane curves; constants excluded by degree positivity. No common-component/coprimality hypothesis is separately stated: finite intersection is assumed. The manifest `manifests/problems/bezout_projective_multiplicity.toml` has `status="archived"`, effective 2026-08-20, reason `policy`. Archived status does not negate the accepted earlier solutions.

#### Every accepted submission found by the recorded issue query

Query `bezout_projective_multiplicity repo:leanprover/lean-eval-submissions` returned seven issues. Read all seven comment endpoints; the following bot results were observed directly:

| solution repository / pinned commit | issue + result comment (UTC) | path / declaration and evidence |
|---|---|---|
| `LorenzoLuccioli/lean-eval-private` @ `17eb4d6975a999fe80dea8e550fb01228ed87868` (Aristotle/Harmonic) | #468, [4803451673](https://github.com/leanprover/lean-eval-submissions/issues/468#issuecomment-4803451673), 2026-06-25T19:29:45Z: **pass** | Exact solution file/name unavailable; target is benchmark `generated/bezout_projective_multiplicity/Challenge.lean : bezout_multiplicity`. Read bot acceptance, not proof source. |
| `GanjinZero/bezout_projective_multiplicity` (Seed Prover/ByteDance) | #508, [4845164613](https://github.com/leanprover/lean-eval-submissions/issues/508#issuecomment-4845164613), 2026-06-30T15:22:07Z: **pass** | Same target; exact solution file/name unavailable. |
| `humanfia/lean-eval` @ `c8f70aae07b59f4d605e5683f69ab1d833ba3b2d` (Humanifa + GPT 5.6 sol) | #889, [5103736563](https://github.com/leanprover/lean-eval-submissions/issues/889#issuecomment-5103736563), 2026-07-28T11:48:01Z: **pass**; #891, [5106096741](https://github.com/leanprover/lean-eval-submissions/issues/891#issuecomment-5106096741), 15:22:44Z: **pass** | **One source revision**, not two independent formalisations; #891 is a model-name correction. Same benchmark target; exact proof file unavailable. |
| `AxiomMath/lean-eval-submissions-final` @ `5e9c44d573477700ec20c7ee47c1d938139dde64` | #1478, [5460511683](https://github.com/leanprover/lean-eval-submissions/issues/1478#issuecomment-5460511683), 2026-08-29T05:13:21Z: **pass** | Same target; private publication status in issue; proof source not read. |
| `lukerj00/tau-lean-eval-submission` @ `1800b17662406d06d965a508f280b86613ec316c` | #1680, [5552281895](https://github.com/leanprover/lean-eval-submissions/issues/1680#issuecomment-5552281895), 2026-09-05T13:54:38Z: **pass** | Same target; private publication status in issue; proof source not read. |
| `savarin/lean-eval-speedrun` @ `ab459a1ea7a89ec6db93da77d522ea384a45d0aa` | #1080, [5312237467](https://github.com/leanprover/lean-eval-submissions/issues/1080#issuecomment-5312237467), 2026-08-17T05:31:43Z: **fail** | **Not counted as a successful Bézout formalisation.** |

Fresh unauthenticated repository API requests returned 404 for all five accepted solution repositories. That does not establish deletion rather than privacy. Their exact `repo + file : declared name` cannot be supplied honestly; the accessible benchmark target above and bot comment are the evidence, explicitly marked as such. These are five distinct submitted solution sources, **not five independently inspected proof architectures**. Independence/copying relationships among inaccessible proofs cannot be certified.

A separate name search in `generated/**/*.lean` for `(?i)cayley.?bacharach|bacharach|AF\s*\+\s*BG|max.?noether` returned no hit.

### 6. Pksingh1992/lean-bezout-multiplicity — public benchmark solution

Clean checkout `1babfc4b4d91cd4536896591d24a0a1587070395`, 2026-09-19T15:03:54Z; live default branch is **master**, with the same SHA. A preliminary `commits/main` request returned 422 and was corrected by reading repository metadata.

* `Pksingh1992/lean-bezout-multiplicity + Solution.lean : bezout_multiplicity` (10–18) has exactly the benchmark statement above and calls `Submission.bezout_multiplicity`.
* `... + Submission.lean : Submission.bezout_multiplicity` (42–50) calls the assembled proof.
* `... + Submission/Interface.lean : Submission.bezout_multiplicity'` (46–85) proves it using a good linear form, regular sequence/Hilbert series, dehomogenization, and Artinian affine-slice splitting.

Scope: n positive-degree homogeneous hypersurfaces in ℙⁿ, exact total degrees, finite common projective zero set, algebraically closed K; same cone-slice multiplicity. This contains the plane case, but not FormalCommons' degree-zero constants extension. It is **a public solution of lean-eval's same specification**, not a separate benchmark theorem or a third unrelated statement. It is a separate public development from the FormalCommons library; no provenance audit was performed to exclude shared material with inaccessible benchmark submissions.

Read `BEZOUT_AND_COMPARATOR.md`: it reports “Lean default kernel accepts the solution / Your solution is okay!”, with permitted axioms `{propext, Quot.sound, Classical.choice}`, plus wrong-statement and forbidden-axiom rejection experiments. This is an **author-reported comparator run**. The active `Submission/**/*.lean` scan found no `sorry`, `admit`, or line-leading `axiom` match. The discovery query also found challenge holes and `notes/old-skeleton` files, which are not the active proof. **Statements and main assembly proof read; not compiled or comparator-run here.**

### 7. Lean Zulip

Endpoint: `https://leanprover.zulipchat.com/json/messages`. Each query used `anchor=newest`, `num_before=100`, `num_after=0`, and JSON narrow `[{"operator":"channels","operand":"web-public"},{"operator":"search","operand":Q}]` (URL encoded). Q and results:

| exact Q | result |
|---|---|
| `Cayley-Bacharach` | 2 messages, `found_oldest=true`: #309906858 (“thoughts on elliptic curves”) proposes using CB and needing Bézout; #630757097 (“Desargues's theorem”) suggests CB as an approach and says the author does not know Mathlib's status. **No declaration/proof hit.** |
| `AF+BG` | 0 messages, `found_oldest=true`; no hit. |
| `Max Noether` | 5 messages, `found_oldest=true`: historical discussion, Jacobson–Noether/central simple algebras, Brill–Noether graphs, invariant-ring finiteness. No plane-curve AF+BG proof hit. Search tokenization is broader than the exact phrase. |
| `Bezout` | 100 messages, `found_oldest=false`: mostly gcd/ring discussion, plus curve-theorem aspirations and elliptic-curve proof discussion. #642394193 gives an AI-generated pointer to `SchemeAndStackFoundations 5.12 : bezout_inequality`; it supplies no verified multiplicity-equality theorem. Follow-up issue query `bezout_inequality repo:TauCetiProject/TauCeti` returned 0. Treat this as an unresolved **inequality** lead, not another full multiplicity formalisation. |

The CB, Max Noether, and Bezout queries were each rerun once to extract readable snippets from the large response; repeated executions are logged separately. Public channels only; the 100-message Bézout window is incomplete.

### 8. AFP / Isabelle

Fetched `https://isa-afp.org/` live (478,207 decoded characters in the search fetch), and ran two case-insensitive regex queries over the entire fetched **index HTML**:

* `cayley.?bacharach|bacharach` → **no hit**.
* `AF\s*\+\s*BG|max.?noether|noether.{0,100}(curve|fundamental)|(curve|fundamental).{0,100}noether` → **no hit**.

This covers entry-title/slug/index text, not Isabelle theorem bodies. No statement read or Isabelle build run. It does not rule out an unnamed theorem inside a differently titled AFP entry.

### 9. Mizar MML

Fetched both `https://mizar.uwb.edu.pl/version/current/html/` (directory index; 178,666 decoded characters) and `https://mizar.uwb.edu.pl/version/current/html/articles.php` (article-title listing; 68,014 characters). Ran **each** of the two exact AFP regex queries above on **each** response: all four returned **no hit**. The directory listing alone exposes filenames rather than theorem text; the article listing adds titles but still not declarations. No Mizar theorem statement read or verifier run.

This is a bounded MML search performed in layer 15; v0.2 §8's “Mizar MML was not searched” no longer describes this audit. Neither this index search nor the earlier report's index search justifies blanket absence in Mizar.

### 10. HOL Light

Clean existing `jrh13/hol-light` checkout `1cd947168aa4164279ad6df366f02501686c557d` (2026-11-26). Ran each of the two exact AFP regexes above, case-insensitively, on `*.{ml,hl}` source files: **no hit** for each. No named curve theorem found by these strings; no HOL Light proof replay. Other HOL libraries and differently named statements remain outside this result.

### 11. Rocq/Coq Mathematical Components

Clean `math-comp/math-comp` checkout `b0a4d18183f8f828628b8eafe51a6cf5be7ba024` (2026-11-27): ran the two exact regexes separately over `*.v`; **no hit** each. Also ran their combined alternation over `*.v` in:

* `math-comp/multinomials` @ `1e07f145b443e761480e94c375877c71dc0672d9`;
* `math-comp/real-closed` @ `ab3cf9e341ed98b37f4afb1300df8df5da917158`;
* `coq-community/coqeal` @ `b08a6cd44d73191a2fc58449e50d2c897b7f7146`.

All returned **no hit**. These are source-string searches, not coverage of all Rocq/Coq projects or proofs under unnamed/general commutative-algebra results. No Coq/Rocq compilation run.

### 12. Metamath

Live `metamath/set.mm` `commits/master` returned `f6dc365cea78ab57fd9442b50dc8e42095e2f298`. Fetched the pinned raw **entire `set.mm`** (42,873,124 decoded characters) and ran the same two regexes separately, case-insensitively: **no hit** each. This searches comments and labels in the ZFC database, not all Metamath databases. No relevant statement or proof label found; no verifier run.

### 13. Additional GitHub leads and rejected false positives

Repository query `bezout language:Lean` returned 6 repositories: the public Pksingh solution, four Bézout identity/domain projects (`coquand/bezout-constructive`, `ComputerScienceLover123/Math157-bezout`, `Zelaron/bezout-counterexample-lean`, `ShubhamSharma2311/lean-bezout-identity`), and `mohamedghali3312-a11y/algebraic-quotient-duality` (principal-ring quotient duality). Only Pksingh was a multiplicity-theorem candidate from this metadata.

Issue/PR query `cayley-bacharach` returned 36 records; `repo:FormalCommons/plane-curves bacharach` returned 0. Several title/description matches warranted primary inspection:

| repo + file : declared name (or exact no-hit query) | assessment |
|---|---|
| `isogeny-labs/cryptanalysis + research/xedni_cb_and_nodal_bezout_20261119/formal/NodalBezoutAndCayleyBacharach.lean : NodalBezoutAndCayleyBacharach.cb_second_relation_iff_nonzero_eight_point_projection` (PR #1849, source `0f9658b...`) | Read full added-file patch. The theorem concerns an integer vector on `Fin 9`, subtraction of a specified scalar vector, and nonzero first-eight coordinates. Other results are arithmetic degree/genus counts. **Not** a proof of CB or Bézout with geometric multiplicities. |
| `isogeny-labs/cryptanalysis + experiments/xedni-phase2-20261119/formal/Phase2Obstructions.lean : XedniPhase2Obstructions.cayley_bacharach_hyperplane_scalar_tautology` (PR #1846, source `618928d...`) | Read full added-file patch. Defines k₉ as minus a sum of eight integers and proves the resulting scalar sum is zero. **Not** the nine-point geometric theorem; CB terminology in comments is insufficient. |
| `isogeny-labs/cryptanalysis` #1810 | Read issue body: modular-kernel/specialization bridges and a proposed CB “Phase 2”; no CB theorem established by the body. |
| `rjwalters/lean-genius + proofs/Proofs/PascalsHexagon.lean : declared CB name not verified` (PR #287) | Read PR body: explicitly says the “core geometric fact (Cayley-Bacharach theorem) is axiomatized.” Not accepted as a proof; current source not inspected. |
| `google-deepmind/formal-conjectures` #5437 | Read issue body: proposal for the Eisenbud–Green–Harris lex-plus-powers **conjecture**; the CB article is a reference, not a proof of arbitrary-degree CB. |
| `competemath/tengoku` #979 | Read intake description; translated/repackaged cubic library, counted under §4 rather than as an independent theorem. |

Other issue hits include visualization pages, bibliographic discussion, roadmap proposals, and Pascal-related work. Their title/metadata were screened, but their full source trees were not searched. No arbitrary-degree CB proof was identified in the inspected statements; this does not certify the remaining repositories' contents.

## Verdict table

`EXISTS-FULL` means an inspected statement covers the requested mathematical theorem in its usual scope, with completed-proof evidence at the level specified. It does **not** mean compiled in this audit. `EXISTS-PARTIAL` means a genuine restricted/nearby theorem only. `UNKNOWN` is used when an absolute absence or derivation-priority claim is not decidable from the searches. `NOVEL` would require a more defensible priority conclusion than these queries supply.

| claim | verdict (NOVEL / EXISTS-FULL / EXISTS-PARTIAL / UNKNOWN) | strongest counter-evidence | search limits |
|---|---|---|---|
| (a) Arbitrary-degree m,n plane-curve Cayley–Bacharach has not been formalised in any proof assistant | **UNKNOWN** — no full arbitrary-degree hit under the listed searches; plausible scoped novelty claim only | `jpbald93/cayley-bacharach + CayleyBacharach/L15Classical.lean : CayleyBacharach.Classical.l15_cb` is full cubic prior art; `FormalCommons/plane-curves + .../Noether/Conditions.lean : PlaneCurves.Projective.exists_isHomogeneous_intersectionCycle_eq_sub_of_card_eq_mul` is arbitrary-degree residual intersection with **all-point** vanishing, not omitted-point CB | Global code search blocked; AFP/Mizar index-only; selected source repositories; private/unindexed and differently named proofs not excluded. Do not write universal absence. |
| (b) Cubic/nine-point case is not formalised, considering standalone statements as hits | **EXISTS-FULL** for the statement; **UNKNOWN** for priority of the particular “corollary of arbitrary-degree CB” derivation | `jpbald93/cayley-bacharach + CayleyBacharach/L15Classical.lean : CayleyBacharach.Classical.l15_cb`, `cov_CB1_a_linear` — any field, coprime nonzero cubics, nine distinct common zeros, vanishing and scalar-span conclusions. FormalCommons' `.../Cubic/Residual.lean : PlaneCurves.Projective.eq_of_intersectionCycle_eq_add_single` is an additional **EXISTS-PARTIAL** irreducible/simple-point cycle version | Standalone cubic proof, not found as specialization of an arbitrary-degree CB theorem. Source and proof bodies read, not compiled. |
| (c) AF+BG already exists in FormalCommons #315, merged 2026-11-19 | **EXISTS-FULL** | `FormalCommons/plane-curves + PlaneCurves/AlgebraicGeometry/PlaneCurve/Projective/Noether/Basic.lean : PlaneCurves.Projective.mem_span_pair_iff_forall_noetherConditionsAt`, `exists_isHomogeneous_mul_add_mul_eq_iff_forall_noetherConditionsAt`; both read at merge commit; exact timestamp 06:32:35Z | **ℙ²**, not ℙⁿ; local-condition definition is general-dimensional. Algebraically closed field, homogeneous F,G,H, `IsRelPrime F G`, local ideal membership at common zeros. CI read; no local compilation. |
| (d) Bézout with multiplicities already exists | **EXISTS-FULL** | `FormalCommons/plane-curves + .../Projective/Bezout/Basic.lean : PlaneCurves.Projective.finsum_intersectionNumber_eq_mul` (plane, constants allowed); `Pksingh1992/lean-bezout-multiplicity + Solution.lean : bezout_multiplicity` (n hypersurfaces in ℙⁿ, positive degrees, finite zero set); lean-eval accepted submissions to `generated/bezout_projective_multiplicity/Challenge.lean : bezout_multiplicity`, earliest observed pass 2026-06-25 | Benchmark challenge has `sorry`; completed proofs are submissions. Five distinct accepted submission sources found, with duplicate #889/#891 counted once; proof architectures inaccessible. Public Pksingh is itself a benchmark solution. No claim that this enumerates every formalisation worldwide. |

## Not searched, and why

1. **Authenticated GitHub global code index:** `gh` absent and unauthenticated API refused with 401. Repository/issue queries cannot replace full code search.
2. **`SCOUT.md`:** root read failed; `**/SCOUT.md` under `john:lean` returned no file. No content was inferred from its name.
3. **Entire AFP theory bodies and entire MML article bodies:** bounded to live entry/article indices for this time-boxed survey. Hidden results under unrelated entry titles remain possible.
4. **Metamath databases other than `set.mm`, and other HOL implementations/libraries:** required principal sources were queried; no claim of exhaustive ecosystem coverage.
5. **All Rocq/Coq repositories:** only Mathematical Components core, multinomials, real-closed, and CoqEAL source strings were searched. The earlier report's IM-Coq observation was not re-audited here and is not counted as fresh evidence.
6. **Private/inaccessible lean-eval solution bodies:** all five accepted repository API probes returned 404. Exact proof paths, axiom closures, and independence among those sources are unverified beyond benchmark acceptance evidence.
7. **Full sources for every one of the 36 GitHub issue hits:** only promising direct CB/formalization leads were followed as documented; others were screened at title/metadata level. The Zulip `bezout_inequality` pointer remains unresolved after a no-hit issue query and is not silently counted as a multiplicity equality.
8. **Zulip non-public channels and Bézout messages older than the returned 100-message window:** unauthenticated visibility and explicit query limit.
9. **General search engines, arXiv, theses, and unpublished/private developments:** not searched in this pass; primary repository, source, and requested archive queries received priority. Earlier layer-12 searches were not silently imported as current searches.
10. **Recompilation/kernel replay of any third-party theorem:** not performed; evidence is statement/proof inspection, lexical scans, live CI/benchmark results, and explicitly labeled author-reported checks. No `.lean` file was edited, including in the reused scratch checkouts.
11. **All semantic equivalents without these names:** no exhaustive theorem-statement or proof-dependency equivalence search was performed. FormalCommons' unnamed cubic theorem illustrates this important limitation.

## Suggested evidence-safe wording for the next draft

“In the sources and queries documented in `L15_PRIOR_ART_v02.md` and `L15_EVIDENCE.tsv` (2026-11-27), we found prior formalizations of the cubic/nine-point Cayley–Bacharach theorem, both ideal-membership and degree forms of Max Noether's theorem for projective plane curves, and Bézout with multiplicities (including n hypersurfaces in ℙⁿ). We found no prior arbitrary-degree plane-curve Cayley–Bacharach formalization under those queries; global code search was unavailable. Our cubic result recovers an existing theorem as a corollary of the general result.”

`PAPER.md` and all Lean sources were treated read-only. The two requested output documents are the only workspace files created/edited by this audit.

Output validation: parsed the TSV as literal tab-separated fields; **106 evidence rows**, all with the requested six columns and `yes`/`no` hit values. Confirmed all four claim rows, the verdict table, and the explicit not-searched list are present. This validates the output structure, not the third-party Lean proofs.
