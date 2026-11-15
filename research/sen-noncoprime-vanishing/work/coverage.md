# Adaptive cluster cover and reconstruction

Status on 2026-11-15: this note separates the elementary covering problem from the analytic reconstruction problem. The covering lemma allows the separation threshold to depend arbitrarily on the compact core size. A global gauge and Sobolev reconstruction estimate is still needed to show that the uniformly controlled gluing charts cover the actual monopole end.

That reconstruction estimate is subsequently developed in [reconstruction.md](reconstruction.md), and [chart-recovery.md](chart-recovery.md) gives the proposed local image-recovery argument. The requirements below describe the role of these steps. They do not settle the remaining global parameter identifications and compatible phase-saturated atlas.

The relevant source is [FKS §5](../input/arxiv-1811.00601v2/source/mcasc.tex), specifically the strong-field decomposition, the positive-charge lemma, the decomposable-cover construction, and the bounded-core compactness statement. This is a development of that construction, not a verification of the announced full compactification.

## An arbitrary threshold can be built into the cover

Suppose a configuration has at most \(N\) nonempty strong-field components, each with diameter at most \(D\). Fix a weak-field collar radius \(b\). Choose

\[
R_0>\max(2D,\,4b,\,32).
\]

Let \(\Gamma:[R_0,\infty)\to(0,\infty)\) be any nondecreasing finite function with \(\Gamma(R)\ge8R\). No polynomial or quantitative upper bound on \(\Gamma\) is required.

Initially assign each strong component to a center and a ball of radius \(R_0\), with the component contained in its concentric half-radius ball. At stage \(j\), all assigned groups lie within half-radius balls of a common radius \(R_j\). Join two centers by an edge if their distance is at most \(\Gamma(R_j)\).

If there are no edges, stop. Otherwise merge every connected component of this graph, choose one of its centers as the new center, and set

\[
R_{j+1}=4N\Gamma(R_j).
\tag{1}
\]

A merged group uses at most \(N\) old centers connected by paths with at most \(N-1\) edges. Every point in that group is at distance at most

\[
(N-1)\Gamma(R_j)+R_j/2<R_{j+1}/2
\]

from its chosen new center. Thus the same containment property holds at the next stage. Each nonterminal step reduces the number of groups, so there are at most \(N-1\) such steps.

At termination either there is one group, or the resulting centers satisfy

\[
|p_i-p_j|>\Gamma(R_j)\quad(i\ne j).
\tag{2}
\]

Only the finite list \(R_0,\ldots,R_{N-1}\) can occur. The terminal balls of radius \(R_j\) are disjoint, contain the weak-field collars of their assigned groups, and have boundaries at distance at least \(R_j/2\) from every strong component. Since \(R_j>32\), that distance exceeds \(R_j^{3/4}\). The positive-charge criterion used by FKS therefore assigns a positive magnetic charge to each ball in the monopole application. The charges sum to the total charge.

This proves an adaptive version of the finite decomposable cover. For each possible core radius \(R_j\), the separation can be made larger than any prescribed finite threshold by choosing \(\Gamma(R_j)\) accordingly.

## Use with a gluing threshold

Let \(K_R\) denote a compact set of centered lower-charge core data covering the allowed strong-field diameter bound, with Higgs masses in a fixed positive compact interval. Suppose a gluing result for this set requires

\[
\min_{i\ne j}|p_i-p_j|\ge S(K_R).
\]

The covering construction can impose \(\Gamma(R)\ge S(K_R)\). Enlarging the core at the next merger changes the required threshold, but there are only finitely many mergers. Thus dependence of the threshold on compact core data does not itself prevent a finite end cover.

This observation applies to the construction in [minimum-separation.md](minimum-separation.md), whose constants depend on the compact core family but not on ratios of intercluster distances. It avoids needing a single core-independent threshold.

It does **not** show that a monopole assigned to such a collection of balls belongs to the image of the gluing map. Strong-field localization is not a system of smooth moduli coordinates. The inverse reconstruction is a separate analytic assertion.

## A separation shortcut that cannot be used

For three centers

\[
p_1=0,\qquad p_2=L e_1,\qquad p_3=T e_2,
\]

with \(L>0\) fixed and \(T\to\infty\),

\[
\sum_{i<j}|p_i-p_j|^{-1}\longrightarrow L^{-1}>0,
\qquad
\max_{i,j}|p_i-p_j|\longrightarrow\infty.
\tag{3}
\]

