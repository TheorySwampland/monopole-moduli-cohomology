# Weighted descent on a finite physical cover

## Status

This note develops the finite-cover alternative to a global compactification. It gives explicit radial operators on moving collision walls, identifies the coarse gcd-three compact projection, and shows how a controlled compact-support primitive produces a small annular transfer error. It also states the exact bounded-chain correction that would turn a finite model calculation into an actual primitive.

The existing finite clearance cover alone does not prove the required angular middle-extension comparison. The remaining task is a bounded wall-to-core chain transfer, including the collision and curvature arrows. The first pair calculation makes this a concrete analytic problem rather than an unspecified sheaf identification.

The entry was read in full at the start of this continuation. The actual local chart inputs are those in [phase-cover.md](phase-cover.md) and [cluster-overlap.md](cluster-overlap.md). The pair transgression and gcd-three finite coefficient complex are developed in the parallel [gcd-three-direct.md](gcd-three-direct.md). The general conditional weighted formula remains in [weighted-induction.md](weighted-induction.md).

## Norms without a compactification

Let `R≥1` be a smooth proper radius comparable to the physical outer separation on the finite charts, with bounded gradient. For the actual metric `g`, put `g_C=R⁻²g`. In dimension `n`, a degree-`j` form has weighted norm

\[
\|\omega\|_{R^{-u}L^2(g_C)}^2
=\int R^{2(j+u)-n}|\omega|_g^2\,d\operatorname{vol}_g.
\tag{1}
\]

This identity requires no boundary defining function or smooth compactification. A bounded physical degree-minus-one contraction gains one power in the conformal norm. A fixed-scale cutoff derivative loses that same power. Thus the finite nested descent and compensated cutoff identities remain available with the physical radius.

At middle degree, the norm and Hodge star are conformally invariant. If a bounded inverse for the actual unweighted middle graph complex of `g_C` can be constructed, it annihilates the actual harmonic form directly. Its primitive need only satisfy `R⁻¹η∈L²(g)`, since that is exactly the `L²(g_C)` condition one degree below middle. The conformally rescaled complete-radius metric is complete when `R` is chosen with the usual bounded-gradient exhaustion property.

## The first coarse compact projection

Consider `k=3q`, `p=3r`, `gcd(q,r)=1`, and put

\[
I=2k-6,\qquad h=2k-2=I+4.
\]

After nonresonant excision, the resonant types are `(q,q,q)` and `(2q,q)`.

For the fine type, the compact internal primitive product has degree `I`, leaving relative degree four. For the coarse type, the selected compact-support degrees are `4q` on `X₂q` and `2q−2` on `X_q`, giving total internal degree `6q−2=h`.

Therefore the fixed-support internal contraction on a whole coarse tube projects a target closed form to a relative degree-zero function. The transferred differential on this single internal line is the flat differential, as in [compact-fiber-contraction.md](compact-fiber-contraction.md). The function is consequently constant on each connected relative tube. Its relative position-and-phase volume is infinite, so `L²` forces that constant to be zero.

The same projection vanishes by degree for every total degree below `h`. Thus a **closed form with fixed compact internal support on a whole coarse tube** has a bounded primitive in all degrees used by target-degree descent. The circle modes must again be contracted first, so that the internal characters are the selected `(2r,r)` pair.

This does not yet give a contraction on an arbitrary intersection of the finite cover. A restriction to an intersection need not have compact internal support or zero relative trace. Multiplying it by an internal cutoff creates an error on the fine/coarse annulus. That annular error is the part that must be retained, rather than replaced by the assertion that the coarse class is absent.

## A radial operator with a moving lower wall

On a fine configuration chart with compact primitive cores, normalize the relative positions by an outer radius `R`. Let `θ` denote the normalized configuration and let `σ(θ)` be its smallest pair separation. A fixed physical minimum-separation condition has the form

\[
R>R_{\min}(\theta)=S/\sigma(\theta).
\]

Using a smooth comparable minimum if necessary, set

\[
t=\log R,\qquad t_0(\theta)=\log R_{\min}(\theta).
\]

