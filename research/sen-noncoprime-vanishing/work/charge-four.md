# A conditional charge-four trivial-character argument

## Status

This note assembles a proposed proof of

\[
\mathcal H^6_{(2)}(X_4)_0=0,
\qquad X_4=\widetilde{\mathcal M}_4^0,
\]

conditional on the announced FKS compactification and metric geometry through charge four. It uses positive-weight QFC cohomology and the KR harmonic-decay theorem. It does not pass through the unresolved zero-weight critical cone calculation.

The charge-two input is established geometry. The corrected weighted tables and their charge-three consequence were derived in this research batch and await independent review. The conclusion is progress in one charge and one character; it does not settle the original all-charge proposition. The earlier `(4,2)` route has its own unresolved geometric uniformity assumptions and is not silently included here.

The fourth-batch [weighted product induction](weighted-induction.md) extends the conditional trivial-character harmonic argument to every charge and proves conditional weighted middle-degree vanishing for every noncoprime character. The nontrivial-character harmonic comparison still needs the [resonant-face decay extension](resonant-decay.md). The detailed charge-four calculation below remains a useful special case.

## Geometric hypothesis

Assume the FKS compactifications through charge four, with their cluster boundary fibrations and finite deck actions, and assume that the relevant monopole metrics are uniformly equivalent to their asserted compatible QFB metrics. In particular, assume the following identifications and compatibility.

* The finite deck quotient `M_k=X_k/μ_k` is compatible with the compactification. Its complete metric is the quotient of the strongly centered monopole metric.
* The boundary fibers are the centered lower-charge spaces and product fibers stated below, with the finite phase quotient and the product QFB structures. Their defining functions and weights agree up to bounded positive factors with those in the local QFC models.
* An exact compatible QFB representative can be chosen with the product-type structure required by the KR decay theorem. The angular wedge metrics may be chosen from the finite spherical quotient models, in the usual middle-extension domain. The associated QFC metrics are complete.

These hypotheses supply the missing full geometric input; this note does not prove them from fixed-compact-set gluing estimates. The general local weighted-sheaf theorem and decay theorem of KR are used as reference results. The disputed small-charge weight table in the supplied §6 is replaced by the direct calculation in [weight-recalculation.md](weight-recalculation.md).

The analytic conclusion is invariant under uniform metric equivalence via reduced `L²` cohomology. Thus the good QFB representative supplied by the decay theorem can be used to prove vanishing and then transfer it to the monopole metric.

## Positive-weight fiber calculation

Fix `0<ε<1/2`, with equal weight at all boundary hypersurfaces. On the deck quotient `M₄`, the four partition types and their fibers have the following selected weighted cohomology.

| Partition | Fiber dimension | Base dimension | Nonzero fiber degree relevant to the calculation |
| --- | --- | --- | --- |
| `(1,1,1,1)` | 3 | 8 | `H*(T³)` |
| `(2,1,1)` | 6 | 5 | `0,1,5,6`, ranks `1,2,2,1` |
| `(3,1)` | 9 | 2 | `0,1,8,9`, each rank one |
| `(2,2)` | 9 | 2 | `0,1,8,9`, each rank one |

The `(2,1,1)` fiber is the even charge-two factor with two compact phase circles. Its common-conformal-factor calculation is

\[
F_{211}=\mathcal M_2^0\times T^2,
\]

with the shifted charge-two weight `ε+a−1` on torus degree `a`. The corrected compact-circle cone table gives precisely the degrees displayed above.

For `(3,1)`, the fiber is the centered charge-three space `N₃`, with its relative phase. The corrected positive-weight calculation of `X₃` has invariant cohomology only in degrees zero and eight. Weighted duality gives the same invariant degree list at the negative weights in `(-1/2,0)` used by the phase shift. Therefore

\[
\operatorname{WH}^j(N_3,+\epsilon)
\cong
\operatorname{WH}^j(X_3,\epsilon-1/2)^{\mu_3}
\oplus
\operatorname{WH}^{j-1}(X_3,\epsilon+1/2)^{\mu_3}
\]

has the listed degrees `0,1,8,9`. In particular its degree-five group is zero. This is the specific corrected calculation that differs from the supplied Lemma 6.6.

The `(2,2)` calculation is in [product-fiber.md](product-fiber.md). After bounded circle averaging and the finite phase quotient, it uses the genuine common-conformal-factor product

\[
Z_{22}=\mathcal M_2^0\times\mathcal M_2^0\times S^1.
\]

Its weighted degree-four and degree-five groups vanish. A formal tensor product of factorwise cusp cohomology would give a spurious partial compact-support candidate; the actual product calculation removes it.

All degree-one classes retained here map to the ordinary relative phase classes. They are not ordinarily exact weighted artifacts: for `N₃` the class is its total relative phase, for `Z₂₂` it is the extra relative phase circle, and for `F₂₁₁` the two classes are its two residual compact phase circles.

## The four local cone maps

The KR local cone theorem retains fiber cohomology in degrees

\[
j<f/2-\epsilon
\]

