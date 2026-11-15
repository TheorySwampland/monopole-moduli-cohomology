# Assembly of the model end

Status on 2026-11-15: the topological and metric assembly theorem below is proved directly under explicit escape, coverage, and singleton-fiber hypotheses. Its application to monopoles still requires the coherent normal-coordinate lift and model-cluster interpretation isolated in [global-model.md](global-model.md). This note supplies no missing lift by assumption. It explains how the actual compact core can be attached once the end map has one sheet, without assuming that the end is simply connected or assigning it an arbitrary filling.

The full [entry](../ENTRY.md) and [status](../STATUS.md) were reread. The local differential and averaging inputs are developed in [gluing-differential.md](gluing-differential.md) and [convexity.md](convexity.md). The final reduced-cohomology comparison is [model-transfer.md](model-transfer.md).

## Assembly theorem

Let \(C\) be a smooth connected noncompact manifold of dimension \(n\) with compact boundary \(B\). The boundary \(B\) is the finite inner boundary of a collar. The ideal fibred-corner boundary at infinity is not part of \(C\). Assume that \(C\) has a smooth proper exhaustion

\[
R:C\longrightarrow[0,\infty)
\]

with compact sublevel sets and that \(\{R>r\}\) is nonempty and connected for all sufficiently large \(r\). A connected source alone does not imply this last condition: a source with several ends must be treated component by component.

Let \((X,g)\) be a connected complete smooth Riemannian manifold of dimension \(n\), without boundary. Suppose

\[
F:C\longrightarrow X
\tag{1}
\]

is smooth up to \(B\), is a local diffeomorphism on \(C\setminus B\), and satisfies the following two conditions.

* **Escape.** Whenever \(R(z_j)\to\infty\), the sequence \(F(z_j)\) leaves every compact subset of \(X\).
* **Approximate coverage.** There are a compact set \(K_0\subset X\) and a finite constant \(L\) such that
    \[
    d_g(x,F(C))\le L\qquad(x\in X\setminus K_0).
    \tag{2}
    \]

Then there is a smooth compact domain \(K\subset X\), with \(F(B)\subset\operatorname{int}K\), such that \(E=X\setminus K\) is connected and

\[
F:F^{-1}(E)\longrightarrow E
\tag{3}
\]

is a finite covering. If one point of \(E\) has exactly one preimage, (3) is a diffeomorphism. It suffices to produce a sequence \(x_j\to\infty\) for which every sufficiently large \(j\) has a singleton fiber.

Suppose additionally that a smooth reference metric \(h\) is given on the source collar and

\[
c|v|_h\le |DF(v)|_g\le C_0|v|_h,
\qquad 0<c\le C_0<\infty,
\tag{4}
\]

outside a compact subset. When (3) has one sheet, one can attach a copy of an actual compact core of \(X\) to a smaller source collar and obtain a global smooth manifold \(M\), a metric \(h_M\), and a diffeomorphism

\[
\widehat F:(M,h_M)\longrightarrow(X,g)
\tag{5}
\]

with uniform upper and lower differential bounds. The metric \(h_M\) agrees with \(h\) near infinity. Thus any fibred-corner structure and QFB metric already constructed at the source infinity are retained. In particular, no smooth QFB extension of the actual metric is needed for the reduced \(L^2\) comparison.

All conclusions have an equivariant version for a prescribed finite deck group, provided the source data and \(F\) are equivariant. The proof does not use a fundamental-group calculation.

## Properness includes the inner boundary

Escape makes (1) proper. Indeed, for compact \(A\subset X\), an unbounded sequence of values of \(R\) on \(F^{-1}(A)\) would contradict escape. Thus \(F^{-1}(A)\) lies in a compact sublevel of \(R\); it is closed there, hence compact.

The inclusion of \(B\) is essential at this step. If only the open collar were retained, sequences approaching its finite inner edge could have images converging in \(X\), while possessing no source limit. Properness toward infinity does not alone make that open-collar map proper. After excluding \(F(B)\) on the target, the restriction in (3) has no such defect.