After the compact primitive internal projection, a relative torus form of degree `a` has radial norm

\[
\int_{t_0(\theta)}^\infty
e^{2\kappa_a t}|f(t,\theta)|^2dt,
\qquad
\kappa_a=a-\frac{d-1}{2}+u.
\tag{2}
\]

The angular form degree does not alter this exponent in the conformal metric. Formula (2) follows directly from the bounded phase torus, its conformal volume factor `e^{-(d−1)t}`, and the norm factor `e^{2at}`.

For `κ≠0`, the radial derivative has the following right inverses:

\[
G_\kappa f(t)=
\begin{cases}
-\displaystyle\int_t^\infty f(s)ds,&\kappa>0,\\
\displaystyle\int_{t_0}^{t}f(s)ds,&\kappa<0.
\end{cases}
\]

Conjugating by `e^{κt}` and using the one-sided convolution kernel gives

\[
\|G_\kappa f\|_{L^2(e^{2\kappa t}dt)}
\le |\kappa|^{-1}
\|f\|_{L^2(e^{2\kappa t}dt)}.
\tag{3}
\]

The constant is independent of `t₀`, hence independent of the position of the moving collision wall. For `κ<0`, the surviving radial degree-zero class is the constant coefficient, corresponding precisely to

\[
a<(d-1)/2-u.
\]

For `κ>0`, no constant survives. This is the fixed low-phase cutoff from the weighted induction, obtained here from an ordinary physical chart.

For a closed form written `ω=ω₁+dt∧ω₂`, integration from the moving wall gives the exact local identity

\[
d\int_{t_0(\theta)}^t\omega_2(s,\theta)ds
=\omega-
\left(\omega_1(t_0,\theta)
+dt_0\wedge\omega_2(t_0,\theta)\right).
\tag{4}
\]

The expression in parentheses is the pullback to the physical wall. In particular, the angular derivative of the lower limit cannot be dropped.

Equations (3)–(4) are radial statements. A torus connection curvature changes torus degree, so the choices of radial inverse in neighboring degrees need not commute with the full differential. A finite perturbation in angular degree can account for that algebra, but it still needs norm estimates at the wall.

## A specific obstruction to naive bounded transfer

At `d=3,u=0,a=1`, one has `κ_a=0`. The radial range is dense and nonclosed, as calculated in [critical.md](critical.md). No uniformly bounded radial inverse exists in that block. The collision differential must remove it before one claims a bounded zero-weight contraction.

There is a second norm issue. Near a pair collision `σ(θ)=ρ`, normalized angular curvature can have size `ρ⁻²`. The physical wall has `ρ≈S/R`. Although physical curvature is bounded there by a fixed multiple of `S⁻²`, its conformal degree-changing norm can grow with `R`. A finite perturbation series is not bounded merely because it is finite.

The dangerous elementary pair curvature block is `θ_pair↦dθ_pair`, with an inverse of scale `r²` before parity is imposed. The exchange-even pair complex removes its two individual harmonic base modes: `θ_pair` and the inner sphere area form are both exchange-odd. The remaining angular modes admit an inverse of scale `O(r)`, while the invariant link groups in degrees zero and three remain. The parallel pair-horn calculation makes this distinction explicit. It is that linear-scale estimate, not a general claim of curvature independence, which can be combined with (3).

These observations identify why the finite ordinary cover and the compact-support contractions do not already imply the angular middle extension. The radial critical block, the moving-wall trace in (4), and the curvature/annular maps have to form one bounded complex.

## A controlled compact class and its annular defect

Suppose a compactly supported selected class `c` on a lower internal space has an actual primitive `b` satisfying

\[
db=c,\qquad b\in L^2,
\qquad
\|b\|_{s>A}\le C A^{-\gamma},
\qquad\gamma>0.
\tag{5}
\]

Let `R` be the outer separation and choose a cutoff `τ` equal to one near zero and zero above a fixed value. Define

\[
b_R=\tau\left(\frac{s}{\delta R}\right)b,
\]

