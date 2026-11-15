# Injectivity and the phase-saturated chart

Status on 2026-11-15: this note gives a proposed fixed-partition injectivity argument for the exact minimum-separation family. Its additional ingredient is an exterior capacity estimate which recovers the framing phases in a cluster limit. Together with the previously derived uniform local inverse theorem, the argument produces injective phase-saturated charts for one fixed gluing prescription. The component gluing, regularity, and recovery arguments await independent review. Different-partition overlap and the construction of a global compactification are not conclusions of this note.

## Precise parameter scope

Fix a partition `λ=(k₁,…,kₙ)` and compact internal core families. Initially one can take `(2,1,1)`, with the charge-two internal family compact. Use the intrinsic framed core spaces and the Gibbons–Manton phase bundle; finite identifications already present in a description such as `X_j×S¹/μ_j` are part of the parameter space, not additional gluing ambiguities.

Choose a single pregluing and correction prescription, natural under framed gauge isomorphisms and permutations of equal-charge cores. The cutoff depends on physical distances, and the correction is the unique small fixed point for its prescribed right inverse. Gauge naturality of the operator and inverse makes the corrected family descend under changes of field representative.

For a phase-saturated patch, no global gauge section over the whole core moduli space is needed. Choose contractible position and unframed-core base patches, but retain the entire phase circles. Universal core fields and the chosen Dirac matching define the family on the associated bundle. Returning an angle through `2π` returns the core field up to its prescribed based gauge transformation; gauge naturality makes the exact gluing map descend as well. A change of the auxiliary gluing prescription is a separate overlap problem and is not identified here by assumption.

Let `𝒫_(λ,S)` denote such a parameter domain with minimum separation greater than `S`, using slightly enlarged compact core neighborhoods. Let `Σ_λ` permute equal-charge clusters. The claim developed below is that for sufficiently large `S`,

\[
\Psi(P)=\Psi(Q)\quad\Longrightarrow\quad
Q=\sigma P\quad\text{for some }\sigma\in\Sigma_\lambda.
\tag{1}
\]

Equality means equality in the framed monopole moduli space. The conclusion compares one fixed gluing family with itself.

## A capacity estimate retaining phase

Let

\[
\Omega_B=\mathbb R^3\setminus\bigcup_{j=1}^{n}\overline{B(c_j,B)},
\]

and suppose the radius-`2B` balls are disjoint. If `h:Ω_B→U(1)` tends to one at infinity and `dh∈L²`, then

\[
\boxed{
\left(\fint_{S_j(B)}|h-1|^2\right)^{1/2}
\le C_n B^{-1/2}\|dh\|_{L^2(\Omega_B)}.
}
\tag{2}
\]

The constant is independent of the positions and all their separation ratios.

To prove this, set `f=h−1`. Fill each hole using a homogeneous `H¹` extension from its collar `B<s_j<2B`. Subtract the collar mean before extending and fill its constant part by that constant. Rescaled Poincaré and the usual fixed-annulus extension give

\[
\|\nabla Ef\|_{L^2(\mathbb R^3)}
\le C_n\|df\|_{L^2(\Omega_B)}.
\]

The disjoint collars make the constant independent of configuration geometry. Euclidean Sobolev applies to `Ef`, which tends to zero at infinity. It can be justified first on truncations of `(|Ef|−ε)_+`, then by letting `ε↓0`. The scaled trace inequality gives

\[
\|f\|_{L^2(S_j(B))}^2
\le C\left(B^{-1}\|f\|_{L^2(\text{collar})}^2
+B\|df\|_{L^2(\text{collar})}^2\right).
\]

Hölder bounds the collar `L²` norm by `CB||Ef||₆`, and Sobolev then proves (2). No choice of a logarithm of `h`, and no assumption about its winding, is required.

An immediate consequence is useful. If

\[
\|dh\|_{L^2(\Omega_B)}\le C B^{-1/2}+\epsilon,
\]

then the normalized boundary deviation in (2) is at most `C/B+Cε/√B`. An independent constant phase on a large inner sphere cannot be hidden in an arbitrarily small exterior connection difference while keeping the framing at infinity fixed.

