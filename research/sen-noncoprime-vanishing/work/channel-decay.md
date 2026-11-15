# Channel energy and positive-weight gain

Sixth-batch continuation: [channel-hardy.md](channel-hardy.md) derives the genuine lower-channel Hardy inequality, its weighted strip, a compact-core bootstrap, and an energy-adapted collision partition. It addresses the distinction between the two radial estimates retained below. Applying the resulting induction to the actual metric still requires the stated uniform operator or quadratic-form comparison on hierarchical charts.

## Status

This note gives an elementary alternative to the mixed-parametrix route. It proves four useful estimates: exponential localization of a primitive kernel from a bounded end contraction, exponentially accurate projection on a truncated fiber, a finite-channel radial coercivity estimate, and a direct implication from exterior scale coercivity to positive-weight gain.

The estimates close the projected calculation away from angular collisions. Gluing them through the coarse collision channels still requires a uniform lower-channel Hardy estimate. That estimate is stated precisely below; it is not replaced by the weaker scale estimate, and it is not inferred merely from vanishing of a lower harmonic kernel.

The entry and current status were read in full for this batch. The complementary operator-calculus route is recorded in [resonant-decay.md](resonant-decay.md). The weighted conclusion that would follow from a positive gain is in [weighted-induction.md](weighted-induction.md).

## Primitive exterior coercivity

Let `A=d_Z+δ_Z` be the selected coprime de Rham operator on a primitive charge-`q` fiber. Suppose its exterior graph complex has a bounded chain contraction `K`, so that

\[
d_ZK+Kd_Z=1
\]

on the selected exterior complex. For a compactly supported exterior form `u`, integration by parts gives

\[
\begin{aligned}
\|u\|^2
&=\langle u,d_ZKu+Kd_Zu\rangle\\
&=\langle\delta_Zu,Ku\rangle
+\langle K^*u,d_Zu\rangle\\
&\le\sqrt2\|K\|\,\|u\|
\left(\|d_Zu\|^2+\|\delta_Zu\|^2\right)^{1/2}.
\end{aligned}
\tag{1}
\]

Thus the exterior Hodge energy has a positive lower bound. A bounded global exterior contraction is stronger than mere vanishing of exterior cohomology. It can be assembled from uniformly bounded local character homotopies with a finite controlled Čech construction; that bounded assembly is part of the phase-control hypothesis.

Let `s` be a proper fiber radius with bounded gradient. Applying (1) to a cut-off multiple of `e^{γs}η`, where `Aη=0`, and using

\[
[A,e^{\gamma s}]=\gamma c(ds)e^{\gamma s},
\]

gives, for sufficiently small `γ>0`,

\[
e^{\gamma s}\eta\in L^2(Z).
\tag{2}
\]

To avoid assuming the conclusion, use bounded truncated exponentials first; the commutator bound is uniform in the truncation, and the term from the fixed initial cutoff is compactly supported. Absorbing the `γ` term and taking the monotone limit proves (2).

Exterior coercivity also separates zero from the essential spectrum. Together with finite-dimensional kernel and the usual compact interior elliptic argument, it gives a positive gap on the orthogonal complement of the kernel. In a compact smooth family with constant kernel dimension, the same argument gives uniform constants. Products preserve the gap, and compact relative torus modes outside their harmonic subspace have their usual positive gap.

Under bounded-geometry elliptic estimates, (2) also holds for the required fiber derivatives. A normalized kernel basis therefore gives a finite-rank projection whose kernel decays exponentially in both internal variables. Since a total radius tends to infinity at every internal boundary face, this implies vanishing to arbitrary order at every such face.

## Projection on the truncated fiber

Let `R` be the outer separation and choose `0<a<1`. Let `χ_R(s)=χ(s/R^a)`, equal to one below `R^a` and zero above `2R^a`. For an orthonormal primitive kernel basis `η₁,…,η_N`, form the truncated Gram matrix

\[
G_R=(\langle\chi_R\eta_i,\chi_R\eta_j\rangle).
\]

Exponential localization gives, for some `c>0`,

