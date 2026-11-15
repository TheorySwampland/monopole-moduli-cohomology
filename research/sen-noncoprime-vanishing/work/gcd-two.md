# The gcd-two sector

Sixth-batch continuation: [gcd-two-vanishing.md](gcd-two-vanishing.md) gives a proposed direct actual-metric proof using the finite clearance cover, compact internal cohomology, and the symmetry mechanism. It records the local physical chart dependencies explicitly and does not assume the global QFB compactification. The earlier model argument below remains part of the route's derivation.

## Status

This note develops a proposed conditional vanishing argument for every character with `gcd(k,p) = 2`, including the first new case `(k,p) = (4,2)`. It does not prove the proposition in the input. The metric compactification and the uniform analytic realization of the cluster action remain hypotheses. The extension of the local QFC calculation to the projected character complex is spelled out below; its application to the actual monopole metric remains to be established. The argument has not undergone independent review.

The useful change of viewpoint is to use the conformally related QFC metric at exactly middle degree. This avoids requiring the general harmonic-decay theorem, whose hypotheses are too restrictive at the surviving two-cluster face.

The next batch gives two more specific implementations: [compensated excision](transition.md) removes the separate conformal-cutoff problem once a bounded transition homotopy is available, and [the symmetry route](symmetry.md) constructs a bounded primitive on the retained relative model. These do not establish the actual transition homotopy, but reduce the remaining analytic requirements beyond the original formulation below.

The third batch found a [weight-threshold mismatch](weight-threshold.md) in the supplied KR small-charge table. A [proposed recalculation](weight-recalculation.md) removes its claimed degree-five centered-charge-three obstruction, conditional on the same geometry. The gcd-two argument below does not use that disputed invariant degree-zero table; references to the KR obstruction should now be read as a source claim under recalculation.

## Source

* Fritzsch–Kottke–Singer, [local source](../input/arxiv-1811.00601v2/source/mcasc.tex), §4.1 for the resultant and deck action, §4.3 for the Gibbons–Manton bundle, and §6, especially lines 2411–2419, for the bounded torus homotopy.
* Kottke–Rochon, [local source](../input/arxiv-2103.16655v3/source/QFBL2.tex), equations with labels `wl2.2`, `wl2.13`, and `wl2.14` for conformal change; `wl2.21`–`wl2.26d` for the local sheaf and truncated product model; Theorem `wl2.26` for the local cone calculation; Corollary `l2qfc.1` for the unweighted odd-fiber case.
* Segal–Selby’s character cohomology formula and middle-degree compact-support comparison are used as literature inputs. Their implications for the present problem are recorded in the unit’s topology note. No new proof of those results is attempted here.

The obstruction asserted in Kottke–Rochon Lemma 6.6, source label `ce.1`, is specifically the noninjectivity of

\[
\operatorname{WH}^{5}_{\mathrm{QFC}}(\mathcal N_3,+\epsilon)
\longrightarrow H^5(\mathcal N_3)=0.
\]

That obstruction lies at the `(3,1)` face of charge four. The character considered here removes this face before applying the cone calculation. The trivial character does not remove it.

## Conditional statement

Write

\[
X_k=\widetilde{\mathcal M}^{0}_k,\qquad
k=2m,\qquad p=2r,\qquad \gcd(m,r)=1,
\qquad h=2k-2,\qquad s=h-2.
\]

Here `k ≥ 4` and `0 ≤ p < k`, so `m ≥ 2` and `p` is nonzero. The dimension of `X_k` is `2h`.

Consider the following explicit hypotheses.

1. **Geometry.** The FKS compactification exists with the stated cluster fibration and finite deck action. The monopole metric is equivariantly uniformly equivalent to a compatible QFB metric. A deck-invariant total boundary defining function `v` can be chosen so that the conformally related metric `g_C = v²g_B` is a complete QFC metric. The local QFC sheaf machinery and truncated product model of KR apply, including the analogous construction on every fiber used below.
2. **Uniform homotopy.** On sufficiently small saturated neighborhoods of each cluster stratum, and on the corresponding neighborhoods in its fibers, the cluster torus isotopies used below act with uniformly bounded pullback operators and bounded infinitesimal generators in the relevant QFC graph complex. They preserve any defining-function weight used in the calculation up to a bounded ratio. They are compatible with restriction and with the finite deck action. The compatible sheaf localization and relative long exact sequence are available for these complexes.
3. **Fiber and character.** The fiber over the equal-cluster stratum has the usual finite-quotient description from two centered charge-`m` factors and one relative phase circle. Under that description the global `p` summand selects the same primitive character of `μ_m` in the two strongly centered factors. The base of this stratum is `B = RP²`.

