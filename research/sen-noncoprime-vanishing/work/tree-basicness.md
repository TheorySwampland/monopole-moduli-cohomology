# Exact basicness of the tree normal ratio

Status on 2026-11-15: under the additive-height rule and the canonical many-body and ordered-product face description, this note proves exact basicness of every required normal ratio on every formal face, including its corners. The proof uses a finite flag of orthogonal Jacobi blocks. It removes the basicness check from the abstract part of CL. It does not identify arbitrary collar retractions with the physical position blowdown, and it does not prove the physical gluing estimates.

The full [entry](../ENTRY.md) was reread. The explicit charge-four calculation is [normal-calibration.md](normal-calibration.md), the abstract collar theorem is [collar-realization.md](collar-realization.md), and the interface with the actual maps is CL in [global-model.md](global-model.md).

## Additive height and the face order

Use \(Q_A=h_A^2>0\) for a squared height, so that the additive rule is

\[
Q_A=\sum_{B\text{ child of }A}Q_B
+\sum_{B\text{ child of }A}K_B|C_B-C_A|^2.
\tag{1}
\]

There is no new additive constant at an internal vertex. Weighted variance gives

\[
Q_A=\sum_{i\text{ terminal}}Q_i
+\sum_{i\text{ terminal}}k_i|c_i-C_A|^2.
\tag{2}
\]

Thus the squared height is independent of regrouping the same terminal data. The notation \(Q\) avoids confusing the squared height with its square root.

Write \(\lambda\prec\mu\) when \(\lambda\) strictly refines \(\mu\). For a fixed centered total-charge problem, a formal face \(H_\lambda\) has base the resolved relative configuration boundary of the \(\lambda\)-blocks, and fiber the corresponding lower-model product together with its phase data. If \(\lambda\prec\mu\), then \(H_\lambda\cap H_\mu\) is a base boundary of \(H_\lambda\) and a fiber boundary of \(H_\mu\).

In the Kottke–Rochon convention ordering faces by increasing base dimension, therefore,

\[
H_\mu<H_\lambda\qquad(\lambda\prec\mu).
\tag{3}
\]

