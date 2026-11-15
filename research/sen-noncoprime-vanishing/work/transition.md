# The first two-scale transition

Status on 2026-11-15: this note proves abstract estimates and a compensated excision lemma, then applies them to the formal `2+2 → 2+1+1` model. It does not establish the required uniform phase action for the actual charge-four monopole metric. The main improvement over [the geometry note](geometry.md) is that separately bounded cutoff gradients in the conformal metric are unnecessary: the cutoff derivative can be paired with the contracting homotopy. The resulting compact-fibre cone uses relative cohomology, which agrees with absolute cohomology in the selected character.

The subsequent [minimum-separation construction](minimum-separation.md) derives a uniform physical-space inverse, an explicit small-defect gluing family, and controlled phase velocities. [coverage.md](coverage.md) separates its still-missing global reconstruction from the elementary adaptive cover. These advances do not yet identify a globally controlled phase action on the actual end.

## Scale and phase

Let `r` be the separation of the two charge-one constituents of one charge-two cluster, and let `R` be the distance to the remaining charge-two cluster. Consider

\[
r\ge r_0,\qquad R\ge 4r.
\]

The transition includes sequences with `r → ∞` and `r/R → 0`. The internal modulus of the remaining charge-two cluster is initially restricted to a fixed compact set. The case in which both charge-two clusters split requires a further chart and is not resolved by that restriction.

For cluster charges `(2,1,1)`, an explicit path in the total-phase kernel is

\[
F_t=(e^{i\pi t/2},e^{i\pi t/2},e^{-3i\pi t/2}),
\qquad 0\le t\le1.
\]

Indeed, twice the first angle plus the other two is zero, and the endpoint is `(i,i,i)`. It therefore represents the charge-four deck generator in this cluster model. Its action on character `p=2` is `−1`. Whenever this path acts on the relevant actual chart, Cartan's formula yields

\[
K=-\frac12\int_0^1F_t^*\iota_{X_t}\,dt,
\qquad dK+Kd=1.
\tag{1}
\]

The group calculation is exact. Realizing the action on a chart of the actual moduli space with uniform estimates is the unresolved geometric requirement.

## Uniform estimate in the formal model

A useful comparison metric has a phase-independent torus block

\[
g_0=\sum_{i,j}A_{ij}\,dx_i\!\cdot dx_j
+\sum_{i,j}(A^{-1})_{ij}\,\eta_i\eta_j
+g_{\mathrm{internal}},
\qquad
A=\operatorname{diag}(2,1,1)-L.
\]

Here `L` is a graph Laplacian with nonnegative interaction weights bounded by `c k_i k_j/d_ij`, and `η_i` are phase-invariant connection forms. Constants depend on normalization; only their bounds matter. Since the smallest separation is `r`,

\[
\|L\|\le C/r.
\]

Consequently, for a fixed sufficiently large `r₀`,

\[
\tfrac12 I\le A\le 2I
\]

uniformly in both scales. The displayed path is an isometry of this model. Its vertical generator has coefficient vector `a=(π/2,π/2,−3π/2)`, so

\[
|X|_{g_0}^2=a^{T}A^{-1}a\le2|a|^2=\frac{11\pi^2}{2}.
\tag{2}
\]

Removing translations and total phase only decreases the length of the induced vector. Thus the formal transition itself exhibits no growth of the phase generator as `r,R → ∞`.

Suppose a diffeomorphism from this model chart to the actual chart satisfies

\[
C_0^{-1}g_0\le\Psi^*g\le C_0g_0
\tag{3}
\]

with one constant `C₀` throughout the transition, and respects the deck endpoint. Conjugating `F_t` by `Ψ` gives uniformly bounded generators and uniformly bounded pullback operators on differential forms. This needs uniform equivalence of metrics, rather than a complete expansion or bounds on every metric derivative. If a conformal factor `v` is phase invariant and bounded above, the same conclusion holds for `g'=v²g`, with generator length bounded by `v|X|_g`.

Equations (2)–(3) identify a sufficient estimate. Equation (3) has not been proved here for the actual two-scale gluing map.

## What conformal rescaling cannot repair

Let `dim M=2h`, and let `F` be a diffeomorphism. Write `σ₁≥⋯≥σ₂ₕ>0` for the singular values of `dF` with respect to `g`. Change of variables gives

\[
\|F^*\|_{L^2\Omega^h(g)\to L^2\Omega^h(g)}
=\operatorname*{ess\,sup}_x
\frac{\sigma_1(x)\cdots\sigma_h(x)}
{\bigl(\sigma_1(x)\cdots\sigma_{2h}(x)\bigr)^{1/2}}.
\tag{4}
\]

