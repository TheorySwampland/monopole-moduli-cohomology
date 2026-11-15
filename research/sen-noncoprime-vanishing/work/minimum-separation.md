# Minimum separation gluing estimate

Scope extension: [local-chart.md](local-chart.md) proves the same construction and bounds for every fixed partition `(k₁,…,k_n)`, with arbitrary fixed compact internal-core families. It retains the charge dependence, summed defects, full tangent dimension, and uniform local second derivatives. The initial `(2,1,1)` presentation below remains the worked example.

Status on 2026-11-15: this note derives a uniform inverse estimate on physical `R³`, constructs a mass-adjusted pregluing field with error controlled by the smallest cluster separation, and closes its nonlinear correction in a Sobolev norm. The constants do not depend on the ratio of largest to smallest separation. For compact internal-core and phase parameters, differentiation gives a uniform bound on the tangent vector along the resulting family of exact monopoles. These arguments await independent review.

This does not yet establish the chart coverage, injectivity, full tangent-metric comparison, or precise deck identification required by [compensated excision](transition.md). In particular, a bound on phase velocities alone is weaker than a bound on pullback of arbitrary middle-degree forms.

The next batch develops the full [gluing differential](gluing-differential.md), [gauge-compatible reconstruction](reconstruction.md), and [local chart recovery](chart-recovery.md), followed by a local [strong-centering and deck transfer](strong-centering.md). Those proposed derivations address several of the third-batch tasks listed below. Global parameter ambiguities and coherent overlap remain open.

## The physical-space inverse

Use the gauge-fixed linearized Bogomolny operator on adjoint-valued one-forms and functions,

\[
L_{A,\Phi}=
\begin{pmatrix}*d_A&-d_A\\-d_A^*&0\end{pmatrix}
+\operatorname{ad}\Phi.
\]

On an exact Euclidean monopole, Kottke–Singer's Weitzenböck identity is

\[
LL^*=\nabla_A^*\nabla_A-(\operatorname{ad}\Phi)^2.
\tag{1}
\]

For arbitrary smooth approximate data, let `E=*F_A−d_AΦ`. Direct multiplication gives the same expression plus an algebraic endomorphism `C(E)`, with

\[
|C(E)u|\le c|E||u|.
\tag{2}
\]

In compatible oriented component conventions it is

\[
C(E)(a,\phi)=
\left(
\epsilon_{ijk}[E_j,a_k]-[E_i,\phi],
\sum_i[E_i,a_i]
\right).
\]

Only the norm bound in (2) is used below. Let `S` be the Euclidean Sobolev constant `||u||₆≤S||∇_A u||₂`, obtained from scalar Sobolev by Kato's inequality. For compactly supported smooth `u`,

\[
\begin{aligned}
\|L^*u\|_2^2
&=\|\nabla_Au\|_2^2+\|[\Phi,u]\|_2^2
+\langle C(E)u,u\rangle,\\
|\langle C(E)u,u\rangle|
&\le cS^2\|E\|_{3/2}\,\|\nabla_Au\|_2^2.
\end{aligned}
\tag{3}
\]

Consequently, if `δ=cS²||E||_(3/2)<1`, the quadratic form `||L*u||₂²` is uniformly equivalent to

\[
\|u\|_{\mathcal E}^2
=\|\nabla_Au\|_2^2+\|[\Phi,u]\|_2^2.
\]

Complete compactly supported sections in this energy norm. Sobolev embeds this completion in `L⁶`, so `f∈L^(6/5)` defines a bounded functional. Lax–Milgram gives a unique `u` satisfying

\[
\langle L^*u,L^*v\rangle=\langle f,v\rangle.
\]

Define `Qf=L*u`. It is a distributional right inverse, and

\[
LQf=f,
\qquad
\boxed{\ \|Qf\|_2\le\frac{S}{\sqrt{1-\delta}}\|f\|_{6/5}\ }.
\tag{4}
\]

The range is orthogonal to the distributional `L²` kernel of `L`, by approximation of `u` by compactly supported sections. No positive unweighted `L²` spectral gap is asserted. The mapping `L^(6/5)→L²` is the relevant scale-compatible statement, and its constant is independent of monopole positions and their separation ratios.

