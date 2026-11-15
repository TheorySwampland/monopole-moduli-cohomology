# Normal calibration at charge four

Status on 2026-11-15: this note checks the normal coordinates, mass matching, and phase bundle at the first charge-four corners explicitly. It also proves the Jacobi-coordinate pentagon and the additive-height rule used in the proposed global model. The calculation removes a specific ambiguity in [global-model.md](global-model.md): ordinary face agreement does not calibrate the physical normal scales. It does not construct all higher-charge core fibrations or prove the full collar-lift statement CL. The gluing comparisons used for the actual metric retain the status stated in their source notes.

## Additive height

Write `H=h²` for a squared model height. Fix `κ>0` and give a unit-charge core the constant height `H₁=κ`. For a composite block `A`, with children `B`, prescribe on the corresponding model collar

\[
H_A=\sum_{B\subset A}H_B
+\sum_{B\subset A}K_B|C_B-C_A|^2.
\tag{1}
\]

There is no additional constant at an internal vertex. Weighted variance gives the exact identity

\[
H_A=\sum_{i\ \mathrm{leaf}}H_i
+\sum_{i\ \mathrm{leaf}}k_i|c_i-C_A|^2.
\tag{2}
\]

Thus the baseline for a charge-`k` all-unit configuration is `κk`, independent of the tree and of how many intermediate blocks have been retained.

Adding a new `+1` at every vertex would fail under coarsening. With unit leaves of height one, a flat four-leaf vertex gives constant five, while first forming `(12)` and then joining it to `3,4` gives constant six. Checking only binary parenthesizations would miss this error, since they all have the same number of vertices. If one instead insists on baseline one for every charge, the equivalent rule is `H_A=1+Σ_B(H_B−1)+variance`; the subtraction must be retained. The charge-additive convention (1) agrees directly with the ordered-product sum.

On a charge-two model collar choose `H₂=2κ+|U|²`. It can be extended positively over the compact core, invariant under phase, deck, and exchange actions. For higher models, (2) makes these prescribed heights agree on overlapping configuration collars whenever the latter use the common blowdown. The reciprocal `v_A=H_A^−1/2` is the total defining function; sums of child heights are exactly the reciprocal-square sums used by the interior-minimal ordered product.

## Four explicit Jacobi vectors

Let four unit charges have positions `c₁,…,c₄` with `Σc_i=0`. Put

\[
U=\frac{c_1-c_2}{\sqrt2},\qquad
V=\frac{c_3-c_4}{\sqrt2},\qquad
W=\frac{c_1+c_2-c_3-c_4}{2}.
\]

The inverse is

\[
c_1=W/2+U/\sqrt2,\quad c_2=W/2-U/\sqrt2,
\quad c_3=-W/2+V/\sqrt2,\quad c_4=-W/2-V/\sqrt2.
\tag{3}
\]

Consequently

\[
\sum_i|c_i|^2=|U|^2+|V|^2+|W|^2,
\qquad H_4=4\kappa+|U|^2+|V|^2+|W|^2.
\tag{4}
\]

For the `(2,1,1)` description, `C₁₂=W/2` is the charge-two center and `(V,W)` are coarse relative coordinates. Its weighted position norm is

\[
2|C_{12}|^2+|c_3|^2+|c_4|^2=|V|^2+|W|^2.
\]

Thus the coarse and fine descriptions have precisely the same height in (4), not merely comparable heights.

## The corner between two-one-one and four units

Set

\[
\xi=(2\kappa+|U|^2)^{-1/2},\qquad
w=(4\kappa+|U|^2)^{-1/2}
=\frac{\xi}{\sqrt{1+2\kappa\xi^2}},
\]

\[
\eta=\frac{\sqrt{4\kappa+|U|^2}}{\sqrt{H_4}},
\qquad v_4=H_4^{-1/2}=\eta w.
\tag{5}
\]

Here `ξ=0` is the inner unit-pair escape, and `η=0` is outer escape relative to the internal scale. On an angular patch write `U=s a`, `(V,W)=Rω`, where `a∈S²`, `ω∈S⁵`, and the three coarse centers are separated in the normalized shape `ω`. Then

\[
s=\xi^{-1}\sqrt{1-2\kappa\xi^2},\qquad
R=\xi^{-1}\sqrt{1+2\kappa\xi^2}\,
\eta^{-1}\sqrt{1-\eta^2}.
\tag{6}
\]