The same equality is understood as infinity if the multiplier is unbounded. Under `g'=v²g`, every singular value acquires the same factor `v(Fx)/v(x)`, which cancels in (4). Equivalently, the middle-degree `L²` norm of every form is itself conformally invariant. Thus no scalar choice of `v` can correct unbounded middle-degree pullback distortion of a proposed phase isotopy.

There is also a completeness constraint on shrinking `v` to control a large generator. Suppose `γ(r)` is a `g`-unit-speed curve escaping every compact set, and

\[
|X(\gamma(r))|_g\ge L(r)>0,
\qquad
v|X|_g\le C.
\]

Then

\[
\operatorname{length}_{v^2g}(\gamma)
\le C\int^\infty\frac{dr}{L(r)}.
\tag{5}
\]

If this integral is finite, the rescaled metric is incomplete. For example, a lower bound `L(r)≥c r^(1+ε)` along such a curve cannot be repaired by a complete conformal rescaling which bounds that generator. Linear growth is compatible with the usual logarithmically complete scaling `v≈1/r`.

These are unconditional facts about metrics and diffeomorphisms. They show why a conformal factor cannot replace the missing bounded-distortion estimate.

## Compensated excision

Here is a useful abstract lemma. Let `W⊂M` carry a phase isotopy and normalized homotopy `K` as in (1). Assume the following on the degrees under consideration.

* The pullbacks are uniformly bounded on `L²(g')` and the homotopy operators `K_j:L²Ω^j→L²Ω^(j−1)` are bounded.
* A smooth function `0≤ρ≤1` is supported in `W`, equals one on the part to be removed, and has support separated from the finite boundary of `W`.
* The operators `dρ∧K_j` are bounded. The phase flow preserves the retained support region when this is needed below.

Extend `B=ρK` by zero to `M`. On smooth forms,

\[
dB+Bd=\rho+d\rho\wedge K,
\qquad
\Pi:=1-dB-Bd=(1-\rho)-d\rho\wedge K.
\tag{6}
\]

The right sides are bounded. Furthermore,

\[
dB\omega=\rho\omega-\rho Kd\omega+d\rho\wedge K\omega,
\]

so `B` preserves the maximal `L²` graph domain and is bounded in its graph norm. By closure, (6) holds on that domain, and `dΠ=Πd`. Thus `Π` is chain homotopic to the identity and localizes forms to the region where `ρ≠1` or `dρ≠0`.

If the flow preserves a compact fibre core `K₂` containing this region, `B` also preserves the subcomplex of forms supported in `K₂`. Inclusion of that support subcomplex and `Π` are then inverse up to the displayed chain homotopy. This is a genuine excision statement for the graph complex; separate boundedness of multiplication by `ρ` on that graph complex is not assumed.

The condition on `dρ∧K` is particularly natural under conformal change. For `g'=v²g`,

\[
|d\rho|_{g'}\,|X|_{g'}
=|d\rho|_g\,|X|_g.
\tag{7}
\]

With uniformly controlled pullback and phase-invariant `v`, the right side bounds the wedge-contraction composition in (6), up to the fixed pullback constant. Hence bounded original-metric gradients and bounded phase generators suffice, even when `|dρ|_(g')` diverges.

For example, in the transition model with `v≈1/R`, a cutoff at fixed internal size `r≈K` satisfies `|dρ|_(g')≈R/K`. Its contraction has an extra factor `v|X|≈1/R`. Their product remains bounded. This cancellation is lost if one insists on a separately bounded partition of unity before using the homotopy.

## The compact-fibre cone

Consider a local patch of the two-cluster base and the corresponding end. Assume a fibre radius `r(z)` is preserved by the phase isotopy on `W={r>K₁}`. Choose `ρ(r)` equal to zero below `K₁`, equal to one above `K₂`, and smooth in between. Assume the bounds in the excision lemma hold on the entire discarded region, including its multiscale portions.

The lemma reduces the end complex to forms supported in the fixed compact fibre core `K₂`. For sufficiently large `R`, such a core lies wholly within the fixed-ideal-data gluing region. The fixed-core metric comparison then reduces the calculation to

\[
\frac{dR^2}{R^2}+g_B+R^{-2}g_{K_2}.
\tag{8}
\]

