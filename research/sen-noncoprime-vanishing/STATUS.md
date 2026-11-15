# Noncoprime Sen vanishing research status

Updated 2026-11-15 after the fourth research batch. The original proposition remains unresolved for the actual monopole metric. The scope is still every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\), including \(p=0\). The full [entry](ENTRY.md) was reread on resumption.

The strongest current conclusions are a proposed conditional weighted theorem for every noncoprime character and a conditional harmonic theorem for every trivial character. Two gaps remain: completing the global geometric comparison, and obtaining the necessary harmonic decay in nontrivial noncoprime sectors. The new derivations await independent review.

## Weighted induction

[weighted-induction.md](work/weighted-induction.md) closes an induction over common-conformal-factor products. It retains the full FKS cluster geometry and, for nontrivial characters, bounded nonresonant phase contractions on the appropriate local graph complexes.

For a single selected sector, set

\[
d=\gcd(k,p)>1,\qquad t=d-1,\qquad I=2k-2d.
\]

The proposed calculation has weighted cohomology only in the two degrees \(I\) and \(I+4t\), with the respective classes present when \(u<t/2\) and \(u>-t/2\). Weights \(u\in\frac12\mathbb Z\) are excluded from this argument. The target degree is strictly between them:

\[
2k-2=I+2t,\qquad
\operatorname{WH}^{2k-2}_{\mathrm{QFC}}(X_k,u)_p=0.
\]

The proof does not discard a fiber-comparison kernel by assumption. Refining a product changes its parameters by \((t',c')=(t-e,c+e)\), preserving the low phase cutoff. The high branch lies above the exceptional degree of the local cone calculation. The retained boundary sheaves have finite-sphere-quotient coefficients, and the upper boundary connecting map is the natural orientation map. External phase circles are handled by the exact weight shift \(u+b-c/2\).

[product-contraction.md](work/product-contraction.md) supplies a separate parameter-uniform Hardy estimate for mixed top-factor forms and the natural connecting-map normalization. The general induction is stronger than that special right inverse; it does not assume a tensor product of separately rescaled cusp cohomologies.

## Harmonic consequence and remaining decay problem

For \(p=0\), the existing KR decay theorem closes the induction under the announced geometry:

\[
\mathcal H^{2k-2}_{(2)}(X_k)_0=0
\qquad(k\ge2).
\]

Every nonmaximal fiber has a lower-charge trivial factor with zero reduced \(L^2\) cohomology. Only the actual maximal all-unit-cluster face remains. Its base and links satisfy the precise kernel conditions in the printed theorem, including the weaker two-dimensional-link condition at a maximal/submaximal pair. Positive-weight gain then transfers the weighted middle-degree vanishing to harmonic vanishing.

For \(p\ne0\) with \(d>1\), the maximal resonant face consists of primitive charge-\(q=k/d\) clusters. It is not necessarily maximal in the full boundary poset. The weaker two-dimensional-link rule cannot be invoked merely by deleting nonresonant faces from the cohomology calculation.

[resonant-decay.md](work/resonant-decay.md) identifies the required operator extension. With vertical operator \(A\), harmonic projection \(P\), and complement \(Q\), the suspended inverse splits into

\[
(A+i\,c(\xi))(A^2+|\xi|^2)^{-1}Q
+\frac{i\,c(\xi)}{|\xi|^2}P.
\]

The finite-rank term has the compact-fiber form. A gap alone is insufficient: rapid internal decay of \(P\), uniform parameter-dependent inverses, and a remainder vanishing at every internal corner must be established. The normal operators have a compatible candidate construction, but the full weighted parametrix or its Schur-complement substitute remains unproved.

## Progress on the actual geometry

The geometric route has advanced from formal phase metrics to a proposed quantitative local construction.

* [minimum-separation.md](work/minimum-separation.md) derives a position-independent physical-space right inverse \(\|Qf\|_2\le C\|f\|_{6/5}\), constructs matched backgrounds with defects controlled by the smallest separation, and closes the nonlinear correction.
* [gluing-differential.md](work/gluing-differential.md) identifies the full gluing differential, including position and mass directions. On constructed families,
  \[
  (1-C\rho^{-1/2})|V|_0
  \le |D\Psi(V)|_{\mathrm{mon}}
  \le (1+C\rho^{-1/2})|V|_0.
  \]
  It also gives uniform local \(C^2\) bounds for the quantitative recovery step.
