# Proposed actual-metric vanishing for gcd three

## Statement and status

Let `X_k` be the strongly centered monopole moduli space with its actual metric and let the deck character be indexed by `p`. Suppose

\[
k=3q\ge4,\qquad p=3s,\qquad\gcd(q,s)=1.
\]

Under the local physical package and the additional horn-realization hypothesis stated below, the proposed conclusion is

\[
\mathcal H^{2k-2}_{(2)}(X_k)_p=0.
\tag{1}
\]

The proof constructs a primitive in one complete common-conformal metric. It uses a finite actual end cover, complete pair horns, and their ordinary overlaps. It does not assume a global manifold-with-corners compactification of the monopole space.

This is a conditional research argument. The horn-realization hypothesis is presently an open interface: the partial-tube construction in actual-decay.md gives a local diffeomorphism with bounded multiplicity, which does not yet give the genuine product-horn cover used here. Thus this note does not currently establish actual gcd-three vanishing from the already recorded local lemmas. The bounded graph-domain transfers, angular matching norm, and conditional global primitive remain substantive progress beyond the earlier finite coefficient calculation. The separate all-sector route through global comparison is not used to fill this gap.

## Local physical input

The proof uses the following local package, with the extra horn requirement separated below.

* There is a finite nested cofinal physical cover with one gauge-natural gluing prescription per partition, controlled actual recovery and injectivity, fixed compact internal core enlargements, and the exact centered/deck phase endpoint. Bounded phase descent removes every nonresonant member. This is the construction in [phase-cover.md](phase-cover.md).
* The remaining gcd-three types are `(q,q,q)` and `(2q,q)`. The parameter horns are partial outer tubes over the exact lower space `X₂q`, with `r<δR`, and uniform metric comparison. Their prescribed finite phase covers have the product differential with the outer GM circle curvature retained. The relevant constructions are [cluster-overlap.md](cluster-overlap.md) and the partial coarse-tube section of [actual-decay.md](actual-decay.md). That section proves only a local diffeomorphism with bounded multiplicity on the required noncompact lower domain.
* Each complete horn admits the full averaged graph-complex retraction in [wall-transfer.md](wall-transfer.md). Its homotopies have physical norm `O(R)` and satisfy the local-scale estimate `‖r⁻¹H‖≤C`. The residue/core block is realized by an actual square-integrable lower primitive; fixed-core errors have normalized zero compact-support moment.
* A smooth actual radius `ρ≥1` has bounded gradient and is comparable to the physical root radius on this finite cover. The controlled-path derivation is in actual-decay.md. This comparison is used in the norm and completeness arguments below.

These inputs involve the actual metric on the chart images. Pointwise metric comparison is sufficient for the de Rham norms; the homotopies use the actual chart diffeomorphisms and hence commute with the exterior differential exactly. The proof does not replace the actual restrictions by leading asymptotic coordinate maps.

## The missing horn realization

The additional hypothesis is that, after the prescribed finite centered/deck and relabeling identifications and after shrinking the horn with fixed clearance, the parameter maps realize genuine actual horn regions. Their actual restrictions must identify each balanced fine/horn overlap with the product overlap used below. On an ordered label cover the distinct pair horns must be disjoint, so the end cover consists of the fine region and those horns and has only Čech columns zero and one. The known finite permutation quotient is then handled equivariantly. The fixed compact core and the escaping lower end must belong to the same genuine horn; separate injective charts on fixed compact lower subsets do not supply this identification.

A finite-cover version would also suffice, but it needs an actual finite covering of constant degree on the relevant regions and overlaps, with controlled metric pullback and the prescribed action on the selected character, low line, and residue line. Normalized pushforward then commutes with `d` and restriction, and equivariant averaging preserves the local retraction. Those properties have not been deduced from bounded multiplicity.

In particular, a bounded-multiplicity local diffeomorphism can acquire or lose sheets through the artificial source boundary. Summing its local inverse branches and dividing by the number of sheets need not define a smooth chain map. Additional self-overlap groupoid terms can also destroy the two-column Čech description. The proof below does not use that unjustified descent.

The proposed repair is quantitative coarse extraction: from a common actual image, recover the same framed exact lower monopole and phase, with error smaller than a uniform local inverse radius. Removing the full external harmonic field in that extraction, rather than only its constant mass term, is necessary on an escaping lower family. This repair is under development and is not asserted here as established. Until it is supplied, the theorem remains conditional on horn realization; the analytic calculations apply to the parameter horn and to a genuine realization if one is obtained.

## Degree and the complete conformal norm

Put

\[
I=6q-6,\qquad h=2k-2=I+4,
\qquad\dim_{\mathbb R}X_k=2I+8.
\]

After the compact primitive internal projection, the remaining middle degree is four. Set

\[
g_C=\rho^{-2}g.
\tag{2}
\]