## Matching the cluster locations

Suppose a sequence violates (1), with

\[
\Psi(P_\nu)=\Psi(Q_\nu),\qquad
\min(r(P_\nu),r(Q_\nu))\longrightarrow\infty.
\tag{3}
\]

Compactness of each internal core family gives a fixed ball containing a uniformly positive amount of its curvature energy. The exact glued solution converges smoothly on fixed translated core balls to that core datum as the separation grows. This follows from the small correction and the same higher-order elliptic bootstrap used for the local regularity estimates.

Conversely, outside a fixed sufficiently large union of core balls, the pregluing field has uniformly small curvature on every fixed-size ball, and the exact correction tends to zero locally with derivatives. Thus a positive-energy core ball from the `Q` description must lie within a fixed distance of some `P` center. The matching is one-to-one because both descriptions have the same number of centers and their minimum separations diverge. Individual fluxes show that matched centers carry the same charge. After an equal-charge permutation,

\[
|c_j(P_\nu)-c_j(Q_\nu)|\le C_0.
\tag{4}
\]

This argument gives a bounded displacement, not yet a displacement tending to zero.

Pass to a subsequence so those displacements converge and all compact core parameters converge in local trivializations. The two position configurations can be compared by short straight displacements. Universal Dirac transport identifies their exterior eigenline bundles, based at infinity. Its connection difference has the dipole bound

\[
|a_D(P_\nu)-a_D(Q_\nu)|
\le C C_0\sum_j s_j^{-2}
\]

outside fixed large core balls. The extra Gibbons–Manton phase transport along these bounded displacements is `O(C₀/r)` and tends to zero. This specifies how phases in the two parameter fibers are compared; unrelated local trivializations must not be compared numerically.

## Recovering the framed core limit

Choose `B` larger than the fixed core bound and the displacement bound in (4), then keep `B` fixed while `ν→∞`. The two exact glued fields are related by a based global gauge transformation. On `Ω_B`, their Higgs norms are bounded away from zero.

In the explicit pregluing gauges the background Higgs directions agree with the common Dirac eigenline direction. The exact corrections tend to zero in `H²`, hence uniformly. Align each exact Higgs direction with that reference by the unique small rotation of the two nearby eigenlines. The rotations tend to the identity on fixed collars and have derivative controlled in `L²` by the correction's `H¹` norm. The remaining gauge equivalence on the exterior preserves the common eigenline and is therefore an exact `U(1)` gauge `h_ν`, based at infinity.

The reduced connections are related by `h_ν^{-1}dh_ν`. Each pregluing connection differs from its Dirac reference by an inverse-square tail, uniformly over the compact core family. The actual correction and the small eigenline alignment add a term tending to zero in `L²`. The reference displacement in (4) has the same inverse-square estimate. Consequently,

\[
\|dh_\nu\|_{L^2(\Omega_B)}
\le C B^{-1/2}+o_\nu(1),
\tag{5}
\]

where the constant is independent of `B` once `B` exceeds the fixed core bound. The order of limits matters: the term `o_ν(1)` is taken with `B` fixed.

Equation (2) now gives

\[
\limsup_{\nu\to\infty}
\left(\fint_{S_j(B)}|h_\nu-1|^2\right)^{1/2}
\le C/B.
\tag{6}
\]

On each fixed translated core ball, the exact gauge-equivalence equation and smooth convergence of the two field families give a convergent subsequence of the gauge transformations: their values lie in compact `SU(2)`, and their derivatives are controlled by that first-order equation. Diagonal extraction gives a gauge equivalence `g_j` between the two limiting lower-charge monopoles, with the limiting center displacement included.

At large local radius its reduced connection derivative has inverse-square decay, so its phase has a constant limit. The small eigenline alignments disappear in the limit. Equation (6), followed by `B→∞`, forces that constant to be one. Thus `g_j` is a **based** gauge equivalence of the limiting framed cores. Unframed core compactness alone would not give this conclusion.

