# Transfer from an abstract metric model

Status on 2026-11-15: the comparison statements below are proved directly at the level of reduced de Rham Hilbert complexes. They show that the actual monopole metric need not admit a smooth QFB compactification in order to inherit a vanishing theorem from a reference model. The remaining geometric task is a global, character-compatible controlled identification, or bounded chain maps with the stated one-sided homotopy. Local gluing charts alone do not supply it.

The full [entry](../ENTRY.md) and [status](../STATUS.md) were reread for this task. This note does not establish the global identification for monopoles.

## Smooth comparison theorem

Let \((M,h)\) and \((X,g)\) be complete smooth Riemannian manifolds of dimension \(n\). Let \(F:M\to X\) be a smooth diffeomorphism such that

\[
c|v|_h\le |DF(v)|_g\le C|v|_h
\qquad(0<c\le C<\infty)
\tag{1}
\]

everywhere. Suppose the unitary flat coefficient bundles are identified by a parallel unitary isomorphism \(E_M\simeq F^*E_X\). Then pullback induces an isomorphism

\[
F^*:\overline H^j_{(2)}(X,g;E_X)
\xrightarrow{\ \cong\ }
\overline H^j_{(2)}(M,h;E_M)
\tag{2}
\]

in every degree. No bound on curvature, higher derivatives of \(F\), or derivatives of the metric comparison is needed for this assertion. No extension of \(F\) to either compactification is required.

To prove boundedness, the singular values of \(DF\) lie in \([c,C]\). Pointwise pullback on \(j\)-forms has norm at most \(C^j\), and its Jacobian is at least \(c^n\). Change of variables gives

\[
\|F^*\omega\|_{L^2(h)}
\le C^j c^{-n/2}\|\omega\|_{L^2(g)}.
\tag{3}
\]

Applying the same argument to \(F^{-1}\) gives the inverse bound. The bounds also apply in degree \(j+1\). Pullback commutes with the flat exterior differential, hence preserves its maximal distributional graph domain. This follows locally from the smooth pullback identity and then by distributional localization. Thus it is an isomorphism of closed Hilbert complexes, not just of their spaces of smooth closed forms.

In particular, boundedness sends \(\overline{\operatorname{im}d}\) into \(\overline{\operatorname{im}d}\), and the bounded inverse gives equality. This proves (2), including when \(\operatorname{im}d\) is not closed.

## Character and harmonic form

Suppose a finite group \(G\) acts isometrically on both manifolds and \(F\) intertwines its prescribed actions. Then \(F^*\) commutes with every character projector. Equation (2) therefore holds sector by sector.

Equivalently, on the deck quotient use the flat line associated to the character. The necessary compatibility is that its holonomy representation on the model equal the actual holonomy composed with \(F_*\). An identification of the underlying untwisted manifolds does not by itself identify these flat lines.

For \(G=\mu_k\), equivariance up to an automorphism \(\zeta\mapsto\zeta^a\), \(\gcd(a,k)=1\), permutes the characters by multiplication by \(a\). It preserves the set of noncoprime characters, but an individual labeled-sector statement should retain the exact action fixed in the problem.

The complete \(L^2\) Hodge theorem identifies reduced cohomology with harmonic forms, so model vanishing implies actual vanishing. Pullback need not preserve coclosedness or send an actual harmonic representative to a harmonic representative of \(h\).

The vanishing implication can be seen directly. If \(\omega\) is an actual harmonic form and the model reduced group vanishes, choose graph-domain forms \(\eta_m\) with

\[
d\eta_m\longrightarrow F^*\omega
\quad\text{in }L^2(h).
\]

Bounded inverse pullback gives

\[
d(F^{-1})^*\eta_m\longrightarrow\omega
\quad\text{in }L^2(g).
\]

A harmonic form is orthogonal to this closed exact subspace, forcing \(\omega=0\). No transfer of asymptotic harmonic expansions or pointwise decay estimates is involved.

## The reference metric can be chosen freely within the comparison class

If a smooth QFB metric \(h\) is defined on an abstract model \(M\), a map satisfying (1) allows all weighted calculations and harmonic analysis to be performed on \(h\). The actual metric \(g\) need not be product-type, polyhomogeneous, or smoothly nondegenerate on a QFB tangent bundle at infinity.

Alternatively, if a reference metric \(h_X\) is defined directly on the same smooth manifold \(X\) and

\[
C_0^{-1}h_X\le g\le C_0h_X,
\]

the identity map gives (2). The reduced cohomology is independent of this bounded metric replacement. This is the precise sense of metric “quasi-isometry” used here: uniform comparison of quadratic forms on the same tangent bundle, or its pullback under a controlled diffeomorphism.

