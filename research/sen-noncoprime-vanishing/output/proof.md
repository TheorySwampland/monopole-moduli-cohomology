# Proposed proof of noncoprime Sen vanishing

Research conclusion on 2026-11-15: the proposition in [the supplied statement](../input/18-sen-noncoprime-vanishing.md) has a proposed affirmative resolution. The argument below uses new geometric and analytic lemmas developed in this research unit. They have not undergone independent review. This is a research proof, not a report that the result has been established in the published literature.

## Statement

Let \(X_k=\widetilde{\mathcal M}_k^0\) be the specified strongly centered charge-\(k\) SU(2) monopole space with its actual complete metric \(g_k\). Let \(\alpha_\zeta\) be the specified generator of the deck group \(\mu_k\). The proposed conclusion is

\[
\boxed{\quad
\mathcal H^{2k-2}_{(2)}(X_k)_{p}=0
\quad
\text{for every }k\ge4,\quad 0\le p<k,\quad
\gcd(k,p)>1.
\quad}
\]

The proof also retains the established charge-two noncoprime case as the induction base. It includes the high-charge trivial character \(p=0\).

## Geometric comparison

[The global comparison construction](../work/global-comparison.md), with its [arbitrary-partition local estimate](../work/local-chart.md), gives a compact model \(\overline Y_k\) with the required iterated cluster fibrations and a smooth interior diffeomorphism

\[
F_k:Y_k=\operatorname{int}\overline Y_k\longrightarrow X_k.
\]

It intertwines the actual deck action and satisfies

\[
C_k^{-1}g_{B,k}\le F_k^*g_k\le C_k g_{B,k},
\qquad
v_k\,(\rho_k\circ F_k)\asymp1.
\tag{1}
\]

Here \(g_{B,k}\) is a smooth complete QFB reference metric, \(v_k\le1\) is its calibrated total defining function, and \(\rho_k\ge1\) is a smooth proper actual radius with bounded gradient. Constants depend on the fixed charge; no uniformity as \(k\to\infty\) is required.

The construction retains open model parameter charts at each lower charge. Their interior transitions use exact weighted Jacobi substitution and the physical Chern-number-two pair bundle. This supplies the normal-coordinate compatibility before relative collar realization. Actual local maps use one direct gluing prescription per compact terminal partition. Controlled overlaps permit intrinsic averaging; properness, a protected all-unit singleton fiber, and attachment of the actual compact core give the global diffeomorphism. The actual finite cover extends over the reduced model.

This is the new geometric derivation in the proof. The announced FKS compactification is not an additional premise. The proof needs the controlled interior comparison (1); it does not claim smooth asymptotic expansion of the actual metric at the model boundary.

## Weighted middle group

Put

\[
d=\gcd(k,p)>1,\qquad
t=d-1,\qquad
I=2k-2d,\qquad
h=2k-2=I+2t.
\]

The [weighted product induction](../work/weighted-induction.md), applied to the constructed model, gives cohomology only in the two degrees

\[
I,\qquad I+4t
\]

at the noncritical weights used here. In particular,

\[
\operatorname{WH}^{h}
\bigl(Y_k,v_k^2g_{B,k},v_k^u\bigr)_p=0
\qquad
\left(u\notin\tfrac12\mathbb Z\right).
\tag{2}
\]

This is unreduced graph cohomology, so its vanishing supplies an actual primitive with the stated weighted norm.

The induction uses the exact resonance condition: every surviving cluster charge is divisible by \(q=k/d\). For common-conformal-factor products, refinement changes the parameters by \((t,c)\mapsto(t-e,c+e)\), preserving the low cutoff. The high compact-support branch lies above the exceptional local-cone comparison degree. Finite sphere-quotient coefficient sheaves and their orientation connecting maps complete the calculation. Thus the exceptional comparison is handled by a degree estimate and a natural map, rather than discarded.

The calculation incorporates the direct charge-two threshold \(a<1/2\) from [weight-threshold.md](../work/weight-threshold.md) and the recalculation in [weight-recalculation.md](../work/weight-recalculation.md). The supplied source files are unchanged.

## Positive weight on the actual harmonic form

Proceed by strong induction on magnetic charge. Assume the target middle-degree vanishing at every proper lower charge. Hitchin's off-middle-degree theorem then makes the entire lower noncoprime harmonic kernel zero.

[The actual energy argument](../work/actual-decay.md) gives, outside a compact set, a weighted Hodge-energy strip