\[
G_R=1+O(e^{-cR^a}),\qquad
R\partial_RG_R=O(R^a e^{-cR^a}).
\]

For large `R`, multiplying the truncated basis by `G_R^{-1/2}` produces an orthonormal basis and a genuine orthogonal projection `P_R`. If `P` denotes the full fiber projection, then

\[
\|P_R-P\|+\|R\partial_RP_R\|
\le C R^M e^{-cR^a}
\tag{3}
\]

for a fixed power `M`. Fiber commutators caused by the cutoff have the same exponential estimate, with an additional harmless factor `R^{-a}`. These are operator-norm estimates for the finite-rank maps.

This resolves the elementary truncation problem on a regular primitive channel: the kernel projection can be taken inside the actual region `s≪R`, rather than projecting through the missing part of a rectangular product. It does not identify the angular collision domain.

For a product-type metric error of order `(s/R)²`, taking `a=1/3` makes the coefficient error on the truncated region `O(R^{-4/3})`. A vertical derivative of this coefficient is of order `s/R²=O(R^{-5/3})`; after multiplying the operator by `R`, it is `O(R^{-2/3})`. Terms in which the principal vertical operator acts on a kernel vector vanish, and terms from differentiating `χ_R` are exponentially small. These powers explain how a decaying graph error can result from a product-type QFB expansion. They require that the stated coefficient and derivative expansion holds in the chosen channel frames; uniform control through angular collisions is not supplied by (3).

## The middle-degree conic system

Put `m=d−1`. After projecting to the primitive internal kernel and torus harmonic degree `a`, the relative position cone has dimension

\[
N=3m,
\]

and the remaining cone form degree is

\[
\ell=2m-a,
\qquad c=\ell-N/2=m/2-a.
\]

The angular coefficient system is `E_a=ΛᵃV_d` on `B=S^{N−1}/S_d`, with the finite-quotient middle-extension domain. Write `t=log R` and

\[
\alpha=R^{c-1}dR\wedge u(t)+R^cv(t).
\]

This normalization gives `‖α‖²=∫(‖u‖²+‖v‖²)dt`. Closedness and coclosedness are equivalent to

\[
\delta_Bu=0,\quad d_Bv=0,\quad
u'-cu-\delta_Bv=0,\quad
v'+cv-d_Bu=0.
\tag{4}
\]

On the constrained angular space, the radial operator is `∂ₜ+B_c`, where

\[
B_c=\begin{pmatrix}-c&-\delta_B\\-d_B&c\end{pmatrix}.
\]

A positive angular eigenvalue `λ` gives indicial eigenvalues `±√(c²+λ)`. Angular harmonic forms would instead give `−c` or `c`.

The finite quotient coefficient calculation has angular harmonic forms only in degree zero for `a=0`, and in top degree for `a=m`. Neither occurs in the degrees `ℓ−1,ℓ` in (4). Thus every harmonic angular branch is absent in relative middle degree.