Consequently a positive lower bound on the sum of inverse pair distances does not bound every pair distance or the configuration diameter.

The proof following FKS's label “thm:convergence.alternatives” uses precisely such an implication. Equation (3) prevents relying on that implication as a reconstruction or properness argument for multiscale configurations. It does not invalidate the finite merging construction above or the fixed-compact-data estimates used elsewhere in this unit. No change to the supplied source is made.

In particular, a divergent sequence need not have its smallest intercluster distance tend to infinity in one fixed fine partition. A pair can remain at a fixed, arbitrarily large separation while another cluster escapes. The appropriate construction uses a sufficiently separated chart at that fixed scale, or regroups the pair; it cannot infer divergence of the minimum separation from divergence of the configuration.

## A sufficient global reconstruction estimate

Fix a compact core family \(K\). A useful missing statement would be:

For every sufficiently small \(\varepsilon>0\), there is \(S(K,\varepsilon)\) such that every actual monopole with decomposition data in \(K\) and minimum separation at least \(S(K,\varepsilon)\) can be placed, by an allowed gauge identification and choice of cluster parameters, within \(\varepsilon\) in the relevant global Sobolev norm of the corresponding preglued field.

One then needs the usual finite-dimensional parameter adjustment and gauge slice to put the remainder in the normal correction space. Uniqueness of the small nonlinear correction would place that monopole in the gluing image. A lower bound for the derivative and compatibility of phase identifications would then give the desired local coordinates and bounded phase flows.

Each clause matters. A right inverse constructs nearby exact monopoles; it does not show that all decomposable monopoles are nearby. A near-isometric linear tangent frame need not already be the derivative of a globally injective parametrization.

## A concrete way to obtain the global norm

The remaining norm issue can be reduced to a useful tail estimate. Suppose that after identifying the exterior eigenline bundles and choosing gauges, a field difference \(a\) satisfies

\[
|a(x)|\le C_K\sum_{i=1}^n |x-p_i|^{-2},
\qquad
|\nabla a(x)|\le C_K\sum_{i=1}^n |x-p_i|^{-3}
\tag{4}
\]

outside the union of radius-\(\rho\) balls about the centers. Here \(\rho\) is larger than the fixed core size, and \(n\le k\). Cauchy–Schwarz for the finite sum and integration outside each ball give

\[
\|a\|_{L^2(\mathrm{exterior})}\le C'_K\rho^{-1/2},
\qquad
\|\nabla a\|_{L^2(\mathrm{exterior})}\le C'_K\rho^{-3/2}.
\tag{5}
\]

The constants do not depend on the positions or their separation ratios. Indeed, the integrals are bounded by sums of
\(\int_\rho^\infty s^{-4}s^2\,ds\) and
\(\int_\rho^\infty s^{-6}s^2\,ds\), respectively.

Choose \(\rho\) first so that (5) is small. On the finite union of fixed-radius core balls, uniform \(C^1\) convergence in compatible gauges then makes the remaining Sobolev norm small as the separation threshold is increased. This order of choices requires no convergence rate on an expanding core ball.

The source's weak-field and multipole estimates are relevant to (4), but they do not immediately state it for a globally gauge-identified connection difference. The scalar estimate for \(|\Phi|\) is not an estimate for \(A-A_{\mathrm{model}}\). One must identify the exterior line bundles with the correct individual fluxes, control their connection difference in a common gauge, match those gauges to the core identifications, and exclude spurious monopole-order tails.

The exterior of disjoint three-balls is simply connected but has nonzero second cohomology. Equality of the individual magnetic charges removes the line-bundle obstruction; it does not by itself supply the quantitative connection estimate. This is the specific reconstruction step left open here.

## Consequence for the research route

The current route now has three separate parts.

* The adaptive finite cover is an elementary construction with arbitrary core-dependent separation thresholds.
* [The minimum-separation construction](minimum-separation.md) supplies a position-uniform inverse and quantitative small correction on controlled pregluing families.
* Global reconstruction, derivative identification, and exact deck-compatible phase coordinates must connect those families to the actual end.

The first two parts do not replace the third. Establishing the gauge-compatible estimate (4), with parameter adjustment and uniqueness, is a concrete continuation toward the actual geometric comparison. Once that comparison is available, [compensated excision](transition.md) and [the symmetry primitive](symmetry.md) explain its use for the gcd-two sector.