with `δ` small enough for the nested chart. For large `R`, the cutoff is one on the support of `c`. With the full differential, including the outer variable,

\[
db_R=c+e_R,
\qquad
e_R=d\left[\tau\left(\frac{s}{\delta R}\right)\right]\wedge b.
\tag{6}
\]

The derivative is `O(R⁻¹)` in both radial directions on its support. Therefore

\[
\|b_R\|\le C,
\qquad
\|e_R\|+\|\partial_Rb_R\|
\le C R^{-1-\gamma}.
\tag{7}
\]

Here the norms in (7) are the internal slice norms, with the outer form variables fixed. The estimate is also uniform on compact auxiliary parameter sets. It must be transferred through the actual nested chart with its uniform metric and phase identification; a formal pair model alone does not define that transfer.

For the actual primitive-pair high class, the construction in gcd-three-direct.md gives

\[
b=\chi(s)\,\gamma_{\mathrm{internal}}
\wedge\theta_{\mathrm{pair}}\wedge\sigma_{S^2},
\qquad |b|=O(s^{-2}).
\]

The physical pair volume has radial factor `s²ds`, so `γ=1/2` in (5), and (7) becomes `O(R⁻³ᐟ²)`. Its period normalizes the wall-to-core connecting map to a nonzero coefficient. The identity `db_R=c+e_R` retains the compensating fine-wall term; it does not erase the compact class by declaration.

More generally, a regular effective `t`-cluster upper boundary form has angular degree `3t−1`, phase degree `t`, and norm `O(s^{-(3t-1)})`. On that regular region its tail exponent is `(3t−2)/2`. This is only a regular-region calculation. Collision corrections can introduce slower tails; they must be constructed and estimated before (5) is asserted globally for a higher internal class.

## An exact contraction of the pair residue block

The pair branch admits a stronger construction than estimating its moving-wall trace. This construction, developed in parallel by the topology route, uses volume averages on a fixed compact internal region.

Work on a phase cover on which the actual outer tube uses the same exact lower point and the fixed internal forms extend as closed total forms. Equivariance then permits finite averaging and descent. Let `a_J` be a closed ordinary class dual to `c`, normalized by `∫a_J∧c=1`. Choose a compact cutoff `ξ` equal to one on the support of `c`, and take `R` sufficiently large that `b_R=b` throughout the supports of `ξ` and `dξ`. With the fiber-integration sign convention fixed by the following equations, put

\[
P_c\omega=\int \xi a_J\wedge\omega,
\qquad
P_z\omega=-\int d\xi\wedge a_J\wedge\omega.
\]

Stokes' formula gives

\[
P_c d=dP_c+P_z,
\qquad P_zd=-dP_z.
\tag{12}
\]

Consequently `p=zP_z+cP_c` is a chain map to the two-term coefficient complex `dz=c`. Define its inclusion into the actual horn complex by

\[
i_Rz=b_R,\qquad i_Rc=db_R=c+e_R.
\tag{13}
\]

The full derivative in (13) includes the outer-radial term. This makes `i_R` a chain map exactly, rather than modulo the small annular error. The normalization and disjoint supports give `p i_R=1`: in particular, `P_zb_R=1` follows by integrating `d(\xi a_J\wedge b)`, while the mixed entries vanish by degree or support.

Let `h(c)=z` and `h(z)=0`. Then

\[
H_{\mathrm{res}}=i_Rhp,
\qquad
dH_{\mathrm{res}}+H_{\mathrm{res}}d=i_Rp.
\tag{14}
\]

Both volume averages are bounded, since their dual forms have fixed compact support. The inclusion is bounded by the uniform slice norms of `b_R` and `db_R`. Thus (14) is a uniformly bounded physical graph-domain contraction of this entire residue/core block, provided the actual outer tube transports the fixed compact region and the annulus with the stated uniform metric bounds. It also acts boundedly in the common-conformal complex by (1). No Sobolev trace is used. The identities first hold on smooth forms and extend to the maximal graph domain by approximation and their bounded right-hand sides.

