# Geometry needed for the two-cluster route

Status on 2026-11-15: the published cluster results inspected here do not remove the geometric hypothesis from [the proposed gcd-two argument](gcd-two.md). They supply the metric near fixed interior data of the surviving face. Uniform control near its noncompact fibre end and across the discarded region remains to be established. This is a scope finding and a proposed weaker replacement lemma, not a proof that the replacement is impossible.

The subsequent [transition calculation](transition.md) supplies a compensated excision lemma. It shows that separate bounds on conformal cutoff gradients in the sufficient package below can be replaced by bounds on the cutoff derivative composed with the phase homotopy. The missing uniform phase action itself remains necessary.

The later physical-space construction is recorded in [minimum-separation.md](minimum-separation.md), [gluing-differential.md](gluing-differential.md), [reconstruction.md](reconstruction.md), and [chart-recovery.md](chart-recovery.md). The fifth batch adds proposed [fixed-partition phase charts](phase-chart.md), [nested overlap estimates](cluster-overlap.md), and a [bounded descent lemma](bounded-descent.md) that permits different phase actions on different intersections. These are new derivations awaiting review, not stronger published scope for the sources below. The outstanding task is global assembly or the direct finite-cover implementation.

## Source scope

### Kottke and Singer

Inspected [arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1), the sole arXiv version listed when checked. Its publication is listed as *Memoirs of the AMS* 280 (1383), 2022, on [Kottke's research page](https://ckottke.github.io/research.html); the published text was not compared with the preprint.

[Theorem 1.2](https://arxiv.org/html/1512.02979v1#S1) constructs a gluing map near each fixed ideal monopole. Theorem 1.3 gives a complete expansion in the separation parameter, with leading product metric and an error of order \(\varepsilon\). The construction in §5.5, source label `T:smooth_map` in `global.tex`, explicitly has quantifiers

\[
K\Subset\mathcal U\quad\Longrightarrow\quad
\varepsilon_K>0,\qquad
\Psi:K\times(0,\varepsilon_K)\longrightarrow\mathcal M_k.
\]

Here \(K\) is compact in the ideal data. The introduction restricts the asymptotic region to cluster separations of comparable size. Section 1.2 leaves the construction and metric control of two-parameter transition families to future work. It illustrates this with the transition between \(2+1\) and \(1+1+1\). Consequently, the stated estimates cannot be read as uniform estimates when internal cluster data also escape to infinity.

Source locator: `intro.tex`, labels `T:main_one`, `T:main_two`, and §1.2; `global.tex`, §5.5 and label `T:smooth_map`. The downloaded author source was inspected in a temporary directory.

### Bielawski

Inspected [*Monopoles and clusters*, arXiv:hep-th/0702190v2](https://arxiv.org/abs/hep-th/0702190v2), revised 2008-04-09. Theorem 12.1 compares the actual monopole metric with a **two-cluster** metric:

\[
\|\Phi_{\zeta_0}^{*}g-\widetilde g\|
\le C(K)e^{-\alpha(K)R},\qquad R\ge R_0(K).
\]

Its domain imposes a bound \(K\) on cluster size and a chart condition on \(\zeta_0\). Section 13.5 only proposes an order-\(R^{-1}\) comparison between the cluster metric and the product of lower-charge metrics. Section 13.6 discusses the construction for more than two clusters, but explicitly leaves asymptotic coverage to be shown. The introductory discussion of arbitrary partitions is therefore broader than the proved comparison theorem used here.

Source locator: the single author-source file `mon4.tex`, equation label `K`, theorem label `compare2`, and remarks 13.5–13.6. The source was inspected in a temporary file.

## Consequence for the surviving face

Write \(k=2q\), \(p=2s\), and \(\gcd(q,s)=1\). The [character calculation](cluster.md) leaves only the proper partition \((q,q)\). Its base is \(\mathbb{RP}^{2}\), but its fibre contains two noncompact lower-charge moduli factors. A sequence can satisfy

\[
R_{\mathrm{outer}}\longrightarrow\infty,
\qquad
R_{\mathrm{inner}}\longrightarrow\infty,
\qquad
R_{\mathrm{inner}}/R_{\mathrm{outer}}\longrightarrow0.
\]

It then leaves every fixed compact set of ideal data on the \((q,q)\) face. Character acyclicity at the refined face is a cohomological statement. It does not itself give uniform metric estimates, bounded primitives, or a partition of unity suitable for the Hilbert complex near this transition.

For the first case \((k,p)=(4,2)\), the issue already occurs when one charge-two cluster breaks into two charge-one monopoles while the separation from the other charge-two cluster grows faster. A fixed compact-fibre two-cluster theorem does not cover that whole limit. The mixed three-cluster configuration also cannot simply be assigned to Bielawski's two-cluster theorem.

The FKS decomposition cover in §5, especially the proposition with source label `thm:decomposables.cover`, is useful topological organization. The existence of such regions does not alone provide their metric comparison, compatible phase action, or bounded derivatives of the cutoffs for the conformally rescaled complex. Those are the analytic properties needed below.

## A weaker geometric target

The projected argument may need less than a full polyhomogeneous compactification. One can try to retain a compact truncation of the resonant fibre, where Kottke–Singer applies, and eliminate the complement by controlled chain homotopies. A useful sufficient package would consist of the following data.

* A complete conformal metric \(g'=v^2g\), deck invariant, whose restriction to the retained region is uniformly equivalent to the two-cluster cusp model needed in the local cone calculation.
* A cover of the discarded region, and of the relevant intersections, by invariant cluster charts. Each chart has a path \(F_t\) from the identity to a deck power \(A^a\) with \(\zeta^{pa}\ne1\).
* Uniform bounds on pullback \(F_t^*\) in the relevant \(L^2(g')\) form degrees and on the generating vector field \(X_t\) in \(g'\). These imply boundedness of

    \[
    K\omega=\int_0^1 F_t^*(\iota_{X_t}\omega)\,dt,
    \qquad
    dK+Kd=(A^a)^*-1.
    \]

    Projection to character \(p\) and division by \(\zeta^{pa}-1\) gives a bounded contraction on that chart.

* Compatible overlap data and a finite cover, or a controlled locally finite replacement, with bounded \(g'\)-gradients of the partition of unity. These must justify the passage from chartwise contraction to the required cohomological excision.

This package asks for uniform equivalence and bounded homotopies rather than complete metric expansions at every corner. Its derivation from the actual monopole metric has not been supplied. In particular, allowing the truncation parameter to grow and choosing a corresponding smaller \(\varepsilon_K\) is insufficient: the chain homotopy and cutoff bounds must stay controlled in the resulting exhaustion.

The most concrete continuation is the \(2+2\to2+1+1\) transition. Establish an exact local phase action with uniform form-pullback and vector-field bounds there, then construct compatible cutoffs. A successful estimate would address the missing property directly without first constructing every expansion in the announced compactification.
