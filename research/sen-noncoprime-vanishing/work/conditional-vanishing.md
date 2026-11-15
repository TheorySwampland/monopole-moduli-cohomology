# Conditional vanishing in every noncoprime character

Eighth-batch continuation: the proposed [global comparison](global-comparison.md) now supplies the geometric premise. The primary assembled argument in [output/proof.md](../output/proof.md) uses [actual energy decay](actual-decay.md) and therefore does not depend on this note's terminal mixed-parametrix extension. This note retains that separate operator-calculus route and its new-proof qualifications.

## Status and statement

This note assembles the weighted induction and the new terminal-face operator construction into a proposed conditional argument for every noncoprime character. It checks the five assumptions of the general KR QFB parametrix theorem, including the half-weight edge mapping property. It does not invoke the stronger sufficient link condition of KR Theorem 17.5 at a face where that condition fails.

**Proposed conditional conclusion.** Assume the full FKS compactification, its metric and phase-normal structure, and the compatible exact QFB representatives specified below. Then, for every `k≥2` and every `p` with `gcd(k,p)>1`,

\[
\mathcal H^{2k-2}_{(2)}(X_k)_p=0.
\]

The terminal noncompact-fiber construction in [mixed-parametrix.md](mixed-parametrix.md), the corrected weighted calculation, and this assembly are new research arguments awaiting independent review. The actual global geometric comparison has not been completed. Accordingly, this is not an unconditional resolution of the proposition in the input.

The parallel elementary estimates in [channel-decay.md](channel-decay.md) are useful but are not needed to assume the missing lower-channel Hardy inequality here. This proof uses the operator calculus and the terminal extension instead.

## Source and geometric hypothesis

