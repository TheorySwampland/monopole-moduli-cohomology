# Noncoprime Sen vanishing research status

Updated 2026-11-15 after the eighth research batch. The research now has a **proposed affirmative proof of the full input proposition**, including every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\). The central record is [output/proof.md](output/proof.md).

This is a new research argument awaiting independent review. The assembled proof no longer assumes the announced global monopole compactification as an additional premise: a controlled reference-model comparison is constructed in the notes. The underlying local physical lemmas, protected open-chart induction, corrected weighted calculation, and actual energy localization are new derivations, not newly located published theorems. The input files remain unchanged.

The full [entry](ENTRY.md) was reread on resumption. Exploration was prioritized; no separate independent review was commissioned.

## Main proof

The proposed argument combines three results.

1. [global-comparison.md](work/global-comparison.md) constructs a compact model with the required cluster fibrations and an actual interior diffeomorphism \(F_k\), retaining the specified finite cover and character. Its metric and radius bounds are
   \[
   F_k^*g_k\asymp g_{B,k},
   \qquad v_k(\rho_k\circ F_k)\asymp1.
   \]
   The actual metric need not extend smoothly to the model boundary.
2. [weighted-induction.md](work/weighted-induction.md) gives unreduced weighted cohomology only in degrees
   \[
   I=2k-2d,\qquad I+4(d-1),
   \qquad d=\gcd(k,p)>1,
   \]
   at noncritical weights. The target \(2k-2=I+2(d-1)\) is strictly between them.
3. [actual-decay.md](work/actual-decay.md) gives a positive actual weight \(\rho_k^\epsilon\omega\in L^2\), by induction on magnetic charge using lower noncoprime vanishing and Hitchin's off-middle theorem.

Choose \(0<u<\min(\epsilon,1/2)\). Pullback places the harmonic form in the zero positive-weight model group, which gives an actual graph-domain primitive. Return that primitive to the complete conformal actual metric \(\rho_k^{-2}g_k\). The middle-degree norm and Hodge star are conformally invariant, so harmonic orthogonality forces the form to vanish.

[energy-vanishing.md](work/energy-vanishing.md) records this induction and the radius comparison in detail. This primary route does not use the new mixed-parametrix extension.

## Geometric construction

The earliest physical estimates were written for the \((2,1,1)\) transition. [local-chart.md](work/local-chart.md) now states and derives their arbitrary-partition version: fixed total charge, finitely many terminal cores in fixed compact families, and arbitrary ratios of separations. The constants depend on those families and the charge. No uniform compact-core estimate over an escaping internal family is asserted.

The physical chain is retained in:

* [minimum-separation.md](work/minimum-separation.md): the energy right inverse and matched nonlinear gluing.
* [gluing-differential.md](work/gluing-differential.md): the complete tangent-metric comparison and local second derivative.
* [reconstruction.md](work/reconstruction.md), [chart-recovery.md](work/chart-recovery.md), and [coverage.md](work/coverage.md): actual image recovery, exact individual charges, and the adaptive finite cover.
* [phase-chart.md](work/phase-chart.md) and [strong-centering.md](work/strong-centering.md): based framing recovery, fixed-partition injectivity, and the actual deck endpoint.
* [cluster-overlap.md](work/cluster-overlap.md): the resolved comparison retaining the fine Dirac centers and cancelling constant mass tails.

The new global step retains **open model charts** at every lower charge. Exact weighted Jacobi substitution constructs interior overlap maps before any relative collar extension. [face-diagram.md](work/face-diagram.md) supplies the strict clean flag diagram; [collar-realization.md](work/collar-realization.md), [normal-calibration.md](work/normal-calibration.md), and [tree-basicness.md](work/tree-basicness.md) supply its realization and calibrated normal functions. Agreement only on ideal faces would be insufficient.

Each actual local map uses one direct gluing prescription for its compact terminal partition. Pure tree reassociation gives the same map. Coarse/fine comparisons use the resolved estimate and inherited lower tolerances. The physical pair line has Chern number two, equivalently the square of the unit Hopf line; this normalization matters for a strict permutation lift.

[convexity.md](work/convexity.md) gives the controlled intrinsic mean. [end-assembly.md](work/end-assembly.md) gives properness, exterior coverage, the protected all-unit singleton test, and attachment of the actual compact core. The actual finite universal cover is then extended over the reduced model. [model-transfer.md](work/model-transfer.md) records the Hilbert-complex comparison.

These steps are assembled in global-comparison.md. No separate CL hypothesis remains identified there. Its substantial new open-chart and physical comparison arguments still await review.

## Actual energy estimate

[channel-hardy.md](work/channel-hardy.md) proves the genuine Hardy inequality, a uniform weighted strip, the extended-kernel bootstrap, and an energy-adapted collision partition.

[operator-comparison.md](work/operator-comparison.md) transfers the estimate using weak adjoint identities and weighted de Rham homotopies/projections. Pointwise-small metric error suffices. The reference product allows an arbitrary complete internal factor, and the proof retains GM curvature and nonzero Fourier modes. Simultaneous pair bounds avoid a loss from the largest separation divided by the smallest separation squared.

The new partial-tube step in actual-decay.md starts outer recipes from the same exact lower monopole. This removes the fixed inner gluing error from their comparison. Moving primitive cutoffs at \(R^{3/4}\) then control both the exponential tail and metric mixing. The finite-sheet IMS normalization is explicit.

Those parametrizations need only local invertibility and bounded multiplicity for the energy argument. They are not automatically genuine global product-horn charts. That distinction remains relevant to the separate gcd-three route below.

## Direct sector route

