# Bounded descent without identical overlap actions

Status on 2026-11-15: this note proves a bounded Čech–de Rham descent lemma for nested covers. Local homotopies may map a smaller intersection into a larger one; they need not preserve the exact intersections of the smallest cover. This offers an alternative to a global fibred-corner atlas for the direct primitive route.

The lemma is abstract. Its proposed monopole implementation uses [phase-chart.md](phase-chart.md), [strong-centering.md](strong-centering.md), and the finite clearance construction below. No complete global QFB compactification is claimed.

## Nested contraction lemma

Fix \(h\ge1\) and a finite nested family

\[
U_i^0\subset\cdots\subset U_i^{h+1},\qquad 1\le i\le M.
\]

Write \(U_J^r=\bigcap_{i\in J}U_i^r\), and \(E=\bigcup_iU_i^0\). The input form is defined on a neighborhood of all largest sets. Suppose every relevant intersection has bounded degree-minus-one operators

\[
K_J^r:\Omega^*_{(2),d}(U_J^{r+1})
\longrightarrow\Omega^{*-1}_{(2)}(U_J^r),
\qquad
dK_J^r+K_J^r d=\operatorname{res}_{r+1,r}.
\tag{1}
\]

These identities are on graph domains, possibly with a fixed flat-line or finite-character coefficient. Suppose \(E\) has a smooth partition of unity \(\chi_i\), subordinate to \(U_i^0\), with bounded gradients in one reference metric \(g\).

Then every closed \(L^2\) \(h\)-form \(\omega\) on the largest neighborhood has a primitive on \(E\), with

\[
d\eta=\omega|_E,\qquad
\|\eta\|_{L^2(E)}
\le C\|\omega\|_{L^2(\text{largest neighborhood})}.
\tag{2}
\]

The constant depends on the finite cover and operator bounds, not on \(\omega\).

## Proof by descent

Use alternating Čech cochains with differential \(\delta\). Set \(c_i^0=K_i^h\omega\) on level \(h\). Then \(dc_i^0=\omega\), so \(\delta c^0\) is closed. Iterating (1) gives

\[
dc^p=\delta c^{p-1},\qquad
\deg_{\mathrm{form}}c^p=h-p-1,
\qquad c^p\text{ is defined on level }h-p.
\tag{3}
\]

At \(p=h-1\), the forms have degree zero on level one. The cochain \(\delta c^{h-1}\) is a closed zero-form. Applying (1) from level one to level zero makes its restriction zero: the homotopy into degree minus one is zero and its exterior differential is zero. Thus

\[
\delta c^{h-1}=0
\quad\text{on the smallest intersections}.
\tag{4}
\]

Every cochain has norm bounded by a finite constant times \(\|\omega\|\). Restrict them all to level zero and define

\[
C_p=\sum_{i_0,\ldots,i_p}
\chi_{i_0}\,d\chi_{i_1}\wedge\cdots\wedge d\chi_{i_p}
\wedge c^p_{i_0\ldots i_p},
\qquad
\eta=\sum_{p=0}^{h-1}(-1)^{p(p+3)/2}C_p.
\tag{5}
\]

The supports make these global forms on \(E\). Put
\(E_p=\sum d\chi_{i_1}\wedge\cdots\wedge d\chi_{i_p}\wedge c^{p-1}_{i_1\ldots i_p}\).
Using \(\sum\chi_i=1\), \(\sum d\chi_i=0\), and (3),

\[
dC_0=\omega+E_1,\qquad
dC_p=E_{p+1}+(-1)^pE_p\quad(p\ge1).
\]

The signs in (5) cancel consecutive errors. Equation (4) gives \(E_h=0\), proving \(d\eta=\omega\). Bounded cutoff derivatives prove (2). The same calculation holds distributionally on the maximal graph domains. No closed-range assumption is used to construct this primitive.

## Why a larger intersection suffices

Suppose a phase isotopy \(F_t\) is defined in one chart containing \(U_J^r\), has bounded pullback and generator, and satisfies

\[
F_t(U_J^r)\subset U_J^{r+1},\qquad F_0=1,\qquad F_1=A^g.
\tag{6}
\]

For \(\alpha\) defined on the larger intersection, Cartan's formula on the smaller one gives

\[
d\int_0^1F_t^*(\iota_{X_t}\alpha)\,dt
+\int_0^1F_t^*(\iota_{X_t}d\alpha)\,dt
=(A^g)^*\alpha-\alpha.
\]

If the endpoint acts by a scalar \(c_J\ne1\) in the selected character, division by \(c_J-1\) yields (1). The endpoint sets must be deck invariant. Intermediate times need not preserve the smaller intersection.

The norm bound follows by change of variables on \(F_t(U_J^r)\subset U_J^{r+1}\). Phase actions chosen on different intersections need not agree: the descent uses each identity separately.

## Metric clearance and a finite hierarchy

If every phase path has \(g\)-length at most \(L\), condition (6) follows when every successive member contains the closed \(L\)-neighborhood of its predecessor and remains inside the necessary chart domain.

