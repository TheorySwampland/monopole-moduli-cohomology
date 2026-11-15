# Local recovery of a gluing chart

Research date: 2026-11-15, fourth batch. This note supplies a quantitative gauge-slice and kernel-coordinate argument turning the global small-distance assertion in [reconstruction.md](reconstruction.md) into local membership in the exact gluing family. It uses the physical right inverse from [minimum-separation.md](minimum-separation.md), and the full differential and uniform local \(C^2\) bounds from [gluing-differential.md](gluing-differential.md). These component derivations and their combination await independent review.

The result concerns local image coverage and local uniqueness in a fixed normalized parameter chart. It does not identify distant parameter descriptions, prove a global injectivity theorem, or settle the centered/deck-compatible overlap needed by the research problem.

## Uniform data

Let \(q=(A,\Phi)\) be an exact glued monopole in the family under consideration. Work on physical \(\mathbb R^3\). Assume uniform bounds

\[
\|\Phi\|_\infty\le C_0,\qquad
\|F_A\|_\infty+\|F_A\|_3+\|d_A\Phi\|_3\le C_0.
\tag{1}
\]

For the fixed-charge exact family, the \(L^3\) bounds also follow by interpolation from a uniform curvature supremum and the fixed \(L^2\) energy. Since \(*F_A=d_A\Phi\), the two curvature/derivative bounds are linked. The higher-regularity correction construction in the differential note supplies such bounds on the constructed family.

Let \(D_q\) denote the infinitesimal framed gauge action, with a fixed consistent choice of signs:

\[
D_q u=(d_Au,[\Phi,u]).
\]

Changing both action signs does not affect the argument. Its nonnegative scalar Laplacian is

\[
B_q=D_q^*D_q=\nabla_A^*\nabla_A-\operatorname{ad}(\Phi)^2.
\tag{2}
\]

For configuration differences set

\[
X_q=H^1_A(\Lambda^1\oplus\Lambda^0;\operatorname{ad}P),
\qquad
\|a\|_{X_q}=\|a\|_2+\|\nabla_Aa\|_2.
\]

The full gauge-fixed linearization at \(q\) is denoted by \(L_q\), and its \(L^2\) kernel by \(H_q\). The physical inverse already constructed has

\[
Q_q:Y\longrightarrow X_q,\qquad
Y=L^2\cap L^{6/5},\qquad
L_qQ_q=1,\qquad
\operatorname{ran}Q_q\perp H_q,
\qquad \|Q_q\|\le C_1.
\tag{3}
\]

There is no assumption of a positive unweighted \(L^2\) spectral gap for \(B_q\) or \(L_q\).

## A based Sobolev gauge algebra

First complete compactly supported smooth adjoint-valued functions in the energy norm

\[
\|u\|_{\mathcal E_q}=\|D_qu\|_2.
\]

Kato's inequality and the Euclidean Sobolev inequality give

\[
\|u\|_6\le S\|\nabla_Au\|_2
\le S\|u\|_{\mathcal E_q}.
\tag{4}
\]

In particular, nonzero constant asymptotic phases are excluded. They are moduli parameters, not elements of this gauge algebra.

Use the stronger gauge space

\[
\mathcal U_q=\{u\in\mathcal E_q:\nabla_A^2u\in L^2\},
\qquad
\|u\|_{\mathcal U_q}=\|D_qu\|_2+\|\nabla_A^2u\|_2.
\tag{5}
\]

By (1) and (4), this norm controls the \(H^1_A\) norm of \(D_qu\), since

\[
\|\nabla_A[\Phi,u]\|_2
\le C\bigl(\|d_A\Phi\|_3\|u\|_6
+\|\Phi\|_\infty\|\nabla_Au\|_2\bigr).
\]

Apply Kato–Sobolev also to \(\nabla_Au\). Then

\[
\|\nabla_Au\|_6\le C\|\nabla_A^2u\|_2.
\]

The scalar Gagliardo–Nirenberg inequality applied to \(|u|\) gives

\[
\|u\|_\infty
\le C\|u\|_6^{1/2}\|d|u|\|_6^{1/2}
\le C\|u\|_{\mathcal U_q}.
\tag{6}
\]

Moreover \(|u|\in W^{1,6}\) is uniformly continuous. Its \(L^6\) integrability forces \(|u(x)|\to0\) uniformly as \(|x|\to\infty\): otherwise uniformly sized disjoint balls around a sequence of nonvanishing values contradict integrability. Hence

\[
g=\exp u\longrightarrow1
\quad\text{uniformly at infinity}.
\tag{7}
\]

This gives a genuine small based Sobolev gauge. It is stronger than a formal exponential of a homogeneous \(H^1\) section, which would not by itself control the pointwise exponential. A separate argument below recovers the original smooth framing after exact equality of smooth monopoles has been proved.

## Scalar inverse with two derivatives

For \(a\in X_q\), solve weakly

\[
B_qu=D_q^*a.
\tag{8}
\]

The variational equation

