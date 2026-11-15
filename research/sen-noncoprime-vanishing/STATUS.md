# Noncoprime Sen vanishing research status

Updated 2026-11-15 after the third research batch. The specified proposition remains unresolved: no unconditional high-charge vanishing theorem or counterexample has been obtained. The original scope remains every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\), including \(p=0\). The full [entry](ENTRY.md) was reread on resumption.

## Latest result

[The charge-four note](work/charge-four.md) now gives a proposed conditional proof of

\[
\mathcal H^6_{(2)}(X_4)_0=0.
\]

It retains the announced FKS compactification and compatible metric geometry. The proof uses positive-weight QFC cohomology and checks all conditions of the KR decay theorem on the deck quotient; it does not assume an unproved zero-weight endpoint argument. This is a result in one charge and one character, awaiting independent review, and leaves the original all-charge question open.

The new route began with a [direct weight-threshold calculation](work/weight-threshold.md): on the charge-two fibered cusp, a constant belongs to \(x^aL^2\) exactly when \(a<1/2\). This contradicts the full interval asserted in the supplied source's small-charge table. [Recalculating the shifted weights](work/weight-recalculation.md) gives corrected centered charge-two groups and, under the compactification hypothesis,

\[
\operatorname{WH}^5_{\mathrm{QFC}}(N_3,+\epsilon)=0
\qquad(0<\epsilon<1/2).
\]

Thus the specific nonzero fiber obstruction asserted in KR Lemma 6.6 is now a source claim under correction, rather than an established barrier in this research record. [The genuine product-fiber calculation](work/product-fiber.md) also gives \(\operatorname{WH}^4(Z_{22},+\epsilon)_0=\operatorname{WH}^5(Z_{22},+\epsilon)_0=0\). Together these supply the four local comparisons in the charge-four argument. The degree-zero discrepancy is a direct integrability calculation; the subsequent corrected comparisons are proposed derivations retaining their stated geometry.

There is separate progress toward removing geometric assumptions. [minimum-separation.md](work/minimum-separation.md) derives a position-independent physical-space inverse

\[
\|Qf\|_2\le C\|f\|_{6/5}
\]

from the Bogomolny Weitzenböck identity and constructs gluing backgrounds whose defects are \(O(r^{-1})\), \(O(r^{-1/2})\), and \(O(r^{-3/2})\) in \(L^{3/2}\), \(L^{6/5}\), and \(L^2\), respectively. Here \(r\) is the smallest cluster separation; the constants do not depend on the ratio of largest to smallest separation. The nonlinear correction and phase/internal derivatives are controlled, and an approximate orthonormal tangent frame is obtained at the constructed solutions. These derivations also await review. Full derivative identification, coverage, injectivity, and the exact centered/deck coordinates remain missing.

[coverage.md](work/coverage.md) proves an adaptive finite cover with arbitrary core-dependent separation thresholds and isolates the gauge-compatible global Sobolev reconstruction needed to identify that cover with the gluing images. It also records why a lower bound on a sum of inverse separations cannot be used to bound the configuration diameter.

## Current reduction

The cluster-phase argument admits a useful refinement beyond the coprime case. Set

\[
X_k=\widetilde{\mathcal M}_k^0,\qquad h=2k-2,\qquad
d=\gcd(k,p),\qquad q=k/d.
\]

For a partition \(\lambda=(k_1,\ldots,k_n)\), let \(g_\lambda=\gcd(k_1,\ldots,k_n)\). The bounded phase homotopy contracts the character complex unless

\[
k\mid p g_\lambda
\quad\Longleftrightarrow\quad q\mid k_j\ \text{for every }j.
\]

Thus the partitions not eliminated by this argument are precisely the proper partitions of \(d\), with every part multiplied by \(q\). The group arithmetic is proved directly; its use for the monopole \(L^2\) complex requires the controlled cluster action. A surviving partition is a possible analytic channel, not an assertion that a harmonic state exists there.

When \(d=2\), only \((q,q)\) remains. [The original gcd-two note](work/gcd-two.md) gives a proposed conditional QFC argument. The second batch supplies a more explicit bounded-primitive implementation, described below. Both retain an unproved uniform geometric estimate on the actual transition region. The proposed arguments await independent review; neither proves the original proposition.