\[
\|\rho_k^a du\|^2+\|\rho_k^a\delta_{g_k}u\|^2
\ge
\kappa_k^2\|\rho_k^{a-1}u\|^2,
\qquad 0\le a\le1.
\tag{3}
\]

Its components are the [Hardy estimate](../work/channel-hardy.md), the [weak metric comparison](../work/operator-comparison.md), and the actual partial-tube localization. Primitive lower factors retain their harmonic projections. Noncoprime lower factors use global Hardy bounds, which allow continuous spectrum at zero. Moving primitive cutoffs at \(R^{3/4}\) make their tail and metric-mixing errors absorbable. The proof includes the finite-sheet IMS normalization and does not require those partial parametrizations to be globally injective.

For an actual selected harmonic form \(\omega\), apply (3) at \(a=1\) to an inner-cutoff multiple of \(\min(\rho_k^\epsilon,T^\epsilon)\omega\). Its energy is the cutoff commutator. Choosing \(\epsilon>0\) small absorbs that term, and then \(T\to\infty\) gives

\[
\rho_k^\epsilon\omega\in L^2(g_k).
\tag{4}
\]

This step requires vanishing only at smaller magnetic charges. The current-charge vanishing is not used to prove its own first decay estimate.

## Primitive and vanishing

Choose

\[
0<u<\min(\epsilon,1/2).
\]

Middle-degree conformal invariance, (1), and (4) imply

\[
F_k^*\omega\in
v_k^u L^2(v_k^2g_{B,k}).
\]

The form is closed and has the prescribed character. Equation (2) therefore gives a graph-domain primitive

\[
d\eta_Y=F_k^*\omega,
\qquad
\eta_Y\in v_k^u L^2(v_k^2g_{B,k}).
\tag{5}
\]

Since \(u>0\) and \(v_k\le1\), this primitive is also unweighted \(L^2\) for the model conformal metric.

On the actual space set

\[
g'_{C,k}=\rho_k^{-2}g_k,
\qquad
\eta_X=(F_k^{-1})^*\eta_Y.
\]

The proper radius and bounded gradient make \(g'_{C,k}\) complete. Equation (1) gives

\[
F_k^*g'_{C,k}\asymp v_k^2g_{B,k},
\]

so \(\eta_X\in L^2(g'_{C,k})\) and \(d\eta_X=\omega\) in the maximal graph domain.

In real dimension \(4k-4=2h\), the degree-\(h\) Hodge star and norm are conformally invariant. Thus \(\omega\) is harmonic for \(g'_{C,k}\). Completeness and the graph-domain identity give

\[
\|\omega\|_{L^2(g'_{C,k})}^2
=
\langle d\eta_X,\omega\rangle
=
\langle\eta_X,\delta_{g'_{C,k}}\omega\rangle
=0.
\]

This proves the current-charge statement. Hitchin's theorem again supplies off-middle vanishing for the next induction step. The detailed analytic assembly is [energy-vanishing.md](../work/energy-vanishing.md).

## Dependency and review status

| Part | Principal record | Evidential status |
| --- | --- | --- |
| Uniform compact-terminal gluing for arbitrary partitions | [Local chart](../work/local-chart.md), [reconstruction](../work/reconstruction.md), [phase chart](../work/phase-chart.md) | New physical-space derivation using the stated standard monopole inputs |
| Global reference model and actual identification | [Face diagram](../work/face-diagram.md), [normal calibration](../work/normal-calibration.md), [global comparison](../work/global-comparison.md) | New protected-open-chart induction and end assembly |
| Unreduced weighted middle vanishing | [Weighted induction](../work/weighted-induction.md) | New product calculation using the KR local cone theorem and corrected weights |
| Actual positive-weight gain | [Operator comparison](../work/operator-comparison.md), [actual decay](../work/actual-decay.md) | New weak-metric and localization argument |
| Final transfer and charge induction | [Energy vanishing](../work/energy-vanishing.md) | Explicit deduction from the preceding components |
| Published topology and analytic framework | [Source record](../work/source.md) | Primary-source inputs with their scope retained |

No separate announced global compactification hypothesis remains identified in this assembled proof. The substantial new component arguments, especially the physical reconstruction, protected open-chart induction, weighted product calculation, and actual localization, remain to be independently reviewed.

The exploration also retains a direct gcd-two proof, a horn-dependent direct gcd-three route, and a mixed-parametrix alternative. Those routes are not required for the proof above. Their separate scopes and unresolved alternative interfaces are recorded in [STATUS.md](../STATUS.md).
