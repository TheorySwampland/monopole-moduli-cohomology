# Realizing a global comparison model

Continuation: [global-comparison.md](global-comparison.md) now gives a proposed closure of CL by a strengthened induction retaining open model charts. It defines the exact interior Jacobi transitions before using relative collar realization, then uses one direct compact-terminal gluing map per partition. The earlier gap formulation below is retained to explain why face agreement alone was insufficient. The new assembly retains the explicit local analytic dependencies and review status stated in that continuation.

Seventh-batch continuation: [collar-realization.md](collar-realization.md) supplies the abstract relative extension and thickening under a strict complete clean face diagram. [normal-calibration.md](normal-calibration.md) and [tree-basicness.md](tree-basicness.md) supply explicit and general calibrated normal identities. [end-assembly.md](end-assembly.md) formalizes the final attachment. The simultaneous physical interior lift remains the separate interface in the discussion below; these continuations do not silently promote CL to an established global construction.

Status on 2026-11-15: this note develops the abstract collar, quantitative patching, and end-attachment steps needed to turn the local gluing estimates into a global QFB comparison. It identifies one remaining realization statement: compatible lifts of the prescribed normal coordinates through every flag of boundary fibrations. Canonical many-body blowdown and ordered products supply substantial parts of that statement, but the simultaneous construction through all lower-core fibrations is not completed here. Accordingly no unconditional global compactification or global comparison is claimed.

The desired result is weaker than smooth asymptotics of the actual metric. It would suffice to construct a smooth compact manifold with fibered corners whose interior maps diffeomorphically to the actual centered space, with a smooth QFB metric uniformly equivalent to the pulled-back monopole metric. [model-transfer.md](model-transfer.md) explains the analytic transfer.

## What is already supplied abstractly

FKS does not provide a completed abstract monopole compactification independently of its announced theorem. In [the local source](../input/arxiv-1811.00601v2/source/mcasc.tex), §4.4, label `cpct.conj`, existence of the compactification and its IBF structure are included in the theorem whose proof is deferred. The paragraph at source lines 1993–1998 explicitly reaches only a formal boundary, assuming the lower products have already been compactified.

There are nevertheless three usable constructions.

* The resolved many-body spaces and their flag faces are constructed in §2. Theorem `thm.mbs.bhs`, with equations `e9.10.3.16` and `e3.29.8.18`, identifies all flag intersections as products of free boundaries of quotient vector spaces.
* The generalized Gibbons–Manton bundles are constructed in §4.3. Lemma `lem.GM.bdy`, equation `E:GM_boundary_ident`, identifies their restrictions at intermediate faces.
* The formal face identifications in §4.4, equations `surface1` and `surface2`, identify the two descriptions of a codimension-two face and its IBF projection.

