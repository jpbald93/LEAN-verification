# Max Noether's AF+BG theorem and the general Cayley–Bacharach theorem in Lean 4

*Final version, 2026-11-28. Two independent referee passes are applied, the §2 counterexample is
formalised and independently verified, and the development is published at
`https://github.com/jpbald93/paperm_plane_curves`. The numbers come from the pinned commit `9ad60d4`;
the check programs cited in §7 are additive commits `e34b287` and `6c87bd4`.*

## Abstract

We formalise in Lean 4, on top of Mathlib, the part of the classical theory of plane algebraic curves
that connects Bézout's theorem to the Cayley–Bacharach theorem: the local intersection multiplicity at
a point of the projective plane, Bézout's theorem with multiplicities, Max Noether's AF+BG theorem, and
the Cayley–Bacharach theorem for forms of arbitrary degrees `m`, `n` meeting in `mn` distinct points,
together with its general-position form over any field. The development is one self-contained library
of twelve modules and about 5,900 lines; it is checked by a gate that prints the axioms of 65 named
theorems and sweeps all 852 constants, with only `propext`, `Classical.choice` and `Quot.sound`
appearing anywhere. Three implementation choices are worth recording. Bézout is obtained from a graded
count plus a local–global cone decomposition rather than from resultants. AF+BG is proved through a
nonzerodivisor line and the Nullstellensatz applied to a colon ideal, with the degree bookkeeping done
by homogeneous projection. And the step usually cited as the hard one in Cayley–Bacharach — the socle
of a two-variable complete intersection — is not needed: a two-line Koszul argument replaces it, so the distinct-point theorem follows from
AF+BG; the general-position form is proved independently, by a dimension count.

The AF+BG theorem itself had already been formalised, independently and one week earlier, in another
Lean library (§8), and the cubic case of Cayley–Bacharach had been formalised by us a month before this
development; we claim no priority for either. What the searches of §8 did not find is a formalisation of
the arbitrary-degree Cayley–Bacharach theorem at an omitted point — the all-point residual form exists
in `FormalCommons/plane-curves` (§8) — and that is the claim this paper is built around.

## 1. Introduction

The Cayley–Bacharach theorem is one of the oldest statements in algebraic geometry that is still an
active topic: `mn − 1` points of a complete intersection of two plane curves of degrees `m` and `n`
determine the behaviour of every form of degree at most `m + n − 3` at the last point. Its modern
treatment (Fulton, *Algebraic Curves*, §5.3, §5.5–5.6) reduces it to Max Noether's AF+BG theorem, and
Noether's theorem in turn to a statement about the ideal `(F, G)` of the intersection.

This paper reports a formalisation of that chain in Lean 4, on top of Mathlib. The formalisation is not
a transcription of Fulton's proofs: two of the three main steps are proved by different-looking
arguments, chosen because they are shorter to formalise and because they make the hypotheses explicit.

**What is proved.** Let `K` be a field, `S = K[X₀, X₁, X₂]`, and let `F`, `G` be nonzero homogeneous
forms of degrees `m`, `n` with no common factor.

1. **Local multiplicity.** For a point `P = [v]` and a form `H`, the multiplicity `mult_P(H)` is the
   largest `r` with `H ∈ p_v^r`, where `p_v` is the homogeneous prime ideal of `P`; the intersection
   multiplicity `I(P; F, G)` is the length of `S_p / (F, G) S_p`. We prove that the chart-based
   definitions used inside the proofs agree with these, independently of the affine chart and of the
   representative of `P` (Theorem 3.1), that the two notions of multiplicity are connected by proved
   bridges (Theorem 3.3), and that `I(P; F, G) ≠ ⊤` for nonzero coprime `F`, `G`. The implication in
   the other direction — a shared local factor forces `⊤` — is not packaged as an exported theorem, and
   the local notion of "share a component through `P`" is not developed (see §9, item 6).
2. **Bézout with multiplicities.** `∑_P I(P; F, G) = m n` over an algebraically closed field
   (Theorem 4.3). The route is a graded count, `dim_K (S/(F,G))_d = m n` for all `d ≥ m + n − 2`
   (Theorem 4.1), together with the saturation comparison between that graded piece and the affine
   slice and the splitting of the slice into one local piece per intersection point; Theorem 4.2
   states the resulting identity.
3. **Max Noether (AF+BG).** If `H` is homogeneous and satisfies Noether's condition at every common
   zero of `F` and `G` — that is, at each `P` there is a form `C` with `C(P) ≠ 0` and `C H ∈ (F, G)` —
   then `H = A F + B G` with `A`, `B` homogeneous of the forced degrees `l − m`, `l − n` (`l = deg H`),
   and `A = 0` when `l < m`, `B = 0` when `l < n` (Theorem 5.1). The reduced case, where all
   intersections are transversal, is a corollary (Theorem 5.2).
4. **Cayley–Bacharach.** If `F` and `G` meet in `mn` distinct points and `E` is a form of degree `s`
   with `s + 3 ≤ m + n` vanishing at all of them except possibly `P_j`, then `E(P_j) = 0` (Theorem
   6.3). No general-position hypothesis is needed. The general-position version for a list of `mn`
   common zeros satisfying its hypothesis — the independence of all but one of them — is proved
   separately over any field, with that hypothesis stated explicitly (Theorem 6.1); for nine distinct points of two cubics that hypothesis is automatic, and
   the cubic `E` through eight of them lies in the span of the two cubics and vanishes at the ninth
   (Theorem 6.5).

**What is not claimed.** Bézout's theorem itself has been formalised before, including in a benchmark
setting for the projective plane with multiplicities; we do not claim a first formalisation of Bézout,
of the notion of intersection multiplicity, or of the projective plane. Max Noether's AF+BG theorem has
also been formalised before, independently and before this development existed (§8); we claim no
priority for it either, and the cubic case of Cayley–Bacharach is already formalised (by us, §8). What
the searches of §8 did not find is a formalisation of the Cayley–Bacharach theorem for arbitrary
degrees `m`, `n` in the reduced form, nor the reduction of it to AF+BG by the Koszul two-line lemma
without the socle computation, nor the bridge between the two definitions of multiplicity used
internally (a feature of the formalisation, not a claim of novelty). Those are the claims, scoped to those searches.

