# Critical QFC mode and collision residue

## Status

This continuation examines what replaces the ordinary cone truncation when a zero-weight QFC mode is critical, or when the fiber comparison map is not injective. It produces explicit local Hilbert-complex calculations, a residue description of the first three-cluster coefficient mode, and a concrete obstruction to a naive higher-gcd truncation. It does not establish a new monopole vanishing theorem.

The entry was reread in full for this batch. The geometric and uniformity hypotheses remain those described in [the gcd-two note](gcd-two.md); that note is a provisional conditional route, not an input theorem about the actual metric.

The spherical extension developed here for three clusters is generalized to every number of primitive clusters in [angular-extension.md](angular-extension.md). That note proves the finite-quotient extension theorem and identifies the still-missing filtered analytic comparison.

The subsequent [weight-threshold calculation](weight-threshold.md) and [small-charge recalculation](weight-recalculation.md) revise the use of KR Lemma 6.6 below: its stated nonzero fiber kernel is a source claim under reconsideration, not an established input to the continuing argument. The abstract trace injection and critical half-line calculations remain independent of that claim. [trace-extension.md](trace-extension.md) adds a concrete norm estimate for a modeled trace class.

The main source is [Kottke–Rochon](../input/arxiv-2103.16655v3/source/QFBL2.tex), particularly the radial inverse `wl2.27`, Lemmas `sa.1`–`sa.3`, the trace calculation `cs.1`, the ordinary-class vanishing `cs.2`, and the obstruction `ce.1`. The torus arithmetic and phase model are in [the cluster note](cluster.md). The calculations below retain the distinction between unreduced cohomology and the reduced cohomology represented by harmonic forms.

## The critical half-line

On a QFC cone with compact fiber of dimension `f`, let `α` be a fiber harmonic form of degree `j=f/2`. Set `t=−log v`. The coefficients of `u(t)α` and `u(t)dt∧α` have ordinary `L²(dt)` norms at weight zero. The critical radial complex is therefore

\[
0\longrightarrow H^1([0,\infty))
\overset{D}{\longrightarrow}L^2([0,\infty))\,dt
\longrightarrow0,
\qquad Du=u'\,dt.
\]

There is no trace restriction on the degree-zero domain; this is the absolute de Rham endpoint convention. The following properties are direct.

* `ker D=0`, since a nonzero constant is not in `L²` on the half-line.
* The adjoint has the degree-one endpoint condition, so `ker D*=0`. Hence the range of `D` is dense.
* The range is not closed. For example, `f(t)=(1+t)⁻¹` is in `L²`, but any primitive is `log(1+t)+C`, which is not in `L²`.
* Nevertheless, `f dt` lies in the closure of exact forms. If `χ` equals one near zero and vanishes for arguments at least two, derivatives of `χ(t/R)log(1+t)` converge to `f` in `L²`; the extra term has norm bounded by a constant times `log R/√R`.

Thus the unreduced degree-one quotient is nonzero and the reduced quotient is zero. There are in fact infinitely many independent unreduced classes: choosing distinct exponents `1/2<α<1` gives `f_α(t)=(1+t)^{-α}`, and the slowest-decaying term in any nonzero finite linear combination has a non-`L²` primitive.

This is a nonclosed-range defect, not a family of local harmonic forms. Consequently an unreduced character sheaf at weight zero cannot simply be assumed finite dimensional at a critical face.

For comparison, on `L²(e^{2εt}dt)` with `ε>0`, the inverse is

\[
u(t)=-\int_t^\infty f(s)\,ds,
\qquad \|u\|_{\epsilon}\le\epsilon^{-1}\|f\|_{\epsilon}.
\]

For `ε<0`, integration from zero is a bounded right inverse and the kernel consists of constants. Crossing zero changes a tangential coefficient class into a radial range defect; it does not create a zero-weight harmonic class by itself. Relative endpoint conditions would change this elementary complex and must not be substituted silently.

## A trace defect beyond cone truncation

Let `Z` have dimension `f` and let

\[
\mathcal V=\{(v,z):0<v<\delta w(z)\}
\]

be the KR truncated-product neighborhood. Suppose

\[
j-1<f/2-a\le j.
\]

For closed conormal forms in the setting of KR Lemmas `sa.3` and `cs.2`, restriction to `v=δw(z)` defines the trace class