## New analytic mechanism

[Compensated excision](work/transition.md) shows that a bounded character contraction \(K\) on the region to be discarded can be combined with a cutoff \(\rho\) through

\[
B=\rho K,\qquad
\Pi=1-dB-Bd=(1-\rho)-d\rho\wedge K.
\]

The conformal factors in the cutoff derivative and contracting vector field cancel. Consequently the construction can localize the graph complex to a compact internal core without requiring separately bounded QFC cutoff gradients. This removes one technical obstacle from the first batch, subject to the actual bounded phase action.

[The symmetry calculation](work/symmetry.md) then removes the entire internal-harmonic, relative-circle-zero component of an invariant middle-degree form on the two-cluster model. The remaining relative degree is two; every rotationally invariant circle-zero relative two-form is exchange-odd, while the internal line is exchange-even. Relative Hodge contraction on the compact core and Fourier contraction on the circle give a bounded primitive directly. Uniform metric equivalence suffices; no harmonic expansion or exponential-decay argument is required for this model step.

For \((k,p)=(4,2)\), the internal charge-two input is established. The unresolved application is to realize the phase contractions and equivariant bundle transfer with uniform bounds on the actual \(2+2\to2+1+1\) transition, including its overlap with further splitting. The new minimum-separation estimates control constructed gluing families; the remaining passage to actual end charts is specified in the latest result above.

## Higher gcd and heat model

[The exact configuration calculation](work/configuration.md) disproves the proposed shortcut that ordinary configuration cohomology and the lowest-half torus cutoff always vanish. The first surviving term is

\[
\dim\left(H^8(\operatorname{Conf}_6(\mathbb R^3))\otimes\Lambda^2V_6\right)^{S_6}=3.
\]

After the incoming torus-degree-three term is discarded, the outgoing curvature map has target dimension one, leaving at least two unexplained candidates. The degree-two family has an elementary formula; exact rational computation through \(d=24\) is retained with its [program](work/configuration/character.py) and [output](work/configuration/result.json). These are ordinary model cohomology computations, not monopole harmonic dimensions.

[The critical-mode calculation](work/critical.md) identifies the three-cluster coefficient classes as collision residues. A spherical middle extension removes those classes, but the actual QFC domain has not yet been identified with that extension. A zero-weight radial complex can have dense, nonclosed range and nonzero unreduced cohomology while its reduced cohomology vanishes; this distinction must survive localization.

[The angular-extension theorem](work/angular-extension.md) gives a general target for that comparison. On \(Y=S^{3d-4}/S_d\), the finite-quotient middle extensions \(\mathscr E_a\) of the coefficient systems \(\Lambda^aV_d\) satisfy

\[
H^{2d-2-a}(Y;\mathscr E_a)=0
\qquad(0\le a\le d-1).
\]

Their collision stalks match the residual phase-torus representations, and the discarded link terms have exactly the degree shift of merged-cluster compact-support cohomology. This is an abstract angular result with a derivation, not a monopole comparison theorem. The QFC cutoff varies across collision strata, so a filtered analytic identification is still required.

[The free heat model](work/heat-model.md) now has an exact integrated outer flux of \(-1\) for every number of identical primitive clusters, including the circle and permutation action. The transfer to the actual monopole operator remains unproved: convergence on rescaled annuli does not settle the limiting core domain or the large-time tail. [The resolvent note](work/resolvent.md) verifies the angular spectral criterion of a candidate compact-fiber low energy theorem, while retaining its metric-order and operator-reduction assumptions.

The third batch adds [explicit collision maps](work/collision-complex.md) and a [two-radial trace estimate](work/trace-extension.md). They show how an excluded primitive can create an ordinarily exact weighted class, and how such a modeled fiber class can nevertheless fail to extend to an outer cone. A formal mixed compact-pair candidate is removed by the corrected product calculation; it should not be treated as an actual weighted class.

[The relative-index continuation](work/regulated-index.md) offers a static alternative through Carron's extended index and a no-half-bound condition. Explicit examples show that zero regulated index and even-parity unregulated kernels do not justify passage to zero regulator; both lifting of threshold modes and escaping regulated states must be controlled.

## Result and limitation