The controlled charts provide a way to reserve this clearance. Use one gluing prescription over the largest compact internal family required for all levels. Enlarge a smaller core family by a fixed distance in its complete lower-charge moduli space; Hopf–Rinow makes the enlargement compact. Reserve a fixed amount in the separation variables as well.

Uniform differential bounds and uniform local image recovery lift sufficiently short actual paths to the parameter domain. A path of length \(L\) has parameter length at most \(CL\). A larger reserve prevents exit. Compactness of the enlarged internal family, phase torus, and localized position range continues the lift. This gives actual metric clearance, rather than only parameter-coordinate containment.

Only \(h+1\) enlargements are needed. The adaptive merging cover in [coverage.md](coverage.md) permits its threshold to depend on the largest enlarged family, and has finitely many merger levels at fixed charge. Thus the finite core enlargements and separation reserves are compatible.

This describes how to construct the needed cover; it does not assert that an arbitrary earlier cover already satisfies it. In particular, changing gluing prescription on enlarging the core family would not automatically give nested images.

For a union of nonresonant charts, choose a nonresonant homotopy from one member of each intersection. Metric clearance keeps that path in the larger intersection without a common exact torus action. If a retained resonant region is also imposed, reserve its clearance in the same way.

## Conformal compensation

Let \(g_C=v^2g\), and suppose the phase isotopies preserve \(v\) up to uniform ratios. Since \(|X_t|_{g_C}=v|X_t|_g\), the normalized phase homotopies satisfy

\[
K_J^r:v^aL^2(g_C;\Lambda^j)
\longrightarrow v^{a+1}L^2(g_C;\Lambda^{j-1})
\tag{7}
\]

for every fixed weight \(a\). A cutoff with bounded \(g\)-gradient satisfies

\[
d\chi\wedge:v^{a+1}L^2(g_C)\longrightarrow v^aL^2(g_C).
\tag{8}
\]

The cochain \(c^p\) uses \(p+1\) homotopies; its collated term has \(p\) cutoff derivatives. Their weights cancel except for one gain:

\[
\|\eta\|_{v^{a+1}L^2(g_C)}
\le C_a\|\omega\|_{v^aL^2(g_C)}.
\tag{9}
\]

Finite weight-ratio bounds justify the intermediate conjugations. Thus separately bounded \(g_C\)-gradients of the partition are unnecessary. This is the finite-descent version of compensated excision.

In dimension \(n\), for input degree \(j\), choosing \(a=n/2-j\) identifies the input norm with \(L^2(g)\). The output weight \(a+1\) does the same in degree \(j-1\), recovering (2).

## Application and remaining scope

The lemma supplies controlled primitives on a nonresonant union once its finite nested clearance cover is implemented. It also applies to intersections with a retained region. This is useful for the direct gcd-two route: contract the nonresonant pieces and reduce a closed middle-degree form to the compact-core two-cluster relative complex where [the symmetry primitive](symmetry.md) is available.

The actual cover, its enlarged core families, and its restriction maps still have to be assembled for that application. The lemma avoids demanding identical phase actions on overlaps. It does not construct the global QFB model required by the full weighted induction.

## Exterior coercivity from closed-input primitives

For a fully nonresonant end, the preceding lemma can also supply operator coercivity without first constructing a chain homotopy on arbitrary input forms.

Let \(U\) be the exterior of a compact set, equipped with the restricted complete ambient metric and the maximal de Rham differential. Suppose every closed \(L^2\) form \(z\) in degree \(j\) has a primitive \(\eta\) with

\[
d\eta=z,\qquad \|\eta\|\le C_j\|z\|.
\tag{10}
\]

Assume this in the adjacent degrees being used. For \(u\in C_c^\infty(U;\Lambda^j)\), choose the minimal-norm primitive \(v\) of \(du\). It exists because the affine space of primitives is a translate of the closed subspace \(\ker d\), and (10) gives

\[
dv=du,\qquad v\perp\ker d,\qquad
\|v\|\le C_{j+1}\|du\|.
\]

Then \(z=u-v\) lies in \(\ker d\), and the decomposition is orthogonal. Apply (10) to \(z\). Since \(u\) is compactly supported in the interior of \(U\), integration by parts against its maximal-domain primitive is legitimate:

\[
\|z\|^2=\langle u,z\rangle
=\langle u,d\eta\rangle
=\langle d^*u,\eta\rangle
\le C_j\|d^*u\|\,\|z\|.
\]

Consequently,

\[
\boxed{\quad
\|u\|^2
\le C_{j+1}^2\|du\|^2+C_j^2\|d^*u\|^2.
\quad}
\tag{11}
\]

The argument does not impose an artificial self-adjoint boundary condition on the inner boundary of \(U\). It only uses compactly supported test forms there. A finite cover implementing (10) in every degree therefore gives the exterior coercivity needed to separate zero from the essential spectrum of the ambient Hodge operator. Interior elliptic compactness then gives a finite-dimensional kernel and a positive gap on its orthogonal complement.

For a primitive coprime monopole character every proper partition is nonresonant. Thus a completed finite clearance cover would prove the required primitive exterior gap directly on the actual metric. For a noncoprime character the resonant region remains, so this last conclusion cannot be inferred merely from contractions on its complement.