\[
\operatorname{Tr}[\omega]
\in\operatorname{WH}^j_{\mathrm{QFC}}(Z,a').
\]

KR’s ordinary-class argument shows that this trace lies in

\[
K^j(Z,a')=
\ker\left[
\operatorname{WH}^j_{\mathrm{QFC}}(Z,a')\longrightarrow H^j(Z)
\right].
\]

Their radial homotopy also gives an injection

\[
\operatorname{WH}^j_{\mathrm{QFC}}(\mathcal V,a)
\hookrightarrow K^j(Z,a').
\tag{1}
\]

Indeed, if the trace class is zero, choose a weighted fiber primitive `η`. The constant-in-`v` extension of `η` is integrable because its degree is `j−1<f/2−a`. Adding it to the radial primitive in `cs.1` gives an admissible primitive for `ω`.

The map in (1) should not be declared surjective without an extension estimate. A fiber class in `K^j` is ordinarily exact, but its ordinary primitive may grow too quickly to produce a form on the truncated product. The image consists of kernel classes that admit the required radial extension. This identifies an explicit analytic question: characterize the extendable part of `K^j` and its restriction to neighboring faces.

For charge four and the trivial character, the `(3,1)` fiber is the setting of KR Lemma 6.6: `f=9` and `j=5`. The source asserts that `K^5(N₃,+ε)` has dimension at least two; the corrected weight calculation linked above instead gives a proposed zero group under the compactification hypothesis. Formula (1) remains a general description of where an additional local cohomology sheaf could occur. Neither automatic radial extension nor survival as a monopole harmonic class follows from a nonzero fiber kernel in a model where one is present.

## Three primitive clusters

Take

\[
k=3q,\qquad p=3r,\qquad \gcd(q,r)=1,
\qquad h=2k-2,
\qquad I=2(k-3)=h-4.
\]

After the nonresonant torus contractions, the surviving partition types are `(2q,q)` and `(q,q,q)`. In the finest primitive-cluster channel, the internal product degree is `I`. The relative torus is two dimensional and its degree-one cohomology is the standard two-dimensional representation `V` of `S₃`.

The finest fiber has dimension

\[
f=4(k-3)+2=2I+2,
\qquad f/2=I+1.
\]

Hence torus degree one is precisely critical. Its tangential degree is `I+1=h−3`; the radial unreduced defect occurs in degree `I+2=h−2`. An ordinary base class of degree two with coefficients in `V` would put that defect in the target total degree `h`.

It is therefore insufficient to observe that `V` has no invariant vectors. The relevant base cohomology with coefficients in `V` is nonzero.

## Curvature does not remove the first coefficient class

Let `eᵢⱼ=−eⱼᵢ` be the degree-two ordered-configuration classes. For three points, write

\[
a=e_{12},\quad b=e_{13},\quad c=e_{23},
\qquad ab-ac+bc=0.
\]

The degree-two representation is `V ⊕ sgn`, and therefore

\[
\left(H^2(\operatorname{Conf}_3(\mathbb R^3))\otimes V\right)^{S_3}
\cong\mathbb C.
\]

A generator is

\[
\Theta=\sum_{i<j}e_{ij}\otimes(\theta_i-\theta_j),
\qquad \theta_1+\theta_2+\theta_3=0.
\tag{2}
\]

The Gibbons–Manton curvature, up to a common nonzero normalization, is

\[
c_1=a+b,\qquad c_2=-a+c,\qquad c_3=-b-c.
\]

In the torus-bundle Koszul model, `Dθᵢ=cᵢ` and

\[
D\Theta=\sum_i c_i^2
=2(ab-ac+bc)=0.
\]

There is no invariant incoming term in `H⁰⊗Λ²V`, since `Λ²V=sgn`. Thus the first invariant curvature differential does not kill (2). Any vanishing mechanism must use the collision extension, reduced-range information, or additional analysis.

## The collision residue is explicit

Remove translation and scale from the ordered three-point configuration. Its completion before deleting collisions is a sphere

\[
S^5\subset\mathbb R^3\otimes V.
\]

The collision set `Σ` is the disjoint union of three fixed two-spheres `Σ₁₂`, `Σ₁₃`, and `Σ₂₃`. A transposition fixes its collision sphere pointwise and acts antipodally on the three-dimensional normal space. Accordingly, the quotient collision stratum in this explicit linear model is `S²`, and its normal link is `RP²`.

Write `B̃=S⁵\Σ`. The `S₃` action on top cohomology of `S⁵` is the sign representation, since its action on `R³⊗V` has determinant `(det V)³=sgn`. Hence

\[
\left(H^*(S^5)\otimes V\right)^{S_3}=0.
\]

The Thom isomorphism for the codimension-three collision spheres and the relative long exact sequence give residue isomorphisms

\[
\begin{aligned}
H^2(B̃;V)^{S_3}
&\overset{\operatorname{Res}}{\cong}
H^0(\Sigma;V\otimes\operatorname{or}\nu)^{S_3}
\cong\mathbb C,\\
H^4(B̃;V)^{S_3}
&\overset{\operatorname{Res}}{\cong}
H^2(\Sigma;V\otimes\operatorname{or}\nu)^{S_3}
\cong\mathbb C.
\end{aligned}
\tag{3}
\]

At `Σᵢⱼ`, the normal orientation representation is the sign of the stabilizing transposition. The vector `θᵢ−θⱼ` has the same sign, so their tensor is invariant. With a normalized angular generator,

\[
\operatorname{Res}_{\Sigma_{ij}}\Theta
=\theta_i-\theta_j.
\tag{4}
\]

Thus the degree-two and degree-four ordinary coefficient classes are entirely collision residues. They do not extend as nonzero classes across the collision spheres in the finite-cover spherical model.

The same fact is visible analytically. Near a pair collision, let `ρ` be the normal radius. The angular two-form has pointwise norm of order `ρ⁻²`, while the three-dimensional normal volume is of order `ρ²dρ`. Its squared norm therefore contains

\[
\int_0^\epsilon\rho^{-2}\,d\rho=\infty.
\]

The sign coefficient allows the class to descend through the transposition; it does not cure this divergence.

## A concrete candidate for the angular extension

Let `π:S⁵→S⁵/S₃`. Consider the coefficient complex

\[
\mathscr E_V=(\pi_*\mathbb C_{S^5}\otimes V)^{S_3}.
\tag{5}
\]

On the collision-free locus it is the desired rank-two local system. At a pair collision, `V` restricts to `1⊕sgn` under the stabilizer. The link `RP²` has degree-zero cohomology in the trivial summand and degree-two cohomology in the sign summand. The middle cone extension keeps the former and removes the latter. This agrees with the local stalk of (5), which is `V^{S₂}` in degree zero.

This local calculation identifies (5) as the natural middle extension in the finite spherical quotient model. Its global cohomology is zero by finite averaging and the preceding representation calculation. Equivalently, smooth invariant `V`-valued forms on the sphere have no harmonic kernel and have a positive spectral gap.

Tensoring this acyclic angular Hodge complex with the critical half-line complex removes the scalar threshold: the squared product operator is bounded below by the positive angular gap. This explains concretely how collision behavior can eliminate the apparent degree-two coefficient mode.

The needed monopole comparison is now specific: prove that the effective coefficient domain selected by the coupled QFC operator at the `(q,q,q)` face is the middle extension (5), after incorporating the `(2q,q)` face and the internal cluster complexes. The finite spherical model does not itself prove this domain identification.

## Relation to the merged pair

The residue in (4) has a useful interpretation in the two-cluster geometry. In the `gcd=2` pair problem, write `s₂=4q−4` for the degree of the primitive internal product. The relative boundary generator

\[
\eta_1\wedge\eta_2\wedge e_{12}\wedge(\theta_1-\theta_2)
\]

has degree `s₂+3`. It is exchange-even, because the angular class and relative phase one-form are both exchange-odd. The ordinary relative sequence identifies this boundary class with the compact-support class in degree `s₂+4` of `X_{2q}` in the selected noncoprime character: the adjacent ordinary cohomology groups vanish by Segal–Selby.

Accordingly, a prospective cancellation at the `(2q,q)` face is not an unspecified sign. It is the connecting homomorphism from the inner pair boundary class to its compact-support class. Matching that connecting map to the QFC trace defect and the actual metric domain is an analytic extension problem. This is a plausible way to retain the classes responsible for failed fiber injection and then account for them through neighboring strata.

## A higher-gcd obstruction to naive truncation

The configuration calculation in the parallel route gives, for six primitive clusters, the invariant dimensions

\[
\begin{array}{c|c}
(\text{base degree},\text{torus degree})&\text{dimension}\\\hline
(6,3)&3\\
(8,2)&3\\
(10,1)&1.
\end{array}
\]

The curvature differential has bidegree `(2,−1)`. Its incoming and outgoing arrows at the middle candidate are therefore

\[
\mathbb C^3_{(6,3)}\longrightarrow
\mathbb C^3_{(8,2)}\longrightarrow
\mathbb C_{(10,1)}.
\]

The strict zero-weight cone cutoff retains torus degrees `a<5/2`, so it removes the incoming degree-three term. The outgoing map has rank at most one, leaving a kernel of dimension at least two in this naive truncated Koszul page. This conclusion does not require computing its exact rank.

Thus adding only the curvature differential to the bare cutoff cannot prove vanishing in this first higher case. Collision extension terms, the derived effect of the discarded incoming degree, or further differentials must enter. This supplies a useful test for any proposed all-gcd complex: if it contains only the strict lowest-half torus powers and their outgoing curvature maps, it already retains an unexplained middle candidate at `d=6`.

## Next analytic step

For `d=3`, the most concrete next step is to construct the effective coefficient domain through a pair collision and prove it equals (5). This should use the merged-pair connecting map and the vanishing of its reduced internal harmonic sector, while preserving the nonclosed-range information of the critical radial complex until the angular gap is established.

For `k=4,p=0`, the corresponding next step is different: characterize the image of the trace injection (1) for `Z=N₃`, and compute its connecting map into the neighboring `(2,1,1)` and `(1,1,1,1)` strata. KR’s noninjectivity shows which classes require attention but does not determine that image or its global survival.

Neither continuation can be replaced by a claim that local reduced acyclicity automatically gives an exact fine sheaf. At weight zero, closure and localization require estimates; the half-line example exhibits the reason.
