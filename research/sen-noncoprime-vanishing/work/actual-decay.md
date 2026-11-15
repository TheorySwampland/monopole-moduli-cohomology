# Positive-weight gain on the actual monopole end

This note gives a proposed induction for positive-weight gain using the local physical chart package, rather than a global smooth QFB compactification. The new localization step keeps the full actual lower-charge manifold in a partial coarse tube. Fixed compact lower-core charts are used to construct that tube, not as scalar IMS boundaries for a primitive harmonic state.

The distinction is essential. At a fixed internal cutoff radius $A$, an exponentially small error $e^{-cA}$ is still independent of the outer radius $R$, and cannot be absorbed by an $R^{-1}$ estimate as $R\to\infty$. The construction below permits $A(R)=R^{3/4}$ with a uniform outer threshold. It then controls both the primitive tail and the metric-induced mixing with its complement.

The conclusion is conditional on the local physical lemmas developed in this unit and on actual noncoprime vanishing at smaller magnetic charges. Those local geometric derivations and the present induction await independent review. No global fibred-corner realization or smooth extension of the actual metric is added as a hypothesis.

## Inductive conclusion

Fix a charge $k$ and a deck character $p$. Assume the following lower-charge information.

* The local physical chart, reconstruction, exact centering, and resolved-overlap statements used in [phase-cover.md](phase-cover.md), [cluster-overlap.md](cluster-overlap.md), and [operator-comparison.md](operator-comparison.md) hold at charge $k$ and for the proper cluster charges involved.
* In every lower noncoprime sector, the actual $L^2$ harmonic kernel vanishes.
* The exterior weighted Hardy strip has already been established at lower charge. In lower coprime sectors, the finite bounded phase contraction supplies the exterior gap, a finite-dimensional primitive kernel, and its exponential localization.

Then the construction below gives a proper smooth radius $\rho\geq1$ with bounded gradient, a compact set $K$, and $\kappa>0$ such that, for selected forms supported outside $K$,

\[
\|\,\rho^a du\,\|^2+\|\,\rho^a\delta u\,\|^2
\geq\kappa^2\|\,\rho^{a-1}u\,\|^2,
\qquad 0\leq a\leq1.
\tag{1}
\]

The constants may depend on $k,p$, but not on cluster separation ratios. In particular every selected $L^2$ harmonic form satisfies

\[
\rho^\epsilon\omega\in L^2
\tag{2}
\]

for some $\epsilon>0$. The argument does not assume a positive spectral gap on a lower noncoprime factor.

The strip is established before using vanishing at the current charge. The lower vanishing hypothesis supplies global lower Hardy estimates through the compact-core argument of [channel-hardy.md](channel-hardy.md). In a coprime current sector, the bounded nonresonant phase contraction gives the stronger exterior gap directly.

## Radius and the finite physical cover

Use the implemented finite phase cover, including its compact internal families, exact finite deck normalization, larger clearance domains, and the compact centered remainder. At fixed charge only finitely many families and partition types occur.

On a lower space choose a smoothed distance $s$ from a fixed compact core. It is proper and has bounded gradient. The physical strong-field diameter obeys

\[
D_{\mathrm{phys}}(z)\leq C(1+s(z)).
\tag{3}
\]

Indeed, on a fixed sufficiently short actual path segment, local recovery bounds the displacement of the cluster centers. The terminal core diameters belong to the same finite bounded family. Concatenating these short segments proves (3). No globally smooth extraction map is needed.

The outer radius in a terminal chart is comparable to distance from the actual compact core. One bound follows from (3). For the other, connect the compact internal data to one of finitely many fixed choices and move the ordered centers through separated configurations to a fixed generic shape. In three dimensions such a path can be chosen with length bounded by a charge-dependent constant times the original configuration diameter: first expand, move the finitely many centers along separated arcs, and then contract the generic shape to the fixed threshold. The full phase torus and its parallel transport have bounded additional length. The chart metric comparison bounds the actual length. Thus a smoothed actual distance $\rho$ is comparable to the physical root radius $R$ on the end charts.