**Proposed conditional conclusion.** Under these hypotheses,

\[
\mathcal H^{h}_{(2)}(X_k)_p=0.
\]

Hypothesis 2 is intentionally stronger and more precise than the mere existence of a topological torus action. Establishing it on the saturated KR local models, uniformly through their corners, is a remaining application step. The note does not assert that a complete proof of it is already supplied by FKS Part I.

If the actual metric is only uniformly equivalent to `g_B`, vanishing transfers through reduced `L²` cohomology. This uses equivalence of the Hilbert norms and closures of exact forms, with the same deck representation; it does not identify harmonic representatives for the two metrics.

## Character contraction

To make the sheaf projection literal, use the finite pushforward to the quotient of the stratified compactification by the deck group, then take its `p` direct summand. Equivalently, work on deck-invariant inverse images of open sets in that quotient. Over the interior this is the usual rank-one character local system. Averaging over the finite group makes projection exact over `C`. One should not apply a global character projector to an arbitrary open set that is not deck-invariant.

For a proper cluster partition `λ = (k₁,…,kₙ)`, let

\[
d_\lambda=\gcd(k_1,\ldots,k_n),\qquad
G_\lambda=\ker\left(\mathbb T^n\longrightarrow\mathbb T,
(z_j)\longmapsto\prod_jz_j^{k_j}\right).
\]

The group of components of `G_λ` is `μ_{d_λ}`. If `A` is the deck generator for a primitive `k`th root `ζ`, then `A^{d_λ}` belongs to the identity component.

Suppose `F_t` is a torus isotopy from the identity to `A^{d_λ}`, with generator `V_t`. Under the uniformity assumption, the operator

\[
K\omega=\int_0^1 F_t^*(\iota_{V_t}\omega)\,dt
\]

is bounded from the relevant weighted `L²` space of degree `j` to that of degree `j−1`. Cartan’s formula gives, first on smooth graph-domain forms and then by closure,

\[
dK+Kd=(A^{d_\lambda})^*-1.
\]

Projecting to the `p` summand gives

\[
dK+Kd=(\zeta^{p d_\lambda}-1)\operatorname{Id}.
\]

Thus the local projected complex is contractible whenever

\[
k\nmid p d_\lambda.
\]

This is the precise condition implicit in FKS’s coprime argument. It also contracts ordinary de Rham complexes, where the norm bounds are unnecessary.

If the vector fields are bounded for `g_B`, then their pointwise QFC norms satisfy

\[
|V_t|_{g_C}=v|V_t|_{g_B}.
\]

This supplies the contraction bound when `v` is bounded and the isotopy has uniformly controlled pullback and weight ratios. It does not by itself supply the latter uniformity conditions. Averaging defining functions over a compact phase torus is a possible local construction, but its compatibility on all required charts must be established.

There is also an important localization distinction. A partition of unity whose derivatives are bounded for `g_B` need not have bounded derivatives for `g_C`, since `|dχ|_{g_C}=v^{-1}|dχ|_{g_B}`. The argument here uses the KR stratified-space sheaf localization with compatible cutoffs, not the original FKS partition of unity without modification.

## The sole surviving stratum

For `k = 2m`, `p = 2r`, and `gcd(m,r) = 1`, the resonance condition is

\[
2m\mid2r d_\lambda
\quad\Longleftrightarrow\quad m\mid d_\lambda.
\]

Consequently every cluster size is a positive multiple of `m`. A proper partition of `2m` has at least two parts, so the only possibility is

\[
\lambda=(m,m).
\]

Every proper refinement of this partition is nonresonant. The corresponding surviving stratum is closed among the strata on which the character complex can have cohomology. Its base is

\[
B=S^2/(x\sim-x)=\mathbb {RP}^2.
\]

The fiber dimension is

\[
f=\dim X_k-\dim B-1
=4k-7=2h-3=2s+1.
\]

