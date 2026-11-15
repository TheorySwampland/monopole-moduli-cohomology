# Uniform convexity for gluing map interpolation

Status on 2026-11-15: this note derives a uniform convexity radius from the finite adaptive family of actual local charts developed in the preceding notes. The chart and coverage inputs retain their stated analytic qualifications and await independent review. No global QFB compactification or global injectivity of a gluing parametrization is assumed. An established curvature theorem is available independently of these local constructions.

The full [entry](../ENTRY.md) was reread. The purpose is to supply the target-space geometry needed for the intrinsic averaging proposed in [cluster-overlap.md](cluster-overlap.md).

## Input and conclusion

Fix charge and positive asymptotic Higgs norm, and let \(X\) be the complete strongly centered monopole space with its specified metric. The local input is a covering of \(X\) by smooth injective charts

\[
\varphi_p:B(0,2r_0)\subset\mathbb R^n\longrightarrow X,
\qquad \varphi_p(0)=p,
\tag{1}
\]

with constants independent of \(p\), satisfying

\[
c^2 I\le\varphi_p^*g\le C^2I,
\tag{2}
\]

and admitting local exact-field representatives whose first and second parameter derivatives are uniformly bounded in the physical \(H^1\) norms used in [gluing-differential.md](gluing-differential.md). The representatives lie in a fixed local affine Sobolev space, as specified there; derivatives of fields in unrelated gauges are not being compared.

The gauge energy inverse and the smooth local moduli-space structure are the inputs of [chart-recovery.md](chart-recovery.md). Its quantitative kernel-coordinate argument provides injectivity on a fixed parameter ball, not just an invertible derivative at its center. Shrinking that ball once gives (1) with a larger chart available around its closure.

These data imply uniform constants \(\iota_*>0\) and \(r_*>0\) such that

\[
\operatorname{inj}_X(p)\ge\iota_*,
\qquad B_g(p,r_*)\text{ is strongly geodesically convex}
\quad\text{for every }p\in X.
\tag{3}
\]

The proof uses only a bound on sectional curvature and a uniform first-coordinate-derivative bound for the metric. It does not require bounds on covariant derivatives of curvature.

## Curvature is already bounded by a published theorem