The compactified blowdown has the particularly simple form

\[
v_4U=\eta
\sqrt{\frac{1-2\kappa\xi^2}{1+2\kappa\xi^2}}\,a,
\qquad
(v_4V,v_4W)=\sqrt{1-\eta^2}\,\omega.
\tag{7}
\]

All coefficients are smooth at `ξ=η=0`. The constants only contribute smooth positive factors. These formulas give the actual position component of both parameter lifts: the fine lift uses (3), while the coarse lift uses `C₁₂,c₃,c₄` and the lower charge-two collar point `(ξ,a,relative phase)`.

The uniform differential bound can be checked without differentiating singular compactified coordinates blindly. Use `(v,ξ)`, with `v=v₄`, so

\[
R^2=v^{-2}-\xi^{-2}-2\kappa,
\qquad
ds=-\frac{d\xi}{\xi^2\sqrt{1-2\kappa\xi^2}},
\]

\[
dR=-\frac{1}{vR}\frac{dv}{v^2}
+\frac{v}{\xi(vR)}\frac{d\xi}{\xi^2}.
\tag{8}
\]

For `η≤σ<1/4` and small `ξ`, the triangular coefficient matrix in (8) and its inverse are uniformly bounded. Also `R²≈v^−2` and `s²≈ξ^−2`. Thus

\[
dU^2+dV^2+dW^2
\asymp
\frac{dv^2}{v^4}+\frac{g_{S^5}}{v^2}
+\frac{d\xi^2}{\xi^4}+\frac{g_{S^2}}{\xi^2}.
\tag{9}
\]

This is the required QFB-frame estimate, uniform as `η→0`, including arbitrarily large outer-to-inner ratios. Base collisions inside `S⁵` are treated by its ordinary many-body blow-up charts, rather than by keeping a singular spherical chart.

## The deeper two-pair corner

For the `(2,2)` description put

\[
H_{12}=2\kappa+|U|^2,\quad H_{34}=2\kappa+|V|^2,
\quad \xi_1=H_{12}^{-1/2},\quad \xi_2=H_{34}^{-1/2}.
\]

The internal ordered-product defining function and outer coordinate are

\[
w=(\xi_1^{-2}+\xi_2^{-2})^{-1/2},
\qquad x=v_4/w.
\]

In the ordered-product chart `ξ₁=tξ₂`, `0≤t≤1`, one has

\[
w=\frac{t\xi_2}{\sqrt{1+t^2}},
\qquad v_4=\frac{x t\xi_2}{\sqrt{1+t^2}}.
\tag{10}
\]

Writing the three Jacobi directions as `a,b,c∈S²`, the scaled vectors are

\[
\begin{aligned}
v_4U&=\frac{x}{\sqrt{1+t^2}}
\sqrt{1-2\kappa t^2\xi_2^2}\,a,\\
v_4V&=\frac{x t}{\sqrt{1+t^2}}
\sqrt{1-2\kappa\xi_2^2}\,b,\\
v_4W&=\sqrt{1-x^2}\,c.
\end{aligned}
\tag{11}
\]

They are smooth at the full corner `ξ₂=t=x=0`. The reciprocal-square product has supplied the missing relative internal scale `t`. In particular, the two routes that split `(12)` and `(34)` in opposite order give the same total function and the same physical blowdown. The other product chart interchanges the pairs. Its transition is the ordinary ordered-product transition, with uniform metric bounds from the product QFB theorem and the triangular calculation (8) at the outer node.

## Exact basicness on the faces

The fibration check is stronger than agreement of first normal jets. In (7), restriction to the all-unit face `ξ=0` gives

\[
(v_4U,v_4V,v_4W)=(\eta a,\sqrt{1-\eta^2}\,\omega).
\]

The fiber there consists of phase variables, and `η` is exactly a function of the resolved configuration base. On the `(2,1,1)` face `η=0`, the base is `ω`, while `ξ,a` and the internal relative phase belong to the charge-two fiber. Thus the outer collar direction is projectable on the fine face and the inner direction is vertical on the coarse face, as required.

For the deeper chart (11), restriction to `t=0` gives

\[
(v_4U,v_4V,v_4W)=(xa,0,\sqrt{1-x^2}\,c).
\]

This is exactly independent of `ξ₂`, the remaining charge-two core coordinate. Therefore `x` is basic for the intermediate `(1,1,2)` face. At `ξ₂=0`, both `t` and `x` are configuration-base ratios; at `x=0`, the two internal normal coordinates are vertical for the `(2,2)` projection. These are literal face restrictions, not asymptotic assertions.

