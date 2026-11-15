# Noncoprime Sen vanishing research status

Updated 2026-11-15 after the second research batch. The specified proposition remains unresolved: no unconditional vanishing theorem for the requested high-charge sectors and no counterexample has been obtained. The original scope remains every \(k\ge4\) and every \(p\) with \(\gcd(k,p)>1\), including \(p=0\). The full [entry](ENTRY.md) was reread on resumption.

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

For \((k,p)=(4,2)\), the internal charge-two input is established. The unresolved application is now sharply specified: realize the phase contractions and equivariant bundle transfer with uniform bounds on the actual \(2+2\to2+1+1\) transition, including its overlap with further splitting. The formal interaction-matrix model satisfies the bound; the actual gluing estimate is still missing.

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

## Result and limitation

| Route | Established or derived here | Remaining issue |
| --- | --- | --- |
| [Cluster](work/cluster.md) | Exact resonance criterion, scaled partition structure, and the phase/exchange model | Uniform realization on the actual metric and control of interacting resonant strata |
| [Gcd two](work/gcd-two.md), [transition](work/transition.md), [symmetry](work/symmetry.md) | Conditional QFC argument, compensated excision, and a direct bounded primitive on the relative model | Uniform phase action and equivariant transfer on the actual multiscale region |
| [Primitive](work/primitive.md) | Ordinary exactness in every target sector; a proved annular primitive estimate sufficient for vanishing | Constructing a primitive with that estimate on the monopole space |
| [Configuration](work/configuration.md), [critical mode](work/critical.md), [angular extension](work/angular-extension.md) | Explicit ordinary obstructions and a finite-quotient middle extension with target-degree vanishing for every \(d\) | A filtered comparison respecting the varying QFC cutoff, trace defects, and reduced domain |
| [Index](work/index.md), [heat model](work/heat-model.md) | Relative bulk cancellation and exact free outer flux \(-1\) | Transfer to the actual operator, including the shrinking core, long-time tail, and nested clusters |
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

1. Prove the actual transition estimate isolated in [transition.md](work/transition.md): a uniform metric comparison, or directly uniform phase-pullback and generator bounds, for internal separation \(r\ge r_0\) and outer separation \(R\ge4r\). Fixed-\(r\) asymptotics do not supply this. Compensated excision and the symmetry primitive explain precisely how the estimate would be used.
2. Establish the filtered angular comparison specified in [angular-extension.md](work/angular-extension.md), beginning with the three-cluster residue map and the varying cutoff. For \(k=4,p=0\), determine which classes in KR's failed fiber comparison extend radially and how they connect to neighboring strata. The finite-quotient model shows a possible cancellation of the \(d=6\) candidates; the actual analytic domain must supply it.
3. For the heat alternative, establish the projected limiting operator and an integrable bound for its rescaled flux. The free calculation is complete; the next work is the operator/domain comparison and uniform tail control.

Do not restart the baseline search or recheck unchanged input without a concrete new reason. On resumption, reread the full entry as it requires, then continue from these specific gaps. The notes preserve failed shortcuts and hypothesis boundaries so future work can advance without assuming that the original proposition has been settled.