**Verification.** The development is checked by a gate that rebuilds the tree, prints the axioms of 65
named theorems, and sweeps the axioms of all 852 constants defined in the library (0 nonstandard); by
six planted defects and three deeper variants, all rejected; by conclusion mutations, a contradiction
probe on every theorem's hypotheses, a hypothesis ablation, a linter pass and an inventory of the
locally defined notions with bridge lemmas. Section 7 reports the exact numbers from the pinned tree,
and — more importantly — what the battery does *not* establish.

## 2. Setting

Throughout, `K` is a field and `S = K[X₀, X₁, X₂]`, graded by total degree. For a form `H` of degree
`d` we write `H ∈ S_d`. A point of the projective plane is the class `[v]` of a nonzero vector
`v ∈ K³`; a form `H` is homogeneous of degree `d` in the sense of Mathlib's `IsHomogeneous`, which
includes the zero form.

The development proceeds through a `Defs` module that states the classical theorems and the notions
they mention, and eleven further modules that prove them or bridge them to the standard notions. The
statements of §2 are the ones a reader should compare with the textbook; every later theorem is stated
in terms of them.

**Definition 2.1** (point ideal). For `v : Fin 3 → K`, the ideal `p_v` in `S` is the kernel of
`H ↦ H(t v) ∈ K[t]`, the composition of `H` with the line through `v`. Equivalently, `H ∈ p_v` iff
every homogeneous component of `H` vanishes at `v`; for a form this is just `H(v) = 0`. For `v ≠ 0`
the ideal is homogeneous (this is stated, not packaged as a separate theorem) and prime (primality is
proved for every `v`, including `v = 0`); it is the
classical ideal of the point, generated by the two independent linear forms through `[v]`, a fact the
development records in a docstring rather than as a separate theorem. (The
kernel of evaluation at the affine point `v` itself would be a different, non-homogeneous ideal, and
would not give the classical intersection multiplicity; the definition above is the one the whole
development uses.)

**Definition 2.2** (multiplicity). `mult_P(H)`, for a form `H`, is the largest `r` with `H ∈ p_v^r`;
the supremum convention over `ℕ` makes it `0` for `H = 0`, which is why every statement about it below
carries `H ≠ 0`. `I(P; F, G)` is the length of `S_p / (F, G) S_p`, an element of `ℕ∞`; for nonzero
coprime `F`, `G` it is finite (`intersectionMult_ne_top`). The informal reading "`⊤` exactly when a
component is shared through `P`" is not an exported theorem in either direction (§9, item 6).

**Definition 2.3** (Noether's condition). `H` satisfies Noether's condition at `P` if there is a form
`C` of some degree with `C(P) ≠ 0` and `C H ∈ (F, G)`. We write `NoetherConditions F G H` when this
holds at every common zero of `F` and `G`.

Two remarks about this definition belong in the paper rather than in a footnote, because both are
places where a plausible-looking alternative is wrong.

*First*, the condition is not "`H` vanishes at every point of `V(F) ∩ V(G)`". That condition is too
weak: `F = y z − x²`, `G = y(y − z)` and `H = (x + y)(x − z)` over a field of characteristic not two
have three common zeros, `[0:0:1]`, `[1:1:1]`, `[−1:1:1]`, with local lengths `2, 1, 1` at them, and
`H` vanishes at all three yet is not in `(F, G)`. AF+BG with the vanishing condition as hypothesis is
therefore false. The example is formalised: `checks/Counterexample.lean` proves, over any field, that
the common zeros are exactly the points listed (three distinct ones when the characteristic is not
two), that `H` vanishes at each of them, and that `H ∉ (F, G)`; over a field of characteristic not two
it further proves the local lengths `2, 1, 1` from
`intMult_mul_left` and `intMult_linForm`, not by assumption. The non-membership argument in the file is
an evaluation: the `K`-algebra map to `K[ε]/(ε²)` with `X0 ↦ ε`, `X1 ↦ 0`, `X2 ↦ 1` kills `F` and `G`
but sends `H` to `−ε`. One headline theorem, `PaperM.CE.vanishesOnIntersection_but_not_mem`, packages
the whole claim in the library's own vocabulary (`ExactlyMeetIn`, `VanishesOnIntersection`,
`H ∉ Ideal.span {F, G}`), with the standard three axioms only (§7).

*Second*, the condition "`I(P; F, G) ≤ mult_P(H)` at every `P`" is sufficient but not necessary; it is
strictly stronger than Noether's condition and is not what the theorem needs. The formalisation proves
the implication in one direction only (`noetherConditions_of_multBound`, any field; its consequence
`afbg_of_multBound` under algebraic closure) and uses Noether's condition throughout.

**Definition 2.4** (`MeetInDistinctPoints`). `F` and `G` of degrees `m`, `n` meet in the `mn` distinct
points `P i` if the `P i` are nonzero, pairwise non-proportional, and both curves vanish at each. The
predicate does not tie `m`, `n` to the degrees of `F`, `G`; they size the index set and are tied to the
degrees by the hypotheses of each theorem that uses it. It deliberately does *not* include
transversality: for nonzero coprime `F`, `G` of degrees
`m`, `n` over an algebraically closed field, Bézout forces `V(F) ∩ V(G)` to be exactly these points and
`I(P i; F, G) = 1` at each of them (`meetInDistinct_spec`, `anchor_meetInDistinctPoints`), and the
formalisation proves that consequence rather than assuming it.

**Definition 2.5** (the Cayley–Bacharach statement). For `E` of degree `s` with `s + 3 ≤ m + n`
vanishing at all `P i` with `i ≠ j`, concluded `E(P j) = 0`. The bound is written `s + 3 ≤ m + n`
rather than `s ≤ m + n − 3` because subtraction on `ℕ` truncates: the two are equivalent in `ℤ`, and
in `ℕ` they are equivalent only under `3 ≤ m + n`, which is exactly the hypothesis the geometric
statements carry (`3 ≤ m + n` in Theorem 6.1, `s + 3 ≤ m + n` throughout). Writing the addition form
keeps the two-line trap — `m = n = 1`, `s = 0` — out of the statement.