In particular, it is odd. For `(k,p)=(4,2)`, the numerical values are `h=6`, `s=4`, and `f=9`.

## Fiber comparison

Let `Z` be the surviving fiber. Locally in the ordered two-cluster base, a finite cover has the form

\[
X_m\times X_m\times S^1.
\]

One way to see the character selection is to write the centered charge-`m` space as a quotient of `X_m × S¹_t` by

\[
(u,t)\sim(a u,t+2\pi/m),
\]

where `a` is a generator of the charge-`m` deck group. Choose the sheet `t₁+t₂=0` of the total-phase condition and write `t₁=θ`, `t₂=−θ`. Its residual identification is

\[
(u_1,u_2,\theta)
\sim(a u_1,a^{-1}u_2,\theta+2\pi/m).
\]

The global charge-`2m` deck generator can be represented on this sheet by

\[
\delta(u_1,u_2,\theta)
=(u_1,a^{-1}u_2,\theta+\pi/m).
\]

Circle translation acts trivially on circle cohomology. Residual invariance therefore requires equal characters on the two `X_m` factors, while the global `p=2r` eigenvalue requires that character to be `a ↦ exp(−2πir/m)` with this convention. Reversing the generator convention changes both signs and leaves primitivity unchanged.

The Segal–Selby coprime cohomology calculation gives one dimension in degree `2m−2` in each selected factor and no other degree. Hence

\[
H^j(Z)_p\cong
\begin{cases}
\mathbb C,&j=s,s+1,\\
0,&\text{otherwise},
\end{cases}
\qquad s=4m-4.
\]

Künneth and the middle-degree compact-support comparison on each selected factor also give an isomorphism

\[
H_c^j(Z)_p\longrightarrow H^j(Z)_p
\]

in every degree. Taking the finite quotient preserves these statements over `C` by averaging.

All strata at infinity of `Z` are proper refinements of `(m,m)`. The uniform homotopy contracts their selected QFC complexes. Using the relative long exact sequence in the QFC sheaf model, this implies that

\[
H_c^j(Z)_p\longrightarrow
\operatorname{WH}^j_{\mathrm{QFC}}(Z,0)_p
\]

is surjective. The argument uses local acyclicity and the relative sequence, rather than an uncontrolled global primitive patched with the FKS cutoffs.

The following elementary comparison observation is sufficient. If

\[
A\overset{u}{\longrightarrow}B
\overset{v}{\longrightarrow}C
\]

has `u` surjective and `vu` an isomorphism, then both maps are isomorphisms: if `v(b)=0`, choose `a` with `u(a)=b`; then `vu(a)=0` implies `a=0` and `b=0`. Apply this with compact-support, QFC, and ordinary cohomology. We obtain

\[
\operatorname{WH}^j_{\mathrm{QFC}}(Z,0)_p
\overset{\cong}{\longrightarrow}H^j(Z)_p.
\]

In particular, the degree needed for the local cone theorem is injective:

\[
\operatorname{WH}^{s+1}_{\mathrm{QFC}}(Z,0)_p
\hookrightarrow H^{s+1}(Z)_p.
\]

This is the comparison property asserted to fail for `N₃` in KR Lemma 6.6; that assertion is now subject to the weight recalculation linked above. The property needed here is obtained after the character projection, for a different fiber.

## Local QFC calculation

The KR local neighborhood is a truncated product, with metric uniformly equivalent to

\[
\frac{dv^2}{v^2}+v^2g_Z+g_B
\quad\text{on}\quad
\{(v,z):0<v<\delta w(z)\}\times B_0,
\]

where `B₀` is a contractible open subset of the stratum and `w` is the total defining function on `Z`. Treating this domain as a full warped product would be incorrect; KR’s Theorem `wl2.26` is specifically designed for this domain.

All radial operators in the proof commute with the finite deck projection after invariant defining functions and local metrics are chosen. Its exceptional-degree comparison is exactly the injection just proved. Since

\[
f/2=s+\tfrac12,
\]

there is no integer indicial threshold at weight zero. The theorem’s proof, applied to the selected summand, yields local cohomology

\[
\mathscr H^j_{\mathrm{QFC},p}\cong
\begin{cases}
H^j(Z)_p,&j<f/2,\\
0,&j>f/2.
\end{cases}
\]