Let \(S=F(C)\). Properness implies that \(S\) is closed. Moreover,

\[
\partial S\subset F(B).
\tag{6}
\]

For if \(y\in S\) has an interior preimage, the local inverse theorem puts a target neighborhood of \(y\) in \(S\). Every boundary point of \(S\) must therefore have its preimages on \(B\).

For \(x\notin S\), any path from \(x\) to \(S\) crosses \(\partial S\). Consequently

\[
d_g(x,S)\ge d_g(x,F(B)).
\tag{7}
\]

If \(B\) is empty, (6) instead says directly that the nonempty image is both open and closed, hence all of \(X\). In the collar case \(B\ne\varnothing\), completeness and finite dimension make closed bounded neighborhoods of the compact set \(F(B)\) compact. Equations (2) and (7) imply

\[
X\setminus S
\subset K_0\cup\{x:d_g(x,F(B))\le L\}.
\tag{8}
\]

Thus the patched map is exactly surjective outside a compact set even though the assumed coverage is only within a bounded distance. This implication concerns distances to the image of the patched map. Coverage by unrelated local gluing images is useful only after their distance from the patched image has been bounded at corresponding source points.

## Connectedness and the number of sheets

Choose a smooth connected compact domain containing the right side of (8) and \(F(B)\) in its interior. Fill any bounded components of its complement. There are only finitely many complementary components: every one meets the compact smooth boundary, which has finitely many components. The bounded components have compact closure by metric properness. Their filling therefore gives another smooth compact domain \(K\) whose complementary components are all unbounded.

Properness gives an \(r\) with

\[
F^{-1}(K)\subset\{R\le r\}.
\]

Increase \(r\) so that \(\{R>r\}\) is connected. Its image lies in one component \(E_0\) of \(X\setminus K\). If another component \(E_1\) existed, exact surjectivity outside \(K\) would give

\[
E_1\subset F(\{R\le r\}).
\]

The right side is compact, contradicting the fact that \(E_1\) is unbounded. Hence \(E=X\setminus K\) is connected.

The restricted map (3) is proper, onto, and a local diffeomorphism. Each fiber is discrete and compact, hence finite. To obtain an evenly covered neighborhood of a point, take inverse neighborhoods of its finitely many preimages; properness excludes additional preimages over a sufficiently small target neighborhood. This proves that (3) is a finite covering. Its sheet number is constant on connected \(E\). A singleton fiber therefore gives a diffeomorphism.

This argument does not infer one sheet from a positive differential determinant or from local injectivity. Nor does it assume that \(E\) has trivial fundamental group. If the source has several ends, the argument applies after assigning source ends to target components, and a sheet count is needed on each target component.

## A checkable escape criterion

The abstract radial escape condition must detect every way to leave compact subsets of the source. A sufficient condition is a function \(D_{\mathrm{mod}}:C\to[0,\infty)\) with compact sublevel sets, a gauge-invariant function \(D_{\mathrm{act}}:X\to[0,\infty)\) bounded on compact subsets, and constants \(a>0\), \(b<\infty\), such that

\[
D_{\mathrm{act}}(F(z))\ge aD_{\mathrm{mod}}(z)-b.
\tag{9}
\]

The function \(D_{\mathrm{act}}\) need not itself be a smooth proper exhaustion. If \(R(z_j)\to\infty\), compact sublevels of \(D_{\mathrm{mod}}\) imply \(D_{\mathrm{mod}}(z_j)\to\infty\), and (9) prevents \(F(z_j)\) from remaining in a compact subset of \(X\).

For cluster models, a suitable candidate is the total spread of all terminal physical clusters after adaptive refinement. It must include internal degeneration as well as the motion of coarse cluster centers. The elementary weighted variance identity makes this bookkeeping compatible with grouping. Write

\[
p_i=C_A+y_i\quad(i\in A),\qquad
K_A=\sum_{i\in A}k_i,\qquad
\sum_{i\in A}k_i y_i=0.
\]

Then