Bielawski proves bounded sectional curvature for the relevant Nahm hyperkähler quotients and explicitly identifies charge-\(k\) \(\mathrm{SU}(2)\) monopole moduli as an application. See [Curvature of hyperkähler quotients, arXiv:math/0702889v1](https://arxiv.org/pdf/math/0702889), Corollary 4.2 and Remark 4.1, printed p. 11. Its normalization-dependent bound supplies a finite constant \(K\) with \(|\operatorname{sec}|\le K\); no asymptotic compactification enters that result.

Removal of the parallel translation and total-phase factors, and passage to the finite strongly centered covering, preserve the local sectional-curvature bound. Thus this part of (3) need not depend on new physical-field regularity estimates.

For completeness, the following physical derivation explains how the existing inverse estimates also control curvature. It is useful on chart images if one prefers to keep the construction entirely in physical space.

## Physical curvature estimate

Write \(q=(A,\Phi)\), let \(B_q\) be the linearization of \(*F_A-d_A\Phi\), and let

\[
D_q\xi=(d_A\xi,[\Phi,\xi]),\qquad
L_q=(B_q,-D_q^*).
\]

At an exact monopole, \(B_qD_q=0\), and horizontal tangent vectors are \(u\in\ker L_q\), with the physical \(L^2\) norm. Assume a uniform bound

\[
M_3=\|F_A\|_3+\|d_A\Phi\|_3\le M_*.
\tag{4}
\]

The other Weitzenböck identity, together with Kato–Sobolev and interpolation, gives

\[
\begin{split}
\|\nabla_Au\|_2^2
&\le c M_*\|u\|_3^2\\
&\le c S M_*\|u\|_2\|\nabla_Au\|_2.
\end{split}
\]

Consequently

\[
\|u\|_{H^1_A}\le C_T\|u\|_2,
\qquad
\|uv\|_{6/5}\le C\|u\|_2\|v\|_2.
\tag{5}
\]

Cutoff exhaustion justifies this argument without assuming global \(H^1\) membership in advance. In particular, a uniform physical curvature supremum is unnecessary for (5); the \(L^3\) bound is sufficient.

For \(u=(a,\phi)\), \(v=(b,\psi)\), the Hessian of the Bogomolny equation and the scalar gauge source are

\[
\begin{split}
C_q(u,v)_i&=\epsilon_{ijk}[a_j,b_k]-[a_i,\psi]-[b_i,\phi],\\
J_q(u,v)&=\sum_i[a_i,b_i]+[\phi,\psi].
\end{split}
\]

Both are bounded pointwise by a constant times \(|u||v|\). Differentiating the constraint along a smooth local solution family shows that the normal second fundamental form is

\[
\mathrm{II}(u,v)=-Q_q(C_q(u,v),0).
\tag{6}
\]

Here \(Q_q:L^{6/5}\to L^2\) is the physical right inverse from [minimum-separation.md](minimum-separation.md). The solution in (6) lies in \(\operatorname{ran}B_q^*\), hence is orthogonal to the full tangent of the solution set before gauge quotient; the identity \(B_qD_q=0\) separates the Bogomolny and gauge outputs.

For the O'Neill term, differentiate horizontality of tangent extensions. It gives \(D_q^*[U,V]=2J_q(u,v)\). If \(B_{\mathrm g}=D_q^*D_q\), the vertical half-bracket is

\[
\mathsf A_uv=D_q B_{\mathrm g}^{-1}J_q(u,v).
\tag{7}
\]

The inverse in (7) is the energy-space inverse, defined by

\[
\langle D_q\xi,D_q\eta\rangle=\langle J_q(u,v),\eta\rangle,
\qquad
\|D_q\xi\|_2\le S\|J_q(u,v)\|_{6/5}.
\]

It is not an asserted bounded inverse of \(B_{\mathrm g}\) on unweighted \(L^2\). Equations (5)–(7) bound both tensors by \(C\|u\|_2\|v\|_2\). For orthonormal horizontal \(u,v\), Gauss and O'Neill give

\[
\operatorname{sec}(u,v)
=\langle\mathrm{II}(u,u),\mathrm{II}(v,v)\rangle
-\|\mathrm{II}(u,v)\|_2^2
+3\|\mathsf A_uv\|_2^2,
\]

and hence a uniform absolute curvature bound. These identities can be obtained by differentiating the smooth local families and using the closed \(L^2\) normal and gauge ranges; they do not require an unrestricted strong Hilbert-manifold quotient assertion.

The additional regularity for this physical derivation is explicit: the local representatives are twice differentiable in physical \(H^1\), the standard exact Weitzenböck identities hold, and (4) holds on the actual chart images. Equation (19) of [gluing-differential.md](gluing-differential.md) supplies (4) for the constructed families. Coverage by a finite adaptive list transfers its finite maximum to the covered actual region. The published curvature bound above avoids needing this last step for curvature itself.

## A uniform coordinate bound for the connection

The \(C^2\) bound for field representatives controls the first derivatives of the quotient metric; it is not necessary to assume a \(C^2\) bound for that metric.

Let \(u_i=\partial_i\Psi_{\mathrm{field}}\) be the raw derivatives in one of the charts, and solve in the gauge energy completion

\[
\langle D_q\xi_i,D_q\eta\rangle
=\langle u_i,D_q\eta\rangle.
\tag{8}
\]

Set \(U_i=u_i-D_q\xi_i\). These are the actual horizontal tangent representatives, and \(g_{ij}=\langle U_i,U_j\rangle\). The energy estimate gives \(\|D_q\xi_i\|_2\le\|u_i\|_2\) and \(\|\xi_i\|_6\le S\|D_q\xi_i\|_2\).

Differentiate (8) in a coordinate direction \(l\). With a prime denoting that derivative,

\[
\langle D_q\xi_i',D_q\eta\rangle
=\langle u_i',D_q\eta\rangle
+\langle U_i,D_q'\eta\rangle
-\langle D_q'\xi_i,D_q\eta\rangle.
\tag{9}
\]

The operator \(D_q'\) is multiplication by the raw field derivative \(u_l\). The uniform \(H^1\) bound gives \(\|u_l\|_3\le C\), so

\[
\|D_q'\eta\|_2\le C\|u_l\|_3\|\eta\|_6
\le C\|D_q\eta\|_2.
\]

Equation (9) yields a uniform energy bound for \(\xi_i'\). Therefore

\[
\|\partial_lU_i\|_2
\le\|u_i'\|_2+\|D_q'\xi_i\|_2+\|D_q\xi_i'\|_2
\le C.
\]

The metric components and their first derivatives are uniformly bounded. Together with (2), this gives

\[
|\Gamma^a_{bc}|\le G
\tag{10}
\]

on every chart, for one constant \(G\). All equations use energy inverses, so no physical \(L^2\) spectral gap has been introduced.

## An actual metric ball lies in the local chart

The image of the closed parameter ball \(\overline B(0,r_0)\) is compact and embedded, because the chart is injective on the larger ball in (1). Its boundary is the image of the parameter sphere.

Any path from \(p\) that first exits \(\varphi_p(B(0,r_0))\) has, before its first exit, coordinate length at least \(r_0\). By (2), its intrinsic length is at least \(cr_0\). Hence

\[
B_g(p,cr_0)\subset\varphi_p(B(0,r_0)).
\tag{11}
\]

This is the needed link between a local recovery radius in parameter space and an intrinsic radius. No global injectivity of the entire gluing family, or comparison with distant parameter descriptions, is used.

## Injectivity from Jacobi estimates

Make a uniformly controlled linear coordinate change so that the metric at the chart center is the identity. Let

\[
E_p(v)=\varphi_p^{-1}(\exp_p v).
\]

For \(|v|<cr_0/2\), the entire radial geodesic remains inside the chart by (11). Parallel transport expressed in these coordinates differs from the identity by at most \(C_1G|v|\) for small \(|v|\), by its first-order equation and the uniform coordinate-speed bound from (2).

A Jacobi field describing the derivative of \(\exp_p\), expressed in a parallel frame, differs from its Euclidean value by at most \(C_2K|v|^2\). This follows by integrating the Jacobi equation twice, using \(|R(\cdot,\dot\gamma)\dot\gamma|\le K|v|^2\). Combining the two estimates gives

\[
\|DE_p(v)-1\|\le C_3\bigl(G|v|+K|v|^2\bigr).
\tag{12}
\]

Choose \(a>0\), independent of \(p\), small enough that \(a<cr_0/2\) and the right side of (12) is at most \(1/2\) on the tangent ball of radius \(a\). The mean-value formula on that convex tangent ball gives

\[
|E_p(v)-E_p(w)|\ge\tfrac12|v-w|.
\]

Thus \(\exp_p\) is injective and nonsingular on that ball. Completeness supplies minimizing geodesics to all points of distance less than \(a\), giving \(\operatorname{inj}_X(p)\ge a\). This proves the first assertion in (3) without a separate volume noncollapse theorem.

## Convexity radius

Choose a uniform \(r_*\) with

\[
4r_*<a,
\qquad
2r_*<\frac{\pi}{2\sqrt K}
\]

when \(K>0\); the second restriction is unnecessary when \(K=0\). For points in \(B_g(p,r_*)\), their unique minimizing geodesic has length less than \(2r_*<a\). Every point on it is within \(2r_*\) of \(p\). Hessian comparison gives positive Hessian for \(\tfrac12d(p,\cdot)^2\) on that larger ball. Convexity along the geodesic then places it inside the original ball. This proves strong convexity and the second assertion in (3).

The construction also supplies quantitative estimates, for \(d(y,z)\le r_*\),

\[
\operatorname{Hess}_y\tfrac12d(y,z)^2
=1+O(Kd(y,z)^2),
\qquad
d_z\log_y(z)=\operatorname{PT}_{z\to y}+O(Kd(y,z)^2).
\tag{13}
\]

Only curvature and the injectivity radius enter these first-derivative estimates.

## Intrinsic averaging and its derivative

Let \(f_i:U_i\to X\) be the local actual gluing maps on an abstract model, and let \(\rho_i\) be a finite subordinate partition of unity. Suppose all active images at a point lie within distance \(\varepsilon\ll r_*\) of one chosen active image. Define \(f\) as the unique minimizer, in their common small convex neighborhood, of

\[
\mathcal E_z(y)=\frac12\sum_i\rho_i(z)d(y,f_i(z))^2.
\tag{14}
\]

On a slightly larger convex ball containing the images, (13) makes the Hessian at least \(\tfrac12g\), while the gradient at the reference image has norm at most \(\varepsilon\). The outward derivative on the radius-\(4\varepsilon\) ball around that image is therefore positive. A minimizer exists inside, is unique, and depends smoothly on \(z\). Choosing another active reference image gives the same minimizer: the candidate balls lie in a common slightly larger convex neighborhood on which the energy is strictly convex. Its definition is intrinsic and therefore independent of a choice of target chart or reference image.

Let \(L\) bound the local differentials, let

\[
\Lambda=\sum_i\|d\rho_i\|,
\]

and suppose that, after parallel transport in the common convex ball, all local differentials differ from the reference one by at most \(\eta\). Differentiating

\[
\sum_i\rho_i\log_f(f_i)=0
\]

and using (13) gives

\[
\|Df-\operatorname{PT}_{f_0\to f}Df_0\|
\le C_4\bigl(\eta+K\varepsilon^2L+\varepsilon\Lambda\bigr).
\tag{15}
\]

The last term is precisely the partition-derivative error. If the lower differential bound for \(f_0\) is \(c_0>0\), making the right side less than \(c_0/2\) proves that the averaged map is a local diffeomorphism with a uniform lower bound. The upper bound follows from the same estimate.

Coordinate differential comparisons on an overlap can be converted to the parallel-transport comparison in (15) using (10); the additional error is \(O(G\varepsilon L)\). Thus the physical chart overlap estimates can be used after this explicit conversion.

If deck transformations, framing rotations or cluster permutations act by target isometries and permute the maps and weights compatibly, uniqueness of the mean makes (14) equivariant. No choice of a target chart or a preferred ordering survives in its definition.

## Application scope

The adaptive cover uses finitely many compact core families at fixed charge, even though their centers may be arbitrarily far apart. For each such family, the differential and local recovery notes give fixed chart radii and bounds independent of separation ratios. Taking the minimum of the radii and the maximum of the constants supplies (1)–(2) on the covered end. The remaining compact centered region has a finite smooth atlas with its own positive constants. The four parallel center/phase directions can be removed by uniform local product coordinates; the same argument then applies to the strongly centered cover.

This passage uses the actual local image-coverage and regularity conclusions already stated in those notes. If they have only been established for a narrower collection of partitions, the convexity conclusion initially applies to that covered region; an unproved all-partition coverage statement is not implicit here. All inputs required for the fixed-charge global conclusion are now explicit, and none is a smooth QFB compactification of the actual metric.

The intrinsic averaging estimate (15) supplies the target-space input requested in the overlap construction. Construction of the abstract model, its coherent domains and controlled partition, and the small overlap estimates remain separate. Once those are available, convexity no longer needs to be inserted as an unexplained additional hypothesis.

No repository input was changed and no commit was made. The physical curvature calculation was developed with the `alf_scaling` subagent; the chart-to-convexity argument was coordinated with `geometry_route`.