Only degree `s` survives. Write `L` for this rank-one local system on `B`. At every other stratum the projected complex is contractible. Thus the restriction of the QFC complex to the ideal boundary has just one nonzero cohomology sheaf, namely `L` in degree `s`, supported on `B`.

This is a direct characterwise local calculation. It is not an application of KR Corollary `l2qfc.1` to the entire compactification: the latter’s global odd-fiber hypothesis is not available before projection.

## The exchange local system

The sign of `L` can be determined without choosing a lift of cluster exchange. Segal–Selby’s formula for `gcd(k,p)=2` gives

\[
H^j(X_k)_p\cong
\begin{cases}\mathbb C,&j=h-2=s,\\0,&\text{otherwise},\end{cases}
\]

and Poincaré duality gives compact-support cohomology only in degree `h+2=s+4`. Therefore the ordinary relative sequence identifies

\[
H^s(X_k)_p\overset{\cong}{\longrightarrow}H^s(\text{end})_p.
\]

The ordinary character complex on the end is supported on `B`; its first nonzero fiber degree is `s`, of rank one. The bottom total degree of its Leray spectral sequence is consequently

\[
H^s(\text{end})_p\cong H^0(B;L).
\]

No differential can remove that bottom-degree term, since every possible target has fiber degree below `s`. It follows that

\[
H^0(\mathbb {RP}^2;L)\cong\mathbb C.
\]

A rank-one complex local system on the connected base with a nonzero global flat section is trivial. Hence `L` is the trivial local system. This avoids relying on a potentially ambiguous extra deck transformation in an exchange lift.

## Global vanishing

The projected QFC boundary complex has only `L` in degree `s`, so its degree-`h=s+2` hypercohomology is

\[
H^{h-s}(B;L)=H^2(\mathbb {RP}^2;\mathbb C)=0.
\]

The relative long exact sequence contains

\[
H_c^h(X_k)_p\longrightarrow
\operatorname{WH}^h_{\mathrm{QFC}}(X_k,0)_p
\longrightarrow H^2(B;L).
\]

The left term vanishes by the same Segal–Selby calculation and the right term vanishes by the exchange argument. Therefore

\[
\operatorname{WH}^h_{\mathrm{QFC}}(X_k,0)_p=0.
\]

No closed-range theorem is needed at this final step. Vanishing of unreduced cohomology says that every closed QFC `L²` form in degree `h` has an `L²` graph-domain primitive. A harmonic form is orthogonal to all such exact forms on the complete QFC manifold, so its norm is zero. One can equivalently pass to reduced cohomology, which is also zero.

Finally, middle-degree Hodge theory is conformally invariant here. For a `2h`-dimensional manifold and `g_C=v²g_B`,

\[
*_{g_C}|_{\Lambda^h}=*_{g_B}|_{\Lambda^h},\qquad
\|\omega\|_{L^2(g_C)}=\|\omega\|_{L^2(g_B)}
\quad(\deg\omega=h).
\]

Thus `dω=0` and `d(*ω)=0`, and the `L²` condition, agree for the two metrics in degree `h`. The QFC vanishing proves the stated conditional QFB vanishing.

## Remaining application

The proposed argument is substantially more specific than a request for a general theorem identifying all monopole `L²` cohomology. Its unfinished step is to establish the geometric and uniform local hypotheses for the actual metric, and to implement the projected local sheaf construction without losing control at corners.

In particular, the following cannot be inferred merely from the supplied papers’ abstracts or from the existence of a finite cover.

* The full metric compactification required in Hypothesis 1 remains the announced FKS input.
* Coarse cluster phase isotopies must act on the entire saturated truncated-product neighborhoods, including the regions where the fiber itself goes to infinity, with the graph-norm bounds in Hypothesis 2.
* Compatible sheaf partitions and the relative sequence must be used for the QFC complex; the QFB cutoff estimate alone is insufficient.
* The local product, finite quotient, and phase selection in Hypothesis 3 must be matched to the actual boundary fibration, not only to its formal ordered-cluster model.

For `gcd(k,p)>2`, more than one resonant partition generally survives. Their incidence and local cohomology require further analysis. For `p=0`, every partition survives, and the KR obstruction is still present. Accordingly, even a completed application of this gcd-two argument would leave part of the original all-character proposition unresolved.