Weights can therefore be estimated in the chart radius and then compared to $\rho$. The final harmonic cutoff argument uses $|d\rho|\leq C$. The internal projections below use the chart radius $R$, which is independent of the internal fiber coordinates.

Choose the compact core invariant under the finite deck group and the compact rotation group. Its distance function is invariant. A smooth approximation with bounded additive error and bounded gradient can be averaged over those groups without losing either property. Thus $\rho$ can be taken invariant as well as proper. The conformal metric $\rho^{-2}g$ is complete: along an escaping path, its length is at least a constant times the total variation of $\log\rho$, which diverges. On a region of bounded $\rho$, completeness follows from that of $g$. Consequently the common-conformal norms in the fine and horn charts agree up to fixed factors with a single global complete conformal metric.

## Partial coarse tubes over actual lower spaces

Let $\lambda$ be a proper coarse partition and let $Z_\lambda$ be the product of its **actual** strongly centered lower-charge spaces. Retain the coarse GM phase bundle and the finite centered/deck identifications. Write $S(z)$ for a smoothed product distance on $Z_\lambda$.

A partial tube is needed on a domain of the form

\[
R>R_0,\qquad S(z)<\sigma r_{\mathrm{out}},
\tag{4}
\]

where $r_{\mathrm{out}}$ is the minimum coarse separation and $\sigma$ is fixed and small. On a regular angular region, $r_{\mathrm{out}}$ is comparable to $R$.

This domain cannot be obtained merely by allowing the compact family in the original gluing theorem to grow with $R$. Its threshold could depend arbitrarily on that family. Instead, cover the known manifold $Z_\lambda$ by its fixed finite physical cover, together with a compact interior chart. On each member construct the outer gluing from the same exact lower monopole $z$, using its resolved multi-Dirac reference.

The relevant overlap estimate is

\[
\|G_i-G_j\|+\|DG_i-DG_j\|
\leq C\left(R^{-1/2}+\frac{D_{\mathrm{phys}}(z)+1}{R^2}\right).
\tag{5}
\]

There is no inner $r_{\min}^{-1/2}$ term in (5). This is stronger than the direct-fine-versus-iterated estimate in the overlap note, and its reason must be stated.

Both outer recipes begin with the identical exact mass-normalized lower field. Their inner corrections therefore cancel identically. The remaining differences are the exterior resolved reference, the external harmonic perturbation on fixed fine-core collars, and the outer matching cutoff. Uniform parametric reconstruction gives an inverse-square remainder relative to either resolved reference. On an annulus of radius $R$, the reference difference and its normalized parameter derivative are consequently $O(R^{-2})$; cutoff defects are $O(R^{-3})$ on volume $O(R^3)$. The physical inverse gives the $R^{-1/2}$ term in (5). The fixed fine collars contribute $O((D_{\mathrm{phys}}+1)/R^2)$.

The exact lower representatives must be identified by their based gauge before this subtraction. Use the same covariant parameter connection on that exact lower family, as in the parametric reconstruction argument. Gauge naturality then makes the shared lower field and its shared covariant derivative cancel. Subtracting two unrelated coordinate representatives would not prove (5).

The same tangent calculation, now comparing against the exact lower tangent frame rather than its fine approximation, gives

\[
\left|\Psi_\lambda^*g-g_{\mathrm{prod}}\right|_{g_{\mathrm{prod}}}
\leq C\left(R^{-1/2}+\frac{D_{\mathrm{phys}}(z)+1}{R^2}\right).
\tag{6}
\]

The normalized lower tangents have inverse-square resolved tails, so their discarded norm outside the outer matching ball is $O(R^{-1/2})$, uniformly in the internal diameter. Their exact inner Gram matrix is retained. The mass-tail cancellation and the fixed-mass rescaling are those of the resolved-overlap construction.

