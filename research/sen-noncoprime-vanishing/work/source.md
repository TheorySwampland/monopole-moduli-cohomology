# Source record

## Scope

The authoritative question remains [the supplied Physics Atlas statement](../input/18-sen-noncoprime-vanishing.md), with the source hierarchy fixed by [the input record](../input/README.md). This record supplements that input; it does not revise the problem or promote an announced geometric result to a proved theorem.

## Baseline refresh on 2026-11-15

The checks below did not locate an unconditional proof of the quantified noncoprime vanishing statement. This is a report of the inspected sources, not an exhaustive certification of open status.

| Source | Observation | Consequence |
| --- | --- | --- |
| [Fritzsch–Kottke–Singer, arXiv record](https://arxiv.org/abs/1811.00601) | The record still identifies v2, 2018-11-06, and explicitly defers a key compactification theorem to Part II. | Retain the geometric hypothesis in applications of the coprime argument. |
| [Kottke–Rochon, arXiv record](https://arxiv.org/abs/2103.16655) | The record identifies v3, 2024-04-02. Its monopole application concerns charge 3 using the announced compactification. | No extension of its theorem to the present all-charge target is supplied by this record. |
| [Kottke's research list](https://ckottke.github.io/research.html) | The list includes the 2026 QFB pseudodifferential monograph, the 2024 cohomology paper, the 2022 partial compactification, and Part I. No Part II is listed. | The newer analytic publication does not itself establish the missing monopole geometry. |
| [ICTS September 2026 talk list](https://www.icts.res.in/program/mnpl2026/talks) | Rochon's abstract concerns centered monopoles of type \((1,\ldots,1)\). | This is a different family from arbitrary charge SU(2) monopoles in the target. |

Targeted searches used “Sen conjecture non coprime monopoles proof 2026 Fritzsch Kottke Singer Part II”, “Sen conjecture charge 4 noncoprime L2 cohomology monopoles vanishing”, and arXiv-restricted variants. Search snippets were used for discovery. The mathematical baseline below is taken from the supplied full sources and the primary papers identified in the route notes.

## Local source locator

Line numbers refer to the unchanged author sources supplied with this unit. TeX labels are also recorded because they survive most source reformatting.

| Claim or tool | Source locator |
| --- | --- |
| Definition of the strongly centered cover and Sen character sectors | [FKS source](../input/arxiv-1811.00601v2/source/mcasc.tex), lines 338–371 |
| Geometric proof deferred to Part II | FKS introduction, lines 323–332 and 604–608 |
| Controlled cluster cover and bounded phase action | FKS §6, label `sen:cover` |
| Phase group \(G_\lambda\), its component group, and bounded homotopy | FKS §6, lines 2400–2420 |
| Compactly supported, harmonic, and ordinary comparison maps | FKS §6; Kottke–Rochon introduction, lines 277–285 |
| Local QFC cohomology and the exceptional-degree injection requirement | [KR source](../input/arxiv-2103.16655v3/source/QFBL2.tex), labels `sa.1`, `sa.2`, `sa.3`, `wl2.26` |
| Unweighted QFC comparison when fibers have odd dimension | KR, label `l2qfc.1` |
| Conditional charge-3 result | KR Theorem 6.5, label `mms.30` |
| Claimed obstruction to an unfiltered charge-4 extension | KR Lemma 6.6, labels `ce.1` and `ce.2`; now subject to the specific weight recalculation below |

## Additional primary source

* [Hitchin, L2 cohomology of hyperkähler quotients](https://arxiv.org/abs/math/9909002): middle-degree concentration and the Taub–NUT example. See [the primitive route](primitive.md) for the exact role of each result.
* [Segal–Selby, The cohomology of the space of magnetic monopoles](https://doi.org/10.1007/BF02099547): ordinary character cohomology and the compact-support pairing. DOI metadata was checked against [Crossref's registration record](https://api.crossref.org/works/10.1007%2FBF02099547). See the primary-source locator in [the primitive route](primitive.md).
* [Dorey–Hollowood–Khoze, Notes on soliton bound-state problems in gauge theory and string theory](https://arxiv.org/abs/hep-th/0105090): the monopole bulk/boundary index proposal and free-cluster calculation. Its physical assumptions are retained in [the index route](index.md).
* [Kottke–Singer, Partial compactification of monopoles and metric asymptotics](https://arxiv.org/abs/1512.02979): fixed-compact-data geometric input. Its precise uniformity scope is recorded in [geometry.md](geometry.md), and the weaker estimate still needed is developed in [transition.md](transition.md).
* [Hersh–Reiner, Representation stability for cohomology of configuration spaces in Euclidean space](https://arxiv.org/abs/1505.04196): the higher Lie representation and cycle-index formulas used in [configuration.md](configuration.md). The theorem and equation locators are recorded there.
* [Kottke–Rochon, Low energy limit for the resolvent of some fibered boundary operators, v3](https://arxiv.org/abs/2009.10108v3): the compact-fiber low energy theorem inspected for [resolvent.md](resolvent.md). Its product-type metric, kernel-bundle, and indicial hypotheses are retained explicitly.

## Specific issue found during the third batch

[weight-threshold.md](weight-threshold.md) derives a degree-zero integrability threshold \(a<1/2\) directly from the weighted norm and the charge-two cusp volume. This disagrees with the full range in the supplied equation “mms.1”. The subsequent weight shifts therefore require recalculation.

[weight-recalculation.md](weight-recalculation.md) gives the corrected charge-two table and a proposed conditional zero result for the centered charge-three degree-five group, disagreeing with the source's Lemma 6.6. [product-fiber.md](product-fiber.md) and [charge-four.md](charge-four.md) continue the calculation under explicitly retained compactification hypotheses. These derivations await independent review and do not establish the original all-charge theorem.

[coverage.md](coverage.md) also records a specific invalid configuration implication in the proof labeled “thm:convergence.alternatives” in FKS: a positive lower bound on the sum of inverse pair distances does not bound every pair distance. The adaptive finite-cover construction does not rely on that implication.

The supplied input files and their authority hierarchy are unchanged. These findings affect how the cited arguments may be used; they do not change the mathematical question.

The product calculation additionally uses [Kottke–Rochon, Products of manifolds with fibered corners](https://arxiv.org/abs/2206.07262), with exact locators in the product note. The static index alternative uses [Carron, Un théorème de l'indice relatif](https://www.numdam.org/item/TSG_1996-1997__15__193_0.pdf), with its extended-domain conditions retained in [regulated-index.md](regulated-index.md).

## Fourth-batch source use

The [weighted induction](weighted-induction.md) uses the existing local cone and product results to derive a new conditional product formula; it is not a newly located published proof. The [resonant-decay analysis](resonant-decay.md) inspects [Kottke–Rochon, QFB pseudodifferential operators, v3](https://arxiv.org/abs/2103.16650v3), particularly the proof of Theorem 17.5 and its vertical kernel-decay assumption. It records why the printed maximal-face exception cannot simply be applied to a maximal resonant face.

The physical-space [gluing differential](gluing-differential.md), [reconstruction](reconstruction.md), and [chart recovery](chart-recovery.md) are proposed derivations from the specific standard gauge, weak-field, and compact-core inputs listed in those notes. Their local conclusions do not constitute a located global compactification theorem. No repeated broad literature-status search was undertaken in this batch.

## Fifth-batch source use

The [terminal resonant-face construction](mixed-parametrix.md) uses the QFB calculus in arXiv:2103.16650v3, especially Proposition 6.7, Corollary 6.9, Theorem 7.10, the suspended normal maps, and the general hypotheses of Theorem 9.18. Its proposed extension of the compact-fiber theorem is new work. The published source is not cited as already proving that extension. The two-cluster indicial strip is treated separately from the larger strip available in higher gcd.

The [nested overlap note](cluster-overlap.md) checks FKS Theorem `cpct.conj` in Section 4.4 and its following deferral paragraph. The actual manifold-with-corners and iterated-boundary-fibration realization is still announced there. The new physical-space estimates and the exact model phase cocycle do not by themselves establish that realization. This batch did not repeat the unchanged broad publication-status search.

## Sixth-batch source use

A targeted geometric search located [Bielawski, Curvature of hyperkähler quotients, arXiv:math/0702889v1](https://arxiv.org/pdf/math/0702889). Corollary 4.2 and Remark 4.1, printed p. 11, give bounded sectional curvature for the charge-k SU(2) monopole moduli spaces. [convexity.md](convexity.md) uses this published input and derives the additional uniform injectivity and averaging estimates from the local chart construction. The curvature bound alone does not supply those chart estimates or the global compactification.

## Seventh-batch source use

[Albin–Melrose, Resolution of smooth group actions, arXiv:1012.5765](https://arxiv.org/abs/1012.5765), Proposition 1.2 and Proposition 3.7, supply commuting product normals and a product structure compatible with iterated boundary fibrations on an existing manifold with corners. [collar-realization.md](collar-realization.md) separates that published statement from the new abstract thickening argument and from the stronger physical normal calibration. The cited product-structure theorem is not used as though it already constructs the monopole compactification.

The new normal formulas also use the already recorded KR ordered-product construction. The direct gcd-three primitive, the weak metric-transfer estimates, and the all-flag calibration are research derivations in this unit. Their source roles and remaining hypotheses are recorded in the corresponding notes.

## Eighth-batch source use

[local-chart.md](local-chart.md) extends the earlier physical calculations from the displayed \((2,1,1)\) example to arbitrary fixed partitions and compact terminal-core families. [global-comparison.md](global-comparison.md) then constructs the proposed controlled reference model through protected open charts, exact Jacobi substitution, relative realization, and end attachment. These stronger geometric conclusions are new arguments; the source's announced compactification theorem is not cited as proved.

The strict pair-bundle construction uses the physical Chern-number-two line, represented by \(TS^2\), matching FKS equation e22.7.10.18. Earlier informal “Hopf line” wording must retain this physical square and the inherited finite phase lattice. An unqualified Chern-number-one antipodal lift is insufficient for the strict order-two permutation argument. [face-diagram.md](face-diagram.md) and global-comparison.md make the normalization explicit.

The proposed all-sector conclusion in [output/proof.md](../output/proof.md) uses actual energy decay and the corrected weighted induction. It does not require the new terminal mixed-parametrix theorem or its source-index interpretation. No newly located published proof of the original proposition is asserted; independent review of the new component arguments remains outstanding.
