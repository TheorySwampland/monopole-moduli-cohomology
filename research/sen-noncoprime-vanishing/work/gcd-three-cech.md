# The global degree-three matching calculation

## Status and input

This note develops the remaining finite Čech assembly for the direct gcd-three route. Its new estimates concern the degree-three mismatch of local primitives and the finite cohomology correction. They avoid an inverse of the small curvature map. The complete entry and current status were reread before this continuation.

Use the notation of [gcd-three-direct.md](gcd-three-direct.md): `k=3q`, `p=3s`, `gcd(q,s)=1`, `I=6q−6`, and target degree `h=I+4`. Degrees below are relative to `I`. The geometric inputs remain the research-derived actual charts, finite phase covers, and partial outer tubes. The local analytic input is the exact averaged pair-horn transfer in [wall-transfer.md](wall-transfer.md).

The calculations below establish a bounded correction for a **closed degree-three mismatch on a balanced fine/horn overlap**, and identify a uniformly invertible finite degree-three Čech matrix. They also prove the closed degree-four contraction in the displayed finite obstruction complex. The final section records the full local chain identities needed for the finite assembly. The global primitive is conditional on an additional genuine horn realization, which is not yet proved by the partial-tube construction. This is a new research argument awaiting independent review, not a theorem attributed to the published literature.

## The geometric interface

The partial coarse-tube section of actual-decay.md proves a local diffeomorphism with bounded multiplicity over the noncompact lower space. It explicitly does not establish global injectivity. That conclusion is sufficient for its local energy comparison but does not identify the image with the single product horn used in this note.

The Čech assembly requires genuine actual horn regions, after the prescribed finite phase and label identifications, whose balanced restrictions agree with the parameter product overlaps. On an ordered label cover the distinct pair horns must be disjoint, leaving only Čech columns zero and one. This is the horn-realization hypothesis stated in [gcd-three-vanishing.md](gcd-three-vanishing.md). A true finite covering with compatible normalized transfer, character action, and restrictions could replace injectivity; bounded multiplicity alone cannot.

Without that hypothesis, the calculations below are calculations on parameter horns and prescribed overlaps. A multivalued inverse to the actual map can have sheets entering or leaving through an artificial source boundary; averaging its branches need not commute with `d`. Extra self-overlap descent terms are also absent from the displayed two-column complex. No such descent is supplied here. Quantitative coarse extraction is being developed as a possible injectivity repair, and the global conclusion remains conditional until it is established. The separate global-comparison route is not invoked by this note.

## One complete conformal metric

Let `g` be the actual monopole metric. The radius construction in [actual-decay.md](actual-decay.md), under its local chart and partial-tube inputs, supplies a smooth invariant proper radius `ρ≥1` with bounded gradient and

\[
\rho\asymp R
\]

on the cofinal fine and horn charts. Here `R` is the largest physical spread. The upper comparison uses actual paths of length `O(R)`: move bounded internal cores to fixed choices, expand and rearrange the separated centers along disjoint three-dimensional arcs, then contract a fixed generic configuration to the core. On a partial tube, first move the lower exact monopole along a lower-distance path while keeping the outer separation fixed. The reverse comparison follows from short-step chart recovery and the physical diameter bound. These are explicit local geometric derivations, not consequences of properness alone.

Put

\[
g_C=\rho^{-2}g.
\tag{1}
\]

This metric is complete. Along an escaping path, bounded `|dρ|` bounds its conformal length below by a fixed multiple of the total variation of `logρ`; on bounded-radius regions use completeness of `g`.

In real dimension `2I+8`, the relative degree-three norm is

\[
\|\eta\|_{g_C}^2
=\int\rho^{-2}|\eta|_g^2\,d\operatorname{vol}_g,
\tag{2}
\]

whereas the target relative degree-four norm is the original physical norm. Thus an `O(R)` physical primitive is bounded into the degree-three space of this single complete conformal complex. All overlap arguments below use (1), not unrelated conformal metrics on separate charts.

## The balanced overlap bundle

Choose the overlap with a pair horn in a fixed ratio interval

\[
\delta_1<r/R<\delta_2,
\qquad 0<\delta_1<\delta_2\ll1.
\tag{3}
\]

All three physical pair separations are comparable to `R` there. After the compact primitive projection and phase averaging, the ordered overlap has two sphere directions, a ratio interval, and two relative phase circles. The pair exchange reverses the inner sphere and inner phase, and fixes the outer ones.