Patch these finitely many outer maps on the known smooth domain $Z_\lambda$ by the intrinsic mean of [convexity.md](convexity.md). The lower partition has bounded gradient. Its derivative contributes the difference (5), so the patched map is a local diffeomorphism with the same estimate (6). By (3), the domain (4) is available with one fixed $R_0$ and $\sigma$; no threshold $S(K_{R^\alpha})$ is being introduced.

The construction is equivariant under the finite deck and relabeling actions by averaging the lower cover and using uniqueness of the mean. Exact center and total phase can be normalized as in the phase-cover construction. On the ordered cover the fundamental group is generated by phase circles and the prescribed finite identifications; periods of the flat total-phase error are checked on fixed compact representatives and are integral. They vanish after increasing $R_0$. Increasing $R$ along a homotopy preserves (4), so this check also fixes the lift on the noncompact partial tube.

For energy estimates the patched tube need not be proved globally one-to-one. Uniform bounded multiplicity suffices. On each lower cover member it is a small $C^1$ perturbation of the injective resolved chart. If two parameters in that member had the same image, their resolved-chart images would be uniformly close. The recovery ball and the injectivity of the larger resolved chart put them in one normalized coordinate ball, where the small derivative perturbation is injective. The finite number of cover members and finite relabeling group therefore bound the multiplicity.

This bounded-multiplicity conclusion supplies the square-localization argument below, but does not supply a genuine product-horn atlas for a Čech cohomology calculation. [horn-realization.md](horn-realization.md) isolates the additional inverse framed-extraction estimate needed for that stronger use.

Work on a smaller domain with clearance inside (4). On the support of the cutoffs below, bounded actual image forces bounded coarse radius by physical extraction, and then bounded $S(z)$ by (4). Thus the relevant source branches are proper over compact target sets. No properness claim is made for an open tube up to its artificial finite boundary.

This partial-tube construction uses actual lower manifolds and their exact chart transitions. It does not require the simultaneous normal-coordinate realization of a new ideal corner space.

## Primitive kernel and complement

On a primitive lower sector the bounded exterior phase contraction gives a positive exterior Hodge-energy bound. Compact-core elliptic theory gives a finite-dimensional kernel and a gap on its orthogonal complement. The truncated-exponential argument then gives

\[
e^{cs}\eta\in L^2
\]

for every primitive kernel form, with the corresponding derivative bounds. These are the arguments recorded in [channel-decay.md](channel-decay.md).

On a product of primitive factors, let $P$ be the kernel projection and $Q=1-P$. The product complement has a gap, and a bounded degree-minus-one operator $K$ satisfies

\[
dK+Kd=Q,\qquad KP=PK=K^*P=0.
\tag{7}
\]

Relative nonzero Fourier modes have their bounded circle contraction before this primitive projection is used. Only the relative Fourier-zero mode forces the primitive internal characters required here.

Choose

\[
A(R)=R^\alpha,\qquad \frac12<\alpha<1,
\]

for example $\alpha=3/4$. The partial tube contains $s\leq 4A(R)$ for large $R$. Truncating the kernel forms there and normalizing their Gram matrix gives $P_R$ with

\[
\|P_R-P\|+\|R\partial_RP_R\|
\leq C R^M e^{-cA(R)}.
\tag{8}
\]

This is an admissible moving truncation on the actual partial tube. It is not justified by the finite compact-core cover alone. The following energy estimate can equivalently be written using $P$ and its exponential tail; it does not differentiate an actual-metric spectral projection.

## Weak complement estimate with metric mixing

Let $G=1+H$ encode the pulled-back actual inner product relative to the complete product metric. By (6), on $s\leq 4A(R)$,

\[
\|H\|\leq\varepsilon(R),\qquad \varepsilon(R)\leq C R^{-1/2}.
\tag{9}
\]