For the unit round sphere, the positive coclosed `(ℓ−1)`-form eigenvalues are `(j+ℓ−1)(j+N−1−ℓ)`, `j≥1`; see [Ikeda–Taniguchi, *Spectra and eigenforms of the Laplacian on spheres and complex projective spaces*](https://ir.library.osaka-u.ac.jp/repo/ouka/all/6956/). The first value satisfies

\[
c^2+\lambda_1=N^2/4.
\]

Hence the middle-degree homogeneous `L²` indicial gap in this exact round model is at least

\[
\beta_0=\frac{3(d-1)}2.
\tag{5}
\]

At `d=2`, the familiar ordered two-cluster roots of size `1/2` are removed by exchange: their angular groups would be `H²(RP²;1)` and `H⁰(RP²;sgn)`, both zero. This middle-degree statement does not erase the endpoint residues in other form degrees required by a full parametrix theorem.

## An estimate that survives angular cutoffs

Angular cutoffs do not preserve the constraints in (4). There is nevertheless an exact unconstrained energy identity. For arbitrary `u` and `v` in the appropriate angular degrees, compactly supported in `t`,

\[
\begin{aligned}
\|R D\alpha\|^2
={}&\|u'-cu-\delta_Bv\|^2
+\|v'+cv-d_Bu\|^2\\
&+\|\delta_Bu\|^2+\|d_Bv\|^2\\
={}&\|U'\|^2+c^2\|U\|^2
+\langle\Delta_Bu,u\rangle
+\langle\Delta_Bv,v\rangle,
\end{aligned}
\tag{6}
\]

where `U=(u,v)`. In the second line the integrated cross term with the self-adjoint `B_c` is a boundary term and vanishes. Multiplication by `R` in this formula occurs after applying `D`; the formula is not for `D(Rα)`.

Across all cone degrees, the round model gives

\[
\|R D\alpha\|\ge
\kappa_d\|\alpha\|,
\qquad
\kappa_d=N/2-1\ge1/2.
\tag{7}
\]

The smallest value comes from the angular degree-zero or top-degree harmonic branch in a neighboring total degree. Every positive angular mode has a larger bound. Passing to an equivariant summand can remove modes but cannot decrease the estimate.

The corresponding weighted inequality follows by applying the triangle inequality to the full first-order system in (6):

\[
\|R^{\epsilon+1}D\alpha\|
\ge(\kappa_d-|\epsilon|)\|R^\epsilon\alpha\|,
\qquad |\epsilon|<\kappa_d.
\tag{8}
\]

One should not obtain (8) by replacing `c²` with a single `(c−ε)²`; the two diagonal entries of the radial system have opposite signs.

## The massive complement and the regular channel

On a regular primitive channel, write a harmonic form as `ω=p+z`, with `p=P_Rω` and `z=(1−P_R)ω`. In the exact product model the complementary vertical operator has a fixed gap. A sufficiently small product-type graph perturbation preserves a coercive exterior estimate on that complement.

The off-diagonal leading horizontal terms are bounded by `C/R`: differentiating a projection produces a zero-order matrix between its range and complement. If the leading connection preserves the kernel bundle, these terms vanish and only the smaller metric remainders remain. Keep the `C/R` bound for the following estimate.

After multiplying by a bounded truncated weight and absorbing the commutator `ε/R`, complementary coercivity gives

\[
\|R^\epsilon z\|
\le C\|R^{\epsilon-1}p\|
+C_{\mathrm{initial}},
\qquad 0\le\epsilon\le1.
\tag{9}
\]

The norm on the right is finite from `p∈L²`. Thus the massive complement gains a positive power without first knowing a gain for the kernel component.

The projected equation has the form

\[
(\partial_t+B_c)p
=C_1(t)z+E(t)p,
\tag{10}
\]

where `C₁` is bounded and `E` is graph-small with a decaying factor, for example `O(R^{-2/3})` under the quantified expansion following (3). The angular operator includes the leading Berry or phase connection; a term of order `R⁻¹` in the unscaled projected operator cannot simply be called a decaying perturbation after multiplying by `R`.

For a self-adjoint `B` with spectrum outside `(-β₀,β₀)`, an `L²` solution of `p'+Bp=F` has the spectral-splitting formulas

\[
\begin{aligned}
p_+(t)&=e^{-B_+(t-T)}p_+(T)
+\int_T^t e^{-B_+(t-s)}F_+(s)ds,\\
p_-(t)&=-\int_t^\infty e^{-B_-(t-s)}F_-(s)ds.
\end{aligned}
\]

Young’s inequality bounds the weighted norm of `p` by the weighted norm of `F`, with denominators `β₀−ε` and `β₀+ε`, when the constrained system is preserved.

For an actual perturbed projection, the two angular constraints can have nonzero forcing as well. In that case one must use the complete first-order system in (6), including those constraint equations, and its coercive constant `κ_d`, rather than silently projecting away the constraint error. Combining its weighted version with (9) and a graph-small remainder yields a regular-channel gain for sufficiently small `ε<min(κ_d,2/3)` in the example powers above. The unweighted graph estimate is applied first to control the remainder; bounded truncated weights then justify the positive-weight estimate without presupposing it.

These are actual block estimates once the indicated operator expansion and compatible angular domain hold. Applying them across every coarse collision would require the next step; the local gap alone does not supply that step.

## Exterior scale coercivity would finish the gain

There is a particularly useful global target that is weaker than constructing the full mixed resolvent. Let `R≥1` be a smooth global radius. Suppose compactly supported forms outside a compact set satisfy

\[
\mathcal Q_R(u):=\|Rdu\|^2+\|R\delta u\|^2
\ge\kappa^2\|u\|^2.
\tag{11}
\]

Then every `L²` harmonic form gains `R^ε` for sufficiently small `ε>0`.

Here is a direct proof. Multiply the harmonic form by a fixed inner cutoff and the bounded truncated weight `w_T=min(R^ε,T^ε)`. Since `dω=δω=0`, its Hodge energy comes only from the derivative of the multiplier. The identity

\[
|df\wedge\omega|^2+|\iota_{\nabla f}\omega|^2
=|df|^2|\omega|^2
\]

and `|Rdw_T|≤Cεw_T` give

\[
\mathcal Q_R(\chi w_T\omega)
\le C^2\epsilon^2\|\chi w_T\omega\|^2+C_{\mathrm{inner}},
\]

with an arbitrarily small harmless enlargement of the first constant if the two cutoff derivatives overlap. Choosing `ε` below the coercive constant absorbs the first term. A further far cutoff can be removed at fixed `T`, because its scaled derivative is bounded and `ω∈L²`. The remaining bound is uniform in `T`, so monotone convergence proves `R^εω∈L²`.

This argument does not require a strip centered at a prescribed indicial weight. It explains why a direct energy argument can potentially avoid the stronger endpoint exclusions of the parametrix construction.

## The collision gluing estimate still needed

For a real partition `Σχ_j²=1`, the first-order Hodge energy satisfies the IMS identity

\[
\sum_j\mathcal Q_R(\chi_j u)
=\mathcal Q_R(u)
+\int R^2\sum_j|d\chi_j|^2|u|^2.
\tag{12}
\]

The conic estimate (6) applies to angular-cutoff forms extended by zero across a collision collar. The difficulty is to absorb the last term of (12) using estimates on the coarse channels.

Suppose a merged lower-charge factor has internal radius `s` and zero selected harmonic kernel. The estimate useful for this purpose is the Hardy estimate

\[
\|s^{-1}u\|
\le C\left(\|d_{\mathrm{low}}u\|^2
+\|\delta_{\mathrm{low}}u\|^2\right)^{1/2}.
\tag{13}
\]

It would give coarse-channel energy of size `(R/s)²`. A cutoff varying slowly in `log(s/R)` has scaled derivative bounded by a small multiple of `R/s`, so its IMS cost could then be absorbed uniformly. This is the concrete role of (13).

The apparently similar estimate

\[
\|u\|\le C\left(\|sdu\|^2+\|s\delta u\|^2\right)^{1/2}
\]

does not imply (13): commuting `s⁻¹` through `d+δ` produces a term of the same size as the quantity one is trying to estimate. It also cannot be replaced by the statement that the lower harmonic kernel vanishes.

In the exact spherical channel model, the growing indicial branches have normalized exponents at most `−N/2≤−3/2`; the endpoint positive branches have exponent `N/2−1`. This leaves room for a comparison between the `s⁻¹L²` extended kernel and the ordinary `L²` kernel. It suggests that (13) can be proved inductively from an appropriate weighted estimate and the absence of lower harmonic forms. Establishing that comparison uniformly through the lower factor’s own corners is still necessary.

The actual block expansion also needs to be uniform in the overlap where a primitive cluster picture changes to a merged lower-charge factor. The projection estimate (3) controls internal truncation on a fixed regular channel; it does not control this change of channel by itself.

Thus the elementary route has reduced the remaining global step to a quantitative lower-channel Hardy estimate and its compatible IMS localization. No global positive-weight gain for every nontrivial noncoprime monopole sector is claimed in this note.