[gcd-two-vanishing.md](work/gcd-two-vanishing.md) gives a proposed direct actual-metric proof from the local physical package, without the global reference model.

The [finite phase cover](work/phase-cover.md) and [bounded descent](work/bounded-descent.md) remove the nonresonant union. The remaining form is supported in a fixed compact-core two-cluster tube. Circle modes are contracted first, then a finite-support internal cohomology contraction is applied. The internal line is exchange-even, while every rotationally invariant circle-zero relative two-form is exchange-odd. The remaining compact error is removed by compact-support cohomology. [compact-fiber-contraction.md](work/compact-fiber-contraction.md) records the bundle and curvature details.

The direct gcd-three route is more qualified. [gcd-three-direct.md](work/gcd-three-direct.md) constructs the actual pair compact-class primitive and the exact collision complex. [wall-transfer.md](work/wall-transfer.md) gives the averaged local graph-complex transfer. [gcd-three-cech.md](work/gcd-three-cech.md) and [gcd-three-vanishing.md](work/gcd-three-vanishing.md) give bounded angular matching and the resulting conditional proof.

The direct gcd-three theorem still explicitly requires genuine horn realization with its ordered star cover and exact restriction maps. Bounded multiplicity from the energy parametrization does not establish that premise. [horn-realization.md](work/horn-realization.md) proves coarse grouping and identifies the additional uniform framed extraction estimate needed for injectivity. Its repair is an alternative geometric task; it is not used by the primary all-sector argument.

## Compact class and further analytic route

[high-class-primitive.md](work/high-class-primitive.md) derives a useful consequence of the actual Hardy strip. A compact closed form of degree \(\ell>h+1\), where \(h\) is the middle degree, has a coclosed primitive \(b\) with
\[
db=c,\qquad \rho^\gamma b\in L^2
\]
for some \(\gamma>0\). Pure-degree resolvents and energy completion prove this without a spectral gap. Its cutoff defect is \(O(R^{-1-\gamma})\). Compact product representatives inherit the bound.

[finite-cover-weighted.md](work/finite-cover-weighted.md) records moving-wall estimates, volume-averaged residue contraction, and the higher-collision Hardy range needed for repeated cutoff compensation. General nested chain maps remain an alternative to the global model construction.

The earlier [mixed-parametrix.md](work/mixed-parametrix.md) and [conditional-vanishing.md](work/conditional-vanishing.md) assemble another all-character implication under the full model geometry. That new terminal noncompact-fiber extension and its source-index interpretation remain proposed work. They are not dependencies of the primary energy proof.

## Source correction and scope

[weight-threshold.md](work/weight-threshold.md) derives the charge-two cusp threshold \(a<1/2\) directly from the weighted norm. This conflicts with the full interval printed in the supplied KR table.

[weight-recalculation.md](work/weight-recalculation.md), [product-fiber.md](work/product-fiber.md), and [charge-four.md](work/charge-four.md) record the corrected calculation and its first conditional consequences. The proposed centered charge-three degree-five result disagrees with the supplied Lemma 6.6. These calculations led to the general weighted induction. The direct integrability discrepancy and the later new induction have different evidential status.

[coverage.md](work/coverage.md) also records the invalid inference from a lower bound on a sum of inverse pair distances to a bound on every pair distance. The adaptive cover avoids it.

[source.md](work/source.md) retains the primary-source locators and publication baseline. FKS supplies the many-body and phase-bundle framework but defers its actual compactification theorem. The new construction uses the source's formal data and supplies its own controlled model identification. No broad baseline search was repeated without new reason.

## Earlier record

| Record | Role |
| --- | --- |
| [Cluster](work/cluster.md) | Exact character resonance and phase/exchange normalization |
| [Primitive](work/primitive.md) | Ordinary exactness, the annular primitive criterion, and its limitations |
| [Gcd two](work/gcd-two.md), [transition](work/transition.md), [symmetry](work/symmetry.md) | Earlier model route leading to the direct proof |
| [Configuration](work/configuration.md) | Exact ordinary coefficient computation, including the first strict-cutoff candidates at \(d=6\) |
| [Angular extension](work/angular-extension.md) | Finite-quotient middle extensions and target-degree vanishing |
| [Critical mode](work/critical.md), [collision complex](work/collision-complex.md), [trace extension](work/trace-extension.md) | Nonclosed ranges, connecting maps, and excluded modeled traces |
| [Product contraction](work/product-contraction.md) | Uniform top-factor Hardy primitives and connecting-map normalization |
| [Index](work/index.md), [heat model](work/heat-model.md), [resolvent](work/resolvent.md) | Relative bulk cancellation, free outer flux, and operator comparison |
| [Regulated index](work/regulated-index.md) | Static extended-index alternative and counterexamples to an unqualified regulator limit |
| [Geometry](work/geometry.md) | Published uniformity scope and the original weaker geometric target |

The configuration program and stored output are [character.py](work/configuration/character.py) and [result.json](work/configuration/result.json). The calculation reaches \(d=24\), with the recorded independent two-block check. Those ordinary model dimensions are not monopole harmonic dimensions.

## Continuation

The original proposition now has the proposed proof in output/proof.md. The next validation task is independent review of its new component arguments, beginning with the arbitrary-partition physical estimates, protected open-chart induction, corrected weighted product calculation, and actual partial-tube localization. That review was deliberately kept outside this exploration's scope.

A continuation may also pursue the weaker-premise horn realization and general finite-cover chain transfer. Those alternative gaps should not be confused with a remaining announced-geometry assumption in the primary proof. On resumption, read the full entry and preserve the distinction between published results, new proofs in these notes, and alternative conditional statements.