The relative torus bundle can be represented by product connections with

\[
d\theta_{\mathrm{in}}=\kappa_{\mathrm{in}}\sigma_{\mathrm{in}},
\qquad
d\theta_{\mathrm{out}}=\kappa_{\mathrm{out}}\sigma_{\mathrm{out}},
\qquad \kappa_{\mathrm{in}},\kappa_{\mathrm{out}}\ne0.
\tag{4}
\]

If necessary take the same finite phase cover used for the actual horn. At the level of Chern classes, the inner difference phase has only the inner sphere class and the outer sum phase has only the outer sphere class. The difference from the fine connection is a basic one-form on a fixed compact ratio region. Its physical norm is `O(R⁻¹)`, and its curvature has norm `O(R⁻²)`. Choosing an equivariant connection change therefore gives a bounded change of de Rham generators. This use of the fixed ratio interval is essential; it is not a uniform curvature assertion throughout the entire shrinking horn.

The exact sphere Hodge correction from wall-transfer.md removes the nonharmonic inner angular modes with norm `O(R)`. Exchange parity leaves only

\[
1,\qquad
\zeta_{\mathrm{in}}=\theta_{\mathrm{in}}\wedge\sigma_{\mathrm{in}}.
\tag{5}
\]

It removes the potentially expensive isolated inner pair `θ_in→σ_in`: both of those generators are exchange-odd. The outer sphere homotopy retains `1,θ_out,σ_out,ζ_out=θ_out∧σ_out`; its curvature arrow in (4) is retained, not inverted.

Average the ratio coordinate `λ=r/R` over a smaller fixed interval inside (3). The retraction uses the full pullback `dr=λ dR`, hence commutes with the total exterior derivative. Its homotopy has physical norm `O(R)`. After these operations a closed relative degree-three form reduces, modulo a bounded exact term, to

\[
\gamma_{0}\;=A(R)\zeta_{\mathrm{in}}
+B(R)\zeta_{\mathrm{out}}
+f(R)\,dR\wedge\sigma_{\mathrm{out}}.
\tag{6}
\]

Here the internal primitive factor of degree `I` is suppressed. No `dR∧σ_in` term survives exchange parity. An exact connection change and the finite sphere correction must precede this normal form; merely taking separate cohomology dimensions would not justify it.

## A bounded primitive for the mismatch

Closedness in (6) gives `A′=B′=0`. The two independent orientation periods are constant in `R`.

The inner band has physical volume of order `R³`, the outer position sphere contributes `R²`, and both orientation generators have norm of order `R⁻²`. Including (2), each squared coefficient has radial measure

\[
R^3 R^2 R^{-4}R^{-2}\,dR=\frac{dR}{R}.
\tag{7}
\]

Consequently a globally `L²(g_C)` closed mismatch has `A=B=0`. This is a norm statement on the entire exterior overlap. It must not be applied to a form defined on only one bounded dyadic annulus.

For the remaining term, choose a lower anchored primitive

\[
F(R)=\int_{R_0}^{R}f(s)\,ds,
\qquad \eta_2=F(R)\sigma_{\mathrm{out}}.
\tag{8}
\]

Then `dη₂=f dR∧σ_out`. The degree-two primitive has conformal density `R⁻³dR`, while its input has density `R⁻¹dR`. Weighted Hardy gives

\[
\int_{R_0}^{\infty}R^{-3}|F(R)|^2\,dR
\le
\int_{R_0}^{\infty}R^{-1}|f(R)|^2\,dR.
\tag{9}
\]

There is no trace evaluation in (8). The identity and estimate hold for distributional coefficients in the indicated graph domain. An averaged lower collar can be used when nested domains require it.

Combining the exact terms discarded before (6) with (8) proves the following local result: every closed degree-three `L²(g_C)` mismatch on a complete balanced overlap has a degree-two primitive bounded in `L²(g_C)`. Since `|dχ|_{g_C}≤C` for cutoffs supported in (3), this primitive gives the bounded Čech correction needed in the collating formula. No inverse of `θ_out→σ_out` was used.

The calculation also works with the common positive weight `R^u` for `0≤u<1`. The orientation norm becomes `R^{-1+2u}dR`, still excluding constants; the Hardy constant becomes bounded by a multiple of `(1−u)^{-1}`. The zero-weight argument is already sufficient for the complete middle-degree conformal complex.