One may take `w=ξ/√(1+2κξ²)` and `η` as the two good defining functions in (5), so `v₄=ηw` exactly. The induced `w` on the internal fiber is in the same fibered-corner class as `ξ` there. This does not assert that every smooth positive rescaling of a normal function is allowed on the full space. Nor does it require an inner collar flow to preserve the ambient total function `v₄`: varying the fiber height at fixed outer ratio changes `v₄`, while the required boundary projection remains unchanged. Confusing an ambient monomial blowdown with the boundary IBF projection would impose an incompatible extra condition.

## Reassociation and the pentagon

For three blocks of charges `a,b,c` and centers `X,Y,Z`, define normalized left Jacobi vectors

\[
u=\sqrt{\frac{ab}{a+b}}(X-Y),\qquad
v=\sqrt{\frac{(a+b)c}{a+b+c}}
\left(\frac{aX+bY}{a+b}-Z\right).
\]

The right-associated vectors are

\[
s=\sqrt{\frac{bc}{b+c}}(Y-Z),\qquad
t=\sqrt{\frac{a(b+c)}{a+b+c}}
\left(X-\frac{bY+cZ}{b+c}\right).
\]

Direct substitution gives

\[
\binom{s}{t}=
\begin{pmatrix}-\alpha&\beta\\\beta&\alpha\end{pmatrix}
\binom{u}{v},
\quad
\alpha=\sqrt{\frac{ac}{(a+b)(b+c)}},
\quad
\beta=\sqrt{\frac{b(a+b+c)}{(a+b)(b+c)}}.
\tag{12}
\]

Since `α²+β²=1`, this is orthogonal. At charge four the comparison between `((12)3)4` and `(12)(34)` uses `a=2,b=c=1`, hence `α=1/√3`, `β=√(2/3)` on the outer two Jacobi vectors.

For all five binary trees on four labels, let `B_T` be the matrix sending the common centered leaf positions to its normalized Jacobi vectors. Every transition is `O_(ST)=B_S B_T^t`. Since each `B_T` is an isometry on the same centered subspace, the five matrices around the associahedral pentagon telescope to the identity. The same holds for the heights by (2). Their many-body lifts are lifts of this one common linear configuration map, so their normal cocycle also agrees exactly wherever the charts overlap.

Incompatible strongly hierarchical trees need not share a boundary corner. The assertion is about transitions on their actual overlaps, not a fictitious five-fold deepest corner. No derivative estimate depends on ratios: the linear part is an isometry, and the radial changes are the smooth ordered-product transformations already checked.

## Mass assignment and compensation

Let `C=C₁₂`, `d₁₂=|c₁−c₂|`, and

\[
E(x)=-\frac1{2|x-c_3|}-\frac1{2|x-c_4|},
\qquad M_{12}=1+E(C).
\]

Direct fine gluing uses `m_i=1−Σ_(j≠i)(2d_ij)^−1`. Inner pair gluing at mass `M₁₂` uses `\widetilde m_i=M₁₂−(2d₁₂)^−1`. For `i=1,2`,

\[
\delta_i=m_i-\widetilde m_i=E(c_i)-E(C),
\qquad
\widetilde m_i+[E(x)-E(C)]
=m_i+[E(x)-E(c_i)].
\tag{13}
\]

The constant Higgs tails cancel exactly. With `r=d₁₂` and `R=min_j|C−c_j|`,

\[
|\delta_i|\le Cr/R^2,\qquad
|\delta_1+\delta_2|\le Cr^2/R^3,
\]

\[
|D\delta_i[V]|\le C\left(
\frac{|v_1-v_2|}{R^2}
+\frac{r}{R^3}\sum_{j=3,4}|v_C-v_j|\right).
\tag{14}
\]

Retaining the fine Dirac centers in the outer reference makes this cancellation reusable along any tree. Replacing them by point-coarse centers instead introduces the usual multipole remainder; for singletons `3,4` the first nonzero difference is `O(r²/R³)`.

There is a separate mass-scaling issue. Scaling a unit-mass core to mass `M` divides its physical internal lengths by `M`. To keep the common physical vector `U`, the coarse lift must first use the lower unit-mass model collar vector `MU`, and then apply physical mass scaling. Denote this collar dilation by `D_M`. Its defining-function transformation is