Bounded `|dρ|` and properness imply completeness of `g_C`: an escaping path has conformal length bounded below by a constant times the divergent variation of `logρ`; bounded-radius regions inherit completeness from `g`.

At degree `h`, both the norm and the Hodge star are conformally invariant. One degree below,

\[
\|\eta\|_{L^2(g_C)}^2
=\int\rho^{-2}|\eta|_g^2\,d\operatorname{vol}_g.
\tag{3}
\]

Thus a physical `O(R)` homotopy is bounded into the degree-three space of the same global conformal complex. Physical cutoff derivatives of size `O(R⁻¹)` are bounded there. Fixed internal cutoffs are controlled by the localized `r⁻¹` estimate, rather than by the global `O(R)` bound alone.

## The complete horn transfer

The selected compact-support pair class has relative degree four. It has an actual primitive

\[
db=c,\qquad
b\sim\gamma_{\mathrm{in}}\wedge\theta_{\mathrm{in}}
\wedge\sigma_{\mathrm{in}},
\qquad |b|=O(r^{-2}),
\]

with `b∈L²` and tail norm `O(r⁻¹ᐟ²)`. With a moving cutoff `b_R=τ(r/(δR))b`, the exact full differential is

\[
db_R=c+e_R,
\qquad \|e_R\|_{\mathrm{slice}}=O(R^{-3/2}).
\tag{4}
\]

The `dR` part of `e_R` is included. Fixed compact dual-volume averages `P_c,P_z` satisfy

\[
P_cd=d_EP_c+P_z,\qquad P_zd=-d_EP_z.
\]

Consequently `p=zP_z+cP_c` maps to the two-term complex `Dz=c`; the inclusion `i_Rz=b_R`, `i_Rc=db_R` has `p i_R=1`. The operator `H_res=i_Rhp`, with `h(c)=z`, contracts that block exactly and boundedly. It is not an unbounded trace map.

The remaining inner link is exchange-even. Its only retained modes are `1` and `θ_in∧σ_in`; the individual modes `θ_in` and `σ_in` are odd. The sphere Hodge homotopy with its finite curvature correction has norm `O(r)`. The low radial mode is averaged from an upper ratio collar, and the top mode from a fixed lower collar. Both satisfy `‖r⁻¹H‖≤C`; the moving upper retraction includes `dr=s dR`.

Before closedness is imposed, these operators have full chain identities. After the residue projection, the end retraction leaves the low ordinary pair line. Its fixed-core error is a chain map with zero compact-support moment: the homotopy has no normal-degree-four output, and its degree-three residue moment vanishes by the angular side condition and the double-average identity. The normalized full relative Hodge homotopy removes that error. Thus the complete horn has a bounded full chain retraction to its low ordinary line, with the outer differential unchanged.

This last full-chain statement matters. A closed-input primitive alone would not justify transferring the entire Čech complex.

## Transfer the angular Čech complex first

Assuming horn realization, choose a fine region `U` and the three pair horns `V_i`, with disjoint horns and balanced overlaps

\[
\delta_1<r_i/R<\delta_2.
\tag{5}
\]

The normalized fine angular region is fixed and compact with boundary. On it the base Hodge homotopy has physical norm `O(R)` and the GM curvature has norm `O(R⁻²)`. Retain the phase exterior algebra and transfer the curvature by finite homological perturbation. Each curvature factor lowers phase degree. On overlaps, use the same exchange-even sphere retraction and average the ratio coordinate with its full outer derivative. These are bounded full chain operations.

The finite Čech complex has only columns zero and one. Its differential is formed from actual restrictions. Transferring those restrictions uses finitely many terms: a restriction perturbation raises Čech degree, and a curvature perturbation lowers phase degree. All constituent operators are bounded in the common-conformal norm. No inverse of a curvature arrow is introduced by this transfer.

The horn low-line complex restricts to the overlap low-line complex by the identity, under the normalized upper radial average and its inclusion. Its differential includes `dθ_out=κσ_out`. Therefore this entire mapping cone cancels by a bounded triangular change of variables. The fine low restriction is absorbed into the horn low component using the same bounded extension. This removes the low outer phase and sphere pairs in every degree, rather than inverting their curvature map separately.

For clarity, in degree three the overlap has two orientation generators

\[
\zeta_{\mathrm{in}}=\theta_{\mathrm{in}}\wedge\sigma_{\mathrm{in}},
\qquad
\zeta_{\mathrm{out}}=\theta_{\mathrm{out}}\wedge\sigma_{\mathrm{out}}.
\]

The fine class restricts to `a ζ_in+b ζ_out`, where `a≠0` is the pair residue, and the horn orientation restricts to `ζ_out`. The matching matrix is

\[
\begin{pmatrix}a&0\\b&-1\end{pmatrix}.
\tag{6}
\]