A defining function of a coarser face must be basic on the finer face. A finer-face normal is instead a vertical fiber normal on the coarser face. This is the convention used below; the direction of an order defined by fiber dimension would be reversed. The formal projection identity is the one displayed in FKS §4.4, source labels `surface1` and `surface2`, followed by the projection \(\operatorname{FB}_{\lambda\mu}\times\operatorname{FB}_{\mu\nu}\to\operatorname{FB}_{\mu\nu}\). [Primary source](https://arxiv.org/abs/1811.00601).

## One normal form for every flag

Consider a strict flag

\[
\lambda_0\prec\lambda_1\prec\cdots\prec\lambda_m,
\]

where \(\lambda_m\) is the final root partition in the problem under consideration. The successive differences of their weighted center subspaces have orthogonal Jacobi spaces \(E_1,\ldots,E_m\). Write their vectors as \(z_a\in E_a\). A simultaneous refinement of several distinct blocks contributes their orthogonal direct sum to one \(E_a\); it does not require choosing a preferred child.

Let the terminal \(\lambda_0\)-core parameters range in a compact local family and put

\[
Q_0=\sum_{A\in\lambda_0}Q_A.
\]

This is a positive smooth bounded function of the terminal core data. Define

\[
L_0=\sqrt{Q_0},\qquad
L_j^2=Q_0+\sum_{a=1}^j|z_a|^2.
\tag{4}
\]

By (1)–(2), \(L_j^2\) is exactly the aggregate squared height of the \(\lambda_j\)-blocks. It depends on the partition and the common physical model data, not on a choice of binary parenthesization.

On a separated flag chart use

\[
t_1=L_1^{-1},\qquad
t_j=L_{j-1}/L_j\quad(2\le j\le m),
\qquad \omega_j=z_j/|z_j|.
\tag{5}
\]

Here \(t_j=0\) is the face \(H_j:=H_{\lambda_{j-1}}\). Thus \(H_1\) is the finest face of this flag and \(H_m\) the coarsest. In (3), the flag order is \(H_m<\cdots<H_1\). The compact terminal height contributes a positive coefficient, not an extra boundary coordinate.

The exact inverse formulas are

\[
L_j^{-1}=\prod_{a=1}^j t_a,
\]

\[
z_1=t_1^{-1}\sqrt{1-Q_0t_1^2}\,\omega_1,
\qquad
z_j=\left(\prod_{a=1}^j t_a\right)^{-1}
\sqrt{1-t_j^2}\,\omega_j\quad(j\ge2).
\tag{6}
\]

The chart is taken where \(Q_0t_1^2<1\) and \(t_j<1\), with a margin on the angular region being used. A vanishing listed Jacobi block requires an ordinary angular chart or a shorter flag. Further collisions in an angular block are handled by the usual many-body refinement. Equations (5)–(6) describe the normal directions of that resolved chart, rather than replacing its angular resolution.

The inverse global height is the total defining function

\[
v=L_m^{-1}=t_1\cdots t_m.
\tag{7}
\]

In particular, it is distinct from any one face function.

## Exact restriction to a face

Fix \(j\). The unresolved outer configuration of the \(\lambda_{j-1}\)-blocks consists of \(z_j,\ldots,z_m\). Its resolved sphere is the base of \(H_j\). For \(l\ge j\), let

\[
S_l^{(j)}=\left(\sum_{a=j}^l|z_a|^2\right)^{1/2}.
\]

For \(l>j\), its intrinsic resolved-base ratio is

\[
\sigma_l^{(j)}=S_{l-1}^{(j)}/S_l^{(j)}.
\tag{8}
\]

Define the smooth quantities

\[
e_{j,l}=\begin{cases}
Q_0\displaystyle\prod_{a=1}^l t_a^2,&j=1,\\[3pt]
\displaystyle\prod_{a=j}^l t_a^2,&j\ge2.
\end{cases}
\tag{9}
\]

They equal \(L_{j-1}^2/L_l^2\) in the interior. Since \((S_l^{(j)})^2=L_l^2-L_{j-1}^2\), cancellation gives

\[
\boxed{
\sigma_l^{(j)}
=t_l\left(\frac{1-e_{j,l-1}}{1-e_{j,l}}\right)^{1/2}
\qquad(l>j).
}
\tag{10}
\]

For a sufficiently small neighborhood of \(H_j\), both radicands are uniformly positive. The right side is smooth even when any other normal coordinate also vanishes. Restricting \(t_j=0\) gives the literal identity

\[
\boxed{\quad t_l|_{H_j}=\phi_j^*\sigma_l^{(j)}
\qquad(l>j).\quad}
\tag{11}
\]

Here \(\sigma_l^{(j)}\) is understood as the coordinate on the resolved base. No positive factor depending on the lower core remains. Equation (11) holds on the whole face chart, not just where \(t_l=0\) or to first order near the intersection.

The resolved qualification matters. On the ordinary sphere the numerator and denominator in (8) can both vanish at a deeper corner. Its many-body resolution retains their ratio as a separate coordinate. Formula (10) cancels the common factors before restricting to the face, and therefore proves the smooth identity through those corners without dividing by a vanished cut coordinate.

The full spherical blowdown confirms the projection. Multiplying (6) by \(v\), and then setting \(t_j=0\), gives zero for the blocks with index \(i<j\), while the surviving blocks are

\[
Y_j=\left(\prod_{a>j}t_a\right)\omega_j,
\qquad
Y_i=\left(\prod_{a>i}t_a\right)
\sqrt{1-t_i^2}\,\omega_i\quad(i>j).
\tag{12}
\]

Their squared norms sum to one by telescoping. They and the additional resolved ratios depend only on

\[
(\omega_j,t_{j+1},\omega_{j+1},\ldots,t_m,\omega_m).
\tag{13}
\]

They are exactly independent of \(Q_0\), the terminal cores, all \(t_i,\omega_i\) with \(i<j\), and the phase-fiber variables. Hence the finer normals \(t_i\), \(i<j\), are vertical on \(H_j\), and the coarser normals in (11) are base pullbacks. This is precisely the required IBF distinction.

## Why the result includes every corner

A boundary point of a lower core is not left hidden inside an unbounded \(Q_0\). Refine its lower-model chart until its terminal cores lie in compact families. Their internal escaping directions then appear as additional Jacobi blocks earlier in the flag. At fixed charge there are finitely many partition flags, and the compact formal faces admit finitely many such local angular and terminal-core charts.

The interior-minimal ordered product retains relative sizes when several cores escape. In the flag formulation these are either directions in a direct-sum Jacobi block, when their scales are comparable, or additional adjacent ratio coordinates when their scales separate. Thus a partial escape, a simultaneous escape, and a nested escape all reduce to (4). Replacing the ordered product by a Cartesian compactification would lose some of these ratios and would not justify the argument.

On each refined chart, (9) vanishes identically after restriction to the chosen face even when earlier fiber normals are zero. Therefore (10)–(13) already include corners lying simultaneously in base and fiber boundaries. The restrictions also agree under further restriction to a subface, since the same formulas are evaluated with additional normal coordinates zero. Alternatively, after their smooth extension has been established by (10), equality on the dense open face extends to its closure by continuity.

The torus bundle does not change this scalar calculation. Heights and Jacobi norms are invariant under its phases, and the formal projection forgets the phase fiber. The common Hopf bundle and finite permutation identifications therefore preserve (11). This assertion uses the prescribed smooth face quotient; it does not introduce a new quotient by the strongly centered deck action.

## Reassociation and refinement

Regrouping a fixed terminal configuration changes its normalized Jacobi coordinates by a weighted orthogonal transformation. Equation (2) preserves every cumulative squared norm corresponding to the same intermediate partition. Thus the scalar identities (4) and (10) are independent of the tree used to represent that partition flag.

Inserting an intermediate partition changes the list of normal coordinates. Its exact law is

\[
\frac{L_a}{L_b}
=\frac{L_a}{L_c}\frac{L_c}{L_b}
\qquad(a<c<b).
\tag{14}
\]

This is a monomial refinement, not equality of each individual function before and after inserting a face. The same law holds for the base radii \(S_l^{(j)}\), and (10) commutes with it. The descended normal ratios are therefore compatible on all resolved flags.

In particular, the raw ratio \(L_{j-1}/L_m\) generally vanishes at several faces. It is not a single defining function near a deeper corner. For \(j\ge2\), write the fiber total inverse height as

\[
w_j=L_{j-1}^{-1}=\prod_{a<j}t_a.
\]

Then

\[
\boxed{\quad
v=w_j\,t_j\,\prod_{a>j}t_a.
\quad}
\tag{15}
\]

The last product is the total-normal factor of the resolved base. The familiar formula \(v=xw\) holds for the terminal outer step \(j=m\), or if \(v\) denotes the intermediate inverse height \(L_j^{-1}\). For the global height at an arbitrary face, (15) is the correct factorization. At \(j=1\), our normalization has absorbed the positive compact terminal coefficient into \(t_1=L_1^{-1}\), so (7) is the corresponding formula without a fiber boundary factor.

## Global good representative and total function

Equations (11) and (14) provide the local good defining functions and the compatible descended base functions needed by [collar-realization.md](collar-realization.md). They do not claim that every raw ratio from every flag is literally one globally defined interior function. Global good representatives are selected through the consistent base data and the relative collar construction. Their local expressions may differ by smooth positive factors.

There is a useful separate normalization of the total function. Here the order is again the KR order by increasing base dimension: \(H_i<H_j\) when the intersecting face \(H_j\) has the larger base. Goodness requires \(\rho_i|_{H_j}\) to be a base pullback only for higher intersecting faces \(H_j>H_i\). It imposes no such restriction on \(\rho_i\) at its own face or at a lower face. In the monopole diagram the all-unit face is maximal, so its defining function has no higher-face basicness constraint.

Suppose the calibrated inverse height \(v\) has been installed as a global smooth total defining function on that collar: it is positive in the interior and vanishes to first order at each ideal hypersurface. Let \(\rho_a\) be any global good defining functions. Then

\[
u=\frac{v}{\prod_a\rho_a}
\]

is smooth and strictly positive up to every ideal face. Choose a maximal face label \(a_*\) in the KR order, and replace

\[
\rho_{a_*}\longmapsto u\rho_{a_*}.
\tag{16}
\]

A maximal face has no higher intersecting face on which its defining function must be basic. Thus (16) preserves goodness, leaves the other good functions unchanged, and makes their product equal to \(v\) exactly. The total comparison ratio is then one, hence basic wherever needed.

This normalization is a choice of global good representatives. It need not preserve a previously fixed fibered-corner equivalence class of the individual function \(\rho_{a_*}\). If all individual classes have already been fixed for another purpose, the ratio \(u\) must instead be checked to be basic before using (16). The argument also presupposes that the calibrated \(v\) is globally smooth; agreement of its value zero on the formal faces would not establish that fact. The common Jacobi blowdown and additive height supply its local formulas, while the geometric atlas construction must retain them on overlaps.

## What this does and does not supply to CL

The general exact-basicness question has a positive answer for the additive-height, resolved-tree model. Every required restriction is the exact base pullback (11), including all deeper corners, and its compatibility is the monomial identity (14). Thus no residual core-dependent multiplier of the form excluded in [collar-realization.md](collar-realization.md) occurs in these face restrictions.

The equality is a face equality. Off the face, the square-root correction in (10) is generally nonzero. For \(j\ge2\), it begins at order \(t_j^2\) times the intervening ratio products. Such an error cannot simply be dropped in physical coordinates: a relative error of size \((r/R)^2\) in an outer coordinate can move a center by \(r^2/R\), which can diverge along a hierarchical end. Physical parameter maps must retain the exact common Jacobi blowdown and the exact ratio relation.

Likewise, choosing the good representatives in (16) does not move physical centers. It changes reference defining functions; the maps \(\beta_T\) remain defined by the calibrated model configuration. The control of their mass, phase, tangential-shape, and gluing discrepancies remains the responsibility of the geometric construction. Abstract collar flows alone are not substituted for those maps.

The all-flag calculation was developed with the `alf_scaling` subagent and coordinated with `geometry_route`. No repository input was changed and no commit was made.
