# Strong centering and the deck endpoint

Status on 2026-11-15: this note isolates the finite-period issue in transferring a cluster phase homotopy to the strongly centered cover. It gives a local transfer lemma once an injective equivariant gluing chart and its differential estimates are available. It does not infer chart coverage or global injectivity from those differential estimates.

The global translation, framing action, moment map, and rational-map description of the deck action are fixed in [FKS §4.1](../input/arxiv-1811.00601v2/source/mcasc.tex), especially the passage identifying the strongly centered space with resultant one. The quantitative input is developed in [gluing-differential.md](gluing-differential.md). The chart reconstruction issue is treated separately in [reconstruction.md](reconstruction.md).

## Geometric phase coordinate

Let \(N_k\) be the framed charge-\(k\) space before removing translations and framing phase, and let \(T\) generate its framing circle, with period \(2\pi\) in the convention fixed by the problem.

The infinitesimal framing deformation is proportional to \((d_A\Phi,0)\). The Bogomolny energy identity therefore makes its squared moduli-metric norm a positive constant depending only on the charge and fixed Higgs norm. The circle is isometric, and the hyperkähler metric is Ricci flat. The Killing-field identity for a constant-length field on a Ricci-flat manifold gives

\[
\nabla T=0.
\]

Indeed, the pointwise Bochner identity has zero Laplacian of \(|T|^2\) and zero Ricci term, leaving the nonnegative term \(2|\nabla T|^2\).

Thus the one-form

\[
\vartheta=\frac{g(T,\cdot)}{|T|^2}
\]

is parallel and closed, with \(\vartheta(T)=1\). The three hyperkähler partners of \(T\) give the parallel translation directions and their center coordinates, after fixed normalization. Translation and phase can consequently be removed by orthogonal projection in the tangent space.

On the centered space the fundamental group is \(\mathbb Z\), and the framing-circle loop represents \(k\) times a generator. This is consistent with the resultant map of degree \(k\) on the framing circle and its simply connected strongly centered fiber. The periods of \(k\vartheta\) are therefore integral multiples of \(2\pi\). Integration defines a geometric total-phase function

\[
\mathcal F(m)=\exp\!\left(ik\int_{m_*}^{m}\vartheta\right),
\qquad
\mathcal F(e^{it}m)=e^{ikt}\mathcal F(m).
\tag{1}
\]

The choice of base point changes this function by a constant phase. Its level-one fiber is a model of the strongly centered cover. Framing multiplication by \(\zeta\in\mu_k\) preserves that fiber and gives the deck action. This avoids assuming a pointwise bound for the derivative of the rational-map resultant in arbitrary polynomial coordinates.

An equivariant identification with the resultant-one model preserves the deck action because both are induced by the same framing multiplication. No sign convention for the character is changed in this construction.

## The local chart hypothesis

Let \(P\) be a cluster parameter chart with charges \(k_1,\ldots,k_n\), including full phase circles with angles \(\theta_j\). Let

\[
\Psi:P\longrightarrow N_k
\]

be an injective gluing chart, equivariant for translations and the diagonal framing circle. Assume its differential is uniformly equivalent to the cluster reference metric and that the reference phase action is isometric.

The reference total-phase one-form is

\[
\Theta_0=\sum_j k_j\,d\theta_j
\tag{2}
\]

in a compatible local trivialization of the total phase line. The weighted sum of the Gibbons–Manton connection terms cancels pairwise, so the same form can be expressed intrinsically using the reference phase connections. The reference centered slice also fixes the weighted center of the cluster positions.

The useful quantitative estimate is

\[
\|\Psi^*(k\vartheta)-\Theta_0\|_{g_0}\le C\rho^{-1/2},
\tag{3}
\]

where \(\rho\) is the smooth minimum-separation scale of the differential calculation. There is an analogous estimate for the three center differentials.

Equation (3) follows from the full tangent-frame comparison if the global framing and translation modes are compared with their cutoff core sums. Their tails have the same \(O(\rho^{-1/2})\) norm as the core zero modes; mass adjustments contribute \(O(\rho^{-1})\) coefficient changes. The leading pairing of the global framing mode with the \(j\)-th phase mode is the charge weight \(k_j\), after the common normalization. This is the specific flat-mode comparison needed in addition to a bare upper bound for \(D\Psi\).

The lemma below takes (3) as its quantitative hypothesis. It does not use mere boundedness of the actual phase differential in place of the small error in (3).