The actual metric need not preserve the reference decomposition $P+Q$. Pair (7) with a general test form $u=p+v$, $p=Pu$, $v=Qu$, in the actual inner product:

\[
\langle u,Qu\rangle_g
=\langle\delta_gu,Ku\rangle_g+\langle u,Kdu\rangle_g.
\]

Since $Ku=Kv$ and $K^*p=0$ in the reference metric, the right side is bounded by

\[
C\bigl(\|du\|+\|\delta_gu\|\bigr)
\bigl(\|v\|+\varepsilon(R)\|p\|\bigr).
\]

The left side is at least $c\|v\|^2-C\varepsilon(R)\|p\|\|v\|$. Solving this quadratic inequality gives

\[
\|Qu\|\leq C\bigl(\|du\|+\|\delta_gu\|\bigr)
+C\varepsilon(R)\|Pu\|.
\tag{10}
\]

This is an operator estimate for arbitrary test forms. It does not replace the metric-mixing error by an unjustified $R^{-1}$ term.

Multiplication by a power of the outer radius commutes with $P,Q,K$. Applying (10) to that multiplier adds only its $O(R^{-1})$ commutator with $d+\delta$. Thus the same estimate with an outer weight has mixing coefficient $\varepsilon(R)+C/R$. This is enough for the internal cutoff.

## Internal primitive cutoff cost

Let $\chi_R$ be a scalar cutoff whose internal transition is in $A(R)\leq s\leq2A(R)$ and whose derivatives are bounded by $C/A(R)$, including the smaller outer derivative. Split $u=Pu+Qu$ only to estimate its cutoff error.

On $Pu$, exponential localization gives

\[
\|R^a d\chi_R\,Pu\|^2
\leq C\sup_{R\geq R_*}
\left(\frac{R^2}{A(R)^2}e^{-cA(R)}\right)
\|R^{a-1}Pu\|^2.
\]

Apply the weighted version of (10) to the $Q$ term, with multiplier $R^a/A(R)$. Uniformly for $0\leq a\leq1$,

\[
\begin{aligned}
\|R^a d\chi_R\,u\|^2
\leq{}&
\epsilon_1(R_*)\bigl(\|R^adu\|^2+\|R^a\delta_gu\|^2\bigr)\\
&+\epsilon_2(R_*)\|R^{a-1}u\|^2,
\end{aligned}
\tag{11}
\]

where both coefficients tend to zero as the discarded outer radius $R_*$ tends to infinity. The decisive mixing factor is

\[
\frac{R^2}{A(R)^2}\varepsilon(R)^2
=O(R^{1-2\alpha})\longrightarrow0.
\tag{12}
\]

The complementary energy term has the small factor $A(R)^{-2}$. Formula (12) is why $\alpha>1/2$ is used here. The exponent $1/3$ used for a different first-order operator expansion in the earlier channel note is not used in this weak-metric argument.

Beyond this primitive cutoff, the primitive charge has split into a proper partition. That refinement is nonresonant for the global selected character, and the finite bounded phase contraction gives the needed mass estimate. The scalar cutoff therefore connects an actual full-fiber tube to a controlled nonresonant region. It never cuts a primitive kernel at a fixed compact radius.

## Noncoprime internal core boundaries

For a lower noncoprime factor, the previous inductive strip and its zero $L^2$ kernel give the global lower Hardy estimate

\[
\|s^{-1}v\|\leq C\bigl(\|dv\|+\|\delta v\|\bigr).
\tag{13}
\]

There is no primitive kernel to protect. One may choose a fixed large core and a finite logarithmic transition to its resolved end. Cutoff derivatives of size $C/(Ls)$ are absorbed by (13), not by the smaller outer potential $R^{-2}$.