For products of lower models, use the **interior-minimal ordered product**, not the Cartesian product compactification. Kottke–Rochon, [arXiv:2206.07262v3](https://arxiv.org/abs/2206.07262v3), constructs it by blow-up, proves its categorical associativity, and proves that a product QFB metric lifts to a QFB metric. The author-source labels are `T:fibcorn_product`, `T:phi_metric`, and `P:product_tbdf`. In particular, representative total defining functions can be combined by

\[
w=(v_1^{-2}+\cdots+v_m^{-2})^{-1/2}.
\tag{1}
\]

This version was inspected in `/tmp/sen-product2206/fcprodv2.tex`. The ordered product resolves the simultaneous internal escapes that a Cartesian product would leave unordered.

## The formal boundary and strict coherence

Assume inductively that lower-charge model compactifications exist, with smooth phase actions and interior comparison maps. For a proper partition `λ`, form the proposed boundary hypersurface

\[
H_\lambda=
\left(\mathcal T_{\lambda k}
\times_{\mathbb T^{\operatorname{row}(\lambda)}}
\overline M_\lambda\right)/\operatorname{Sym}_\lambda,
\tag{2}
\]

where `\overline M_λ` is the ordered product of the lower models. Its internal and base faces have the FKS formal identifications. The ordered-product face labels correspond to refinements in the individual factors; simultaneous refinements introduce exactly the additional ordered product faces.

Pairwise bundle isomorphisms alone would not give the higher cocycle needed here. Use one common physical pair-line construction over the resolved fine configuration space, as in [cluster-overlap.md](cluster-overlap.md) and the normalization in [face-diagram.md](face-diagram.md). The physical line is `TS²`, of Chern number two; an unqualified Chern-number-one Hopf line would not supply the strict antipodal permutation lift. A flag only groups these factors according to the first separating vertex. Tensor associativity and

\[
\sum_{i\in A,\,j\in B}k_i k_j=K_AK_B
\]

then give identifications for every flag. Ordered products are likewise associated through their canonical product isomorphisms. Thus this construction supplies a candidate **strict system of face identifications**, including the finite permutation quotients. Separately chosen parallel transports are not used as an exact cocycle.

## A collar realization lemma with its full input

The following elementary gluing statement specifies what must actually be constructed.

Suppose a finite family of compact manifolds with corners `H_i` has identified faces `H_I`, with strict identifications on all flags, and has the following compatible product data. Near each `H_I`, the collar of `H_I` inside `H_i` is

\[
H_I\times[0,\epsilon)^{I\setminus\{i\}},
\]

and all restriction maps identify the labeled normal coordinates literally. Require in addition that the product retractions respect the prescribed base and fiber projections. Then the family is the ideal boundary of a compact collar with an IBF structure.

**Construction.** Add the missing normal coordinate to each `H_i`. Near an open flag stratum use `H_I^\circ×[0,ε)^I`. Glue these charts using the given face collars and their labeled normal coordinates. On a triple overlap the coordinate maps agree because the input collar maps commute and the face identifications satisfy the strict cocycle. A point lying in `|I|` ideal hypersurfaces has an orthant chart with exactly those `|I|` normal coordinates. To check Hausdorffness, first work in compact closed subcollars and shrink their widths. Identifications occur only along the finitely many common flag charts; their graphs and finite compositions are closed. The resulting equivalence relation is closed, and the quotient is Hausdorff. The open orthant charts give its smooth structure. The IBF maps are the specified projections in those charts, so their compatibility is literal rather than inferred from topology.

The remaining finite boundary can be rounded to a smooth inner hypersurface. Indeed, compatible collar fields give a vector field increasing the product of ideal defining functions. A sufficiently small regular positive level of that product cuts off the collar. Its inner boundary is compact. Compact phase groups and finite permutation groups can be retained by invariant choices of the collar data and the cutoff level.

This proves the realization statement **with the product-data hypothesis**. It does not justify deleting that hypothesis. One can attempt to construct the product data inductively from deepest intersections: extend already prescribed product fields, lift base collar fields, and add vertical corrections. On overlaps these fields must preserve the prescribed normal coordinates and commute. Ordinary partitions of unity preserve linear tangency constraints, but do not automatically preserve commutators or a prescribed normal-scale calibration. The simultaneous construction for (2) is the remaining issue specified below.

## Canonical normal calibration

There is a useful way to avoid arbitrary normal shears. For a rooted cluster tree, let `C_A` be the charge-weighted center of a block `A`, and let `B` range over its children. The exact variance identity is

\[
\sum_i k_i|c_i-C_{\mathrm{root}}|^2
=\sum_{A\ \mathrm{internal}}
\sum_{B\ \mathrm{child\ of}\ A}K_B|C_B-C_A|^2.
\tag{3}
\]

It follows by applying the weighted variance decomposition at each node; the intermediate center terms telescope. Hence different tree descriptions of the same fine positions are related by one linear change of weighted Jacobi coordinates. It is orthogonal for the quadratic form in (3), independently of separation ratios.

The many-body blowdown resolves these linear configuration maps. Its inverse radial and ratio variables give the correct position normal coordinates. For the internal products, use (1). If `x` is the new outer boundary coordinate and `w` is the total defining function of the fiber, choose

\[
v=xw,\qquad R_{\mathrm{outer}}=v^{-1},
\qquad R_{\mathrm{fiber}}=w^{-1}.
\tag{4}
\]

Thus `x=R_fiber/R_outer`, rather than the inverse outer radius itself when the fiber also escapes. At a two-scale corner, one may write `r=1/x₁`, `R=1/(x₁x₂)`. Multiple internal scales are combined by the associative sum of squares in (1). Equations (1), (3), and (4) are compatible candidates for all normal-coordinate changes.

The comparison derivative is measured in the QFB frame. In one conic direction, `x²∂_x` is a physical unit radial displacement and `x∂_ω` is a physical unit angular displacement. Therefore the linear Jacobi-coordinate changes have uniform frame bounds; estimates do not acquire a factor equal to the largest separation. The ordered-product tangent-bundle theorem supplies the corresponding statement for internal factors.

Face agreement by itself would not suffice. For example,

\[
x_1'=x_1(1+x_2),\qquad x_2'=x_2
\]

is smooth and restricts to the identity on both boundary faces. Nevertheless, with `r=1/x₁` and `R=1/(x₁x₂)`, it changes `R` by approximately `−r`. This can be unbounded even when `r/R→0`. Thus a generic formal-boundary thickening cannot simply be fed into the physical overlap estimate. The canonical blowdown calibration is substantive.

## The outstanding collar lift statement

Here is a precise finite target, denoted **CL**. For every prescribed `ε>0`, construct the product collars for (2), with the normal functions calibrated by (1)–(4), and a finite cover `U_T` of a sufficiently small resulting ideal collar. On its interior construct maps `β_T` into the resolved tree parameter domains such that:

1. The leaf core data lie in fixed compact families, the required hierarchical separation inequalities hold, and the maps use the common fine Gibbons–Manton bundle.
2. For a smooth QFB model metric `g₀`, the tree reference metrics satisfy `C^−1g₀≤β_T^*g_T≤Cg₀`, uniformly at every corner. A subordinate partition `χ_T` has `Σ|dχ_T|_(g₀)≤Λ<∞`.
3. Put `f_T=Ψ_T∘β_T`. On every overlap, after parallel transport along the short target geodesic,

    \[
    d(f_T,f_U)\le\epsilon,
    \qquad
    \|Df_T-\operatorname{PT}Df_U\|_{g_0\to g}\le\epsilon.
    \tag{5}
    \]

    The constants are uniform on the finite cover, and `ε(1+Λ)` can be made arbitrarily small by choosing the relevant separation thresholds.

4. A model sequence approaching any ideal face maps under every applicable `f_T` to monopoles with some cluster separation tending to infinity. The actual large-separation cover is represented by these same model parameter domains, with a finite reserve in the core and separation coordinates.

The local estimates in [cluster-overlap.md](cluster-overlap.md) give (5) **once these parameter lifts have been made compatible**. The weighted Jacobi identity proves the position part of their consistency. The ordered-product theorem handles the product radial classes, and the common Hopf construction handles the phase cocycle. The remaining verification is that these choices extend together through every internal/base flag of (2), using the lower model collar charts, while keeping (4) and the fiber projections compatible. This is a specific normal-coordinate realization problem; it is not a request for new full asymptotic expansions of the monopole metric.

An inductive strategy is to use smooth lower-model collar maps for the abstract transition, and only afterward insert the actual lower comparison map into `β_T`. Replacing a smooth model collar map by an actual inverse gluing transition would be incorrect: the latter has only the metric-scale estimates presently available and has not been shown smooth at the ideal boundary. The induction must keep these two maps distinct.

## Global patching once CL holds

The actual end has a uniform convexity scale by [convexity.md](convexity.md). On a common sufficiently small convex ball define

\[
F(z)=\operatorname*{argmin}_y
\frac12\sum_T\chi_T(z)d(y,f_T(z))^2.
\tag{6}
\]

The mean is intrinsic and unique. It is independent of the auxiliary reference chart used to describe the ball. It is equivariant when the local maps and partition are equivariant under the global framing action or finite deck action.

Let `L` bound the local differentials, `K` the target sectional curvature, and `η` the derivative discrepancy in (5). Differentiating the mean equation gives, relative to any active map,

\[
\|DF-\operatorname{PT}Df_T\|
\le C\bigl(\eta+K\epsilon^2L+\epsilon\Lambda\bigr).
\tag{7}
\]

The last term is exactly the derivative of the partition. With the local lower differential bound and the smallness in CL, (7) makes `F` a local diffeomorphism and gives a uniform upper and lower metric bound. No boundary differentiability of the actual metric is used. A smooth positive QFB metric can be chosen on the abstract collar from the local ordered-product metrics and compatible connections; all such choices on a fixed compact model are uniformly equivalent.

## Properness, degree, and attachment

These steps do not require guessing a filling of the formal boundary.

Keep the compact inner boundary of the model collar. A global radial exhaustion must detect **every** ideal face, for example the reciprocal of a total defining function. An inverse minimum-separation function from one chart is not a replacement: internal or outer scales can escape while that minimum stays bounded.

By CL(4), a sequence approaching the ideal boundary has an applicable local gluing image escaping every compact actual set. Since `F` stays within `O(ε)` of it, `F` also escapes. Completeness of the actual metric makes bounded neighborhoods of compact sets compact. Thus `F`, with its inner boundary included, is proper. Actual local recovery and the finite cover put every sufficiently distant actual point within a uniform distance of `F`'s image. The boundary of that image is contained in the image of the compact inner boundary, since `F` is open at interior points. Properness therefore implies that the image contains the complement of a compact actual set. These statements are formalized in [end-assembly.md](end-assembly.md).

The formal boundary is connected: the all-unit-cluster face is connected, and every other face meets it through refinements. A sufficiently thin connected model tail avoids the preimage of any fixed actual compact set. Together with properness and coverage at infinity, this leaves one unbounded actual component; other missed or bounded components can be absorbed into a compact set. Above that end, the proper local diffeomorphism is a finite covering.

To determine its degree, choose actual monopoles `q_R` with all unit-charge centers `R a_i`, where the fixed configuration `(a_i)` is generic and all pair distances are comparable. Keep the full phase torus in this free-face patch. Arrange `χ₀=1` on a smaller patch of the open free face, so there `F` is the single fixed all-unit gluing map.

Every sequence of preimages of `q_R`, with `R→∞`, approaches the ideal boundary. A limit with a bounded higher-charge leaf core contradicts the all-unit separation. A genuine hierarchical corner contradicts the comparability of all pair distances. Cluster extraction therefore forces the limit into the open free-face patch at shape `(a_i)`. Framed extraction retains the phase, as proved in [phase-chart.md](phase-chart.md). Thus all preimages eventually lie in the one intrinsic all-unit chart, where fixed-partition injectivity gives exactly one preimage. The covering degree is one.

Cut the actual end along a smooth compact hypersurface outside the exceptional compact set. Its preimage is compact and smooth because `F` is a local diffeomorphism. Attach the actual compact core using the resulting boundary diffeomorphism. This gives a compact manifold with corners whose ideal boundary is the constructed formal boundary and whose interior comparison is a global diffeomorphism. The compact attachment does not affect uniform metric equivalence. Global framing equivariance permits quotienting the phase circle and lifting the finite strongly centered cover; the deck normalization is the one in [strong-centering.md](strong-centering.md).

Alternatively, if a complete connected global model and a globally defined local diffeomorphism are obtained before this end argument, a uniform lower differential bound gives the covering property directly by finite-length path lifting. For a simply connected target, that covering is a diffeomorphism. This shortcut does not apply to the unfilled collar, which has an inner boundary.

## Current conclusion

There is now an explicit assembly mechanism after CL: intrinsic mean, quantitative derivative estimate, proper end covering, degree one in the generic all-unit region, and attachment of the actual compact core. The complete actual metric need not acquire a smooth boundary expansion.

What remains unproved in this note is CL's simultaneous normal/fiber realization on the inductive formal boundary. FKS supplies the face pattern, not that missing actual or abstract collar theorem. The new weighted Jacobi and ordered-product calibration identifies how to attempt the realization and why arbitrary collars are inadequate. Completing that finite all-flag construction would activate the assembly argument above; treating it as a generic atlas theorem would leave the central gap unchanged.