\[
\xi'=
\frac{\xi}{\sqrt{M^2+2\kappa\xi^2(1-M^2)}}.
\tag{15}
\]

For `M=M₁₂`, the function `M−1` is a smooth multiple of `v₄` on the separated angular chart. Thus (15) is smooth at both faces. Its physical displacement is `O(|M−1||U|)=O(r/R)`, and its differentiated effect has the bounds from (14). The dilation can be extended equivariantly over a compact lower core by a cut-off radial flow; near this corner its explicit formula is (15).

This dilation is part of the **actual parameter lift**, not a change of the model height rule. The latter remains (1). Confusing the two would spoil exact height associativity. One may define the mass-`M` gluing prescription by scaling the unit-mass prescription, making this compensation literal. The remaining difference between direct and iterated exact outputs is the controlled nonlinear gluing difference in [cluster-overlap.md](cluster-overlap.md), not an asserted equality of those outputs.

## Phase line and its finite quotient

Choose one reference oriented **physical pair line** `H_ij` for each `i<j` over the fine configuration space and set `H_ji=H_ij^−1`, with dualities fixed once. Here `H_ij` is the pullback of the complex tangent line `TS²`, with Chern number two, equivalently the square of the Chern-number-one Hopf line. This is the normalization in the FKS curvature formula `e22.7.10.18`. The earlier shorthand “Hopf line” in this construction means this physical even-Chern line. Reversing the pair direction identifies it with its dual and squares to the identity. Using a Chern-number-one Hopf line without its central finite quotient would not justify that strict permutation action: an antipodal lift can square to `−1`. See [face-diagram.md](face-diagram.md) for the all-flag action. For unit charges the fine phase lines are `L_i=⊗_(j≠i)H_ij`. For `A={1,2}`,

\[
L_1L_2=(H_{13}H_{23})(H_{14}H_{24})
\longrightarrow (H_{A3}H_{A4})^2=L_A^2.
\tag{16}
\]

The internal pair lines cancel. Also `L₃→H_(3A)^2H₃₄`, and similarly for `L₄`. The square in (16) must not be replaced by an arbitrary square root.

On a real phase-angle cover the explicit pair coordinates are

\[
\theta_1=\theta_A+\psi,\qquad
\theta_2=\theta_A-\psi.
\tag{17}
\]

The map of phase tori has kernel generated by `(θ_A,ψ)=(π,π)`. Retaining this finite quotient recovers the fine phase torus exactly and is the local form of the internal charge-two deck/phase identification. Weighted phase averages `Θ_A=K_A^−1Σ_(i∈A)k_iθ_i` associate exactly on the real cover; their inherited lattices, rather than separately chosen roots on circles, determine the quotient phase bundles.

At finite scale, for `D=C−c_j`, `a_i=c_i−C`, use the direction homotopy `D+t a_i`, `0≤t≤1`. It avoids zero when `r/R` is small. For the physical pair curvature `τ`, its transgression is

\[
\beta_{ij}(V)=\int_0^1
\tau_{D+t a_i}(a_i,D_VD+tD_Va_i)\,dt,
\qquad d\beta_{ij}=F_{ij}-F_{Aj}.
\]

Since `|τ_z(v,w)|≤C|v||w|/|z|²`,

\[
|\beta_{ij}(V)|\le
C\frac{r}{R^2}(|D_VD|+|D_Va_i|).
\tag{18}
\]

This is a uniform estimate in the physical/QFB frame. It proves bounded connection change, not equality of the connections at finite scale.

For each tree choose a single identification `I_T` with this common fine phase bundle, including its internal finite quotients. Define the transition by `I_S^−1I_T`. The phase pentagon then telescopes exactly. Independent parallel transport along each tree flip would generally have nonzero Hopf-curvature holonomy and would not prove the cocycle.

## Basicness by pruning a general tree

The preceding face calculation has a general inductive form. Assume each lower model height satisfies (1) on its sufficiently far configuration collars. Extend it arbitrarily and invariantly over its compact core. Restrict a finer splitting chart to that calibrated region. A core that stays in the compact region is not simultaneously assigned a finer chart, so the arbitrary extension cannot enter a refined overlap.

At a node `A` define

\[
b_A^2=\sum_B H_B,\qquad
q_A^2=\sum_B K_B|C_B-C_A|^2,\qquad
x_A=\frac{b_A}{\sqrt{b_A^2+q_A^2}},
\qquad \sigma_B=\frac{\sqrt{H_B}}{b_A}.
\tag{19}
\]