The framed core limits therefore agree. Their centered representatives have unique centers, so their limiting displacement is zero. Their internal and phase parameters agree in the intrinsic core moduli space. Hence, after the equal-charge permutation and the short Gibbons–Manton transport,

\[
d_{\mathcal P}(P_\nu,Q_\nu)\longrightarrow0.
\tag{7}
\]

Here `d_𝒫` is the local normalized parameter distance, including the full phase circles and the ordinary center displacement. Built-in finite identifications of core coordinates are already divided out.

## Uniform injectivity

The uniform `C²` estimate and horizontal lower bound in [gluing-differential.md](gluing-differential.md), applied through [chart-recovery.md](chart-recovery.md), give one radius `δ>0` on which the exact gluing family is injective in normalized local parameter coordinates. This radius is independent of minimum separation and separation ratios. A finite compact-core and angular cover supplies a uniform choice of coordinate neighborhoods. When (7) holds, the two points eventually lie in such a common neighborhood.

If no sufficiently large separation threshold made (1) true, choose distinct equal-output parameters with minimum separation at least `ν`. The preceding argument gives (7), contradicting this local injectivity. Therefore there exists `S_*` such that (1) holds whenever both parameters have minimum separation greater than `S_*`.

The quantifier is uniform over the chosen compact core families and all phase angles. It is independent of the largest separation. The argument compares only one fixed partition and one fixed gauge-natural gluing prescription.

## Interpretation as framed extraction

The proof also explains an approximate left inverse. Group the strong-field regions using the fixed core bound; choose a coarse center in each group. Compare the exterior eigenline connection with the corresponding Dirac bundle using a based normalization, then retain the resulting collar phases when fitting the translated core fields to the compact framed core families. Increasing the fitting radius after fixing an error tolerance gives a parameter extraction with error tending to zero as the separation tends to infinity.

For precision, before a smooth inverse chart is established this extraction can be set-valued: choose a best fit from a compact core family in a fixed-ball gauge norm. Compactness ensures the needed subsequences, and the framed-limit argument above shows that every convergent extraction choice has the same limit when the input is `Ψ(P_ν)`. A slowly increasing fitting radius therefore gives

\[
\sup_{r(P)\ge S}
d_{\mathcal P}(\mathcal R_S\Psi(P),P)\longrightarrow0
\quad(S\to\infty),
\tag{8}
\]

modulo equal-charge permutations, for choices calibrated by the fixed Dirac matching. Neither smoothness of this preliminary extraction nor a nonexistent unframed phase measurement is assumed. Once injectivity is proved, the actual inverse of the local diffeomorphism is smooth and replaces this preliminary construction.

## The saturated chart

Take an open parameter patch whose position and unframed-core conditions are independent of phase, retain the complete phase torus, and increase the separation threshold to `S_*`. Modulo the free equal-charge relabeling, the gluing map is an injective local diffeomorphism. It is therefore a diffeomorphism onto its open image. The entire reference phase path stays in this parameter domain, so conjugation defines an actual phase isotopy on that image.

The metric comparison is uniform, and the reference phase action is isometric. Its pullback on every required form degree and its generating vector field are consequently uniformly bounded. Reference phase-invariant defining functions and cutoffs remain invariant under the conjugated action. This is the phase-saturated chart hypothesis needed for [strong-centering.md](strong-centering.md), whose integer-period argument then fixes the normalized endpoint to the specified deck transformation.

This conclusion still leaves overlap between different cluster partitions, choices of auxiliary gluing prescriptions, and coherent global QFB structure to be established. A smooth inverse on each fixed-partition image does not supply those compatibilities by itself.

## Dependency

The new estimate in this note is (2), followed by its application (5)–(7) to retain the inner framing constants. The remaining inputs are the compact-core tail and small-correction estimates in [minimum-separation.md](minimum-separation.md), the full differential and local regularity in [gluing-differential.md](gluing-differential.md), and uniform local uniqueness in [chart-recovery.md](chart-recovery.md). [reconstruction.md](reconstruction.md) gives the exterior connection and collar-phase interpretation; the proof above uses the explicit gluing gauges to compare two constructed families. No claim of independent review or a completed global compactification is made.