Subtracting the chain projection `i_Rp` removes this block before the remaining angular inverse is constructed. This does not yet contract the residue-free complement. It does show that the compact-support high branch and its annular residue must be treated as one exact bounded block, rather than as separate finite-dimensional classes connected by an unbounded boundary evaluation.

## Why this error size is useful

Suppose a model annular homotopy has the physical linear-scale bound

\[
\|K_R f\|\le C R\|f\|.
\tag{8}
\]

Composing (8) with the defect in (7) gives a coefficient-operator bound

\[
\|K_Re_R\|\le C R^{-\gamma}.
\tag{9}
\]

For the pair branch this is `O(R⁻¹ᐟ²)`. It is uniformly small after moving the outer cutoff sufficiently far out. The same conclusion holds in a fixed common-conformal weight, since source and target degrees are tracked by (1), and the radial homotopy’s one-degree factor is precisely its physical factor `R`.

The exponent in (7) is thus sufficient for a bounded correction scheme. It is not necessary to prove a full asymptotic expansion or smooth extension in inverse radii in order to obtain this smallness.

## Bounded-chain correction lemma

Let `C` be the actual graph complex on a sufficiently far end. Suppose a constructed degree-minus-one operator `K₀` and a chain projection `P` satisfy

\[
dK_0+K_0d=1-P+E,
\tag{10}
\]

where `E` is bounded, degree preserving, commutes with `d`, and has norm less than one. Suppose the target degree has `P=0`. Then every closed target form has the primitive

\[
\eta=K_0(1+E)^{-1}\omega,
\qquad
\|\eta\|\le\frac{\|K_0\|}{1-\|E\|}\|\omega\|.
\tag{11}
\]

Indeed the inverse is the norm-convergent Neumann series and preserves closed forms. Applying (10) to it gives `dη=ω`. The argument works equally with nested supported domains when every composition is defined on the next reserved clearance level.

The chain identity is substantive. A small error in a list of cohomology dimensions, or an arbitrary small operator not commuting with `d`, does not justify (11). For the moving primitive (6), `d e_R=0` is automatic; after all incidence and curvature arrows are included, the corresponding total error must retain this chain property. The finite normalized complex in gcd-three-direct.md includes the required correction to the naive curvature arrow precisely to preserve `D²=0`.

## A finite comparison sufficient for gcd three

A direct implementation can use the fine three-cluster region and the three pair-collision horns. At a sufficiently small fixed angular ratio the pair horns are disjoint; there is no nested triple collision on the normalized `S⁵`. The required comparison consists of the following concrete maps.

* The moving-wall radial operators (3), with the trace (4).
* The fixed compact internal contractions on the coarse cores, retaining their degree-`h` compact line until its connecting map is included.
* The actual normalized pair primitive (6), with the bounds (7).
* The exchange-even linear-scale link contraction and the relative circle curvature maps.
* A chain-compatible identification on the fixed annulus where the fine and coarse actual charts meet. The resolved direct-versus-iterated transition of cluster-overlap.md gives a candidate uniformly close map; its pullback homotopy must be included, not replaced by an assumed equality of coordinates.

If these maps produce (10) with the finite model projection zero in degree `h`, then (9) and the finite number of horns make its error small, and (11) gives the actual weighted primitive. This needs no global smooth monopole compactification. It does need the stated bounded chain comparison on every horn and overlap.

The finite coefficient matrix has already identified the correct algebraic cancellation. The remaining analytic construction is to realize all its arrows simultaneously with the above norms and supports. This note does not promote the matrix alone to a proof of actual gcd-three vanishing.

There is a precise target for the residue-free angular step. The only zero radial exponent at `d=3,u=0` is phase degree one. Its anticipated low angular coefficient is `E₁=(π_*C⊗V₃)^{S₃}` on `S⁵/S₃`; the finite-sphere calculation in [angular-extension.md](angular-extension.md) gives `H^*(E₁)=0`. An actual uniformly bounded angular contraction realizing that coefficient complex would therefore remove the critical radial block, rather than attempt an impossible bounded inverse for its isolated radial derivative. The pair-horn `O(r)` estimate has the correct scale: in normalized angular variables it is `O(r/R)=O(ρ)`. The remaining assertion is the chain comparison, with its residual outer-phase line and the exact residue projector (14); the vanishing of the proposed coefficient sheaf is not a substitute for constructing it.