The fibre complex in this model has **relative** boundary conditions: extension by zero from the core has no distributional boundary contribution precisely for the relative graph domain. Equivalently, one can use smooth representatives supported away from the core boundary and then take graph closure. It is not correct to substitute unrestricted absolute fibre forms without a comparison argument.

On a compact smooth core, the relative de Rham complex has closed range. The usual radial integration argument therefore gives local cusp cohomology

\[
H^j_{(2),\mathrm{loc}}
\cong
\begin{cases}
H^j(K_2,\partial K_2)_p,&j<f/2,\\
0,&j>f/2,
\end{cases}
\tag{9}
\]

where `f=dim K₂` is odd. There is no integer critical degree. One can see the cutoff directly: an `R`-independent vertical `j`-form has squared norm proportional to

\[
\int^{\infty}R^{2j-f}\,\frac{dR}{R},
\]

which converges exactly when `j<f/2`. Radial components are removed by the noncritical one-dimensional homotopy. A contractible base patch contributes degree zero only.

For the selected charge-four fibre, a finite cover is `X₂×X₂×S¹`. Its selected relative and absolute cohomology are both one-dimensional in degrees `4,5` and vanish otherwise. Take a stabilized core for which these groups and their comparison agree with `H_c(Z)_p→H(Z)_p`. The latter is an isomorphism by the lower-charge compact-support comparison. The long exact sequence of the core pair then gives

\[
H^*(\partial K_2)_p=0,
\qquad
H^*(K_2,\partial K_2)_p\cong H^*(K_2)_p.
\tag{10}
\]

Here the subscript includes the induced finite representation; all core choices and boundaries must be invariant. Since `f=9`, (9) retains exactly degree `4`. This is the same rank-one local contribution needed in [the gcd-two argument](gcd-two.md), obtained from a compact relative fibre rather than the noncompact-link comparison theorem.

This calculation is conditional on the geometric and support assumptions preceding (8). It clarifies what a successful transition estimate would accomplish. It does not supply the bounded phase isotopy on the actual discarded region.

## A quantified gluing target

Let `u₀(r,R,θ)` be approximate monopole data, `E=F(u₀)` its Bogomolny defect in a chosen gauge, and `Q_(r,R)` a right inverse for the linearized correction operator. In a contraction-mapping regime, differentiating the correction equation gives a bound of the form

\[
\|\partial_\theta a\|
\le2\|Q\|
\bigl(\|\partial_\theta E\|
+\|(\partial_\theta L)a\|
+\|\partial_\theta N(a)\|\bigr).
\tag{11}
\]

The spaces and normalization in (11) must be chosen to dominate the physical `L²` norm of the resulting tangent deformation. Orthogonal projection to a gauge slice does not increase that norm. The same estimate for every model-unit tangent direction, together with a uniformly approximately isometric initial tangent map, would imply (3) if its error is smaller than a fixed number below one.

A concrete sufficient new estimate is therefore a uniform bound on the product of inverse norm and differentiated defect throughout

\[
r\ge r_0,\quad R\ge4r,
\]

with constants independent of `r,R`. It need not give the full metric expansion. One must also prove that the gluing chart is injective on the required quotient and that the phase endpoint agrees with the deck map; a tangent estimate alone does not establish those facts.

The fixed-compact-data theorem in Kottke–Singer does not supply (11) uniformly in `r`. This is a real quantifier gap: a scalar error such as `r³/R` tends to zero as `R→∞` for every fixed `r`, yet diverges along `R=r²`, where `r/R→0`. More generally, estimates with uncontrolled constants depending on the core cannot be substituted into (3).

Even a bound of the schematic form `r^a(r/R)^N` for each fixed expansion order `N` does not control every hierarchical sequence when `a>0`: along `R=r log r`, it grows like `r^a/(log r)^N`. Thus a proof based on finite-order expansions must quantify how coefficients and the right inverse depend on the internal scale, or obtain an estimate depending directly on the smallest separation and relative scale.

## Continuation

The useful next step is to establish (3), or directly the weaker pullback and generator bounds used in (6), for the actual `(2,1,1)` chart with the remaining charge-two core compact. The model phase vector is already explicit and uniformly bounded. Compensated excision supplies the required localization once that estimate is available, and removes the separate conformal-cutoff obstacle.

The source scope remains as recorded in [geometry.md](geometry.md): [Kottke–Singer, arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1), Theorems 1.2–1.3 and §5.5, and [Bielawski, hep-th/0702190v2](https://arxiv.org/abs/hep-th/0702190v2), Theorem 12.1. No claim of a uniform two-scale estimate is attributed to either source.