## The finite degree-three matching matrix

The same overlap calculation identifies the finite correction before imposing global square integrability. Let `z_f` be the fine degree-three class `Θ`. Its restriction has the form

\[
\operatorname{res}z_f=a\zeta_{\mathrm{in}}+b\zeta_{\mathrm{out}},
\qquad a\ne0.
\tag{10}
\]

The nonzero inner coefficient is the pair residue isomorphism already normalized in gcd-three-direct.md. The complete horn retains the low ordinary pair line, so its outer orientation generator `z_h` restricts to `ζ_out`. The finite Čech map is therefore

\[
\begin{pmatrix}z_f\\z_h\end{pmatrix}
\longmapsto
\begin{pmatrix}a&0\\b&-1\end{pmatrix}
\begin{pmatrix}z_f\\z_h\end{pmatrix}.
\tag{11}
\]

It is invertible with coefficients independent of `R`. In the natural edge convention, write `A=e₁₂`, `B=e₁₃`, `C=e₂₃`, and take the collision limit `B=C=σ_out`. With `θ_in=(θ₁−θ₂)/2` and `θ_out=θ₁+θ₂=−θ₃`,

\[
\Theta=A(\theta_1-\theta_2)
+\sigma_{\mathrm{out}}(\theta_1+\theta_2-2\theta_3)
=2\zeta_{\mathrm{in}}+3\zeta_{\mathrm{out}}.
\tag{12}
\]

Changing the integral phase normalization changes the fixed nonzero constants, not the conclusion.

The norm assertion is as important as invertibility: the fine orientation, the low-line horn orientation, and their overlap restrictions all have the same logarithmic conformal density (7). The low-line extension is bounded by the averaged upper radial retraction of wall-transfer.md. Thus the inverse of (11) is uniformly bounded. It removes the extra outer-orientation Čech pair explicitly. This is the quantitative explanation for suppressing that pair in the smaller six-generator complex.

This matching must precede any independent radial solution on a horn. A low-line horn target `f(R)dR∧ζ_out` has input density `R dR`, while its proposed primitive `F(R)ζ_out` has density `dR/R`; that isolated radial inverse is critical. The joint angular Čech matrix supplies the missing primitive coefficient, just as the residue/core block supplies it for the fine normal orientation.

## Closedness in the remaining degree-four block

After this matching, use the normalized finite complex

\[
Dz=c,\qquad Db=\alpha-u,
\qquad D\alpha=Du=v.
\tag{13}
\]

Here `deg z=3`, `deg c=deg b=4`, `deg α=deg u=5`. The map `z→c` is realized by the residue/core construction, including its moving cutoff, rather than by dividing by a curvature coefficient.

On the outer radial parameter, a total degree-four input has the form

\[
\omega_{0}=A(R)c+B(R)b+dR\wedge C(R)z.
\]

The tensor-product sign gives