\[
\sum_i k_i|p_i|^2
=\sum_A K_A|C_A|^2
+\sum_A\sum_{i\in A}k_i|y_i|^2.
\tag{10}
\]

Iterating (10) over a cluster tree retains each internal contribution. In a finite adaptive chart family whose terminal core data range over compact sets, the terminal core radii have a common finite bound. Uniform physical extraction of a positive-charge strong-field region near each terminal model center would then compare actual and model total spread up to an additive constant. For fixed total charge, the centered quadratic spread and the terminal diameter are equivalent up to fixed constants.

Two properties still have to be established for the chosen model lifts: bounded terminal spread and compact terminal core data must make the source parameters precompact, and every terminal model cluster must correspond to the extracted actual cluster. They are geometric statements about the source identifications, not consequences of the inverse function theorem.

An internal scale tending to infinity with a bounded coarse outer scale cannot simply be ignored. Either the hierarchy inequalities exclude that sequence in the chart, or adaptive refinement exposes the growing internal spread in (10). Likewise, divergence of the configuration does not imply that its smallest pair distance tends to infinity. [coverage.md](coverage.md) records this distinction and the failure of an inverse-distance-sum shortcut.

## Coverage of the patched image

Suppose local image recovery gives, for each sufficiently distant \(x\in X\), a source point \(z\in C\) and an active local gluing map \(\Psi_i\) such that

\[
d_g(x,\Psi_i(z))\le L_0.
\]

If the convexity construction gives

\[
d_g(F(z),\Psi_i(z))\le\varepsilon
\tag{11}
\]

uniformly whenever \(\Psi_i\) is active, then (2) holds with \(L=L_0+\varepsilon\). Exact local image recovery permits \(L_0=0\). Vanishing interpolation error is not needed for the properness-and-surjectivity theorem; it is needed in the finer extraction argument below if no protected all-unit patch is used.

The source point in this statement must belong to the assembled model and represent the recovered local physical parameters through its prescribed lift. An abstract collar plus separately covering physical charts does not supply that correspondence by itself.

## A protected all-unit patch gives one sheet

Fix generic centered unit positions \(a_1,\ldots,a_k\in\mathbb R^3\) with pairwise distinct entries and no permutation stabilizer, and let the phase data vary in the full prescribed all-unit phase torus. Let \(U\subset C\) be an actual open region of the assembled source with shape near \([a]\), sufficiently large common scale, and all these phases. Its coordinate descriptions must already be identified by the exact model cocycle. Quotienting equal-charge labels is allowed; replacing the strongly centered cover by its deck quotient is not.