**Definition 2.6** (separator). A form `Y` of degree `d` is a separator of `P j` from the rest if it
vanishes at every `P i`, `i ≠ j`, and not at `P j`. Cayley–Bacharach is equivalent to the statement that
no separator exists in degrees with `s + 3 ≤ m + n`; the formalisation proves one direction of that
equivalence and uses the separator form only for the degree bookkeeping and the converse direction,
not as an input to the proof of Theorem 6.3 (§6).

## 3. Local multiplicity

The first module (`Mult.lean`, 1,081 lines) develops multiplicity in an affine chart: for a point with
`v_i ≠ 0` one dehomogenises at `X_i` and works in the local ring of the affine plane at the image
point, where the multiplicity is the length of the quotient by the dehomogenised pair.

**Theorem 3.1** (chart independence). For homogeneous `F`, `G` and a point `P`, `I(P; F, G)` computed in
any chart containing `P`, and from any representative vector of `P`, is the same.

The proof is a comparison of the two localisations through the map `x_j ↦ X_j / X_i`; the key point is
that the two maximal ideals extend to one another, so lengths agree. Flatness is proved for the map from the chart ring to
`S_p` (`DefsBridge.lean`), which is what the bridge of Theorem 3.3 uses; the change of chart itself is an
isomorphism.

**Lemma 3.2** (multiplicities: what is proved). The formalisation proves the following, each over any
field.

*(a) Intersection multiplicity.* `intMult(P; F G, H) = intMult(P; F, H) + intMult(P; G, H)` for forms,
with no hypotheses (`intMult_mul_left`), and therefore the same identity for `I` by Theorem 3.3; two
linear forms with independent coefficient vectors through `P` meet with multiplicity one
(`intMult_linForm`); `I(P; F, G) ≠ 0` iff `P` lies on both curves, and then
`1 ≤ I(P; F, G)` (`intMult_ne_zero_iff`, `one_le_intMult`); and the lower bound
`mult_P(F) · mult_P(G) ≤ I(P; F, G)` (`multP_mul_multP_le_intMult`). The inequality is in this
direction: the product of the multiplicities is a lower bound for the intersection multiplicity, with
equality iff the two curves have no common tangent at `P` (Fulton §3.3); that sharper form is not
proved here. It is not an upper bound.

*(b) Single-form multiplicity.* For a nonzero form `H`, `mult_P(H) = 0` iff `H(P) ≠ 0`, and
`0 < mult_P(H)` iff `H(P) = 0` (`multAt_pos_iff`, `multAt_eq_zero_iff`); both need `H ≠ 0`, because
`mult_P(0) = 0` by the supremum convention while `0` vanishes at `P`. For a nonzero form `L` through
`P` — in particular a line — one has the estimate `mult_P(H) ≤ intMult(P; L, H)` (`multAt_le_intMult`,
`multAt_le_intMult_linForm`). Additivity of `mult_P` on
products, and the value `mult_P(L) = 1` for a line through `P` that is not a component of `H`, are
classical and are *not* yet proved here: they are recorded as open in §9 item 5.

*(c) The two objects are the same.* The chart multiplicity `multP` of `Mult.lean` and the ideal-power
multiplicity `multAt` of `Defs.lean` are equal, over any field and for any form
(`multP_mk_eq_multAt`, `MultBridge.lean`). This is the bridge that lets (a) and (b) be read as
statements about one object rather than two.

**Theorem 3.3** (the bridge, risk R3 of the design). For forms `F`, `G` and `v ≠ 0`,
`I(P; F, G) = intMult [v] F G` in `ℕ∞`, over any field, with no coprimality hypothesis; since the two
sides are equal, `⊤` on one side is `⊤` on the other. Companion forms: `I = 1` iff `intMult = 1` (same
hypotheses); for `F`, `G` nonzero and coprime over an algebraically closed field meeting in `mn`
distinct points, `I(P_j; F, G) = 1` at each; and a Bézout companion summed in `ℕ` (again under
coprimality and algebraic closure). The two companions need care about codomains: the `ℕ` sum (`sum_intersectionMult_eq_mul`) sums
`(I(·)).toNat`, while the `ℕ∞` form (`bezout_plane_enat`) is stated for `intMult`; no single exported
theorem states the `ℕ∞` sum directly for `I`. That a shared local factor forces `⊤` is not a separate
exported theorem (§9, item 6).

This theorem closes the gap between the statement layer (`Defs`, where `I` is a length in the
homogeneous localisation) and the proof layer (`Mult`, where it is a chart length). Without it a paper
could state the theorems in one language and prove them in another; the formalisation refuses to leave
that gap open, and the design document flagged it in advance as the one place where it was likely.

## 4. Bézout with multiplicities

**Theorem 4.1** (graded count, `Graded.lean`, 327 lines). For nonzero coprime homogeneous `F`, `G` of
degrees `m`, `n`, `dim_K (S/(F,G))_d = m n` for every `d ≥ m + n − 2`. For `m, n ≥ 1` and
`d + 3 = m + n` the dimension is `m n − 1`, so the bound is sharp, and in that form the boundary
statement carries `m, n ≥ 1` explicitly (`graded_finrank_boundary`); without them the claim is false
for a constant generator.

The proof is the Hilbert-function computation for a complete intersection — the exactness of
`0 → S_{d−m−n} → S_{d−m} ⊕ S_{d−n} → S_d → (S/(F,G))_d → 0` — together with the exactness at the two
ends, which is where the hypothesis `d ≥ m + n − 2` enters; in the formalisation this is done as a
dimension computation with `(F,G) ∩ S_d = (F)_d + (G)_d` and `(F)_d ∩ (G)_d = (FG)_d`, not as a named
Koszul complex. The sharp form is `graded_finrank_large_sharp` (`Graded.lean:280`); `bezout_number`
records the same threshold as an existential stabilisation bound, the shape later sections use. The
Cayley–Bacharach degree `m + n − 3` is exactly the degree at which the count fails by one
(`graded_finrank_boundary`).