* [reconstruction.md](work/reconstruction.md) derives an exterior connection comparison using a flux-preserving Helmholtz correction. Individual cluster charges are matched exactly, and the connection difference satisfies inverse-square bounds independent of separation ratios. Fixed-ball compactness then upgrades to global physical \(H^1\) closeness.
* [chart-recovery.md](work/chart-recovery.md) combines a uniform gauge slice, finite-dimensional kernel adjustment, and normal uniqueness to recover nearby actual monopoles in the gluing image.
* [strong-centering.md](work/strong-centering.md) gives a local center/phase normalization and an integer-period argument fixing the endpoint to the specified deck transformation.

These derivations use the explicit regularity and framing inputs stated in their notes and await review. They give proposed local image coverage and controlled differentials, not a completed global compactification. Global parameter ambiguities, phase-saturated inverse charts, compatible overlaps, and the passage to a coherent global QFB model still need to be supplied.

[coverage.md](work/coverage.md) gives the adaptive finite cover with arbitrary core-dependent separation thresholds. It does not infer global chart uniqueness from strong-field localization.

## Source correction retained

The [weight-threshold calculation](work/weight-threshold.md) directly shows that the charge-two cusp constant lies in \(x^aL^2\) exactly when \(a<1/2\). This conflicts with the full interval in the supplied KR small-charge table.

[weight-recalculation.md](work/weight-recalculation.md) derives replacement tables and a proposed conditional result \(\operatorname{WH}^5(N_3,+\epsilon)=0\), disagreeing with the source's Lemma 6.6. [product-fiber.md](work/product-fiber.md) computes the two-pair product with its common conformal factor. These calculations led first to [the conditional charge-four argument](work/charge-four.md), now included in the broader trivial-character induction.

The direct integrability discrepancy and the later conditional derivations have different evidential status. The supplied inputs remain unchanged. The specific alleged charge-four obstruction is no longer used as an established barrier in this research record.

## Earlier result and alternative route

| Record | Role in the continuing research |
| --- | --- |
| [Cluster](work/cluster.md) | The exact resonance criterion: every surviving cluster charge is divisible by \(k/d\) |
| [Gcd two](work/gcd-two.md), [transition](work/transition.md), [symmetry](work/symmetry.md) | Compensated excision and a direct bounded-primitive mechanism for the two-cluster model |
| [Primitive](work/primitive.md) | Ordinary exactness and a sufficient annular primitive bound; Taub–NUT shows why exactness alone fails |
| [Configuration](work/configuration.md) | Exact ordinary coefficient computation, including the first strict-cutoff candidates at \(d=6\) |
| [Angular extension](work/angular-extension.md) | Finite-quotient middle extensions and their uniform target-degree vanishing |
| [Critical mode](work/critical.md), [collision complex](work/collision-complex.md), [trace extension](work/trace-extension.md) | Nonclosed ranges, connecting maps, and a concrete exclusion of modeled outer traces |
| [Index](work/index.md), [heat model](work/heat-model.md), [resolvent](work/resolvent.md) | Relative bulk cancellation, exact free outer flux \(-1\), and the remaining actual-operator comparison |
| [Regulated index](work/regulated-index.md) | A static extended-index alternative and explicit counterexamples to an unqualified zero-regulator limit |
| [Geometry](work/geometry.md), [source](work/source.md) | Published scope and source locators, including the specific issues found during the exploration |

The exact configuration program and its output remain at [character.py](work/configuration/character.py) and [result.json](work/configuration/result.json). The stored calculation reaches \(d=24\); the independent two-block formula checks the specified exterior-degree-two family. These ordinary model dimensions are not monopole harmonic dimensions.

## Next research step

1. Complete the resonant-face decay extension. Realize the primitive coprime restriction as a uniformly fully elliptic family with rapidly decaying kernel projection, then construct the mixed corner inverse or weighted Schur estimate. Reproduce the degree-filtered residue step needed by KR; the normal split alone is not enough.
2. Complete the global geometry from the local recovery chain. Establish phase-saturated inverse charts with controlled ambiguities and overlap, make the exact centered/deck normalization compatible, and prove uniform equivalence to a coherent global QFB model. Do not replace this with an assertion that local diffeomorphisms automatically form the required atlas.
3. Retain the direct gcd-two primitive and static relative-index approaches as distinct alternatives if the global weighted/corner argument stalls. Their concrete outstanding estimates are recorded in the linked notes.

No unconditional proof or counterexample for the original proposition is claimed. On resumption, reread the full entry and continue from these gaps without repeating unchanged baseline searches or calculations.