If `|F_A|+|d_AΦ|` is uniformly bounded, the other Weitzenböck formula, for `L*L`, gives

\[
\|\nabla_A Qf\|_2
\le C\bigl(\|f\|_2+\|f\|_{6/5}\bigr).
\tag{5}
\]

Indeed, its curvature endomorphism is bounded by a constant times `|F_A|+|d_AΦ|`, while the Higgs-square term is nonnegative. Apply the energy identity with large compact cutoffs and use (4). Local elliptic regularity justifies this argument for the weak solution. Thus `Q:Y→X` is uniformly bounded for

\[
Y=L^2\cap L^{6/5},\qquad
\|a\|_X=\|a\|_2+\|\nabla_Aa\|_2.
\]

## Cluster data and abelian matching

Take charges `(k₀,k₁,k₂)=(2,1,1)` at positions `c_j`. Put

\[
r=\min_{i\ne j}|c_i-c_j|,
\qquad r\ge r_0.
\]

No upper bound on any separation is imposed. The charge-two internal datum ranges in a fixed compact subset; charge-one data have no nontrivial internal modulus. Normalize the asymptotic Higgs norm to one. Set

\[
m_j=1-\sum_{i\ne j}\frac{k_i}{2|c_i-c_j|}.
\tag{6}
\]

For large fixed `r₀`, all `m_j` lie in `[1/2,1]`. Rescale each core to mass `m_j` using

\[
(A_m,\Phi_m)(x)=(mA_1(mx),m\Phi_1(mx)).
\]

The compact internal family and compact mass interval give uniform core estimates, including parameter derivatives in smooth local framing charts.

Outside a fixed core ball, write `τ_j=Φ_j/|Φ_j|`. The standard monopole expansion gives an abelian Dirac leading term, an `O(s^−2)` remainder in Euclidean norms, and rapid decay of `d_(A_j)τ_j`, where `s=|x−c_j|`. The exterior field is the exact multi-Dirac field with scalar part

\[
\phi_D(x)=1-\sum_i\frac{k_i}{2|x-c_i|}.
\]

On the ball `s≤r/8`, define the external harmonic variation

\[
h_j(x)=
-\sum_{i\ne j}\frac{k_i}{2|x-c_i|}
+\sum_{i\ne j}\frac{k_i}{2|c_j-c_i|}.
\tag{7}
\]

Its value at the center is zero. Let `b_j` be an abelian connection potential for its curvature, in radial gauge centered at `c_j`, so `db_j=*dh_j`. The radial-gauge formula and the distance lower bound imply

\[
|h_j|+|b_j|\le Csr^{-2},
\qquad
|\nabla h_j|+|\nabla b_j|\le Cr^{-2}
\quad(s\le r/8).
\tag{8}
\]

For example,

\[
(b_j)_\alpha(y)=\int_0^1t y^\beta
(F_{\mathrm{ext}})_{\beta\alpha}(ty)\,dt,
\qquad y=x-c_j.
\]

This construction has no local bundle obstruction. The external Dirac lines are trivial on the whole ball surrounding `c_j`; the self line has the same Chern number `k_j` as the core eigenline. Their matching is made in the chosen local framing chart. It does not assert a global trivialization of the Gibbons–Manton phase bundle over all position configurations.

## A background with small defect

Add `(b_j τ_j,h_j τ_j)` to the mass-adjusted core outside a fixed core collar. Within that collar, interpolate this addition to zero. This is different from interpolating an unmodified core directly to the global Dirac field.

Where the addition is not cut off, the exact core equation and `*db_j=dh_j` give the residual

\[
E_j=-*(b_j\wedge d_{A_j}\tau_j)-h_jd_{A_j}\tau_j.
\tag{9}
\]

The commutators with `Φ_j` vanish because `τ_j` is its normalized direction. By (8) and rapid decay of `d_(A_j)τ_j`, (9) has norm `O(r^−2)` in every `L^p` needed here. The fixed core collar has the same bound: all derivatives of its cutoff are fixed, and the added field and its derivative are `O(r^−2)` there.

Choose a second cutoff at radius `ℓ=r/8`, in an annulus with radii fixed multiples of `ℓ`, and interpolate to the global multi-Dirac field. The full external harmonic pair has already been included. Equation (6) matches its constant Higgs contribution. Hence the difference on this annulus is only the core's own multipole remainder:

