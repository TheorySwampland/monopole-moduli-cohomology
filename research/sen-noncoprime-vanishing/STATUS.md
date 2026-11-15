# Noncoprime Sen vanishing research status

Updated 2026-11-15. The exploration has begun and the full [entry](ENTRY.md) has been read. The specified proposition remains unresolved: this batch provides no unconditional vanishing theorem for the requested high-charge sectors and no counterexample. The original scope remains every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\), including \(p=0\).

## Main result of this batch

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

When \(d=2\), only \((q,q)\) remains. [The gcd-two note](work/gcd-two.md) develops a proposed conditional vanishing argument for this entire family, including \((k,p)=(4,2)\). It uses middle-degree conformal invariance, the character-projected QFC local complex, and the triviality of a rank-one local system on \(\mathbb{RP}^2\). Its explicit geometric and uniform homotopy hypotheses have not been established for the actual monopole metric. The argument awaits independent review; it is not a proof of the original proposition.

## Result and limitation

| Route | Established or derived here | Remaining issue |
| --- | --- | --- |
| [Cluster](work/cluster.md) | Exact resonance criterion, scaled partition structure, and the phase/exchange model for two equal clusters | Uniform realization on the actual metric and control of interacting resonant strata |
| [Gcd two](work/gcd-two.md) | A detailed conditional argument reducing the middle-degree boundary contribution to \(H^2(\mathbb{RP}^2;\mathbb C)=0\) | Announced geometry, saturated-chart homotopy bounds, and compatible QFC localization |
| [Primitive](work/primitive.md) | Ordinary exactness in every target sector; a proved annular primitive estimate sufficient for vanishing | Constructing a primitive with that estimate on the monopole space |
| [Index](work/index.md) | A relative localized heat identity that cancels the bulk contribution before exhaustion | Proving a relative boundary flux of \(-1\), including long-time and nested-cluster estimates |
| [Geometry](work/geometry.md) | Existing partial metric results control fixed compact sets of cluster data | Uniformity when a cluster itself degenerates; a weaker bounded-contraction theorem may suffice |

The [source record](work/source.md) preserves the literature refresh and local source locators. The inspected references still leave the announced compactification as an assumption. Kottke–Rochon's charge-4 obstruction is not merely a missing estimate: their Lemma 6.6 gives a noninjective weighted-to-ordinary map. The character \(p=2\) removes the offending \((3,1)\) face at charge four; \(p=0\) does not.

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

1. Develop the minimal geometry needed by the gcd-two argument: use the proved partial compactification on a compact truncation of the \((q,q)\) fiber, and establish a bounded character contraction on the nonresonant complement with compatible overlap control. This may avoid proving every feature of the full announced compactification, but the required uniform estimate is still missing.
2. Extend the character-projected local calculation to the resonant partition structure for \(d>2\). Track the relative phase-torus cohomology, permutation local systems, exceptional radial degrees, and the connecting maps between strata. In particular, retain \(p=0\) as part of the main objective.
3. Keep the relative heat-flux route as a distinct alternative. The immediate model calculation is the \(2+2\) channel with its actual exchange action; the decisive transfer estimate must hold for heat times comparable to separation squared, not merely fixed time.

Do not restart the baseline search or recheck unchanged input without a concrete new reason. On resumption, reread the full entry as it requires, then continue from these specific gaps. The notes preserve failed shortcuts and hypothesis boundaries so future work can advance without assuming that the original proposition has been settled.