## A local-scale estimate for the finite Čech formula

The radial maps in the parallel pair-horn calculation admit a stronger estimate than their global `O(R)` bound. The surviving normal link degree-zero coefficient has radial measure `r²dr`; the degree-three coefficient has measure `r⁻²dr`. Average the degree-zero radial endpoint in `[δR/2,3δR/4]`, and the degree-three endpoint in a fixed collar `[S,2S]`. Their integration operators satisfy

\[
\|r^{-1}H_0f\|_{L^2(r^2dr)}
\le(1+\sqrt2)\|f\|_{L^2(r^2dr)},
\qquad
\|r^{-1}H_3f\|_{L^2(r^{-2}dr)}
\le2\|f\|_{L^2(r^{-2}dr)}.
\tag{15}
\]

These are weighted Hardy inequalities; the exceptional density exponent for an estimate `‖r⁻¹Hf‖_{L²(r^μdr)}≤C‖f‖` is `μ=1`, while the two surviving exponents are `2` and `−2`. Averaging preserves the bounds. The upper endpoint is implemented by pullback under `(R,r)↦(R,sR)`, so its projection includes `dr↦s dR`. That term is required for the total chain identity. The lower endpoint is independent of `R`.

If a collision cutoff satisfies `|dχ|_g≤C/r`, (15) gives

\[
\|d\chi\wedge Hf\|_{R^{-u}L^2(g_C)}
\le C_u\|f\|_{R^{-u}L^2(g_C)}.
\tag{16}
\]

Indeed `|dχ|_{g_C}≤CR/r`, while a one-degree physical homotopy has the compensating factor `R⁻¹` in (1). Since the outer radius and its weight are fixed during each normal slice estimate, (15) applies before integration in the outer variables. Uniformly comparable actual chart metrics preserve this estimate. This proves more than bounding `H` by `CR`: a global radius bound alone would not control multiplication by a cutoff derivative at a much smaller collision radius.

For gcd three, the fine region `U` and the three pair horns `V_i` can be chosen with `V_i∩V_j=∅` for `i≠j`. Let `χ_U+Σχ_i=1` be a subordinate partition. Suppose a degree-`h` closed input has local primitives `A_U,A_i`, and overlap primitives `B_i`, satisfying

\[
dA_U=dA_i=\omega,
\qquad dB_i=A_i-A_U.
\tag{17}
\]

Then the exact collating formula is

\[
\eta=\chi_U A_U+\sum_i\chi_i A_i
+\sum_i d\chi_i\wedge B_i,
\qquad d\eta=\omega.
\tag{18}
\]

Only one cutoff derivative occurs. Thus the sufficient norm bounds are

\[
\|A_U\|+\sum_i\|A_i\|
+\sum_i\|(R/r_i)B_i\|_{\operatorname{supp}d\chi_i}
\le C\|\omega\|,
\tag{19}
\]

in the common-conformal norms and the appropriate form degrees. A residue-free overlap homotopy satisfying (15) supplies precisely the last bound once its input has a controlled norm. Fixed compact core cutoffs use the fixed-collar version of the same estimate. Formula (18) is valid distributionally and does not require matching local phase actions, provided the actual restrictions and the graph-domain identities (17) are defined on the reserved larger intersections.

The finite coefficient complex controls which overlap inputs require a primitive. In its degree-four block, the only closed coefficient is the compact class `c`, and (14) supplies its primitive through `z`. One should not demand a uniformly bounded inverse for every coefficient arrow if only a closed middle-degree primitive is needed. In particular, the fine curvature arrow from a base-degree-two, phase-degree-two representative to base degree four and phase degree one can have a physical inverse of size `R²`. Its algebraic injectivity imposes a constraint on a closed middle input; it does not by itself provide an `O(R)` homotopy in adjacent degrees. A complete implementation must state which closed inputs it contracts and use (17)–(19) only in those degrees.