and requires injectivity of the fiber-to-ordinary map in the first excluded degree.

* At the maximal `(1,1,1,1)` face, `f=3`. Degrees zero and one remain. The exceptional degree-two map is the identity on cohomology of the compact torus.
* At `(2,1,1)`, `f=6`. Degrees zero and one remain. The exceptional degree-three group is zero.
* At `(3,1)` and `(2,2)`, `f=9`. Degrees zero and one remain. In both cases the exceptional degree-five group is zero.

Thus every required positive-weight comparison is injective. No critical equality is used, because `0<ε<1/2`.

Let `𝓑ε` be the restriction of the weighted QFC complex to the ideal configuration boundary

\[
Y_4=S^8/S_4.
\]

The local cone calculation proves that it has cohomology sheaves only in degrees zero and one.

## The coefficient attachment

Let `V₄` be the standard three-dimensional permutation representation, and let `π:S⁸→Y₄`. The two cohomology sheaves are

\[
\mathscr H^0(\mathscr B_\epsilon)
=(\pi_*\mathbb C)^{S_4}=\mathscr E_0,
\qquad
\mathscr H^1(\mathscr B_\epsilon)
=(\pi_*\mathbb C\otimes V_4)^{S_4}=\mathscr E_1.
\tag{1}
\]

Here the degree-zero attachment is canonical because every fiber is connected. For degree one, the finest torus is the relative phase torus `T⁴/T`, with cohomology representation `V₄`. At a collision partition with `n` blocks, the surviving relative phases are the block-constant ones, giving

\[
V_4^{\prod_jS_{m_j}}\cong\mathbb C^{n-1}.
\]

The local degree-one classes described above are exactly these phase classes, and their maps under refinement are induced by grouping and ungrouping cluster phases. Thus the attachment agrees with the invariant subspace attachment of the finite-pushforward sheaf; this is more than an equality of ranks.

For example, at `(2,2)` the invariant line has sign monodromy under exchange of the equal clusters, since the relative phase changes sign. This is also the action on `V₄^{S₂×S₂}`. At `(2,1,1)` the two residual circles form `V₄^{S₂}`, and at `(3,1)` the single relative circle forms `V₄^{S₃}`.

There may be extension or curvature data between the two sheaves in (1). No splitting of the derived boundary complex is assumed.

## Positive-weight middle cohomology

The finite-quotient calculation in [angular-extension.md](angular-extension.md) gives

\[
H^b(Y_4;\mathscr E_0)=
\begin{cases}\mathbb C,&b=0,\\0,&b>0,
\end{cases}
\qquad
H^b(Y_4;\mathscr E_1)=0\quad\text{for every }b.
\tag{2}
\]

Indeed, `H⁸(S⁸)` carries the sign representation of `S₄`, while neither the trivial representation nor `V₄` pairs with it to give an invariant. The standard representation also has no invariant vector in degree zero.

The hypercohomology spectral sequence for (1) therefore has no term in total degree six. In fact its only nonzero term is in degree zero, but only the consequence

\[
\mathbb H^6(Y_4;\mathscr B_\epsilon)=0
\]

is needed.

The relative exact sequence contains

\[
H_c^6(M_4;\mathbb C)
\longrightarrow
\operatorname{WH}^6_{\mathrm{QFC}}(M_4,+\epsilon)
\longrightarrow
\mathbb H^6(Y_4;\mathscr B_\epsilon).
\]

The first term is zero by the trivial-character Segal–Selby calculation. Consequently

\[
\operatorname{WH}^6_{\mathrm{QFC}}(M_4,+\epsilon)=0,
\qquad 0<\epsilon<1/2.
\tag{3}
\]

This is unreduced weighted cohomology: every closed form in this weighted complex has an actual weighted graph-domain primitive.

## Lower-charge reduced harmonic input

The nonmaximal boundary fibers needed for the decay theorem have zero reduced `L²` cohomology in the trivial sector.

For the charge-two quotient, the unique charge-two harmonic form on the strongly centered cover has odd deck character. The even quotient therefore has no reduced `L²` cohomology. Compact phase circles and products preserve this zero result. This deals with the `(2,1,1)` and `(2,2)` fibers after their phase quotients.

For the `(3,1)` fiber, one needs trivial-character charge-three vanishing. This can be obtained conditionally with the corrected weighted calculation rather than relying on the disputed weight table. On `M₃=X₃/μ₃`, the sole nonmaximal fiber is `N₂`, whose reduced `L²` cohomology is zero by the charge-two input. The maximal fiber is `T²`.

The KR decay conditions on charge three are then as follows. The maximal base is `S⁵/S₃`; the tested base degrees are two and three, where the finite-spherical coefficient model has no kernel. The only normal link has dimension two, and the maximal-to-submaximal condition tests only degree one, which also vanishes. The compatibility projection onto lower-face harmonic degrees is zero because the lower fiber has no harmonic kernel. Thus the decay theorem supplies a compatible representative with positive-weight gain. The corrected positive-weight degree-four group on `M₃` is zero, and the harmonic-to-primitive argument in the last section below, in dimension eight, proves the required conditional charge-three vanishing.

