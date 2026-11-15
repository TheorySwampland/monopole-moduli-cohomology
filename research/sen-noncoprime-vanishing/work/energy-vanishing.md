# All-sector vanishing from actual energy decay and a weighted model

The actual energy estimate and the weighted product calculation give a second route to all noncoprime sectors. It uses no terminal mixed-parametrix theorem. An actual harmonic form first gains a positive power of an intrinsic radius; a controlled global comparison then places its pullback in a positive-weight model complex with zero middle cohomology. The resulting primitive returns to the complete conformal actual metric, where orthogonality forces the harmonic form to vanish.

The global comparison input is now supplied by the proposed construction in [global-comparison.md](global-comparison.md), with the arbitrary-partition local estimate in [local-chart.md](local-chart.md). This note states the analytic implication modularly so its geometric dependency remains explicit. Combining those constructions gives the proposed full argument in [output/proof.md](../output/proof.md). The geometric, actual-energy, and corrected weighted derivations await independent review.

## Required input

For each charge $k$, write

\[
X_k=\widetilde{\mathcal M}_k^0,\qquad
h_k=2k-2,\qquad \dim_{\mathbb R}X_k=2h_k.
\]

Use the following input, retaining the exact $\mu_k$ action of the problem.

1. **Actual energy calculation.** The local physical package and its finite-cover assembly in [actual-decay.md](actual-decay.md) hold. At charge $k$, they require actual noncoprime vanishing only at proper lower charges. They give a smooth invariant proper radius $\rho_k\geq1$, with $|d\rho_k|_{g_k}\leq C_k$, and a positive gain

    \[
    \rho_k^{\epsilon_k}\omega\in L^2(g_k)
    \tag{1}
    \]

    for every selected actual $L^2$ harmonic form, for some $\epsilon_k>0$.

2. **Weighted model.** A smooth model $M_k$ has the cluster and ordered-product geometry, phase coefficients, and nonresonant weighted contractions required in [weighted-induction.md](weighted-induction.md). Let $g_{B,k}$ be its complete QFB metric, $v_k\leq1$ a positive total boundary defining function on its interior, and $g_{C,k}=v_k^2g_{B,k}$. Its unreduced weighted graph cohomology satisfies

    \[
    \operatorname{WH}^{h_k}(M_k,g_{C,k},v_k^u)_p=0
    \tag{2}
    \]

    whenever $\gcd(k,p)>1$ and $u\notin\frac12\mathbb Z$.

3. **Global controlled identification.** There is a smooth diffeomorphism

    \[
    F_k:M_k^\circ\longrightarrow X_k
    \]

    intertwining the prescribed deck action, with

    \[
    c_k g_{B,k}\leq F_k^*g_k\leq C_k g_{B,k}.
    \tag{3}
    \]

    The model uses the actual compact-core topology, as in [end-assembly.md](end-assembly.md). The comparison need not extend smoothly to the ideal boundary.

4. **Radius compatibility.** On the model interior,

    \[
    c'_k\leq v_k\,(\rho_k\circ F_k)\leq C'_k.
    \tag{4}
    \]

    The next section derives (4) from the calibrated model radius and (3). It is an explicit requirement, rather than a consequence of a coarse map between metric spaces.

The weighted input (2) is vanishing of an actual graph cohomology quotient, not merely its reduced quotient. It therefore produces a primitive with the stated weighted norm. The model assumptions are those needed by the weighted induction; an arbitrary uniformly equivalent manifold with an unspecified end structure would not suffice.

## The radius comparison

The model construction uses a charge-additive squared height

\[
H=\sum_{\text{leaf}}H_i+
\sum_{\text{node}}\sum_{\text{child }A}K_A|C_A-C_{\mathrm{node}}|^2,
\qquad v=H^{-1/2}.
\tag{5}
\]

The lower radii combine by the ordered-product sum of squares, and the position terms are the weighted Jacobi coordinates. Put $h=H^{1/2}$ in this section; this radius notation is unrelated to the middle degree $h_k$.

For the calibrated cluster model,

\[
h\asymp1+\operatorname{dist}_{g_B}(\,\cdot\,,K_M)
\tag{6}
\]

for a fixed compact core $K_M$. Here are the two needed estimates.

* The local product metrics and the bounded gradients of the lower radii give $|dh|_{g_B}\leq C$, by Cauchy–Schwarz in (5). Integrating along a path to $K_M$ gives the lower bound on distance.
* A path to the core first contracts lower internal data, preserving the hierarchical clearance, and then contracts the Jacobi configurations through the finitely many model merger charts. Its length is at most a constant times the sum of the node radii and leaf heights. Fixed charge bounds the number of terms, so that sum is at most $C\sqrt H$. Phase costs are bounded and attaching the actual compact core adds only a fixed constant. This gives the upper bound on distance.

The second step is a controlled path property of the calibrated cluster model, not merely properness of $v^{-1}$. An arbitrary proper exhaustion need not satisfy it.

Because $F_k$ is a global diffeomorphism, (3) compares lengths in both directions and hence compares global distances:

\[
\sqrt{c_k}\,\operatorname{dist}_{g_{B,k}}(x,K_M)
\leq
\operatorname{dist}_{g_k}(F_k(x),F_k(K_M))
\leq
\sqrt{C_k}\,\operatorname{dist}_{g_{B,k}}(x,K_M).
\tag{7}
\]

The actual radius is a smoothed distance from a compact core, up to a bounded additive error. Changing one compact core to another changes the distance by a bounded additive amount. Equations (5)–(7) therefore prove (4). On the compact part the constants can be enlarged.