**Theorem 4.2** (local–global decomposition, `Bridge.lean`, 1,219 lines). Let `K` be algebraically
closed, `F`, `G` nonzero coprime forms of degrees `m`, `n`, and `d ≥ m + n − 2`. Then
`dim_K (S/(F,G))_d = ∑_P I(P; F, G)`, the sum over the intersection points. What the module proves is
the pair of facts behind that identity: the affine slice algebra `S/(F, G, L − 1)` splits as the
product of the local rings `O_P/(f, g)` over the intersection points
(`PrimeSpectrum.toPiLocalizationEquiv`, `affQ_splits`), each local piece has length `I(P; F, G)`
(`local_piece_eq_intMult`), and the graded piece agrees with the slice in high degree — the saturation
comparison `exists_saturation` with `finrank_affPiece_eq` and `finrank_affQ_eq`, the step where most of
the module's work sits. The identity `cone_additivity`, which states Theorem 4.2 in the form
`dim (S/(F,G))_d = Σ_P intMult`, is a corollary obtained under this route by combining Bézout with the
graded count; it is not an ingredient of Bézout. The linear equivalence of graded pieces is not
asserted, because the formalisation does not construct one.

**Theorem 4.3** (Bézout). For nonzero coprime homogeneous `F`, `G` of degrees `m`, `n` over an
algebraically closed field, `∑_P I(P; F, G) = m n`; the intersection is finite. For `m, n ≥ 1`,
nonemptiness follows from that sum being `mn > 0`, but it is not packaged as a separate declaration. The `ℕ` form (`bezout_plane`) and the `ℕ∞` form (`bezout_plane_enat`) are both
recorded; both assume coprimality, so no infinite term occurs in either, and the `ℕ∞` version is a
codomain choice, not an extension to common components.

Two corollaries are recorded because later sections use them: Bézout for curves meeting in `mn`
distinct points (the `MeetInDistinctPoints` case), and the transport of the identity through the bridge
of Theorem 3.3.

The route deserves a comment, and a correction of an earlier draft. Fulton obtains Bézout in §5.3 from
a graded count, an avoiding line and local–global lengths — not from resultants, as an earlier draft of
this paper said. Our proof differs in implementation rather than in architecture: the graded count is
done as a dimension identity in a fixed degree, and the local–global step is an Artinian splitting of
the affine slice `S/(F,G,L−1)` together with a comparison in high degree. That comparison is a real
theorem and is where most of the 1,219 lines of `Bridge.lean` go.

## 5. Max Noether's AF+BG theorem

**Theorem 5.1** (AF+BG, `Noether.lean`, 799 lines). Let `F`, `G` be nonzero coprime homogeneous forms
of degrees `m`, `n` over an algebraically closed field, and let `H` be homogeneous of degree `l` with
`NoetherConditions F G H`. Then there are homogeneous `A`, `B` with `A ∈ S_{l−m}`, `B ∈ S_{l−n}`
(and `A = 0` when `l < m`, `B = 0` when `l < n`) such that `H = A F + B G`. The cofactors are
homogeneous of the forced degrees; nothing is claimed about their being nonzero.

The proof has two steps.

*Step A (Nullstellensatz on a colon ideal).* Let `J = (F, G) : H`. If `L` vanishes at the origin
(as every homogeneous `L` does) then `L ∈ √J`. Indeed, if `x ≠ 0` lies in `V(J)` then `F, G ∈ J` give
`F(x) = G(x) = 0`, Noether's condition at `x` supplies `C` with `C(x) ≠ 0` and `C H ∈ (F, G)`, and
`C H ∈ J` forces `C(x) = 0` — a contradiction. So `V(J) ⊆ {0}`, the only prime of `S` containing `J`
is the irrelevant one, and the Nullstellensatz puts `L` in the radical. Note that no reducedness or
transversality of the intersection is used here, and that the argument applies to every linear form
`L`, since every homogeneous `L` vanishes at the origin.

*Step B (a line that is a nonzerodivisor).* There is a linear form `L` vanishing at no common zero of
`F` and `G`, hence a nonzerodivisor on `S/(F,G)`. What this step needs is an infinite field, so that a
finite set of points is avoided by a line; algebraic closure enters it through
`exists_idealOfVars_pow_le`, which produces the power `(X)^N ⊆ (F, G, L)`, and it also needs `m ≥ 1`,
the `m = 0` branch being handled separately. Step A uses a different Nullstellensatz, the affine one
(`vanishingIdeal_zeroLocus_eq_radical`). Formally, the statement proved is that for such an
`L`, `L p ∈ (F, G)` implies `p ∈ (F, G)`, for every `p`, by a substitution argument rather than by a
dimension count. Chaining the two steps for this particular `L`: Step A gives a power `L^k` with
`L^k H ∈ (F, G)`, and Step B removes the powers one at a time.

The degree bookkeeping is separate and elementary: from a relation `a F + b G = H` one takes the
degree-`l` homogeneous component of the equation, which gives `A = (component l−m of a)`,
`B = (component l−n of b)` — the components of the *cofactors*, not of `H`. In Lean the choice is a
case split, `A := if m ≤ l then component (l−m) a else 0` and likewise for `B`
(`exists_homog_cofactors`), because subtraction on `ℕ` truncates: the unconditional component formula
would be false in the branches `l < m` and `l < n`. An earlier draft described this as assembling
cofactors of homogeneous components of `H`; that is not what is proved.

**Theorem 5.2** (reduced AF+BG). Let `K` be algebraically closed, `F`, `G` nonzero coprime homogeneous
forms of degrees `m`, `n` meeting in `mn` distinct points, and let `H` of degree `l` vanish at all of
them. Then `H ∈ (F, G)`.

