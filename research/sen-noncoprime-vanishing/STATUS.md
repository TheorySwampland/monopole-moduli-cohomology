# Noncoprime Sen vanishing research status

Updated 2026-11-15 after the fifth research batch. The original proposition remains unresolved for the actual monopole metric. The scope is still every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\), including \(p=0\). The full [entry](ENTRY.md) was reread on resumption.

The strongest current conclusion is a proposed conditional harmonic vanishing argument for every noncoprime character. The new terminal-face parametrix supplies the analytic extension left open in the fourth batch. The global geometric comparison for the actual monopole space remains incomplete. The corrected weighted calculation, the new operator extension, and their assembly await independent review.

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

## Conditional harmonic conclusion

[conditional-vanishing.md](work/conditional-vanishing.md) assembles the proposed all-character implication:

\[
\text{full compatible FKS model and metric comparison}
\quad\Longrightarrow\quad
\mathcal H^{2k-2}_{(2)}(X_k)_p=0
\quad\text{for }\gcd(k,p)>1.
\]

The new [mixed-parametrix.md](work/mixed-parametrix.md) treats a terminal resonant face with a noncompact primitive vertical fiber. Primitive phase homotopies make every internal normal invertible. The resulting primitive kernel projection is finite rank and rapid at every inner face. Inner normal errors are removed first; outer corrections are then constructed in the ideal of kernels rapid at those inner faces. The note records the outer residual orders, the low-energy continuation, and the suspended inverse needed at the next induction step.

The two-primitive case needs its own weight choice. Its cohomological roots are \(1/2,-3/2\), so the larger strip used at higher depth fails. The initial harmonic gain instead uses QFB weight zero; after weighted vanishing removes the kernel, the terminal half-density inverse supplies the low-energy base case. At higher complexity the active base has dimension at least five and allows the larger strip.

The assembly checks the general KR assumptions directly, including wedge self-adjointness, the edge inverse between the required half-weight spaces, rapid vertical projections, and the suspended normal index conditions. It does not declare a maximal resonant face to be geometrically maximal or invoke the printed weak-link exception outside its stated scope. The new terminal extension is an explicit dependency of the conditional conclusion, not a theorem attributed to the published source.

[channel-decay.md](work/channel-decay.md) retains a separate energy route: primitive coercivity, truncated kernel projections, and a conic estimate valid after angular cutoffs. That route still needs a lower-channel Hardy estimate and compatible collision localization. Its unfinished step is not used in the operator-calculus assembly.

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

The fifth batch adds two proposed steps.

* [phase-chart.md](work/phase-chart.md) retains the individual framing constants through a capacity estimate on the exterior of separated balls. Equal gluing outputs then have the same limiting framed cores. Uniform local recovery gives fixed-partition global injectivity and phase-saturated charts for one gauge-natural gluing prescription.
* [cluster-overlap.md](work/cluster-overlap.md) compares direct and resolved nested gluing, retaining fine Dirac centers to avoid constants growing with the inner cluster diameter. Its proposed physical \(H^1\) and first-derivative error is \(C(r^{-1/2}+R^{-1/2}+D/R^2)\). A universal pairwise phase bundle gives an exact model cocycle; independently chosen connection transports need not be associative.

These derivations use the explicit regularity and framing inputs stated in their notes and await review. They give local image coverage, fixed-type injectivity, and controlled overlap estimates. They do not yet construct an abstract global collar, attach it properly to the actual space, or give the required global metric comparison. FKS Section 4.4 announces the actual manifold-with-corners and iterated-fibration realization; it cannot be treated as an already proved topological input.

[coverage.md](work/coverage.md) gives the adaptive finite cover with arbitrary core-dependent separation thresholds. It does not infer global chart uniqueness from strong-field localization.

[bounded-descent.md](work/bounded-descent.md) proves a finite nested-cover lemma for bounded primitives. Phase actions on different intersections may differ: each path only needs to remain inside a specified larger intersection. Its conformal weight bookkeeping preserves the compensation between contraction and cutoff derivatives. Implementing the finite clearance cover on the actual end could advance the direct gcd-two route without first constructing the full QFB model.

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

1. Construct the global reference model and a controlled identification with the actual space from the local recovery chain. A uniform metric comparison on the interiors may suffice; full smooth asymptotic expansion of the actual metric is stronger than the reduced-cohomology transfer needs. The abstract collar, phase cocycle, compact-core attachment, and global map must nevertheless be supplied.
2. Implement the finite clearance cover in the bounded-descent lemma, first in the gcd-two sector. Use enlarged compact core families and separation reserves rather than requiring identical overlap phase actions. Combine it with the exact symmetry projection on the retained two-cluster channel.
3. Continue the independent channel-energy route by deriving its lower-channel Hardy estimate and quantitative localization. Preserve the static relative-index route as another alternative. Do not repeat baseline searches or independent checks of unchanged calculations without new evidence.

No unconditional proof or counterexample for the original proposition is claimed. On resumption, reread the full entry and continue from these gaps without repeating unchanged baseline searches or calculations.