For completeness, the comparison on a fixed core $s\leq B$ needs no unproved weighted projection theorem on that lower factor. In the exact product with the outer Euclidean variables, (13) bounds the reference Hodge potentials from $L^2$ to $s^{-1}L^2$. The unweighted Hodge projection has norm one. In the weak metric identity, its coefficient error on a form supported in $s\leq B$ is bounded by

\[
\|s^{-1}P_{\mathrm{ex}}(G-I)u\|
\leq \varepsilon(R)B\,\|s^{-1}u\|.
\]

After $B$ and the finite transition width have been fixed, increase the outer threshold to absorb this term. Any dependence of that threshold on the larger compact family is harmless: $B$ is fixed here, and (13) already controls the cutoff cost.

On the escaping lower region, the resolved subcluster estimates of operator-comparison.md give the stronger coarse potential. The finite lower hierarchy and its IMS bounds can be reused. Additional outer metric errors are no worse than the current-node error; at every moving primitive subcutoff the calculation (12) applies at that node's scale. Finite depth allows one common small error budget.

## Geometric localization and its coverage

Use two kinds of scale decisions.

1. For relative cluster positions, use a finite hierarchy of separated groups. The existence of a grouping with a definite scale gap follows by considering successive distance thresholds: each merger reduces the number of groups, so after finitely many charge-dependent levels there is a gap. On a gap region, group diameters are a fixed small fraction of their mutual separation. If there is no small ratio, the configuration lies in a regular angular region.
2. For internal factors, use (11) for a primitive factor and (13) for a noncoprime factor. Fixed compact lower-cover cutoffs used in constructing the partial tube do not appear in this energy localization.

Use the energy-adapted sine/cosine transitions of channel-hardy.md at a geometric merger. Their derivatives satisfy, in a common overlap coordinate,

\[
R^2\sum|d\chi|^2
\leq \tau\left(
\kappa_{\mathrm f}^2\chi_{\mathrm f}^2
+\kappa_{\mathrm c}^2(R/s)^2\chi_{\mathrm c}^2\right).
\tag{14}
\]

The transition length in the logarithmic ratio is fixed after its energy constants are known. Choose the hierarchy's scale gaps and reserve domains to include that whole interval. This is why a mere arbitrary finite partition of unity is not being used as an IMS proof.

The lower global Hardy estimate supplies the coarse term in (14) when a merged selected factor is noncoprime. A nonresonant refinement has the stronger bounded phase contraction. The weak product comparison supplies the fine outer strip on the complete-factor partial tube. At fixed charge the number of mergers and finite cover members is bounded; choose the tolerance in each step smaller than its assigned part of a finite total budget.

The original cofinal phase cover proves coverage: every sufficiently distant actual monopole belongs to a terminal compact-core chart. That chart lies deep in the corresponding partial tube for large outer radius. The patched partial map is close to the original local image, and the reserved recovery ball makes this coverage exact after increasing the discarded compact set. Subsequent scale decisions only replace such a region by its regular or merged subregions; their sine/cosine pairs retain coverage.

## Finite-sheet square localization

The source estimates need not be pushed through a globally injective tube. Let $\Phi_i:V_i\to X_k$ be the finitely many local tube maps, with pullback metrics. Choose raw source cutoffs $\psi_i$ with support away from their artificial boundaries. Properness on these supports and bounded multiplicity make

\[
S(x)=\sum_{i,\ y\in\Phi_i^{-1}(x)}\psi_i(y)^2
\]

smooth, with $0<c\leq S\leq M$ on the end. Set

\[
\widehat\chi_i=\frac{\psi_i}{\sqrt{S\circ\Phi_i}}.
\]

Then the pushed-forward sum of their squares is one. Their derivative cost has the exact formula

\[
\sum_i\Phi_{i*}|d\widehat\chi_i|^2
=S^{-1}\sum_i\Phi_{i*}|d\psi_i|^2
-\frac{|dS|^2}{4S^2}
\leq S^{-1}\sum_i\Phi_{i*}|d\psi_i|^2.
\tag{15}
\]