| Route | Established or derived here | Remaining issue |
| --- | --- | --- |
| [Weight recalculation](work/weight-recalculation.md), [product fiber](work/product-fiber.md), [charge four](work/charge-four.md) | Corrected noncritical local tables and a proposed conditional proof for \(k=4,p=0\) | Announced geometric input, independent review, and extension to other charges |
| [Minimum separation](work/minimum-separation.md), [coverage](work/coverage.md) | Uniform physical inverse, small nonlinear correction, controlled phase velocities, and adaptive finite cover | Full gluing differential, gauge reconstruction, chart coverage and deck-compatible overlap |
| [Cluster](work/cluster.md) | Exact resonance criterion, scaled partition structure, and the phase/exchange model | Uniform realization on the actual metric and control of interacting resonant strata |
| [Gcd two](work/gcd-two.md), [transition](work/transition.md), [symmetry](work/symmetry.md) | Conditional QFC argument, compensated excision, and a direct bounded primitive on the relative model | Uniform phase action and equivariant transfer on the actual multiscale region |
| [Primitive](work/primitive.md) | Ordinary exactness in every target sector; a proved annular primitive estimate sufficient for vanishing | Constructing a primitive with that estimate on the monopole space |
| [Configuration](work/configuration.md), [critical mode](work/critical.md), [angular extension](work/angular-extension.md) | Explicit ordinary obstructions and a finite-quotient middle extension with target-degree vanishing for every \(d\) | A filtered comparison respecting the varying QFC cutoff, trace defects, and reduced domain |
| [Index](work/index.md), [heat model](work/heat-model.md), [regulated index](work/regulated-index.md) | Relative bulk cancellation, exact free outer flux, and a static extended-index alternative | Actual end identification and control of threshold or extended zero modes |
| [Geometry](work/geometry.md) | Existing partial metric results control fixed compact sets of cluster data | Uniformity when a cluster itself degenerates; a weaker bounded-contraction theorem may suffice |

The [source record](work/source.md) preserves the literature refresh and local source locators. The full compactification remains an assumption. The supplied Lemma 6.6 must now be read together with the weight-threshold issue and proposed correction above. The character \(p=2\) removes the \((3,1)\) face; the new \(p=0\) argument instead retains it and recalculates its actual noncritical weighted comparison.

## Useful negative result

Segal–Selby topology gives

\[
H^j(X_k)_p=\mathbb C\ \text{only at }j=2k-2d,
\qquad H^h(X_k)_p=H_c^h(X_k)_p=0\quad(d>1).
\]

This makes each target harmonic form ordinarily exact but does not make it zero. Taub–NUT provides a complete hyperkähler example with a nonzero exact \(L^2\) harmonic form. The missing analytic control cannot be replaced by ordinary cohomology, completeness, or middle-degree concentration alone.

The sufficient primitive estimate proved in this batch is

\[
\omega=d\eta,\quad d^*\omega=0,\quad \omega\in L^2,
\qquad
\sup_{R\ge R_0}R^{-1}\|\eta\|_{L^2(\{R<r<2R\})}<\infty
\quad\Longrightarrow\quad \omega=0.
\]

No such primitive estimate has yet been proved uniformly for the target spaces.

## Next research step

1. Complete the geometric passage from [minimum-separation.md](work/minimum-separation.md) to actual bounded phase charts: identify the full gluing derivative, establish the global gauge-compatible reconstruction estimate in [coverage.md](work/coverage.md), and control the centered/deck quotient and overlaps. Phase velocity bounds alone do not control pullback on middle-degree forms.
2. Extend the corrected weighted calculation beyond charge four. Track common-conformal-factor product fibers and their natural phase attachments; do not reuse the disputed shifted-weight table or infer weighted product cohomology from factorwise cusp groups. The general angular extension is a comparison target, not a replacement for this calculation. The original \(p=0\) and larger-gcd sectors remain in scope.
3. For the index alternative, prove the static no-half-bound condition or the uniform heat-tail estimate on the actual projected end. The explicit regulator counterexamples rule out an unqualified zero-mass limit.

Do not restart the baseline search or recheck unchanged input without a concrete new reason. On resumption, reread the full entry as it requires, then continue from these specific gaps. The notes preserve failed shortcuts and hypothesis boundaries so future work can advance without assuming that the original proposition has been settled.