**Theorem 5.3** (Noether's condition in local form). For homogeneous forms `F`, `G`, `H`, Noether's
condition at `P` is equivalent to `H ∈ (F, G) S_p`; in a chart it is equivalent to the corresponding
statement in the affine local ring. This is the bridge between the global definition of §2 and the
local computations of §5 (Steps A and B), and it is proved for any field. Homogeneity of `F`, `G`, `H`
is required: the condition is stated with a homogeneous multiplier, and no version without homogeneity
is proved here.

**Theorem 5.4** (multiplicity bound implies Noether). For homogeneous forms `F`, `G`, `H`, if
`I(P; F, G) ≤ mult_P(H)` at every common zero, then `H` satisfies Noether's condition
(`noetherConditions_of_multBound`, any field). The converse is neither proved nor used here; the
formalisation records this one-directional criterion and its AF+BG consequence under algebraic closure
(`afbg_of_multBound`), and does not use either as a definition.

**Theorem 5.5** (vanishing plus distinctness). Let `F`, `G` be nonzero coprime homogeneous forms of
degrees `m`, `n` over an algebraically closed field meeting in `mn` distinct points `P i`, and let `H`
be homogeneous. Then the following are equivalent: `H ∈ (F, G)`; `H` vanishes at every `P i`; and
`H` satisfies Noether's condition at every `P i`. The three forms are recorded separately
(`mem_of_vanishes_and_distinct'` for the unrestricted degree, with `vanishingIdeal_eq_span` and
`anchor_noetherConditions_reduced`) because later sections cite them in different shapes. In this reduced case the
Noether condition is automatic from vanishing, which is why Theorem 5.2 can be stated with vanishing
alone.

## 6. Cayley–Bacharach

Three statements are proved, in contrasting shapes.

**Theorem 6.1** (general position, any field; `CBGeneral.lean`, 237 lines). Let `F`, `G` be nonzero
coprime forms of degrees `m`, `n` with `3 ≤ m + n`, and let `v i` be `mn` vectors — the declaration
quantifies over vectors, so only the `mn − 1` entries other than `v j` are constrained. If those
`mn − 1` vectors impose independent conditions on forms of degree `m + n − 3` — that is, the space of
such forms through them has dimension `C(m+n−1, 2) − (mn − 1)` — then every form `E` of degree
`m + n − 3` through those points vanishes at `P j`, and indeed lies in `(F, G)`. Because the
independence count fixes the number of entries, it forces the `mn − 1` vectors to be pairwise
non-proportional, and nonzero whenever `m + n − 3 ≥ 1`; only `v j` itself is unrestricted. The
declaration therefore covers exactly the general-position configurations, not arbitrary lists.

The proof is a dimension count from Theorem 4.1 and needs no AF+BG. This is the version that
specialises to the published cubic theorem once the independence hypothesis is known to be automatic;
for an arbitrary list of common zeros it is *not* automatic (eight of the nine points may coincide),
which is why the hypothesis is stated explicitly.

**Corollary 6.2** (cubic case, general position). For `m = n = 3` and nine common zeros of two coprime
cubics, *assuming* the independence hypothesis on the first eight points, every cubic through those
eight vanishes at the ninth and lies in the span of the two cubics. This is the general-position cubic
theorem with its hypothesis retained; the next corollary shows when the hypothesis is automatic.

**Corollary 6.2b** (automatic independence). For two nonzero coprime cubics meeting in nine distinct
points, in the sense of Definition 2.4, over an algebraically closed field, the independence
hypothesis of Corollary 6.2 holds automatically (`cayleyBacharach_cubic_hind`).

**Theorem 6.3** (distinct points, no independence hypothesis; `Reduced.lean`, 432 lines). Let `K` be
algebraically closed, let `F`, `G` be nonzero coprime homogeneous forms of degrees `m`, `n` meeting in
the `mn` distinct points `P i` of Definition 2.4, and let `E` be a form of degree `s` with
`s + 3 ≤ m + n` vanishing at every `P i` with `i ≠ j`. Then `E(P j) = 0`.

The proof, in the order the code uses:

1. Take two distinct lines `M₁`, `M₂` through `P j`. Each of `M₁ E`, `M₂ E` vanishes at every point of
   the intersection (at `P j` because the line does), so both lie in `(F, G)` by reduced AF+BG
   (Theorem 5.2).
2. The two-line Koszul lemma (Lemma 6.4.1) then gives `E ∈ (F, G)`, hence `E(P j) = 0`.

Two further results are in the module for the degree bookkeeping and the converse direction, and are
not inputs to that proof: existence of a separator of degree `m + n − 2` at each point, and the Hilbert
function identity `dim (I_Γ)_d + dim (S/(F,G))_d = C(d+2, 2)`, where `I_Γ` is the ideal of forms through
the `mn` points. The identity follows from reduced AF+BG (`vanishingIdeal_eq_span`) and the graded count
(`finrank_quotPiece_add`), not from Theorem 4.1. An earlier draft listed them as the proof's ingredients
in the wrong order; the direct proof above does not use them.

**Theorem 6.4** (full Cayley–Bacharach; `CBFull.lean`, 282 lines). The same statement as Theorem 6.3,
proved independently on the second machine from AF+BG with the two-line Koszul lemma. This is a second
implementation of the same theorem, not a strengthening: the hypotheses are identical, and the
difference is that `Reduced.lean` phrases the lemma with `¬ M₁ ∣ M₂` and carries the separator
lemmas, while `CBFull.lean` phrases it with `IsRelPrime M₁ M₂` and adds the cubic corollaries. An
earlier draft presented the second as a proof with a weaker hypothesis; that was wrong.

**Lemma 6.4.1** (Koszul replacement). Let `K` be any field, `F`, `G` nonzero homogeneous forms of
degrees `m`, `n` with `IsRelPrime F G`, let `M₁`, `M₂` be nonzero linear forms with `¬ M₁ ∣ M₂` (in
`CBFull.lean`: `IsRelPrime M₁ M₂`), and let `Y` be a form of degree `s` with `s + 3 ≤ m + n`. If
`M₁ Y` and `M₂ Y` lie in `(F, G)`, then `Y ∈ (F, G)`.

*Proof.* Write `M₁ Y = A F + B G` and `M₂ Y = C F + D G` with homogeneous cofactors
(`exists_homog_cofactors`, which needs no algebraic closure). The two relations combine into a syzygy
`(M₂ A − M₁ C) F = (M₁ D − M₂ B) G`; coprimality gives `G | M₂ A − M₁ C`, but that form has degree
`s + 2 − m < n`, so it is zero, and then `M₂ A = M₁ C`, `M₂ B = M₁ D`. The branch `n = 0` is separate
and is not an `A = C = 0` argument: a nonzero homogeneous `G` of degree `0` is a nonzero constant, so
`(F, G)` is the unit ideal and every form is already a member. Since `M₁` is coprime to `M₂`, `M₁`
divides `A` and `B`, and cancelling `M₁` from `M₁ Y = A F + B G` gives `Y ∈ (F, G)`. The hypotheses
`M₁ ≠ 0` and `¬ M₁ ∣ M₂` are both needed: with `M₁ = 0` the lemma is false.

The Cayley–Bacharach statement then follows: take two distinct lines through `P j`; for `E` of degree
`s ≤ m + n − 3` vanishing off `P j`, both `M₁ E` and `M₂ E` vanish on all of `Γ`, hence lie in
`(F, G)` by Theorem 5.2, hence `E ∈ (F, G)` by the lemma, hence `E(P j) = 0`. The descending induction
over degrees that the design anticipated is not needed, and neither is the Gorenstein duality of the
two-variable quotient.

**Theorem 6.5** (cubics). Let `K` be algebraically closed and let `F`, `G` be two nonzero coprime cubic
forms meeting in nine distinct points; a cubic `E` through eight of them lies in the span of `F` and
`G` and vanishes at the ninth. This is Theorem 6.4 at `m = n = 3`, `s = 3`, proved directly from the
full theorem and not through the general-position route. Corollary 6.2b (automatic independence) is a
separate consequence, proved afterwards; it is what connects this statement to the general-position
formulation, and it is not a dependency of Theorem 6.5. The algebraic closure is inherited from the
section and is stated here explicitly.

## 7. What was checked

The library is checked by a gate and a tamper suite, and comes with a battery of further layers. The gate
rebuilds the tree; scans it for forbidden tokens (`sorry`, `admit`, `axiom`, `native_decide`, and the
escapes by which an axiom report could be forged); prints the axioms of the 65 declarations the paper
relies on; and sweeps every constant defined in a `PaperM` module. It passes with all 65 on `propext`,
`Classical.choice` and `Quot.sound`, and 852 constants swept with none nonstandard. The tamper suite
rejects 6/6 planted defects (3/3 of the deep variants). Beyond that:

The layers, and what each returned:

- **conclusion mutations** — 438 mutants generated on the 307 source theorems; 434 rejected; the 4 survivors individually re-checked, 0 genuine
- **contradiction probe** — no contradiction derived; 215 probed
- **hypothesis ablation** — 412 `NEEDED`, 1 documented `UNUSED`, 0 bad controls
- **satisfiability** — the 29 headline declarations of `checks/AxiomsAll.lean` instantiated with concrete objects; 29/29 compile with every hypothesis discharged
- **counterexample (§2)** — proved in `checks/Counterexample.lean`; standard axioms only
- **restatement audit** — every numbered statement restated and compared with the Lean statement: 60 rows, findings applied
- **blind re-formalisation** — a writer without the library rebuilt 26 statements from a name-stripped list; 22 pairs resolved
- **prior art** — 106 recorded evidence entries across Lean, GitHub, the Lean Zulip, the AFP, the Mizar MML, HOL Light, Rocq and Metamath
- **fresh-clone receipts** — two build machines at the pinned commit; the second marked PARTIAL for its automated manifest comparison


The battery shows that the proofs are accepted and use only the standard axioms, and that the tested
mutations and ablations failed as recorded. It does not show that every hypothesis is necessary, or that
no contradiction could ever be derived; and it does not by itself show that the formal statements mean
what this text says — that is what the restatement audit, the bridge audit and the blind re-formalisation
address, and none of these layers replaces the author's hand check, which is the final gate.

**Pinned tree.** The development is public at `https://github.com/jpbald93/paperm_plane_curves`.
Commit `9ad60d42cbf8d6818ddb1a5cc787fab4328ef958`, 81 tracked files: twelve library modules, `5,903`
lines, plus a `16`-line root that imports eleven of them — `Layer9Bridge` is built by the gate explicitly
and is not in the root's import closure. The five check programs tracked at that commit add `187` lines,
so all eighteen tracked Lean files total `6,106` lines; three additively committed later files add the
layer-8 witnesses (`e34b287`, 475 lines) and the counterexample (`6c87bd4`, 369 lines), the library
byte-identical in all three commits. A clean clone of the pinned commit builds in 30.0 s (8,718 jobs) on
one machine and 86.7 s on the other, and in both the gate prints `PASS (65 declarations, standard axioms
only)` and the tamper suite `PASS (6/6 defects rejected)`; the second machine's receipt is marked
PARTIAL because its automated manifest comparison could not run, its build, gate, tamper and axiom runs
all passing. One packaging defect is recorded: `gate.sh` regenerates two tracked files and can reorder
their import lines, and the tamper suite rewrites ten tracked logs, so `git status` is not clean after a
gate run; no declaration changes.

The full record — each layer's exact command and output, the receipts, the reviews and their
dispositions, the numbers audit and the recorded limits — is the companion document `COMPANION.md`,
deposited with this paper and kept in `github.com/jpbald93/LEAN-verification/PaperM`.

## 8. Related work and what is new

Bézout's theorem for the projective plane, including the multiplicity-weighted form, is available in a
formal benchmark (`lean-eval`, `bezout_projective_multiplicity`) with several accepted solutions, and
in a public submission that also uses a graded count plus an Artinian decomposition of the affine slice
(`Pksingh1992/lean-bezout-multiplicity`). Our Theorem 4.3 is a reproof in a related architecture, not a
first, and the local–global decomposition as an idea is theirs as much as ours.

Max Noether's AF+BG theorem was formalised one week before this development, independently, in
`FormalCommons/plane-curves` (pull requests #315, merged 2026-11-19, proving the ideal-membership and
degree forms for projective **plane** curves — only its Noether-condition definition and some
preliminary infrastructure are general-dimensional; #275 for Fulton's axiomatic characterisation of the
local intersection number; #306 for Bézout with multiplicities). That library was not known to us
before the search reported here. We therefore claim no priority for AF+BG, for the degree form of it,
or for the axiomatic characterisation of multiplicity; our §3 and §5 are an independent second
formalisation. The definitions differ in a precise way: `FormalCommons` builds on the local ring
`HomogeneousLocalization.AtPrime` of the homogeneous point ideal — the degree-zero projective local
ring — while this development defines `mult_P` through the point ideal and its powers and `I(P;F,G)`
as the length over the full localisation `S_p`, comparing it with the chart localisation in the bridge
(Theorem 3.3). Its statements and proof scripts
were read in the prior-art audit but nothing there was compiled or axiom-checked, so no comparison of
the two proofs is claimed.

For the Cayley–Bacharach theorem the picture is different, and an earlier draft got it wrong in both
directions. The cubic (nine-point) case is **fully formalised already**, in our own earlier development
`jpbald93/cayley-bacharach` (September–October 2026): the classical statement over any field — two
nonzero coprime cubics meeting in nine distinct points, every cubic through eight of them vanishes at
the ninth — is proved with **no independence hypothesis**
(`CayleyBacharach/L15Classical.lean : Classical.l15_cb`), together with the scalar-span form
`F = a F₁ + b F₂` (`cov_CB1_a_linear`) and finite-field and general-position variants. A restricted
residual version for a cubic with a simple point is in `FormalCommons/plane-curves`
(`Cubic/Residual.lean`). The cubic statement is therefore not new and we claim no priority for it; the
earlier draft's "with a linear-independence hypothesis on the pencil" understated the prior art, ours
included.

A second group of declarations in the same library is closer to the general case than the cubic one,
and an earlier draft of this paper did not cite it. Its AF+BG theorem
(`Projective/Noether/Basic.lean : mem_span_pair_iff_forall_noetherConditionsAt`) gives, for homogeneous
`F`, `G`, `H` with `F` prime to `G`, the equivalence between `H ∈ (F, G)` and Noether's condition at
every common zero; on the reduced complete intersection the condition is automatic at the `de` distinct
simple points, so the all-point membership statement this paper's Theorem 5.2 states is available
there. `Projective/Noether/Conditions.lean : exists_isHomogeneous_intersectionCycle_eq_sub_of_card_eq_mul`
is the corresponding **cycle-level** consequence (Fulton §5.5's residual-intersection corollary, case
(1)): for homogeneous `F`, `G`, `H` of degrees `d`, `e`, `r` with `0 < d`, `F` prime to `H`, and the
intersection set exactly `de` distinct points at which `H` vanishes, it yields `e ≤ r` and a nonzero
homogeneous `B` of degree `r − e`, prime to `F`, with `B • F = H • F − G • F` as an identity of
intersection cycles on `F` — not a polynomial identity. Neither form concludes vanishing at an omitted
point. What separates Theorem 6.3 from this prior art is therefore the omitted-point step: two lines
`M₁`, `M₂` through the omitted point make `M₁E` and `M₂E` vanish everywhere, all-point AF+BG puts both
in `(F, G)`, and the two-line Koszul lemma (Lemma 6.4.1) returns `E ∈ (F, G)`. The novelty claimed in
(i) below is that step and its formalisation, not the all-point form, which exists.

For arbitrary degrees `m`, `n` the searches documented in the dossier found no formalisation. The claim
is scoped to those searches, which ran on 2026-11-27: local Mathlib source and its theorem catalogues,
GitHub code and repository search, the Lean Zulip, the AFP, the Mizar MML, HOL Light, Rocq/Coq and
Metamath, 106 recorded evidence entries in all — queries, repeats and failed attempts included
(`L15_EVIDENCE.tsv`). Global third-party code search was not
available to us, the AFP and Mizar searches reached only their public search pages and did not compile
anything, and a project whose name and description do not mention the theorem would have been missed.
We therefore write "not found", not "does not exist". A dossier with every query and every hit is kept
with the formalisation.

**What is new, precisely.** (i) The omitted-point step of the Cayley–Bacharach theorem for arbitrary
degrees `m`, `n`, in the reduced form of Theorem 6.3: given the all-point (residual) AF+BG form, the
two-line Koszul lemma (Lemma 6.4.1) yields the theorem at the omitted point, without the socle or
Gorenstein computation that the design had assumed necessary. Both the reduced input and the two-line
trick are classical and the all-point membership form is available in `FormalCommons/plane-curves`
(§8), so the claim is the combination and its formalisation. (ii) The general-position form over any field with the
independence hypothesis stated explicitly; inside this development, the derivation of the cubic theorem
from the arbitrary-degree one and the automatic-independence step for nine distinct points of two
cubics — the cubic statement itself is prior art (§8), and our own any-field theorem is strictly more
general than the algebraically closed cubic case proved here, so this is a new proof of a special case
of a known theorem, not a new theorem.
(iii) Two implementations of the same reduction (`Reduced.lean`, `CBFull.lean`), which served as a
cross-check — with a limit stated: they share `Noether.lean`, `Graded.lean` and the cofactor lemma, and
differ in the Koszul phrasing (the line choice and the separator lemmas), so the independent surface is
that step, not the whole chain. (iv) The bridges tying the two internal definitions of multiplicity to
each other and to Fulton's (Lemma 3.2(c), Theorem 3.3), which is what makes the statements comparable
with the textbook. The two-line lemma itself is classical; we claim the implementation, not the trick.

## 9. Limitations

1. **Interpretation gap.** See §7. The statements are compared with the classical ones by a
   restatement audit, a blind re-formalisation and a bridge audit, all reported and applied here; what
   they still do not establish is that a reader of the prose and a reader of the Lean must read every
   sentence the same way. The blind pass used a hand-written statement list, not the text of this
   paper, and the third-party proofs it cites were read, not compiled. The author's hand check remains
   the final gate.
2. **Field hypotheses.** Bézout, AF+BG and the distinct-point Cayley–Bacharach assume an algebraically
   closed field; the general-position form, the bridges and the Koszul lemma hold over any field. The
   formalisation records the weakest hypothesis it proves, and does not upgrade a theorem by assuming
   more. The abstract's earlier phrase "algebraic closure exactly where the mathematics needs it" was
   too strong: the distinct-point theorem is proved over algebraically closed fields although the
   mathematics extends beyond them.
3. **The degree bound.** `s + 3 ≤ m + n` is used rather than `s ≤ m + n − 3`, because subtraction on
   `ℕ` truncates; the two are equivalent in `ℤ` and in `ℕ` only under `3 ≤ m + n`. No lemma asserting
   an unconditional equivalence exists, and none is claimed.
4. **`MeetInDistinctPoints` does not bake in transversality.** It requires distinct nonzero common
   zeros only; multiplicity one and completeness of the intersection are then derived from Bézout for
   coprime forms over an algebraically closed field (`meetInDistinct_spec`). The earlier draft said the
   opposite.
5. **Not covered.** The Gorenstein/socle structure of a two-variable complete intersection is not
   formalised (it is not needed); resultants are not developed; additivity of single-curve multiplicity
   on products, and the equality `mult_P(L) = 1` for a line through `P` not containing a component of
   `H`, are not proved (only the estimate of Lemma 3.2(b) is); and the paper says nothing about the
   higher-dimensional Cayley–Bacharach conjectures of Eisenbud–Green–Harris. (The §2 counterexample is
   formalised: `checks/Counterexample.lean`, committed at `6c87bd4`, proves over any field that the
   common zeros are exactly the three listed points, that `H` vanishes at all of them and that
   `H ∉ (F, G)`, and over a field with `2 ≠ 0` the local lengths `2, 1, 1`.) Satisfiability witnesses are machine-checked
   for the 29 headline declarations of `checks/AxiomsAll.lean`: eight in `checks/w_easy.lean` (four over
   ℚ, four over ℂ), twenty-one in `checks/Satisfiability.lean`, with `checks/SatisfiabilityB.lean`
   re-deriving four of them by a shorter route. That list is not every hypothesis-bearing lemma the
   paper cites — for example `graded_finrank_boundary`, `intMult_linForm`, `exists_homog_cofactors`,
   `cayleyBacharach_cubic_hind` and `imposesIndependentConditions_of_distinct` are used inside witnesses
   or are not witnessed as targets, and no numbered statement's own declaration is witnessed when it
   sits outside the list — Corollary 6.2 (`cayleyBacharach_cubic`), Theorem 5.3, Lemma 6.4.1 and the
   bridge of Theorem 3.3 among them — and the witnesses themselves lean on the library where a
   hypothesis is a library theorem (§7). The three witness programs and the counterexample check are
   committed at `e34b287` and `6c87bd4`, children of the pinned commit `9ad60d4` that add only files
   under `checks/` (the library is byte-identical between the three commits), in the public repository
   `github.com/jpbald93/paperm_plane_curves`; the tree at `6c87bd4`
   builds with `lake build` (8718 jobs) and its gate prints `PASS (65 declarations, standard axioms
   only)`. The two witness files that once shared a helper name (`relPrime_X1_X2_C`) were renamed
   (`relPrime_X1_X2_C_w`, and `relPrime_lines_B` in `SatisfiabilityB.lean`) so all three build in one
   tree; the layer-8 reports of 2026-11-27 predate the rename and were rerun at `e34b287`.
6. **Common components.** Finiteness for nonzero coprime forms is proved. No exported theorem states
   "`I(P;F,G) = ⊤` iff `F` and `G` share a component through `P`", and the local notion of "share a
   component through `P`" is not developed. Likewise, the nonemptiness of the intersection for positive
   degrees, the failure of the converse of the multiplicity criterion, and the failure of the Noether
   equivalence without homogeneity are stated in the text as consequences or remarks, not as
   declarations.

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts,
to run the prior-art searches, the numerical checks and the verification battery, and to draft this
paper; parts of the checking were done by a different model from the one that wrote the proofs. The
author directed the work, reviewed the paper and checked the numbered statements against the development
by hand, which remains the final gate (§7, §9.1); an earlier check of the text did not catch several
sentence-level defects that two referee passes then found and that are corrected here. Every proof is
checked by the Lean kernel, and the author takes responsibility for all content.

## References

1. W. Fulton, *Algebraic Curves: An Introduction to Algebraic Geometry*, Benjamin, 1969; §3.3
   (intersection numbers), §5.1 (projective plane curves), §5.3 (Bézout's theorem), §5.5 (Max Noether's
   fundamental theorem), §5.6 (applications: Pascal, cubic Cayley–Bacharach).
2. D. Eisenbud, M. Green, J. Harris, "Cayley–Bacharach theorems and conjectures", *Bull. Amer. Math.
   Soc.* 33 (1996), 295–324.
3. A. Cayley, "On the intersection of curves", *Cambridge Mathematical Journal* 3 (1843), 211–213.
4. I. Bacharach, "Ueber den Cayley'schen Schnittpunktsatz", *Math. Ann.* 26 (1886), 275–299.
5. M. Noether, "Ueber einen Satz aus der Theorie der algebraischen Functionen", *Math. Ann.* 6 (1873),
   351–359.
6. The Mathlib Community, *Mathlib4* (Lean 4 mathematical library), release `v4.33.1`, commit
   `0df444a360eaa60ab8c11dca51a86af692955474` (the manifest rev of the pinned tree).
7. `lean-eval` benchmark, task `bezout_projective_multiplicity` (prior formalisation of Bézout).
8. `Pksingh1992/lean-bezout-multiplicity` (graded-count and affine-slice formalisation of Bézout with
   multiplicities), commit `1babfc4b4d91cd4536896591d24a0a1587070395`.
9. `FormalCommons/plane-curves`, pull requests #275, #306 (merge `8330a40`, 2026-11-19) and #315
   (merge `eca8c2d`, 2026-11-19): Fulton's axiomatic intersection number, Bézout with multiplicities,
   and Max Noether's AF+BG theorem. Its `Noether/Conditions.lean` and `Cubic/Residual.lean` were read
   at commit `6294d7c` (2026-11-20). The same library's
   `Projective/Noether/Conditions.lean : exists_isHomogeneous_intersectionCycle_eq_sub_of_card_eq_mul`
   is the arbitrary-degree residual-intersection form discussed in §8.
10. `jpbald93/cayley-bacharach`, our own earlier development (September–October 2026), commit
    `d9c674c` (2026-10-22), and its re-export in `competemath/tengoku`: the cubic Cayley–Bacharach
    theorem with no independence hypothesis (`CayleyBacharach/L15Classical.lean`), the scalar-span form,
    the finite-field thresholds, and the general-position variants.

---