The general source is [KR, *Quasi-fibered boundary pseudodifferential operators*, arXiv:2103.16650v3](https://arxiv.org/html/2103.16650v3). Its author-source labels used here are:

| Requirement | Source label |
| --- | --- |
| Exact product-type metric | `do.1` |
| Product-type Dirac model | `su.2` |
| Vertical kernel and internal weight | `su.7`, `su.7b` |
| Suspended normal inverse | `do.46b`–`do.46dd` |
| Indicial strip and edge inverse | `do.26`, `do.26a` |
| General parametrix and decay | `do.28`, `do.48` |
| Wedge normal condition and edge inverse | `e.3`, `e.7`, `e.11` |

The compact-fiber terminal comparison comes from [KR, arXiv:2009.10108v3](https://arxiv.org/pdf/2009.10108v3), labels `dt.10`, `dt.31`, `le.4`–`le.7`, and `le.46b`. The extension to a primitive fully elliptic noncompact fiber is the construction in mixed-parametrix.md, not a result already stated in those references.

For each fixed charge, assume the full FKS manifold with fibered corners, its covering and cluster fibrations, the product descriptions of the vertical metrics, and uniform phase-normal bounds. The metric may be replaced within its uniform equivalence class by compatible exact QFB metrics satisfying

\[
g_B-\left(\frac{dv^2}{v^4}
+\frac{\phi_i^*g_{S_i}}{v^2}+\kappa_i\right)
\in x_i^2 C^\infty(M;S^2({}^{\mathrm{QFB}}T^*M)).
\tag{1}
\]

The corresponding Hodge operator differs from its product-normal operator by `xᵢ² Diff¹_QFB`, as required by `su.2`. The finite cover defining the deck character is assumed to extend as the FKS covering of manifolds with corners. Thus the selected operator can be realized as an ordinary Hodge–de Rham operator twisted by a smooth unitary flat line on the quotient compactification. A nonlocal character projector is not substituted into a theorem about differential operators.

Angular metrics and their link metrics can be scaled within this fixed uniform class. At a fixed charge there are finitely many relevant types, so no estimate uniform as `k→∞` is required by the quantified conclusion.

## The induction package

Write

\[
k=qd,\qquad p=rd,\qquad \gcd(q,r)=1.
\]

The nonresonant normal models are contracted by the bounded relative-phase homotopies. Their normal operators are fully elliptic and invertible. The only possible nonzero vertical harmonic bundle occurs at the primitive-cluster face `(q,…,q)`.

At a coarser resonant partition `q(m₁,…,mₙ)`, at least one `mᵢ>1`. Its lower-charge noncoprime factor has zero harmonic kernel by induction. Compact phase averaging, product Hodge theory, and the finite phase quotient then make the whole coarse vertical kernel zero.

The operator induction includes products with external phase tori. For

\[
\prod_iX_{qm_i}\times T^c,
\qquad t=\sum_i(m_i-1),
\]

the effective active base is

\[
S^{3t-1}/\prod_iS_{m_i}.
\]

For `t=0`, all internal factors are primitive and fully elliptic in their selected character. For `t=1`, the active base has dimension two and is handled by the new terminal construction. For `t≥2`, its dimension is at least five, and the general QFB strip can be chosen with the margin needed by the low-energy induction.

External torus Fourier modes with nonzero frequency have a positive mass and use a fully elliptic inverse. The zero mode belongs to the same product class. In a product containing a noncoprime factor, the entire `L²` kernel is zero after the factor’s vanishing has been proved. These observations close the class of vertical families under the normal, low-energy, and suspension operations used below.

## Vertical kernels: Assumption 9.3

The bounded primitive phase homotopy gives the normal coercive estimate

\[
\|u\|\le\sqrt2\|K\|\,\|D_vu\|
\]

at every proper primitive normal face. The QFB fully elliptic theorem then gives a generalized inverse in the small calculus and a finite-rank primitive kernel projection rapid at all internal faces, with the same property for base derivatives. Products and finite quotients preserve these properties.

The primitive kernel is the tensor product of the coprime internal lines and compact torus harmonic forms. Its rank is constant, and its flat coefficient representation is the relative phase exterior algebra, with the even internal degree shift. The same is true for product families, with the corresponding block-permutation representation.

For a nonmaximal face, `su.7b` asks for more than finite rank. In physical fiber norms it requires

\[
\ker D_{v,i}
\subset\left(\prod_{H_j>H_i}x_j^{1/2}\right)
L^2_{\mathrm{QFB}},
\tag{2}
\]

with conormal control; the source gives the equivalent density-conjugated exponent `(dim S_j+1−dim S_i)/2`. The primitive projection is rapid and therefore satisfies every finite power in (2). Coarser resonant kernels are zero, so the requirement is vacuous there. Nonresonant fibers are invertible and also have zero kernel.

This verifies the actual internal weight in Assumption 9.3 without using the overly strong two-dimensional-link vanishing rule of Theorem 17.5.

## Wedge self-adjointness and the edge half weights

At the active face, the base is a finite spherical quotient with coefficient bundle given by the primitive harmonic line and the phase exterior algebra. Every normal link has the form

\[
S^f/H,
\qquad f=3e-1\ge2,
\]

with a finite unitary coefficient representation. Its finite-quotient middle extension has harmonic cohomology only in degree zero or degree `f`.

The link-tip indicial family in `e.3g` therefore has cohomological roots

\[
-\frac{f-1}{2},\qquad\frac{f+1}{2}.
\tag{3}
\]

For the smallest link `f=2`, these are `−1/2` and `3/2`, outside the interval `[0,1]` required by `e.3a`. Equivalently, the unshifted tangential harmonic eigenvalues are `±1`, outside `[-1/2,1/2]`. The middle link group `H¹(RP²;E)` vanishes, but the endpoint groups need not vanish and have not been discarded.

For `f≥5`, the same roots are farther from `[0,1]`. Shrinking the positive-spectrum link metrics moves every noncohomological root away from that interval. Induction over link depth now verifies `e.3`; Corollary `e.11` supplies the unique self-adjoint wedge extension, and `e.7` supplies its edge inverse with a positive side-weight margin.

Here is the explicit passage to the half weights in `do.26a`. Let

\[
A_\zeta=cI(D_b,\zeta)
=cD_S-(\zeta+1/2),
\]

and let `ρ` be the product of the base boundary defining functions. Whenever `Aζ` has no eigenvalue zero, apply `e.7` with its weight parameter `a=0` to

\[
\rho^{1/2}A_\zeta\rho^{1/2}.
\]

Its generalized inverse is an edge operator `Gζ,0∈Ψ⁻¹,τ_e,cn` with `τ>0`. Its kernel and cokernel vanish: multiplying a putative weighted kernel element by `ρ^{1/2}` produces an `L²_b` eigenfunction of `Aζ` or its adjoint. Thus

\[
A_\zeta^{-1}
=\rho^{1/2}G_{\zeta,0}\rho^{1/2}
\in\rho^{1/2}\Psi^{-1,\tau}_{e,\mathrm{cn}}\rho^{1/2},
\tag{4}
\]

and it maps

\[
\rho^{-1/2}L^2_b\longrightarrow\rho^{1/2}L^2_b.
\]

The edge indices in `e.7` are independent of the spectral parameter. After taking a slightly smaller strip than the root-free one, a fixed positive `τ` works throughout it. This is the mapping statement needed by the general theorem; ordinary coefficient-cohomology vanishing alone would not prove it.

## The active indicial strip for at least three primitive groups

Let `b=3d−4` for a single sector, or `b=3t−1` for the product family. For at least three primitive groups in the relevant internal problem, `b≥5`. Since the angular coefficient cohomology is supported only in degrees zero and `b`, `do.27e` gives the only cohomological roots

\[
\lambda_-=-\frac{b+1}{2},
\qquad
\lambda_+=\frac{b-1}{2}.
\tag{5}
\]

Take the QFB weight `δ=−1/2`. Assumption `do.26` evaluates the indicial family at `ζ=−1+λ`. Choose

\[
1<\mu_R<\frac{b-1}{2},
\qquad\mu_L=\mu_R+1.
\tag{6}
\]

Then the strip `−μ_R<Re λ<μ_L` contains neither root in (5) after the shift. Positive angular eigenvalues can be made sufficiently large that their roots also avoid a slightly larger closed strip. Equation (4) supplies the required edge inverse on the half-weight spaces, and the preceding section supplies essential self-adjointness.

Thus all parts of Assumption 9.14 are checked, not just its scalar spectral interval. The choice `μ_R>1` is also the quantitative margin needed to continue the low-energy and suspension induction.

At a face with zero vertical kernel, the indicial family acts on the zero bundle, so this requirement is vacuous and arbitrarily large formal margins may be chosen there.

## The terminal two-primitive case

For two primitive groups, `b=2`, and the roots are

\[
\lambda_-=-3/2,\qquad\lambda_+=1/2.
\tag{7}
\]

The QFB `δ=−1/2` strip is centered at `−1`, and cannot have the required left width greater than `1/2`. This failure is real and is not corrected by scaling positive eigenvalues.

To obtain the initial harmonic gain, instead use the general theorem at `δ=0`. Its strip is centered at `−1/2`; the roots (7) have distance one. Choose

\[
1/2<\mu_L=\mu_R<1.
\]

The primitive projection is rapid, all other faces are nonresonant and fully elliptic, and the suspended inverse is the stabilized primitive inverse constructed in mixed-parametrix.md. The base is closed, so the base edge weight `ρ` equals one. These observations check the five assumptions at this weight. Corollary `do.48` gives a positive gain `γ<μ_L−1/2` for the original `L²` kernel.

The weighted middle group is zero by weighted-induction.md. The final harmonic-to-primitive argument below therefore proves terminal noncoprime vanishing. Off-middle vanishing supplies the zero kernel in every degree for the lower-charge factor.

The inverse subsequently required by the low-energy construction is supplied by the **new terminal parametrix**, using the compact-fiber half-density convention rather than the failed QFB strip. In the compact source, `dt.31` uses a strip centered at `δ−1`; its low-energy step `le.5`–`le.6` takes `δ=+1/2` and inverts

\[
D_{\mathrm{fc}}=x^{-1/2}D_\phi x^{-1/2}.
\tag{8}
\]

That strip is centered at `−1/2`. The gap `(-1−\epsilon,\epsilon)` is available for any sufficiently small `0<ε<1/2`, and the terminal extension preserves this precise construction. It does not claim that `do.26` holds at QFB weight `−1/2` in the terminal case.

After terminal vanishing, the actual kernel is zero. The extra kernel-decay assumption of the compact low-energy theorem is then vacuous, so one may choose `ε₁>1+ε`. The low-energy side margin in `le.46b` is

\[
\nu=\min\{\epsilon,\epsilon_1-1\}=\epsilon>0.
\tag{9}
\]

This is the base case needed for the suspended normal inverses at higher depth.

## Suspended inverse: Assumption 9.11

At a primitive active face, let `A` be the fully elliptic vertical operator and let `P` be its rapid kernel projection. The normal inverse has the exact split

\[
\widehat N(D)(\xi)^{-1}
=(A+i c(\xi))(A^2+|\xi|^2)^{-1}(1-P)
+\frac{i c(\xi)}{|\xi|^2}P.
\tag{10}
\]

The stabilized suspended inverse and the rapid ideal construction in mixed-parametrix.md put this expression in the required calculus, uniformly through every finer internal face. At those finer faces the projection has zero normal and the complementary normal is invertible.

At a coarse resonant face, the vertical operator is a product family of smaller internal complexity. Its kernel is zero, but its continuous spectrum at zero is not ignored. The low-energy construction and inverse Fourier transform from the earlier induction step provide its suspended inverse. Complexity one is supplied by (8)–(9); complexity at least two uses (6), with `μ_R>1`, and the ordinary KR low-energy and suspended recursion. Primitive spectators are fully elliptic, and external compact phase tori split into the zero mode and uniformly massive nonzero modes. Thus the product class is preserved.

The resulting inverse must satisfy the actual normal-face conditions of `do.46`, namely

\[
G_{\mathrm{ff}_i}\in
\Psi^{-1,\mathcal E/\mathfrak e}_{\mathrm{ff}_i},
\]

with the specified orders

\[
\mathcal E|_{H_{ii}}=b_i+\mathbb N_0,
\qquad
\mathcal E|_{H_{jj}}=b_j+\mathbb N_0,
\qquad
\mathcal E|_{\mathrm{ff}_j}=\mathbb N_0,
\]

and positive weak remainder weights, strictly exceeding `b_j` on the relevant finer diagonal faces. The coefficient of order `b_j` factors through the corresponding harmonic projection on both sides. At the face being inverted, it is `i c(ξ)P_i` on the unit normal sphere.

These properties hold in (10) by the Euclidean kernel term and the fully elliptic complementary inverse. For coarse zero-kernel families, the inductive low-energy inverses have the same index bounds; the terminal construction retains the compact-fiber outer bounds and makes all added internal indices infinite. The positive margin (9), or the larger margin from (6), survives suspension. Thus this step supplies the full `do.46` hypothesis, rather than replacing it by an operator-norm spectral gap.

The recursion is noncircular: first prove terminal harmonic vanishing using `δ=0`, then obtain its zero-kernel low-energy inverse; use those inverses in the next product complexity; prove the next harmonic vanishing; and continue. Each vertical refinement reduces complexity. No higher-charge vanishing is used to construct its own first normal inverse.

## Residual orders and compactness

The two geometric assumptions (1) and `su.2`, the vertical condition (2), the edge mapping (4) with the strip (6), and the suspended inverse (10) are the five inputs of the general QFB theorem. Its residual gains produce finite-dimensional kernels and positive conormal weight gain.

There is a source-index discrepancy worth making explicit. At `ip.1a`, the source prints the dimension-free equality `r(Hᵢⱼ)=μ_L+μ_R` together with the inequality `r(Hᵢⱼ)>b_j+2`. In the later proof of `id.1`, it instead records the mixed order `b_j+1+\widetilde μ_L+μ_R`. This assembly uses the latter, density-aware order. Interpreting the former equality as missing `b_j+1` is **our proposed correction of that displayed source formula**, not a quoted erratum.

The relevant local blowup calculation is elementary. Before a mixed corner blowup, write the left and right defining functions as `x_L=rω` and `x_R=r(1−ω)`, with `0<ω<1`. A joint product weight pulls back as

\[
x_L^A x_R^B=r^{A+B}\omega^A(1-\omega)^B.
\]

Thus its order at the new mixed face is `A+B`. In the right-density normalization used in the construction, `A=μ_L+1/2` and `B=b_j+1/2+μ_R`, giving

\[
b_j+1+\mu_L+\mu_R>b_j+2,
\tag{11}
\]

consistent with the order stated in the source proof of `id.1`. The `b_j+1` is already included in those right-density exponents; no second Jacobian factor is added. This calculation applies to the joint product weight of the lifted residual. Separate side bounds on an already resolved space would not, by themselves, determine its mixed-face order. The assembly therefore uses the joint multiweight furnished in the source’s residual construction and in `id.1`, with the displayed normalization above. In the new terminal extension every mixed internal residual is rapid, so that case does not depend on a finite mixed-order correction. This source-notation interpretation remains an explicit item for independent review of the combined conditional proof.

The resulting residual has left order greater than one, right order greater than `b_i+1`, front order greater than one, and the mixed order (11). These are the positive margins used for the compact residual and the kernel-decay mapping. At an inactive face the corresponding kernel block is absent; its normal error is handled by the invertible family rather than by introducing a fictitious indicial obstruction.

For complexity at least two, the QFB theorem can be used at `δ=−1/2`. Since an ordinary `L²` harmonic form also belongs to `v^{-1/2}L²`, Corollary `do.48` gives

\[
\omega\in v^{\nu-1/2}L^2,
\qquad \nu<\mu_L-1/2.
\]

Choose `ν>1/2`; this is allowed by (6), and gives a positive exponent. At terminal complexity one, the `δ=0` argument already supplied a positive exponent. In either case there is `γ>0` with

\[
\mathcal H_{(2)}(X_k)_p\subset v^\gamma L^2.
\tag{12}
\]

## Weighted vanishing removes the harmonic form

The weighted product induction gives

\[
\operatorname{WH}^{2k-2}_{\mathrm{QFC}}(X_k,u)_p=0
\]

for every noncritical weight `u` in a noncoprime sector. Choose

\[
0<u<\min(\gamma,1/2),
\qquad u\notin\tfrac12\mathbb Z.
\]

For a harmonic middle-degree form `ω`, (12) places it in this weighted complex. In real dimension `4k−4`, middle-degree `L²` norms and the Hodge star are unchanged under `g_C=v²g_B`. Hence `ω` is also harmonic for the complete QFC metric.

Weighted vanishing gives an actual graph-domain primitive

\[
\omega=d\eta,
\qquad\eta\in v^uL^2(g_C).
\]

Because `u>0` and `v` can be normalized to be at most one, `η∈L²(g_C)`. Orthogonality of harmonic forms to the image of `d` gives `‖ω‖²=0`. Uniform metric equivalence then transfers reduced-cohomology vanishing to the monopole metric in the assumed geometric class.

This closes the proposed conditional induction in every noncoprime character. It also gives the zero lower-factor kernels needed at the next step; off-middle vanishing is the existing Hitchin input.

## What remains for the original proposition

The analytic assembly above depends on the new terminal noncompact-fiber parametrix and the corrected weighted induction, both of which require independent review. Their role is explicit and is not attributed to the published compact-fiber theorem.

The actual global geometric premise is still missing. The local gluing, derivative, recovery, and phase-normal calculations in this unit have not yet been assembled into the full compatible global QFB model or an equally strong bounded-complex transfer theorem. A conditional argument under that premise does not establish the proposition for the actual monopole metric.

This note therefore records a proposed all-character conditional proof and identifies the remaining geometric transfer, rather than marking the original task solved.