Let \(\Psi_0:U\to X\) be the fixed-prescription all-unit gluing map. Assume it is injective on \(U\), as supplied by the proposed phase-saturated fixed-type result in [phase-chart.md](phase-chart.md). Reserve a smaller shape region \(U'\Subset U\) in the angular variables and choose the averaging partition so that the weight of \(\Psi_0\) is one there for sufficiently large scale. The intrinsic mean then satisfies

\[
F=\Psi_0\quad\text{on }U'.
\tag{12}
\]

Take \(z_j\in U'\) with positions \(R_j a_i\), \(R_j\to\infty\), fixed phases, and set

\[
x_j=F(z_j)=\Psi_0(z_j).
\tag{13}
\]

The decisive extraction statement is

\[
F^{-1}(x_j)\subset U'
\quad\text{for all sufficiently large }j.
\tag{14}
\]

Then (12) and injectivity of \(\Psi_0\) imply \(F^{-1}(x_j)=\{z_j\}\). Escape puts these points in the connected exterior \(E\) for large \(j\), proving one-sheetedness.

The geometric route can establish (14) by the following sequential criterion. For every sequence \(w_j\) with \(F(w_j)=x_j\), require that its compactified model limit lie in the open all-unit face, with shape \([a]\) and the prescribed phase-bundle interpretation. Since \(x_j\) escapes, \(w_j\) cannot remain in a compact subset of \(C\). Compactness of the source compactification then supplies a boundary-convergent subsequence. If a preimage outside \(U'\) existed for arbitrarily large \(j\), choose such a sequence; the criterion puts it inside \(U'\) eventually, a contradiction.

Here is the proposed physical verification of that criterion, conditional on the model-cluster interpretation of the normal-coordinate lift.

1. The finite adaptive compact-core family has a common core-radius bound and fixed-radius charge-detecting spheres. Exact-solution regularity converts the sufficiently small local physical comparison error into a collar comparison that preserves each eigenline degree. A fixed-radius compact core of charge greater than one cannot agree with the target in (13), whose unit strong-field regions are separated by distances comparable to \(R_j\). A matching ball contains at most one unit core and therefore has charge zero or one.
2. After exposing any degenerating internal core by model refinement, a genuinely hierarchical corner would exhibit a proper group of unit centers at a separation negligible compared with the total scale. The generic target in (13) has all pairwise distances comparable to that scale. Uniform cluster extraction therefore excludes such a corner.
3. The remaining limit lies in the open all-unit face. Matching the actual core centers recovers the normalized shape \([a]\). The full phase torus was retained in \(U'\), so this angular localization places every preimage in the protected region. A fixed phase trivialization or a quotient by the deck group must not be substituted for that full source region.

This protected-patch argument only needs localization in a fixed open angular region because \(\Psi_0\) is injective on the entire phase-saturated region. It does not need an absolute center error tending to zero. It still needs localization of every source preimage, with exact source identifications; equality of gluing outputs cannot be used to define those identifications after the fact.

## A quantitative alternative without a protected patch

There is another singleton-fiber criterion when the interpolation is used everywhere. Let

\[
j_R:B(0,2\delta)\longrightarrow C,
\qquad j_R(0)=z_R,
\]

be embedded normalized source charts with a radius \(\delta\) independent of \(R\). Suppose \(\Psi_R=\Psi_0\circ j_R\) is an injective target chart and

\[
f_R=\Psi_R^{-1}\circ F\circ j_R,
\qquad
\sup_{B(0,\delta)}\|Df_R-I\|\le\eta<1.
\tag{15}
\]

The expression is assumed to be defined on that ball. For \(v,w\) in its convex domain, integration along the straight segment gives

\[
|f_R(v)-f_R(w)|\ge(1-\eta)|v-w|.
\tag{16}
\]

Thus \(F\) is injective there. If all-preimage extraction gives

\[
F^{-1}(F(z_R))\subset j_R(B(0,\delta)),
\tag{17}
\]

the fiber is a singleton. Choosing \(F(z_R)\) makes existence automatic; choosing \(\Psi_0(z_R)\) instead requires an additional inverse-function or degree argument to prove existence.

For (17), relative shape convergence alone is insufficient. The recovered center errors must tend to zero in absolute normalized coordinates, and the phase errors must tend to zero in the actual phase bundle with its specified framing. A possible derivation is to exclude higher-charge compact cores by the preceding charge argument, match unit centers within a bounded absolute displacement, and then use the vanishing unit-chart interpolation errors in the framed extraction proof of [phase-chart.md](phase-chart.md). Its exterior estimate becomes

\[
\|dh_R\|_{L^2(\Omega_B)}\le C B^{-1/2}+o_R(1).
\tag{18}
\]

First taking \(R\to\infty\) at fixed \(B\), and then \(B\to\infty\), the capacity estimate fixes each limiting framing constant to one. Equality of the limiting framed unit cores then fixes both the absolute center displacement and the phase. Applied to an arbitrary offending preimage sequence, this proves (17), provided the canonical unit region is already embedded in the assembled source.

The finite deck action must be retained in this argument. An extraction only modulo \(\mu_k\) does not prove (17) for the specified strongly centered cover. One can instead recover the prescribed framing lift directly. An alternative is to prove a uniform positive displacement for every nontrivial deck translate along the generic unit family, using its phase translation together with the uniform embedded target chart, and then use equivariance and vanishing interpolation error. A pointwise phase-metric estimate alone does not exclude a shorter path through a different region of the actual space.

## Attachment of the actual compact core

Assume (3) has one sheet. Choose a larger smooth compact domain \(K_1\) such that

\[
K\subset\operatorname{int}K_1,
\qquad \partial K_1\subset E.
\]

A whole two-sided neighborhood \(V\) of \(\partial K_1\) lies in \(E\), so \(F^{-1}(V)\to V\) is a diffeomorphism. Set

\[
C_1=F^{-1}(X\setminus\operatorname{int}K_1),
\qquad B_1=F^{-1}(\partial K_1).
\tag{19}
\]

Then \(B_1\) is a compact smooth hypersurface disjoint from the original \(B\), and

\[
F:C_1\longrightarrow X\setminus\operatorname{int}K_1
\]

is a diffeomorphism of manifolds with boundary, with a prescribed two-sided collar. All source points discarded in passing from \(C\) to \(C_1\) lie in the compact set \(F^{-1}(K_1)\). In particular, no extra bounded source component changes the source germ at infinity.

Glue a copy of the actual core \(K_1\) to \(C_1\) through \(F|_{B_1}\), using this pulled-back collar. The resulting smooth manifold

\[
M=K_1\cup_F C_1
\tag{20}
\]

has the source fibred-corner compactification at infinity. Define \(\widehat F\) to be the identity from the copied core to \(K_1\), and \(F\) on \(C_1\). The collar construction makes it smooth with smooth inverse across the seam. It is a global diffeomorphism onto \(X\).

This construction uses the actual core topology. It does not assert that a previously chosen abstract cap has the right topology. Ordinary cohomology of the resulting model is therefore the ordinary cohomology of \(X\), while its structure at infinity is the one constructed on the collar.

To extend the metric, keep \(h\) on a smaller neighborhood of infinity, interpolate on a compact source collar to \(\widehat F^*g\), and use that pullback on the copied core. Convex combinations of positive quadratic forms stay positive. Equation (4) controls the infinite part, and compactness gives finite upper and positive lower bounds on the interpolation region. Thus (5) has global uniform differential bounds. Completeness of \(h_M\) follows from uniform equivalence with the complete metric \(\widehat F^*g\).

## Equivariance and coefficient

For a finite group \(\Gamma\), assume the original source collar, its identifications, and \(F\) carry the prescribed equivariant structures. Choose \(K\) and \(K_1\) invariantly: average a proper smooth exhaustion over \(\Gamma\), use a regular level, and fill bounded complementary components invariantly. The preceding compact-core attachment then glues the actual \(\Gamma\)-action on \(K_1\) to the source action on \(C_1\). The global diffeomorphism \(\widehat F\) is equivariant. If needed, average the metric extension over the finite group; the uniform comparison remains valid.

For sector flat bundles on the deck quotient, use the prescribed parallel identification over the exterior and the actual flat bundle on the copied core. The gluing preserves its holonomy representation. End identification alone does not justify substituting another extension of that line bundle through the core.

Consequently the smooth-comparison theorem of [model-transfer.md](model-transfer.md) applies character by character:

\[
\overline H^j_{(2)}(M,h_M)_p
\cong
\overline H^j_{(2)}(X,g)_p.
\tag{21}
\]

The actual metric need not extend to the source compactification. The QFB and weighted calculations can be performed on the reference metric, while (21) transfers their final unweighted reduced-cohomology conclusion.

## Remaining geometric input

The proof above reduces the end assembly to concrete outputs of the construction in [global-model.md](global-model.md): an assembled source collar with connected high radial tails; coherent physical parameter lifts; a controlled local diffeomorphism obtained by averaging; the uniform cluster interpretation needed for escape; bounded-distance coverage of that patched image; and the all-preimage extraction into the protected all-unit region, or the stronger absolute extraction in (17).

Given those inputs, properness, end surjectivity, one-sheetedness, actual-core attachment, and characterwise metric transfer are established here. The precise normal-coordinate lift remains a separate geometric task. No proof of the full noncoprime Sen statement is claimed by this note.

The degree and core-attachment sublemmas were developed with the `alf_scaling` subagent and coordinated with `geometry_route`. No repository input was changed and no commit was made.