It is stronger than a coarse quasi-isometry with additive distance errors. Such a coarse map supplies neither a de Rham pullback nor an isomorphism of complexes. For example, all compact metric spaces are coarsely quasi-isometric to a point, but compact manifolds can have different \(L^2\), equivalently ordinary, cohomology. The coarse statement alone cannot imply (2).

## Weighted comparison

If positive functions \(v_M,v_X\) also satisfy

\[
a\le\frac{v_X\circ F}{v_M}\le b
\qquad(0<a\le b<\infty),
\tag{4}
\]

then for every fixed real weight \(u\), pullback is bounded with bounded inverse between the corresponding \(v^uL^2\) complexes. The same is true for their graph domains and for both unreduced and reduced weighted cohomology. Only boundedness of the ratio is used; derivatives of that ratio are unnecessary because the differential is transported by \(F\), not conjugated by a new multiplication map.

If the relevant cusp metrics are \(v_M^2h\) and \(v_X^2g\), (1) and (4) also give uniform comparison of those metrics under \(F\). Thus the common-conformal-factor weighted calculation transfers with the same weights.

For the final unweighted harmonic-vanishing implication, no actual defining function \(v_X\) is needed at all. One may complete the weighted-to-harmonic argument entirely on the abstract model, and then apply (2). This avoids demanding a boundary-defining function or smooth compactification on the actual monopole space.

## A proper local diffeomorphism is enough

Suppose a global smooth map \(F:M\to X\) is a proper local diffeomorphism, with \(M,X\) connected and of the same dimension. It is a finite covering onto \(X\): its image is open by local invertibility and closed by properness, and its discrete point fibers are compact, hence finite. The number of sheets is constant.

Any one of the following supplies one sheet:

* A point of \(X\) has exactly one preimage.
* The absolute topological degree is one, for connected oriented manifolds and a proper local diffeomorphism.
* The target \(X\) is simply connected.

Then \(F\) is a global diffeomorphism. If its local differential satisfies the uniform upper and lower bounds (1), the comparison theorem applies. In particular, a proper degree-one controlled local gluing map suffices; it need not extend smoothly to the model boundary.

For an end-only map, the same argument identifies the open ends if properness and one-sheetedness are supplied there. A compatible identification of the compact cores is still needed for a global complex isomorphism. Compact-core topology cannot be discarded from a middle-degree cohomology problem. Once a smooth core extension is a diffeomorphism, its metric comparison constants are automatically finite by compactness.

## Completeness can replace properness and degree

There is a useful stronger route for the strongly centered universal cover. Suppose \((M,h)\) is connected and complete, \(X\) is connected, and \(F:M\to X\) is a smooth local diffeomorphism satisfying just the lower bound in (1). Then \(F\) is a covering map onto \(X\), even without a properness assumption.

Indeed, the pullback metric \(F^*g\) is complete. A Cauchy sequence for it is Cauchy for \(h\), hence converges in \(M\); local smooth metric equivalence gives convergence for \(F^*g\) as well. A finite-length piecewise smooth path in \(X\) can be lifted for its full length: its lift has the same length in \(F^*g\), and a finite-time endpoint cannot escape a complete source. Local uniqueness of lifts and lifted sufficiently small normal balls then give evenly covered neighborhoods. Paths from one image point to every target point prove surjectivity.

If \(X\) is simply connected, this covering is one-sheeted because \(M\) is connected. The uniform upper bound then gives (1) and the complex isomorphism.

Thus a genuinely global controlled local diffeomorphism from a connected complete abstract model to the specified strongly centered universal cover automatically has the required global bijectivity. A collar alone is usually incomplete at its inner boundary, so this argument cannot be applied to it before the compact-core attachment and the global map are constructed.

## A one-sided chain comparison suffices for vanishing

The metric theorem is convenient but stronger than the algebraic requirement. Let \((\mathcal H_X^*,d_X)\) and \((\mathcal H_M^*,d_M)\) be the closed de Rham Hilbert complexes in question. Suppose there are degreewise bounded chain maps

\[
T:\mathcal H_X^*\to\mathcal H_M^*,\qquad
S:\mathcal H_M^*\to\mathcal H_X^*,
\]

preserving graph domains, and a bounded degree-minus-one graph homotopy \(K\) with

\[
ST-1=d_XK+Kd_X.
\tag{5}
\]

Then \(T\) induces an injection on reduced cohomology. If \(u\) is closed and \(Tu\in\overline{\operatorname{im}d_M}\), boundedness gives \(STu\in\overline{\operatorname{im}d_X}\). Equation (5) gives \(STu-u=d_XKu\), so \(u\) belongs to that same closed exact subspace. This proves injectivity and therefore transfers model vanishing to \(X\).

Only this one-sided identity is needed for vanishing. A second bounded homotopy \(TS-1=d_ML+Ld_M\) gives a bounded isomorphism of reduced cohomology. No closed-range assumption is required. If the chain maps intertwine finite deck actions, the conclusion is characterwise; the homotopies can be averaged over the finite group without changing their boundedness or identities.