The ordered product makes the `σ_B` smooth on its resolved charts, with `Σσ_B²=1`. If `U_B=√K_B(C_B−C_A)/q_A` denotes the normalized outer Jacobi data, then

\[
\frac{\sqrt{K_B}(C_B-C_A)}{\sqrt{H_A}}
=\sqrt{1-x_A^2}\,U_B,
\qquad
\frac{\sqrt{H_B}}{\sqrt{H_A}}=x_A\sigma_B.
\tag{20}
\]

Apply (20) recursively. Every normalized position or height arising strictly inside a child subtree acquires the factor `x_A`. The remaining factors are normalized child weights and angular data, bounded in the resolved product. This remains true when a child itself escapes: one uses `x_Aσ_B`, not an undefined product of zero with an infinite unnormalized height.

**Calibration proposition.** On the boundary face corresponding to the resolved cluster cut at `A`, every defining function required to project to its base is exactly the pullback of the corresponding many-body base defining function. These descended functions agree on all flags.

**Proof.** Restrict (20) to `x_A=0`. All child-subtree coordinates disappear, while the outer normalized vectors become precisely `U_B`. A coarser normal coordinate that is required to project is a radial ratio in this surviving outer configuration. It therefore depends only on `U_B` and its many-body resolution coordinates, not on child core points, internal heights, or phases. This equality holds on the whole face patch as the remaining base normals vary, not only at the deepest corner.

If an outer ratio reaches a further base boundary, use its many-body blow-up chart. Its normalization divides common factors belonging to outer ancestors. It does not divide the factor `x_A` attached to the discarded fiber subtree: the partition order places that subtree strictly below the base cut. Hence the same restriction calculation holds at the deeper base corner. This is also visible in (11), where the intermediate restriction `t=0` remains independent of the surviving internal variable `ξ₂`.

For two successive cuts, restriction amounts to pruning the corresponding internal subtrees. Pruning in either order gives the same surviving weighted leaf centers and the same quadratic form, by (2) and the Jacobi variance identity. The common fine configuration blowdown therefore gives the same descended normal functions. Associativity of the ordered-product sum handles simultaneous child escapes. This proves the flag compatibility.

The proposition supplies the exact-basic input of [collar-realization.md](collar-realization.md). It requires equality on a neighborhood **inside the face**, which the calculation gives. It does not assert that an ambient extension of the boundary fibration preserves the physical total height off the face. Such an assertion is unnecessary for normalized compatible IBF collar fields and would conflict with `v=xw` when an internal height is varied.

Consequently one should construct the product collars using these already calibrated good defining functions, rather than first choosing arbitrary collars and making finite-order normal corrections afterward. A formal correction can be small in compactified coordinates and still move physical positions by an unbounded amount, as the example in [global-model.md](global-model.md) shows. Here no such correction is needed: the calibrated normal functions have exact compatible descents.

## The parameter lifts obtained here

On the `(2,1,1)` corner patch, the fine lift consists of the four positions (3), their direct masses, and the fine phase bundle. The coarse lift consists of `C₁₂,c₃,c₄`, the charge-two model collar point with the mass compensation (15), the lower comparison map followed by physical mass scaling, and the phase decomposition (16)–(17). The global resolved Dirac reference fixes their abelian identifications. Equations (7)–(9), (13)–(15), and (18) give the normal, differential, mass, and phase bounds required to use the direct-versus-iterated comparison.

Equations (10)–(12) verify the additional ordered-product and reassociation normal cocycles at charge four. The pruning proposition supplies the exact-basic, flag-compatible normal functions needed by the abstract relative collar construction, under the explicit lower-height induction. This establishes a reusable calibration mechanism; it does not by itself construct an unknown lower-charge compact core. Combining that induction with the collar realization and the actual global comparison remains the geometric assembly task. The calculation shows that additive constants, tree reassociation, and the finite phase-root ambiguity do not obstruct that assembly when treated as above.

The geometric inputs are the many-body blowdown and GM bundles in [FKS](../input/arxiv-1811.00601v2/source/mcasc.tex), the ordered-product total defining function in [Kottke–Rochon, arXiv:2206.07262v3](https://arxiv.org/abs/2206.07262v3), and the previously developed mass and derivative estimates. The explicit coordinates and compatibility calculations in this note are new derivations in the research record and await independent review.