The finite cover `\widetilde N₃=S¹×X₃` and its `μ₃` quotient then give zero reduced `L²` cohomology for the centered `N₃` fiber. This establishes the lower-charge analytic input under the same geometric hypothesis, without assuming a high-charge conclusion.

## Charge-four decay condition

Use the decay theorem reproduced in the source as `qfb.12`, originating from Theorem 17.5 of the companion QFB-operator paper. Work on the deck quotient `M₄`, so no additional theorem for a character projector is required.

All nonmaximal fiber harmonic bundles vanish by the preceding section. The sole nonzero fiber harmonic bundle comes from the compact maximal torus `T³`, and its flat representation is

\[
H^*(T^3)=\Lambda^*V_4.
\]

It is finite dimensional. The other fiber harmonic spaces are zero and hence finite dimensional as well.

The required kernel checks can be listed completely.

| Pair in the decay theorem | Dimension tested | Required degree | Reason for vanishing |
| --- | --- | --- | --- |
| Maximal face with itself | Base dimension 8 | `3,4,5` | Sphere-quotient coefficient cohomology is supported only at degrees 0 and 8 |
| Maximal face over `(2,1,1)` | Link dimension 2 | `1` | This lower face is submaximal, so `qfb.12aa` applies; the middle link group is zero |
| Maximal face over `(3,1)` | Link dimension 5 | `2,3` | Normal sphere quotient has cohomology only at degrees 0 and 5, with the restricted coefficient representation |
| Maximal face over `(2,2)` | Link dimension 5 | `2,3` | The same finite normal-sphere argument applies |
| Any pair whose upper face is nonmaximal | Any | Every tested degree | Its coefficient harmonic bundle is zero |

The two-dimensional link is `RP²` with the coefficient representation restricted to the collision transposition. Every such representation splits into trivial and sign pieces; both have zero degree-one cohomology. The five-dimensional links are finite quotients of normal five-spheres by the corresponding stabilizers (`S₃` or `S₂×S₂`). Their finite-pushforward middle extensions have no cohomology in degrees two and three. With the spherical wedge metrics and their middle-extension domain, these are precisely the required vanishing `L²` harmonic groups.

This verifies `qfb.12a` and its weaker maximal/submaximal alternative `qfb.12aa`. For `qfb.12b`, every lower face `H_j` is nonmaximal and has an empty set `𝔓_j` of fiber harmonic degrees. Hence its projection `𝓟_ij` is zero, and the entire condition is automatic.

The decay theorem therefore supplies a compatible QFB metric `g′`, in the same uniform metric class, and a number `δ>0` such that

\[
\mathcal H^*_{(2)}(M_4,g')
\subset v^\delta L^2\Omega^*(M_4,g').
\tag{4}
\]

The product-type geometric assumption needed to apply that theorem is retained explicitly in the geometric hypothesis above.

## From weighted vanishing to the harmonic kernel

Choose

\[
0<\epsilon<\min(\delta,1/2).
\]

Let `ω` be an `L²` harmonic six-form for `g′`, and put `g_C=v²g′`. In dimension twelve and degree six, both the `L²` norm and the Hodge star are conformally unchanged. Thus `ω` is also an `L²` harmonic form for the complete QFC metric `g_C`.

The decay (4) places `ω` in the positive-weight QFC complex with weight `v^ε`. By (3), there is a graph-domain five-form `η` such that

\[
\omega=d\eta,
\qquad \eta\in v^\epsilon L^2\Omega^5(M_4,g_C).
\]

After normalizing `v≤1`, positive weight implies `η∈L²(g_C)`. Since `dη=ω∈L²(g_C)`, the primitive lies in the unweighted graph domain. Harmonic forms on this complete metric are orthogonal to the image of `d`, so

\[
\|\omega\|_{L^2(g_C)}^2
=\langle\omega,d\eta\rangle=0.
\]

Therefore `𝓗⁶_(2)(M₄,g′)=0`. Uniform metric equivalence transfers the vanishing through reduced `L²` cohomology to the quotient monopole metric. Pullback under the finite covering identifies quotient harmonic forms with the invariant harmonic forms on `X₄`, proving the proposed conditional conclusion

\[
\boxed{\mathcal H^6_{(2)}(X_4)_0=0.}
\]

The primitive used here is `L²` for the QFC metric. It need not be `L²` for the original QFB metric; the middle-degree conformal invariance is what makes this sufficient.

## Limitation

The proof is conditional on the full geometric compactification and its analytic metric structure. Its weighted calculation replaces a specific supplied table and therefore needs independent review before being treated as an established correction. The role of the KR general local and decay theorems is explicit; no proof of their general analytic machinery is claimed here.

The argument settles neither the unproved geometric input nor the other charges in the original question. It also does not convert the earlier `(4,2)` model argument into an unconditional result. Its concrete contribution is a complete positive-weight route for the charge-four trivial character, with the four local comparison maps and all decay-kernel conditions specified.