\[
\langle D_qu,D_qv\rangle=\langle a,D_qv\rangle
\]

has a unique solution in \(\mathcal E_q\), and

\[
\|D_qu\|_2\le\|a\|_2.
\tag{9}
\]

This is Lax–Milgram in the energy completion, not inversion of \(B_q\) as a bounded operator on unweighted \(L^2\). The source also belongs to \(L^2\):

\[
\|D_q^*a\|_2\le C\|a\|_{X_q}.
\]

The covariant second-derivative estimate needed here is

\[
\|\nabla_A^2u\|_2
\le C\bigl(\|B_qu\|_2+\|D_qu\|_2\bigr).
\tag{10}
\]

For completeness, commuting two covariant derivatives and integrating by parts bounds the difference between \(\|\nabla_A^2u\|_2^2\) and \(\|\nabla_A^*\nabla_Au\|_2^2\) by terms controlled by

\[
C\|F_A\|_\infty\|\nabla_Au\|_2^2
+C\|F_A\|_3\|u\|_6\|\nabla_A^2u\|_2.
\]

Terms containing a derivative of curvature can be integrated once more to obtain these expressions; an \(L^2\) bound for \(u\) is unnecessary. Absorb the final Hessian factor and use (4). Finally,

\[
\|\nabla_A^*\nabla_Au\|_2
\le\|B_qu\|_2+C\|[\Phi,u]\|_2.
\]

These estimates prove (10), initially with cutoffs and then by weak regularity and exhaustion. Consequently

\[
R_q:=B_q^{-1}D_q^*:X_q\longrightarrow\mathcal U_q,
\qquad \|R_q\|\le C.
\tag{11}
\]

All constants depend only on the uniform bounds already specified, not cluster separation ratios.

## Nonlinear Coulomb slice

In the action convention compatible with \(D_q\), write

\[
\exp(u)\cdot(q+a)-q=a+D_qu+N_q(a,u).
\tag{12}
\]

For small \(\|u\|_{\mathcal U_q}\), the usual integral expression for differentiation of the exponential and Sobolev multiplication give

\[
\|N_q(a,u)\|_{X_q}
\le C\bigl(\|u\|_{\mathcal U_q}^2
+\|a\|_{X_q}\|u\|_{\mathcal U_q}\bigr).
\tag{13}
\]

The corresponding Lipschitz bound holds in \(u\), and the map is twice continuously differentiable on fixed small balls with uniform constants. The derivative products are controlled, for example, by

\[
\|[u,\nabla_Aa]\|_2\le C\|u\|_\infty\|\nabla_Aa\|_2,
\qquad
\|[\nabla_Au,a]\|_2\le C\|\nabla_Au\|_6\|a\|_3,
\]

and similarly for \(\nabla_Au\,D_qu\). Terms involving \(d_A\Phi\,u^2\) use its \(L^3\) bound, one \(L^6\) factor, and one \(L^\infty\) factor. This is why the gauge space in (5), rather than only its energy part, is used.

The Coulomb condition relative to \(q\) is

\[
D_q^*\bigl(\exp(u)\cdot(q+a)-q\bigr)=0.
\]

Using (11), it becomes the fixed-point equation

\[
u=-R_q\bigl(a+N_q(a,u)\bigr).
\tag{14}
\]

For \(\|a\|_{X_q}\le\epsilon_0\), where \(\epsilon_0\) is uniform, this is a contraction on a ball \(\|u\|_{\mathcal U_q}\le C\epsilon_0\). The resulting sliced difference \(S_q(a)\) satisfies

\[
D_q^*S_q(a)=0,
\qquad \|S_q(a)\|_{X_q}\le C\|a\|_{X_q}.
\tag{15}
\]

It depends \(C^2\)-smoothly on \(a\). At zero,

\[
DS_q(0)=1-D_qR_q,
\tag{16}
\]

the \(L^2\)-orthogonal projection to the linear Coulomb slice. For smooth solutions, interior elliptic regularity makes the gauge and sliced fields smooth on \(\mathbb R^3\).

## Kernel coordinates of the exact family

Now fix \(q_0=\Psi(t_0)\), an exact glued monopole. Use normalized parameter coordinates \(t\in\mathbb R^{4k}\) in a fixed-radius ball about \(t_0\), with the phase-bundle transport specified in the differential note. Assume its derived estimates:

\[
\|D\Psi\|_{X_{q_0}}+\|D^2\Psi\|_{X_{q_0}}\le C_2,
\tag{17}
\]

and that the horizontal differential at \(t_0\) is an isomorphism onto \(H_{q_0}\), with

\[
c_2|v|\le\|D\Psi(t_0)v\|_{L^2,\mathrm{horizontal}}
\le C_2|v|.
\tag{18}
\]

The finite-dimensional kernel lies in \(X_{q_0}\), with a uniform estimate \(\|h\|_{X_{q_0}}\le C\|h\|_2\). This follows from the Weitzenböck formula for \(L_{q_0}^*L_{q_0}\) and (1). Hence the orthogonal projection \(P_H\) to \(H=H_{q_0}\) is uniformly bounded in the norms needed below.