## Higher gcd

The same strategy would replace the global sheaf proof by a finite family of collision walls and nested annuli. The compact-support high branches are represented by actual primitives as in (5), and their derivative errors are corrected by (11). The low branches use the fixed phase cutoff from (2), while the exceptional comparison must be checked by the same operator estimates rather than only the degree gap of the abstract weighted induction.

For larger gcd, collision horns intersect and nested compact classes occur. A simultaneous chain transfer with compatible higher intersection maps is required. The finite clearance construction controls domains and support, but does not supply those maps automatically. Producing the higher-class primitives with a positive uniform tail exponent and constructing that finite collision complex are the current specific obstacles to extending this route to every sector.

There is also an explicit norm requirement at higher Čech order. Collating a cochain on a `(p+1)`-fold intersection introduces `p` cutoff derivatives. A separate bound `‖K‖≤CR` for each homotopy does not compensate derivatives at several unequal collision scales. The transfer must provide the corresponding products of local-scale weights, or arrange the nested homotopies so that each derivative is paired with its own estimate of the form (15). The single-overlap formula above avoids this issue only because the three pair horns are disjoint. Thus the all-gcd extension requires a coherent family of multi-scale bounded chain maps, not merely finitely many individually bounded local primitives.

## A higher-collision Hardy criterion

The normal dimension supplies useful room for those additional weights. Consider a collision of `e+1` effective primitive groups, so the relative position normal dimension is `3e`. On the regular normal region, the low constant angular coefficient has radial density exponent `μ_low=3e−1`. The upper orientation coefficient has angular degree `3e−1` and bounded phase directions, hence exponent `μ_top=1−3e`. These are the two densities after a proposed lower angular transfer has retained only its low and upper branches; this statement does not assert that such a transfer has already been constructed.

For a radial integral `H`, weighted Hardy gives

\[
\|r^{-(m+1)}Hf\|_{L^2(r^\mu dr)}
\le C_{\mu,m}\|r^{-m}f\|_{L^2(r^\mu dr)},
\tag{20}
\]

provided the effective exponent `ν=μ−2m` differs from one and the endpoint is chosen on the correct side. For an upper endpoint and `ν>1`, the unaveraged constant is `2/(ν−1)`; for a lower endpoint and `ν<1`, it is `2/(1−ν)`. Integration by parts in `∫r^{ν−2}|Hf|²dr`, followed by Cauchy–Schwarz, proves these estimates, with the endpoint boundary term having the favorable sign. Averaging the upper endpoint in a fixed ratio collar or the lower endpoint in a fixed inner collar changes the constant by a controlled factor and avoids evaluation traces.

For every `0≤m≤e−1`,

\[
\mu_{\mathrm{low}}-2m\ge e+1>1,
\qquad
\mu_{\mathrm{top}}-2m<1.
\tag{21}
\]

Thus the same upper low-branch homotopy and lower top-branch homotopy admit all the weights in (20) needed to compensate up to `e` cutoff factors at that collision. No Hardy critical exponent is crossed in that range. This is a genuine estimate for the retained radial blocks, rather than a cohomological dimension count.

A sufficient finite-cover organization would therefore have the following additional properties: at a collision of codimension `3e`, at most `e` cutoff factors are assigned to its radial scale; each radial homotopy preserves the other collision-radius weights up to uniform ratios; and the angular and compact-support transfers satisfy the same weighted estimates. Under these properties, (20) controls the finite products of cutoff derivatives and homotopies in Čech collation. The common-conformal factors cancel as in (16).

Constructing the actual nested maps remains essential. A homotopy that changes a second radius by an unbounded ratio can invalidate the iteration even though (20) holds in each separate variable. Similarly, higher compact-support branches need actual collision-corrected primitives, not just the regular upper orientation form. Equations (20)–(21) isolate a favorable analytic feature of a depth-compatible construction; they do not establish that construction or settle all-gcd vanishing.