The geometry construction must provide the global map and the calibrated path property together. The local inverse theorem alone gives neither (7) nor (4).

## The actual complete conformal metric

Define

\[
g'_{C,k}=\rho_k^{-2}g_k.
\tag{8}
\]

This metric is complete. An escaping path has infinite total variation of $\log\rho_k$, and

\[
|d\log\rho_k|\leq C_k\,\rho_k^{-1}
\]

shows that its $g'_{C,k}$ length is infinite. A path staying in a bounded sublevel of $\rho_k$ cannot escape by properness and completeness of $g_k$.

In real dimension $2h_k$, the Hodge star and the $L^2$ norm on degree $h_k$ are conformally invariant:

\[
*_{g'_{C,k}}|_{\Lambda^{h_k}}
=*_{g_k}|_{\Lambda^{h_k}},
\qquad
\|\omega\|_{L^2(g'_{C,k})}
=\|\omega\|_{L^2(g_k)}.
\tag{9}
\]

Therefore an actual closed and coclosed middle-degree form is also harmonic for (8).

The metric and radius comparisons give

\[
F_k^*g'_{C,k}
=(\rho_k\circ F_k)^{-2}F_k^*g_k
\asymp v_k^2g_{B,k}=g_{C,k}.
\tag{10}
\]

This comparison holds in every form degree, including the degree of the primitive. No derivative of the conformal-factor ratio is needed to compare these Hilbert norms or to commute pullback with the exterior derivative.

## From the actual harmonic form to a model primitive

Fix $\gcd(k,p)>1$ and let $\omega$ be an actual selected $L^2$ harmonic form of degree $h_k$. Choose

\[
0<u<\min(\epsilon_k,1/2),
\qquad u\notin\tfrac12\mathbb Z.
\tag{11}
\]

Using middle-degree conformal invariance, (1), (3), and (4),

\[
\|v_k^{-u}F_k^*\omega\|_{L^2(g_{C,k})}
\leq C\|\rho_k^u\omega\|_{L^2(g_k)}
<\infty.
\tag{12}
\]

The pullback is closed and has the same prescribed character. Consequently it defines a class in the weighted graph complex in (2). That group vanishes, so there is a graph-domain form $\eta_M$ with

\[
d\eta_M=F_k^*\omega,\qquad
\eta_M\in v_k^uL^2(g_{C,k};\Lambda^{h_k-1}).
\tag{13}
\]

Since $u>0$ and $v_k\leq1$, this primitive is also in unweighted $L^2(g_{C,k})$. Pull it back to the actual space:

\[
\eta_X=(F_k^{-1})^*\eta_M.
\]

Equation (10) and smooth pullback of distributional forms give

\[
\eta_X\in L^2(g'_{C,k}),\qquad d\eta_X=\omega.
\tag{14}
\]

In particular, $\eta_X$ belongs to the maximal graph domain of $d$ for the complete metric (8). The pullback of the harmonic form need not be coclosed for the model metric; only closedness and the weighted norm were used in (12)–(13).

By (9), $\omega$ is harmonic for (8). On that complete manifold,

\[
\|\omega\|_{L^2(g'_{C,k})}^2
=\langle d\eta_X,\omega\rangle
=\langle\eta_X,\delta_{g'_{C,k}}\omega\rangle
=0.
\tag{15}
\]

Thus $\omega=0$. This step uses an actual primitive in the complete conformal metric; it does not require a comparison of harmonic representatives or a mixed parametrix on the model.

## The induction is noncircular

Begin with the established charge-two noncoprime vanishing. Charge one has no noncoprime sector. Suppose actual noncoprime vanishing has been proved for every magnetic charge below $k$.

[Hitchin's off-middle-degree theorem](https://arxiv.org/pdf/math/9909002) gives vanishing outside the middle degree on every strongly centered monopole space. Hence the inductive lower middle-degree statements imply that the **entire** lower noncoprime harmonic kernels vanish. Those are the lower-factor inputs used in actual-decay.md to obtain their global Hardy estimates.

The actual energy argument then gives (1) at charge $k$. The weighted product induction gives (2) independently of current-charge harmonic vanishing: it is an induction on the product complexity, using the local cone comparison and the nonresonant contraction. Equations (11)–(15) prove the current-charge middle-degree vanishing. Hitchin's theorem again supplies the zero off-middle kernel for use at the next charge.

Every merged lower factor occurring in a proper current boundary partition has magnetic charge strictly below $k$. No estimate at charge $k$ is justified by assuming its own harmonic kernel already vanishes. Primitive coprime factors use the bounded exterior phase contraction and their ordinary compact-support comparison; their allowed middle kernel is retained.

The conclusion under the stated inputs is

\[
\boxed{
\mathcal H^{2k-2}_{(2)}(X_k)_p=0
\quad\text{for every }k\geq2
\text{ and }\gcd(k,p)>1.}
\tag{16}
\]

This includes the trivial character and all nontrivial noncoprime characters. It implies the specified high-charge proposition once the global geometric premise and the new analytic derivations are established.

## Current scope

This assembly replaces the model harmonic-decay step of conditional-vanishing.md by actual energy decay. Its dependencies are the corrected unreduced weighted calculation, the local physical energy induction, and a global character-compatible metric comparison with the calibrated radius.

The proposed global comparison and its distance estimate are recorded in global-comparison.md. Combining that construction with the implication above gives (16) as the proposed research conclusion. The argument does not assume the announced actual compactification and does not import the terminal noncompact-fiber mixed-parametrix construction. Its new component proofs remain to be independently reviewed.