## Removing the center and phase

Let \(P^0\subset P\) be the reference centered, total-phase-one slice. Its phase directions lie in the kernel of (2). On a patch with contractible position and internal-core coordinates, the only possible periods of \(\Psi^*(k\vartheta)\) on \(P^0\) come from the phase torus.

Generators of that torus can be chosen with uniformly bounded reference length. Their integrals of \(\Theta_0\) are zero. By (3), their actual phase integrals are smaller than \(2\pi\) once the separation threshold is large enough. They are also integral multiples of \(2\pi\), by (1). Hence all those periods are zero.

There is therefore a real lift \(\beta\) of \(\mathcal F\circ\Psi\) on this patch of \(P^0\), with

\[
d\beta=\Psi^*(k\vartheta).
\]

Translate each image point to its exact geometric center, and multiply it by \(e^{-i\beta/k}\). This defines a map \(\Psi_{\mathrm{sc}}\) into the level-one strongly centered cover.

Its derivative is the horizontal projection of \(D\Psi\). On the reference horizontal tangent space, (3) and the analogous center estimate show that the discarded flat component is \(O(\rho^{-1/2})\). Thus the near-isometric differential estimate survives this normalization for large separation.

Different choices of the lift \(\beta\) on an overlap differ by a constant integral multiple of \(2\pi\). The normalized maps then differ by a deck isometry. This is compatible with a character local system; it is not an uncontrolled change of metric.

## The endpoint is the specified deck transformation

Let \(g=\gcd(k_1,\ldots,k_n)\), and let \(F_t\), \(0\le t\le1\), be a bounded reference phase path in

\[
G_\lambda=\ker\!\left((S^1)^n\longrightarrow S^1,\quad
(z_j)\longmapsto\prod_jz_j^{k_j}\right)
\]

joining the identity to simultaneous multiplication by \(\zeta^g\), where \(\zeta=e^{2\pi i/k}\). Its infinitesimal motion satisfies \(\Theta_0(\partial_tF_t)=0\).

Equivariance of the full gluing chart gives

\[
\Psi(F_1P)=\zeta^g\Psi(P).
\]

By (1), the actual total-phase values at the endpoints agree. The phase increment along the path is consequently \(2\pi m\) for an integer \(m\). On the other hand, (3) gives

\[
|2\pi m|
\le C\rho^{-1/2}\operatorname{length}_{g_0}(F_tP).
\tag{4}
\]

The path length is uniformly bounded, so for sufficiently large separation the right side is smaller than \(2\pi\). It follows that \(m=0\).

After exact center and phase normalization, therefore,

\[
\Psi_{\mathrm{sc}}(F_1P)
=\alpha_{\zeta^g}\Psi_{\mathrm{sc}}(P),
\tag{5}
\]

with the deck action fixed in the problem. There is no additional deck factor from an unnoticed full winding of the correcting phase.

This integer-period argument is the reason the small differential error matters. A merely bounded correction could leave \(m\ne0\), changing the character scalar in the Cartan homotopy.

## Operator bound and limitation

On a patch where \(\Psi_{\mathrm{sc}}\) is injective and the entire phase path remains in its image, conjugate \(F_t\) by this map. Uniform equivalence with the phase-invariant reference metric bounds its pullback on all required form degrees, and bounds its generating vector field. Phase-invariant defining functions on the reference chart provide controlled weights as well.

Cartan's formula then yields the bounded homotopy

\[
dK+Kd=\alpha_{\zeta^g}^*-1.
\]

On character \(p\), division by \(\zeta^{pg}-1\) gives the desired contraction whenever \(k\nmid pg\). The geometric normalization and exact endpoint do not alter the resonance criterion.

The remaining global qualification is substantial. A local diffeomorphism with a controlled derivative does not automatically give an injective phase-saturated chart, a finite covering of such charts, or compatible inverse reconstruction on their overlaps. Those conclusions must come from the reconstruction and uniqueness argument. The present lemma supplies the centering and deck transfer once that chart statement is established; it does not supply the chart statement itself.

The fifth-batch [phase-chart argument](phase-chart.md) supplies a proposed fixed-partition injectivity result for one gauge-natural gluing prescription. The [overlap argument](cluster-overlap.md) compares resolved nested prescriptions and uses a universal pairwise phase bundle for the exact cocycle. These results address the local chart premises above. Global assembly remains separate.