\[
d\omega_{0}
=B(\alpha-u)
+dR\wedge\bigl[(A'-C)c+B'b\bigr].
\tag{14}
\]

Hence closedness forces `B=0` and `C=A′`, and

\[
\omega_{0}=d(Az).
\tag{15}
\]

The only inverse in (15) is the bounded residue/core map. A full inverse `b←α−u` could cost `R²` physically; (14) never uses it. A parameter-dependent compatible frame gives the same conclusion with the covariant derivative. The possible residual kernel lies in the separately retained orientation line, already matched by (11) or excluded by (7).

These equations hold weakly. In particular, constructing `Az` uses the coefficient `A` already present in the input; it does not integrate the critical radial coefficient `C` in isolation. This distinction avoids the nonclosed radial range of the punctured fine chart.

Before eliminating the outer-orientation pair, the same argument uses the full map `D₃` in (11). Write a total closed degree-four form as `w₄+dR∧h₃`. Its equations are

\[
D_4w_4=0,\qquad \partial_Rw_4-D_3h_3=0.
\]

The outgoing curvature component forces the `b` coefficient of `w₄` to vanish. The remaining coefficient lies in `im D₃`, and

\[
A_3=D_3^{-1}w_4,
\qquad
D_3(\partial_RA_3-h_3)=0.
\tag{17}
\]

Injectivity of `D₃` gives `∂_RA₃=h₃`, so `dA₃=w₄+dR∧h₃`. Its norm is controlled by the uniformly bounded inverse in (11). This proves the joint closed-input estimate without first constructing separate fine and horn radial primitives.

## The finite Čech implementation

Assume horn realization and use the fine region `U` and the three disjoint pair horns `V_i`. Their overlaps can then be chosen in the balanced region (3). After the joint angular transfer and (17), a total Čech primitive consists of local components `A_U,A_i` and overlap components `B_i` with

\[
dB_i=A_i-A_U.
\]

With a subordinate partition, the exact formula is

\[
\eta=\chi_UA_U+\sum_i\chi_iA_i
+\sum_i d\chi_i\wedge B_i,
\qquad d\eta=\omega.
\tag{16}
\]

Every term is bounded in the common-conformal norm. There are no triple horn intersections and hence no further Čech derivatives. If local primitives have instead been chosen by another bounded construction, the closed-mismatch result (6)–(9) supplies their overlap correction directly.

The correct order is to include the complete-horn residue/core transfer before constructing a fine primitive. The punctured fine region alone contains the critical block `f(R)dR∧z`; a primitive obtained by integrating `f` alone need not have a bounded logarithmic norm. The complete transfer removes the normal top component near the physical collision wall and retains its finite transgression. The coefficient equations (14) then supply the missing primitive coefficient without a critical radial inverse.

On the fixed-angle fine region, the base Hodge homotopy has physical norm `O(R)`, and curvature has norm `O(R⁻²)`. Its finite homological perturbation corrections are bounded: in the common-conformal norm the base homotopy is bounded and each curvature term removes one phase factor. Likewise the Čech differential raises Čech degree, which is at most one. These two filtrations make the formal perturbation series finite. The remaining local restrictions must be the actual chart restrictions; leading coordinate identifications are insufficient for an exact chain identity.

For completeness, the local identities can be retained before closedness is imposed. In the notation of wall-transfer.md, after `Q=1−i_Rp` the end identity is

\[
Q=dH_{\mathrm{end}}+H_{\mathrm{end}}d+i_{\mathrm{low}}E.
\tag{18}
\]

The top radial projection vanishes as an operator because `P_zQ=0` and its averaging functional is exactly `P_z`. Let `χ` be the fixed core cutoff, equal to one on the residue test support, and define

\[
\Pi_{\mathrm{core}}
=Q-d(\chi H_{\mathrm{end}})-\chi H_{\mathrm{end}}d-i_{\mathrm{low}}E.
\tag{19}
\]

This is a chain map with fixed compact internal support. Its compact moment vanishes as an operator: `P_cH_end=0` by normal degree, and `P_zH_end=0` by the link side condition and the double-average identity for the lower radial homotopy. The normalized fixed-core homotopy `S` satisfies `dS+Sd=1−cℓ`; hence `SΠ_core` removes (19) on arbitrary cochains in the required degree range. Thus

\[
H_{\mathrm{tot}}=H_{\mathrm{res}}+\chi H_{\mathrm{end}}+S\Pi_{\mathrm{core}}
\]

is a full local chain homotopy to the low ordinary line, with the outer differential and its curvature retained. Preparatory compact-internal homotopies use the zero cohomology-moment normalization recorded in wall-transfer.md. Fixed-collar estimates bound the derivatives of `χ`. This supplies the full-chain interface needed for the finite Čech perturbation; it does not infer it from the local cohomology ranks.

The balanced-overlap retractions and the fixed-angle fine retraction are also full chain maps, with the connection curvature retained as a finite perturbation. Transfer their actual restriction maps to the two-column Čech complex. The local deformation retractions are bounded in the common-conformal norm; the perturbations raise Čech degree or lower phase degree, so only finitely many bounded terms occur. The resulting coefficient maps are the residue map, the low-line restriction, and the curvature maps already used in (11) and (13). Changes of the bounded representatives conjugate these maps by bounded chain equivalences and do not require a curvature inverse.

Equations (11), (14)–(19) therefore give a proposed global bounded middle-degree primitive under the local physical inputs **and the additional horn-realization hypothesis**. A radial cutoff leaves a compact closed remainder; `H_c^h(X_k)_p=0` removes it. Completeness of (1) and middle-degree conformal invariance then imply vanishing of the actual target harmonic form. The bounded-multiplicity partial tube does not yet establish that extra hypothesis. The local analytic estimates and their conditional assembly remain research derivations awaiting review; no global smooth monopole compactification is used in this deduction.