\[
|\Delta A|+|\Delta\Phi|\le C\ell^{-2}.
\]

Its first derivative is `O(ℓ^−3)`. The cutoff defect is therefore `O(ℓ^−3)` on volume `O(ℓ³)`. Quadratic mismatch terms are of smaller order; off-diagonal terms decay rapidly. The annuli are disjoint, since their radii are fixed small fractions of the minimum separation.

Let `(Ā,Φ̄)` be the resulting global smooth pregluing field, and `E=*F_(Ā)−d_(Ā)Φ̄`. Summing the three fixed collars and annuli gives

\[
\boxed{
\|E\|_{3/2}\le Cr^{-1},\qquad
\|E\|_{6/5}\le Cr^{-1/2},\qquad
\|E\|_2\le Cr^{-3/2}.
}
\tag{10}
\]

The constants are uniform in all position ratios. In particular, they apply in the transition `R≥4r` with no upper bound on `R/r`. The background curvature and covariant Higgs derivative are uniformly bounded: this follows from compactness of the core family, (8), the cutoff estimates, and the explicit exterior Dirac field.

A naïve interpolation which omits the full external harmonic pair leaves an `O(r^−2)` defect throughout a radius-`r` annulus. Its `L^(3/2)` norm is only `O(1)`. Thus including the harmonic variation, rather than merely adjusting the mass, is essential for the critical Sobolev estimate with a linear-size cutoff. The sublinear cutoff `ℓ=r^(2/3)` provides a weaker alternative, but is unnecessary for the improved construction above.

## Nonlinear correction

The correction equation in the fixed background gauge is

\[
La=-E-N(a),
\]

where `N` is algebraic and quadratic in the connection and Higgs corrections. Kato–Sobolev and interpolation give

\[
\begin{aligned}
\|N(a)\|_2&\le C\|a\|_4^2\le C\|a\|_X^2,\\
\|N(a)\|_{6/5}&\le C\|a\|_{12/5}^2\le C\|a\|_X^2.
\end{aligned}
\]

The corresponding bilinear difference estimate also holds. Equations (4)–(5), (10), and the contraction mapping theorem therefore solve

\[
a=-Q(E+N(a)),
\qquad
\boxed{\ \|a\|_X\le Cr^{-1/2}\ }.
\tag{11}
\]

This argument is on physical `R³` and does not use a compactification of monopole moduli space. The weak solution is smooth by elliptic regularity for the gauge-fixed equation. It has finite energy, since `a∈X` and `a∈L⁴`. Its `L²` Higgs difference from the background preserves the mass and charge: a changed nonzero constant or Coulomb coefficient in the finite-energy monopole expansion would give a non-`L²` difference. The fixed-point choice is unique in the small ball of the chosen right-inverse range, which is weaker than uniqueness among all possible cluster descriptions of the same monopole.

## Phase derivative

Let `θ` be a phase or compact internal-shape parameter, with positions fixed. The mass and cutoff radii are then fixed. Choose the local framing family used in the matching above. Its derivative satisfies

\[
\|\partial_\theta E\|_Y\le Cr^{-1/2},
\qquad
\|\partial_\theta L\|_{L^6\to L^2}
+\|\partial_\theta L\|_{L^2\to L^{6/5}}\le C.
\tag{12}
\]

The latter bounds follow from the uniform `L³` norm of the derivative of the background coefficients. The derivative has uniformly controlled core support and an `O(s^−2)` tail in the matching annulus; the exterior abelian field is phase independent. The defect derivative has the same collar and annulus estimates as (10).

Smooth dependence of the energy solution can be obtained without assuming a uniform pseudodifferential family. Differentiate its bilinear form. If `B=∂_θL`, then

\[
\partial_\theta\langle L^*u,L^*v\rangle
=\langle B^*u,L^*v\rangle
+\langle L^*u,B^*v\rangle.
\]

The `L³` coefficient bound and Sobolev bound this derivative uniformly on the energy space. Differentiated Lax–Milgram therefore controls `∂_θQ:L^(6/5)→L²`. The identity `LQf=f`, together with (5), supplies its `Y→X` bound. Differentiating the fixed-point equation and absorbing its small quadratic derivative gives

