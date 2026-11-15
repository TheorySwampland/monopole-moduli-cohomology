# Compact vertical contraction on the relative bundle

## Status

This note supplies the chain-homotopy step for a fixed compact internal two-cluster chart. It treats the curvature of an associated bundle explicitly and shows that it introduces no new middle-degree transferred class. No global QFB compactification is assumed.

The preferred phase cover being constructed in [phase-cover.md](phase-cover.md) is simpler: its internal transition maps are finite, and all continuous phase curvature belongs to the relative circle bundle. In that case the direct construction below needs no homological perturbation. The associated-bundle calculation is a fallback for a description with genuine internal connection curvature.

The internal compact-support contraction is supplied by the topology route. This note uses its boundedness, character selection, equivariance, and support-control properties; it does not replace the global phase-cover or overlap construction.

## Contract the circle modes first

Write

\[
k=2q,\qquad p=2r,\qquad\gcd(q,r)=1,
\qquad Z=X_q\times X_q,
\qquad t=4q-4,
\qquad h=t+2.
\]

Let `E` be the relative phase circle bundle over `(R₀,∞)×S²`, and let `P₀` denote averaging over that circle. For its normalized generator `V`, define

\[
K_{\mathrm{circle}}
=\mathcal L_V^{-1}\iota_V(1-P_0).
\]

Cartan’s formula gives the exact identity

\[
dK_{\mathrm{circle}}+K_{\mathrm{circle}}d=1-P_0.
\tag{1}
\]

This formula is intrinsic on a nontrivial circle bundle and includes its curvature. It is bounded when the circle period and generator length are uniformly bounded in the chart reference metric.

The order is important. Nonzero relative-circle Fourier modes in the global deck character can carry different internal characters. Only after applying `P₀` does the finite phase quotient select the same primitive character `r` in both charge-`q` factors. Thus the internal contraction is applied to `P₀ω`, not indiscriminately to every Fourier mode.

## Internal contraction data

On the selected zero-circle-mode internal complex, compact-support cohomology is a single line `L` in degree `t`. Choose maps

\[
i:L\longrightarrow\Omega_c^t(Z),
\qquad p:\Omega_c^*(Z)\longrightarrow L,
\qquad H:\Omega_c^*(Z)\longrightarrow\Omega_c^{*-1}(Z),
\]

with

\[
pi=1,\quad d_Zi=0,\quad pd_Z=0,
\qquad d_ZH+Hd_Z=1-ip.
\tag{2}
\]

The maps are bounded on the fixed compact supports needed in the chart and equivariant under rotations, exchange, and the relevant finite deck group. The generator `i(1)` is rotationally invariant and exchange-even. The latter sign is positive because each primitive factor has even degree `2q−2`.

For the general perturbation calculation, use normalized contraction data satisfying

\[
H^2=0,\qquad Hi=0,\qquad pH=0.
\tag{3}
\]

These can be obtained algebraically from an equivariant contraction on a common domain. Put `Q=1−ip`, `H₁=QHQ`, and `H₂=H₁d_ZH₁`; then `H₂` has (2)–(3). The identity follows from `d_ZH₁+H₁d_Z=Q`, and the square-zero property follows from `d_ZH₁²d_Z=0` on `Q`.

Boundedness of this normalization uses boundedness of `d_ZH` as well as `H`; compact relative Hodge contractions and the finite-rank correction construction have that property. The composites must be defined on a common support-controlled domain, or by a coherent finite-buffer realization. Arbitrary unrelated contractions on successively larger compact sets are not automatically one normalized deformation retract. The preferred finite-transition construction below does not need the side conditions (3).

## Preferred finite-transition cover

In the phase-cover description, a finite cover of the two-cluster bundle has the form

\[
Z\times E,
\]

with finite internal deck and exchange identifications. The physical phase action lifts to translation in the phase-circle coordinates of the centered factors; it does not give a continuous action on the strongly centered `X_q` factors. The opposite Gibbons–Manton Chern classes leave the relative circle bundle `E` nontrivial, but do not create an internal differential-form curvature term on this cover.

Consequently the exterior differential is the graded product differential `d_Z+d_E`. An equivariant `H` satisfying (2) descends through the finite identifications, and the total bounded homotopy is

\[
K=K_{\mathrm{circle}}+H P_0,
\qquad
dK+Kd=1-ipP_0.
\tag{4}
\]

The extension of `H` to forms with relative factors includes the usual Koszul sign. Equation (4) needs neither `H²=0` nor commutation with contraction by any internal vector field. The curvature of `E` is already included in `d_E` and in (1).

The associated-bundle calculation next explains what changes if an alternative coordinate description retains an internal connection term.

## The associated differential

Suppose the internal bundle is associated to a compact group action on `Z`. Choose an invariant connection. In the horizontal/vertical splitting, its de Rham differential is

\[
D=d_Z+\nabla-\mathcal I_F,
\tag{5}
\]

where `∇` has bidegree `(1,0)` and `𝓘_F` is contraction by the vertical fundamental vector fields paired with connection curvature, of bidegree `(2,−1)`. The sign in (5) fixes the convention for `𝓘_F`. The identities `∇²=\mathcal L_F` and `[d_Z,\mathcal I_F]=\mathcal L_F`, together with the Bianchi identity, give `D²=0`.

Equivariance of `H,i,p` makes them parallel for the induced connection. In graded notation,

\[
H\nabla+\nabla H=0,
\qquad \nabla i=i\nabla_L,
\qquad p\nabla=\nabla_Lp.
\tag{6}
\]

There is no assumption that `H` commutes with `𝓘_F`. That failure is exactly what the correction below handles.

## Finite perturbation formula