The natural edge normalization gives `a=2,b=3`; only the nonzero first coefficient is needed. Every orientation representative has common-conformal squared radial density `dR/R`: inner volume contributes `R³`, outer spherical volume `R²`, the orientation norm contributes `R⁻⁴`, and the degree-three conformal factor contributes `R⁻²`. The horn low-line extension has the same norm by its averaged radial construction. Thus (6) and its inverse are uniformly bounded, not merely algebraically invertible.

The detailed finite matching and the independent overlap-primitive calculation are recorded in [gcd-three-cech.md](gcd-three-cech.md).

## The closed middle block

After the low-line cone cancellation, the remaining finite complex in the relevant degrees is

\[
Dz=c,\qquad Db=\alpha-u,
\qquad D\alpha=Du=v.
\tag{7}
\]

The degrees are `3` for `z`, `4` for `c,b`, `5` for `α,u`, and `6` for `v`. The nonzero residue and outer curvature maps give the forced `−u` term in `Db`; omitting it would violate `D²=0`.

Let a closed total degree-four input in this block be

\[
\omega_0=A(R)c+B(R)b+dR\wedge C(R)z.
\]

Its differential is

\[
d\omega_0
=B(\alpha-u)
+dR\wedge\bigl[(A'-C)c+B'b\bigr].
\tag{8}
\]

Closedness therefore gives `B=0` and `C=A′`, and the primitive is

\[
\eta_0=A(R)z.
\tag{9}
\]

The coefficient `A` is already supplied by the input's compact/residue component. Equation (9) does not integrate `C` through the critical radial Hardy exponent. The map `c→z` is bounded by the residue/core construction and the angular matching norm. The potentially `O(R²)` physical inverse `b←α−u` is never used: the `b` coefficient vanishes by closedness.

Equivalently, before eliminating the outer-orientation pair, let `D₃` denote (6). The target angular coefficient lies in `im D₃`; its primitive is `D₃⁻¹w₄`. Closedness gives

\[
D_3\bigl(\partial_R(D_3^{-1}w_4)-h_3\bigr)=0,
\]

so injectivity gives the required outer derivative. This also treats compatible parameter-dependent frames. It shows why the angular Čech transfer must precede radial inversion: both the isolated fine orientation and the isolated horn outer orientation otherwise have a critical radial primitive problem.

The argument holds distributionally on the maximal graph domain. It only uses a bounded inverse on the closed degree-four subspace, not a bounded inverse in all neighboring degrees.

## Global primitive and compact remainder

Transfer (9) back through the finite chain homotopies. A total Čech primitive has local components `A_U,A_i` and overlap components `B_i`, with

\[
dA_U=dA_i=\omega,
\qquad dB_i=A_i-A_U.
\]

For a subordinate partition, set

\[
\eta=\chi_UA_U+\sum_i\chi_iA_i
+\sum_i d\chi_i\wedge B_i.
\tag{10}
\]

Then `dη=ω` exactly. The fixed-ratio cutoff derivatives are bounded in `g_C`, so all terms in (10) are `L²(g_C)` with norm controlled by the target norm. There are no higher horn intersections. Nonresonant descent and the internal preparatory contractions were bounded in the same norm, with cutoff compensation as in [finite-cover-weighted.md](finite-cover-weighted.md).

If local primitives are changed, their closed degree-three overlap mismatch has constant inner and outer orientation periods. Their logarithmic norm `∫dR/R` forces those constants to vanish. The remaining normal form is `f(R)dR∧σ_out`; its degree-two primitive satisfies the noncritical bound

\[
\int R^{-3}|F(R)|^2dR
\le C\int R^{-1}|f(R)|^2dR,
\qquad F'=f.
\]

Thus (10) is stable under bounded choices of local representatives. This is an independent norm check of the global matching, rather than an assumption that overlap cohomology vanishes.

Cut off the end primitive at a fixed large radius. The remaining form is compactly supported, closed, in the selected character, and in degree `h`. Segal–Selby gives `H_c^h(X_k)_p=0` for gcd three, so it has a compactly supported primitive. Adding that primitive gives a global `L²(g_C)` primitive of the target harmonic form.

Finally, the original target harmonic form is also harmonic in the complete metric (2), by middle-degree conformal invariance. A harmonic `L²` form in the range of the maximal differential has zero norm by integration by parts on the complete manifold. This proves the proposed conclusion (1) under the local physical package and the additional horn-realization hypothesis.

## Scope

The conditional conclusion concerns all gcd-three sectors. Its additional horn-realization requirement is not yet established by the bounded-multiplicity partial-tube construction, so this note must not be counted as an unconditional extension of the proposed actual gcd-two result. The finite coefficient calculation by itself was insufficient; the added analytic ingredients are the full averaged horn retraction, the bounded low-line cancellation, the matching matrix norm, and the angular-before-radial order of solution.

For larger gcd, horns intersect and nested compact-support branches occur. The order-one Čech argument and the two-orientation matrix above do not supply those higher transfers. No all-gcd actual-metric theorem is claimed here.