The bounded inverse or homotopy is essential. A bounded chain map alone may kill a nonzero reduced class. For example, the Witten multiplication map discussed in [regulated-index.md](regulated-index.md) has an unbounded inverse and supplies no automatic reduced-cohomology injection.

## Why a collection of local maps is insufficient

Suppose local pullbacks \(T_i\) are defined on an open cover \(\{U_i\}\) of the destination, and let \(\{\rho_i\}\) be a subordinate partition of unity. Although each \(T_i\) commutes with \(d\), their naive average has defect

\[
d\left(\sum_i\rho_iT_i\right)
-\left(\sum_i\rho_iT_i\right)d
=\sum_i d\rho_i\wedge T_i.
\tag{6}
\]

Bounded partition derivatives make (6) bounded, not zero. A small defect is also not automatically a chain equivalence.

If local maps agree on overlaps, they already define a global map and the defect cancels. Otherwise one needs overlap homotopies and their coherence. For example, suppose bounded degree-minus-one operators satisfy

\[
dH_{ij}+H_{ij}d=T_j-T_i.
\]

Then

\[
T^{(1)}=\sum_i\rho_iT_i
+\sum_{i,j}\rho_i\,d\rho_j\wedge H_{ij}
\]

has defect \(\sum_{i,j}d\rho_i\wedge d\rho_j\wedge H_{ij}\). A bounded degree-minus-two homotopy must resolve the triple-overlap cocycle:

\[
dH_{ijk}-H_{ijk}d=H_{jk}-H_{ik}+H_{ij}.
\]

The next correction is \(-\sum\rho_i\,d\rho_j\wedge d\rho_k\wedge H_{ijk}\). Higher intersections require the corresponding higher coherence. On a finite cover the resulting descent construction is finite; every term is bounded if the partition derivatives, local pullbacks and coherence operators are bounded on the chosen graph complexes. A locally finite cover requires uniform multiplicity and summability bounds as well.

Precisely, for an operator of degree \(a\), set \(\partial A=dA-(-1)^aAd\). Require alternating operators \(H^{(r)}_{i_0\ldots i_r}\) of degree \(-r\), with \(H^{(0)}_i=T_i\), satisfying \(\partial H^{(0)}=0\) and \(\partial H^{(r)}=\delta_{\mathrm{Cech}}H^{(r-1)}\). Then the bounded chain map is

\[
T=\sum_{r\ge0}(-1)^{r(r-1)/2}
\sum_{i_0,\ldots,i_r}
\rho_{i_0}\,d\rho_{i_1}\wedge\cdots\wedge d\rho_{i_r}
\wedge H^{(r)}_{i_0\ldots i_r}.
\]

The differential of the \(r\)-th unsigned summand is its all-\(d\rho\) term plus \((-1)^r\) times the preceding all-\(d\rho\) term. The displayed signs telescope; the final term vanishes because the partition sums to one. This proves chain commutation. The identities may be imposed on a common graph core and extended by closedness of \(d\), provided the stated operator bounds hold.

These data construct a global chain map. To use (5), reverse local maps and compatible bounded homotopies must also provide a one-sided equivalence. Pairwise closeness of chart images does not itself provide the higher identities.

A geometric overlap isotopy can supply \(H_{ij}\) through the usual integral of pullback followed by contraction with its velocity field, provided the pullbacks and velocities have the required uniform bounds. Higher-parameter isotopies supply the higher operators only when their boundary restrictions satisfy the prescribed coherence. This is a concrete alternative to a global diffeomorphism, but it has its own global compatibility work.

## Geometric target for this unit

The existing controlled gluing differential is the local estimate (1). The remaining assembly can aim at either of two explicit outcomes.

1. Construct a connected complete abstract model with the QFB metric used in the conditional analysis and a global, character-compatible local gluing diffeomorphism with both differential bounds. If its target is the actual strongly centered universal cover, completeness and simple connectedness then give a global diffeomorphism automatically.
2. Construct bounded, graph-domain chain maps between the actual and model complexes, with the one-sided bounded homotopy (5), retaining the exact deck character. A finite coherent Čech construction is sufficient, but a partition-of-unity average of local maps is not.

For an end-first construction, a proper degree-one end map plus a compatible compact-core extension is a practical variant of outcome 1. The geometry route is developing formal compatible collars and actual gluing maps; their boundary-scaled overlap compatibility remains the part that cannot be inferred from local invertibility alone.

Once either outcome is established, the actual metric need not satisfy the smooth asymptotic hypotheses used to prove vanishing on the model. The transfer is through the reduced Hilbert complex and exact character, not through equality of harmonic equations or through a coarse metric equivalence.

No repository input was changed and no commit was made. The bounded Čech discussion was developed with the `alf_scaling` subagent; the geometric target was coordinated with `geometry_route`.