\[
\boxed{\ \|\partial_\theta a\|_X\le Cr^{-1/2}\ }.
\tag{13}
\]

Thus the exact family produced by (11) has uniformly bounded physical `L²` phase velocities. Passing to the gauge quotient cannot increase their norm. The phase variation must include the matched Dirac framing; a compactly supported gauge transformation by itself represents a zero moduli tangent vector.

One further estimate gives actual approximate horizontal frames. Take normalized core zero modes `t_j` with `|t_j(s)|≤C(1+s)^−2`, and cut them off at `ℓ≈r`. The commutator error has size `O(r^−3)` on the shell. Within the ball, the added external pair changes `L` by `O(s/r²)`; multiplying by the zero-mode tail gives `O(r^−2 s^−1)`. Its `L^(6/5)` norm on `1≤s≤r` is `O(r^−1/2)`. The fixed core collar has smaller error. Finally, the nonlinear correction has `L³` norm `O(r^−1/2)`, so its change of operator contributes at most

\[
C\|a\|_3\|t_j\|_2=O(r^{-1/2})
\]

in `L^(6/5)`. Thus, on the exact glued monopole, the sum `t` of the cutoff modes satisfies

\[
\|L_{\mathrm{exact}}t\|_{6/5}\le Cr^{-1/2}\|t_{\mathrm{core}}\|,
\qquad
T=t-Q_{\mathrm{exact}}L_{\mathrm{exact}}t\in\ker L_{\mathrm{exact}},
\]

with

\[
\|T-t\|_2\le Cr^{-1/2}\|t_{\mathrm{core}}\|.
\tag{14}
\]

The cutoff tails have `L²` norm `O(r^−1/2)`, and different core supports are disjoint. Hence (14) gives a near-isometric linear map from the direct sum of the core tangent spaces to the actual monopole tangent space. Both have dimension `4k`, so the map is an isomorphism when `r` is large. This is a statement about linear tangent frames at the constructed solutions. Identifying this frame with the differential of the chosen full parameterization, including normalized position directions and phase-bundle transport, remains a separate step.

## Remaining geometric step

The estimates above remove a possible inverse-norm obstruction: there is a position-independent physical-space right inverse in the appropriate Sobolev norms, and explicit minimum-separation backgrounds meet its smallness condition. They do not complete the transition theorem. The remaining tasks are concrete.

* Extend the derivative comparison to a full normalized tangent frame, including position variation and the phase-bundle connection, and prove the lower metric bound after gauge projection.
* Show that the exact gluing family is injective on the relevant quotient, or identify and control its finite ambiguity. Small-ball uniqueness in one correction slice does not imply this global statement.
* Prove that every actual monopole in the needed transition region belongs to these chart images. Existence of glued examples does not prove asymptotic coverage.
* Match the centered quotient, the strong-centering condition, and the deck endpoint exactly, then patch the charts with the controlled overlap required by the contraction in [transition.md](transition.md).

The construction with one compact charge-two core does not by itself handle the overlap in which that core also splits. The same physical-space estimate is available there, but its chart compatibility must still be supplied.

## Source locator

The derivation uses [Kottke–Singer, arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1) for standard monopole tails, framing, and the exact Weitzenböck formula. The version was already inspected in the preceding batch; no new literature-status search was performed.

* `bogoscat.tex`, equation `e7.10.10.15`, and `linear.tex`, equation `E:LX_bochner`: formula (1).
* `single.tex`, equation `e11a.25.10.15` and adjacent rapid off-diagonal statement: the Dirac leading term and remainder.
* `dirac.tex`, Proposition `p1.25.10.15`, and `single.tex` around `e19.25.10.15`: Dirac framing and eigenline matching.
* `single.tex`, equations `e21.25.10.15` and `e31.25.10.15`: harmonic superposition and abelian cancellation.

The minimum-separation cutoff construction, its norm estimates, and the Sobolev correction above are developed here. They are not attributed to a published uniform corner theorem. In the source's own construction, compact ideal-data control enters the error-norm supremum in `coulomb.tex`, the Borel summation in `global.tex` §5.5, and the minimum choice of the separation parameter over a compact set. The argument here replaces those particular uniformity requirements for this low-order estimate; it does not replace the source's entire compactification construction.