This identity is an improvement over a rough normalization estimate. Proper supported branches are essential; bounded multiplicity alone would not make $S$ smooth.

The area formula and the ordinary local IMS identity give

\[
\sum_i Q_a(\widehat\chi_i\Phi_i^*u)
=Q_a(u)+
\int\rho^{2a}
\left(\sum_i\Phi_{i*}|d\widehat\chi_i|^2\right)|u|^2.
\tag{16}
\]

The raw cutoff estimates (11), (13), and (14) hold for arbitrary inputs. Apply them to $S^{-1/2}u$ before normalization. Then $\psi_i\Phi_i^*(S^{-1/2}u)=\widehat\chi_i\Phi_i^*u$ exactly. One must not commute $S^{-1/2}$ through a primitive fiber projection.

At each binary scale decision, solve the resulting small error inequality against the sum of its child energies. Iterating over the finite hierarchy gives

\[
\text{IMS error}
\leq\tau\sum_i Q_a(\widehat\chi_i\Phi_i^*u)
+\epsilon\|\rho^{a-1}u\|^2,
\tag{17}
\]

where $\tau<1$ can be fixed in advance and $\epsilon$ made arbitrarily small by increasing the final outer threshold. The term $\epsilon$ contains the moving primitive-cutoff errors; the fixed logarithmic and geometric errors are included in $\tau$.

Each terminal local estimate has

\[
\sum_i Q_a(\widehat\chi_i\Phi_i^*u)
\geq\kappa_0^2\|\rho^{a-1}u\|^2
\]

with a common positive $\kappa_0$. Equations (16)–(17) therefore yield

\[
Q_a(u)\geq\bigl((1-\tau)\kappa_0^2-\epsilon\bigr)
\|\rho^{a-1}u\|^2.
\]

Choose $\epsilon<(1-\tau)\kappa_0^2/2$. This proves (1), uniformly for $a\in[0,1]$.

## Positive-weight gain

Let $\omega$ be an actual $L^2$ harmonic form in the selected sector. Apply the $a=1$ estimate in (1) to an inner-cutoff multiple of

\[
w_T\omega,\qquad w_T=\min(\rho^\epsilon,T^\epsilon),
\]

with smooth truncations satisfying $|\rho\,dw_T|\leq C\epsilon w_T$. Its Hodge energy comes only from the derivatives of the multipliers. At fixed $T$, a far cutoff is removed using $\omega\in L^2$. The Clifford identity for wedge and contraction gives

\[
\kappa^2\|\chi w_T\omega\|^2
\leq C^2\epsilon^2\|\chi w_T\omega\|^2+C_{\mathrm{inner}}.
\]

Choose $\epsilon<\kappa/(2C)$, absorb, and let $T\to\infty$. This proves (2). No decay expansion and no closed-range statement at a critical QFC weight are used.

## Scope of the deduction

The positive-weight argument is an actual-end energy argument once the local physical package is accepted. Its substantive new geometric step is the partial tube over the actual lower manifold, with the outer-only comparison (5)–(6). That step uses uniform parametric resolved reconstruction and exact based identification of the same lower field. The older direct-versus-iterated estimate containing $r_{\min}^{-1/2}$ would not by itself justify the moving cutoff calculation.

The finite phase cover alone is likewise insufficient: arbitrary compact-family thresholds cannot justify $A(R)\geq c\log R$. Here its compact families and bounded cutoffs are used once to patch a full lower-factor tube, after which (3)–(6) supply a linear scale domain. This is the mechanism that removes the internal-core boundary problem.

At the current charge the note proves only positive-weight gain, under lower actual noncoprime vanishing and the stated local physical derivations. It does not by itself identify actual weighted cohomology with the global model computation or conclude the full Sen proposition. That remaining pairing is the task for the weighted primitive and topology route.