Let `T=\nabla-\mathcal I_F`. Since `T` raises base degree, the formal perturbation series is finite on a four-dimensional base. For the sign convention in (2), the perturbed maps are

\[
\begin{aligned}
H'&=H(1+TH)^{-1},\\
i'&=(1+HT)^{-1}i,\\
p'&=p(1+TH)^{-1},\\
d_L'&=pT(1+HT)^{-1}i.
\end{aligned}
\tag{7}
\]

The inverse symbols in (7) are finite polynomials, not analytic inverses requiring a small norm. The homological perturbation identities give

\[
DH'+H'D=1-i'p',\qquad
Di'=i'd_L',\qquad
p'D=d_L'p',\qquad p'i'=1.
\tag{8}
\]

By (3) and (6), every expression `H∇H`, `H∇i`, and `p∇H` vanishes. Therefore no horizontal derivative survives in the corrected homotopy or projection. Writing `C=\mathcal I_F`, the formulas become

\[
\boxed{
\begin{aligned}
H'&=H+HCH+HCHCH,\\
i'&=i+HCi+HCHCi,\\
p'&=p+pCH+pCHCH.
\end{aligned}}
\tag{9}
\]

Terms with three curvature insertions vanish because they have base degree at least six. If the connection is pulled back from the three-dimensional relative position base, or its curvature has only the angular two-form component, still fewer terms survive.

Formula (9) is the needed correction when `H` does not commute with contraction. Averaging to commute with Lie derivatives alone does not justify dropping these terms.

## The transferred differential has no curvature correction

The only internal cohomology degree is `t`. The leading transferred differential is

\[
p\nabla i=\nabla_L.
\]

Every term containing a curvature contraction lowers internal degree by at least one. Every extra `H` lowers it further. None can return a class beginning in internal degree `t` to the only degree seen by `p`. Hence

\[
d_L'=\nabla_L.
\tag{10}
\]

This is a degree argument for every higher correction, not merely the observation that contraction by a vector field induces zero on the line. The resulting connection is flat, as follows either from (8) or from the Gauss–Manin action on the single cohomology line.

The finite phase quotient in the selected two-cluster sector makes this line trivial along the relative-circle-zero branch, with trivial rotation action and even exchange action. A different discrete holonomy or an exchange-odd coefficient line would change the conclusion; the phase identification is part of the input from the cluster and phase-cover calculations.

## The corrected middle projection still vanishes

For a total form of degree `h=t+2`, the corrected projection has values in `L` tensored with relative two-forms. In fact, by internal degree counting,

\[
p'\omega=p\omega+pCH\omega
\tag{11}
\]

in this degree: the term with two curvature insertions would require negative initial base degree. Thus curvature can change the projection, even though it cannot change the transferred differential. It must be included before applying symmetry.

Choose the connection and the contraction data invariant under spatial rotations, relative circle translation, and exchange. Compact-group averaging supplies such choices whenever the associated-bundle description has those exact lifted symmetries. The finite polynomials (9) then preserve them.

On the relative circle bundle choose an invariant connection `θ` with

\[
\tau^*\theta=-\theta,\qquad
\tau^*\sigma=-\sigma,\qquad\tau^*R=R,
\]

where `σ` is the direction-sphere area form. Every rotation-invariant and circle-invariant relative two-form is

\[
a(R)dR\wedge\theta+b(R)\sigma.
\]

Both summands are exchange-odd. Since `L` is exchange-even, an invariant, exchange-even middle form satisfies

\[
p'P_0\omega=0.
\tag{12}
\]

This applies to the curvature contribution in (11) as well as to the naive projection. No expansion or harmonic equation for its radial coefficients is needed.

## Bounded primitive

On fixed internal compact sets, `H`, `i`, `p`, and contraction by the curvature’s fundamental vector fields are bounded in the vertical norms. For an ALF-type relative metric

\[
g_E\asymp dR^2+R^2g_{S^2}+\theta^2,
\]

a connection pulled back from the direction sphere has curvature norm `O(R⁻²)`, in particular uniformly bounded for `R≥R₀`. The finite formula (9) therefore gives a uniform bound

\[
\|H'\|
\le C_H+C_H^2C_F+C_H^3C_F^2,
\tag{13}
\]

with the analogous bounds for `i′,p′`. There are no hidden horizontal derivatives of the input in (13). Finitely many larger compact buffers suffice for the displayed compositions when the support realization is coherent.

The correct full homotopy, retaining the Fourier order, is

\[
K=K_{\mathrm{circle}}+H'P_0,
\qquad DK+KD=1-i'p'P_0.
\tag{14}
\]

For a closed, rotation-invariant, exchange-even middle form, equations (12)–(14) give

\[
\omega=D(K\omega),\qquad
\|K\omega\|_{L^2}\le C\|\omega\|_{L^2}.
\tag{15}
\]

The graph-domain identity follows first for smooth supported forms and then by the bounded chain identity; relative weak extension by zero must be performed using the support-controlled contraction supplied by the topology construction. Uniform equivalence of the actual fixed-core chart metric and the reference metric transfers the norm bound without requiring commutation with the actual Hodge Laplacian.

## Role in the direct route

For the preferred finite-transition phase cover, (4) and the symmetry argument already prove (15), so the normalized associated-bundle contraction is not an additional requirement for that implementation. The general formulas show that genuine internal connection curvature would also be harmless if the stronger normalized compact contraction is available.

The remaining global work is the construction and descent of the actual phase-saturated chart cover, compatible fixed-core excision, and controlled overlaps. This note establishes the bounded chain-homotopy step on the stipulated fixed-compact two-cluster chart; it does not claim that such local primitives have already been patched over the entire monopole end.