Gauge-fix the family into the single slice at \(q_0\):

\[
F(t)=S_{q_0}\bigl(\Psi(t)-q_0\bigr),
\qquad \kappa(t)=P_HF(t).
\tag{19}
\]

Equation (16) identifies \(D\kappa(t_0)\) with the horizontal differential in (18). Equations (13), (17) give a uniform Lipschitz bound for \(D\kappa\). The quantitative finite-dimensional inverse function theorem therefore gives uniform radii \(\delta,\eta>0\) such that \(\kappa\) is one-to-one on the parameter ball of radius \(\delta\), and its image contains the \(H\)-ball of radius \(\eta\). The radii depend on \(c_2,C_2\) and the slice constants, not on separation ratios.

Thus every sufficiently small kernel coordinate of a nearby actual solution is achieved by the exact gluing family.

## Uniqueness after matching the kernel

Let \(q_0+a_{\mathrm{raw}}\) be any actual monopole with sufficiently small \(X_{q_0}\) difference. Apply (15) and put

\[
a=S_{q_0}(a_{\mathrm{raw}}).
\]

Choose \(t\) using (19) so that \(P_HF(t)=P_Ha\), and set

\[
b=a-F(t).
\]

Then \(b\perp H\), and both \(a\) and \(F(t)\) satisfy the same Coulomb condition. Because both configurations are exact solutions, subtraction of their equations gives

\[
L_{q_0}b=-\bigl(\mathcal N_{q_0}(a)-\mathcal N_{q_0}(F(t))\bigr),
\tag{20}
\]

where \(\mathcal N_{q_0}\) is the quadratic Bogomolny nonlinearity, with zero gauge component. Physical-space Sobolev multiplication gives

\[
\|\mathcal N_{q_0}(a)-\mathcal N_{q_0}(F(t))\|_Y
\le C\bigl(\|a\|_{X_{q_0}}+\|F(t)\|_{X_{q_0}}\bigr)\|b\|_{X_{q_0}}.
\tag{21}
\]

Here the \(L^2\) estimate uses \(H^1\hookrightarrow L^4\), and the \(L^{6/5}\) estimate uses \(H^1\hookrightarrow L^{12/5}\).

By (3),

\[
b=Q_{q_0}L_{q_0}b.
\]

Indeed, the difference between the two sides belongs to \(H\), while both sides are orthogonal to \(H\). Combining this equality with (20)–(21) gives

\[
\|b\|_{X_{q_0}}
\le C\bigl(\|a\|_{X_{q_0}}+\|F(t)\|_{X_{q_0}}\bigr)\|b\|_{X_{q_0}}.
\]

Shrink the uniform neighborhood so that the coefficient is less than one. Then \(b=0\). Consequently the actual monopole is gauge-equivalent to \(\Psi(t)\).

This argument uses uniqueness around an exact base point. It does not require the reconstructed difference to begin in the right-inverse range of the approximate pregluing operator.

## Recovery of the original framing

The gauge transformations used for the slice were constructed in the based Sobolev group and tend uniformly to the identity. At the end of the argument their composition is an exact gauge equivalence between two smooth framed monopoles. Its first-order gauge-equivalence equation makes it smooth in the interior.

At infinity, choose smooth radial gauges for both original framed configurations. Their radial components have the decay required to solve the radial gauge ODE with identity boundary value; in the inverse-radius coordinate this is a smooth ODE. In those radial gauges, the equivalence satisfies \(\partial_r g=0\). Since \(g\to1\), it is identically one on that exterior radial collar. Returning to the original gauges shows that the equivalence extends smoothly to infinity with identity boundary value and belongs to the original framed gauge class.

This final upgrade avoids asserting that every element of \(\mathcal U_q\) automatically has the full smooth radial asymptotic expansion required by the original configuration space.

## Consequence for actual end coverage

The argument proves the following local recovery statement under (1), (3), (17), and (18): there exists a uniform \(\epsilon_*>0\) such that every exact monopole within physical \(H^1\) distance \(\epsilon_*\) of an exact glued monopole is represented by a unique parameter in its fixed small normalized gluing chart, modulo the framed gauge equivalence just constructed.

The reconstruction note gives arbitrary small \(H^1\) distance to a pregluing background. The correction from that background to the exact glued monopole is \(O(r^{-1/2})\) in the same norm. Thus sufficiently large minimum separation puts the reconstructed monopole within \(\epsilon_*\) of the exact family. The local recovery theorem then places it in that family's image.

Together with the adaptive finite cover, the estimates therefore provide a proposed actual end-coverage argument with core-dependent but ratio-independent separation thresholds. This is stronger than constructing glued examples. The remaining geometric tasks concern global compatibility: identifying all finite ambiguities between parameter descriptions, making the strong-centered/deck endpoint exact, and transferring the controlled local phase action consistently across overlaps. Local uniqueness here only compares parameters within the specified small chart; it does not settle those global identifications.
