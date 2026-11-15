# Weighted cohomology of the two-pair product fiber

For the product model of the charge-four $(2,2)$ fiber in the trivial deck character, the corrected weight calculation gives

\[
\operatorname{WH}_{\mathrm{QFC}}^j(Z_{22},\pm\epsilon)_0
\cong
\begin{cases}
\mathbb C,&j=0,1,8,9,\\
0,&\text{otherwise},
\end{cases}
\qquad 0<\epsilon<\frac12.
\tag{1}
\]

In particular, both degree four and the degree-five comparison group vanish. This removes the mixed compact-pair candidate of [the finite collision model](collision-complex.md) **inside the weighted product fiber**; one need not retain it as an outer boundary class.

The calculation uses the genuine product QFB compactification and a common QFC conformal factor. It does not replace the product by a product of factorwise cusp metrics. Applying (1) to the monopole compactification still uses the identification of its fiber with this product model, including its finite phase quotient. The separate zero-weight critical issue is stated at the end.

The subsequent [weighted induction](weighted-induction.md) generalizes the noncritical product calculation. [product-contraction.md](product-contraction.md) also gives a direct parameter-uniform primitive estimate for mixed top-factor forms.

## Geometric input

Let $X=\widetilde{\mathcal M}_2^0$ and let $a$ denote its order-two deck isometry. Put

\[
Y=X/\langle a\rangle=\mathcal M_2^0.
\]

The charge-two metric is a known ALF fibered-boundary metric. Topologically,

\[
Y\cong S^4\setminus\mathbb {RP}^2,\qquad
H^*(Y;\mathbb C)=\mathbb C[0],\qquad
H_c^*(Y;\mathbb C)=\mathbb C[4].
\tag{2}
\]

Its end is a circle fibration over $\mathbb {RP}^2$. The orientation local system of that circle is the sign representation: the total boundary is orientable and the base is not.

The product construction is supplied by Kottke–Rochon, *Products of manifolds with fibered corners*, [arXiv:2206.07262v3](https://arxiv.org/pdf/2206.07262). Theorem 4.13 describes the boundary fibrations; Proposition 6.4 supplies a total defining function; Theorem 6.6 proves that product QFB metrics lift to the ordered product. Equation (6.8) gives the radial metric formula used here.

For depth-one compactifications $\overline Y$, the nine-dimensional model is

\[
M=[\overline Y\times\overline Y;
\partial\overline Y\times\partial\overline Y]\times S^1.
\tag{3}
\]

The bracket denotes the real blowup of the product corner. The closed circle adds no boundary face. There are two disjoint side faces and one joint face. Each side has base $\mathbb {RP}^2$ and six-dimensional fiber

\[
F=Y\times T^2.
\tag{4}
\]

The joint face has fiber $T^3$. Its resolved base has the form

\[
[0,\pi/2]\times\mathbb {RP}^2\times\mathbb {RP}^2
\]

with the endpoint fibrations, and its associated stratified base is

\[
B=\mathbb {RP}^2*\mathbb {RP}^2
\cong S^5/(\mathbb Z_2\times\mathbb Z_2).
\tag{5}
\]

The two endpoint strata of this join are the side-face bases.

If $R_i=\rho_i^{-1}$ are the ALF radii, choose

\[
v=(\rho_1^{-2}+\rho_2^{-2})^{-1/2}
=(R_1^2+R_2^2)^{-1/2}.
\tag{6}
\]

Up to the standard compatible QFB equivalence, the product metric is

\[
g_B=dR^2+
R^2(d\vartheta^2+\sin^2\vartheta\,g_{B_1}
+\cos^2\vartheta\,g_{B_2})
+\kappa_1+\kappa_2+d\psi^2.
\tag{7}
\]

The QFC metric is $g_C=v^2g_B$, with the **same** factor $v$ on both internal spaces and the circle. The weight $\pm\epsilon$ below means the uniform multiweight, equivalently $v^{\pm\epsilon}$ for this choice of total defining function.

## The finite phase quotient

The phase quotient described in [the cluster calculation](cluster.md) gives, before the outer deck projection,

\[
Z=(X\times X\times S^1_\theta)/\langle h\rangle,
\qquad
h(u_1,u_2,\theta)=(au_1,au_2,\theta+\pi).
\]

A charge-four deck generator is represented by

\[
\delta(u_1,u_2,\theta)=(u_1,au_2,\theta+\pi/2).
\tag{8}
\]

Both the weight and the product metric are invariant under circle translation. Averaging over this circle is chain-homotopic to the identity on its weighted graph complex: the nonzero Fourier mode homotopy divides by its integer frequency and contracts with the circle vector field. The latter has QFC length bounded by a constant times $v$, so the homotopy is bounded.

On the circle-invariant complex, $\delta$-invariance forces even character on the second $X$ factor; $h$-invariance then forces even character on the first. Thus the global trivial-character weighted complex is chain-equivalent to the common-conformal-factor product on

\[
Y\times Y\times S^1.
\tag{9}
\]

Circle periods and finite quotients change metric constants, not the groups computed below. This justifies the use of $Y$ in (3)–(4) rather than retaining the odd charge-two harmonic class.

## Correct side-fiber weight calculation

The corrected charge-two table is derived in [the weight recalculation](weight-recalculation.md). With the source convention

\[
\|\omega\|_{x^uL^2}^2=\int x^{-2u}|\omega|^2\,d\operatorname{vol},
\]

the even-character fibered-cusp cohomology of $Y$ is

\[
\operatorname{WH}_{\mathrm{fc}}^j(Y,u)=
\begin{cases}
\mathbb C\text{ at }j=0,&-\frac32<u<-\frac12,\\
\mathbb C\text{ at }j=0,4,&-\frac12<u<\frac12,\\
\mathbb C\text{ at }j=4,&\frac12<u<\frac32.
\end{cases}
\tag{10}
\]

No equality endpoint is used in this calculation.

For the side fiber $F=Y\times T^2$, a compatible QFC metric is

\[
g_{F,C}=g_{Y,C}+x^2g_{T^2}.
\]

On torus harmonic degree $b$, the volume factor $x^2$ and form norm factor $x^{-2b}$ shift the charge-two weight to

\[
u=\epsilon+b-1.
\tag{11}
\]

The bounded nonzero Fourier contractions and the compact torus Hodge decomposition justify the warped-product decomposition. Equations (10)–(11) give, for either sign of $\epsilon$ with $0<|\epsilon|<1/2$,

\[
\begin{array}{c|c|c}
b&\text{charge-two degree retained}&\text{total degree}\\ \hline
0&0&0\\
1&0,4&1,5\text{, each of multiplicity }2\\
2&4&6.
\end{array}
\]

Therefore

\[
\operatorname{WH}_{\mathrm{QFC}}^j(F,\pm\epsilon)
=
\begin{cases}
\mathbb C,&j=0,6,\\
\mathbb C^2,&j=1,5,\\
0,&\text{otherwise}.
\end{cases}
\tag{12}
\]

In particular, both degrees three and four vanish. These are exactly the exceptional degrees needed at the six-dimensional side fiber: degree three for positive weight, and degree four for negative weight.

This calculation also explains the failure of the separated marked-pair representative. A compact degree-four form in one internal factor, tensored with a constant in the other, has squared QFC norm proportional to $R\,dR$ as the second factor escapes. Its apparent factorwise cohomology cannot be used in the common-conformal-factor product.

## Local cone calculation and the coefficient attachment

Apply Kottke–Rochon's local weighted cone theorem, source label [wl2.26](../input/arxiv-2103.16655v3/source/QFBL2.tex), to (3).

At a side face, the cutoff is $j<3\mp\epsilon$. Equation (12) leaves precisely degrees zero and one, of ranks one and two. The exceptional comparison hypothesis is automatic because the relevant source group is zero.

At the joint face, the compact fiber is $T^3$, and the cutoff is $j<3/2\mp\epsilon$. Again only degrees zero and one remain, now of ranks one and three. The compact-fiber comparison is ordinary cohomology, so there is no additional injection issue.

Thus the boundary restriction of the weighted complex has cohomology sheaves only in degrees zero and one. These sheaves can be identified, including their side attachment.

Write $G=\langle\sigma_1,\sigma_2\rangle\cong\mathbb Z_2^2$, with characters $\chi_i(\sigma_j)=(-1)^{\delta_{ij}}$. On

\[
S^5\subset\mathbb R^3\oplus\mathbb R^3,
\]

the two generators reverse the corresponding vector. The joint torus degree-one representation is

\[
W=\mathbf1\oplus\chi_1\oplus\chi_2:
\tag{13}
\]

the first line is the additional phase circle, and the other two are the ALF circle orientations.

At the endpoint where the second vector vanishes, the point stabilizer is $\langle\sigma_2\rangle$. The invariant subspace of $W$ is $\mathbf1\oplus\chi_1$, exactly the two circle classes in the corresponding side fiber. The collapsed internal $Y$ contributes no ordinary degree-one class. The other endpoint behaves symmetrically. The natural restriction of the bounded circle forms gives these invariant projections, so this is not merely a match of ranks.

Consequently, with $\pi:S^5\to B$, the two cohomology sheaves are

\[
\mathscr H^0=(\pi_*\mathbb C)^{G}=\mathscr E_0,
\qquad
\mathscr H^1=(\pi_*\mathbb C\otimes W)^G=\mathscr E_W.
\tag{14}
\]

Possible torus-curvature extension data between these sheaves are allowed. The global calculation next does not require that the derived boundary complex split as a direct sum.

## Boundary and global cohomology

Finite averaging gives

\[
H^b(B;\mathscr E_\rho)
\cong(H^b(S^5;\mathbb C)\otimes\rho)^G.
\]

The orientation character of $S^5$ is $\chi_1\chi_2$. It occurs in neither $\mathbf1$ nor $W$. Hence

\[
H^b(B;\mathscr E_0)=
\begin{cases}\mathbb C,&b=0,\\0,&b>0,\end{cases}
\qquad
H^b(B;\mathscr E_W)=
\begin{cases}\mathbb C,&b=0,\\0,&b>0.\end{cases}
\tag{15}
\]

The hypercohomology spectral sequence for (14) has just two nonzero entries, in total degrees zero and one. There is no possible curvature differential between them, because such a differential has total degree one but must also satisfy the spectral-sequence bidegree, and its higher-base-degree target vanishes. The boundary hypercohomology is therefore $\mathbb C$ in degrees zero and one only.

On the interior product (9), equation (2) and compact-support Künneth give

\[
H_c^j(Z_{22})_0=
\begin{cases}\mathbb C,&j=8,9,\\0,&\text{otherwise}.\end{cases}
\tag{16}
\]

The relative long exact sequence for the weighted sheaf complex now proves (1). In degrees zero and one the boundary map is an isomorphism; in degrees eight and nine the compact-support map is an isomorphism. Every other degree vanishes. In particular,

\[
\operatorname{WH}_{\mathrm{QFC}}^4(Z_{22},\pm\epsilon)_0
=\operatorname{WH}_{\mathrm{QFC}}^5(Z_{22},\pm\epsilon)_0=0.
\tag{17}
\]

The low-degree comparison is natural. The constant represents degree zero, and the global degree-one class in (15) is precisely the extra relative phase $d\theta_0$, the invariant line of $W$. Its period is nonzero on the ordinary circle generator, so

\[
\operatorname{WH}^j_{\mathrm{QFC}}(Z_{22},\pm\epsilon)_0
\longrightarrow H^j(Z_{22})_0
\]

is an isomorphism for $j=0,1$. Interchanging the two outer charge-two clusters reverses their relative phase. Thus the degree-one line has exchange-sign monodromy over the outer $\mathbb {RP}^2$ base, while degree zero is trivial. This is the natural residual phase representation needed when the fiber is inserted into the charge-four boundary complex.

The conclusion is stable under compatible uniformly equivalent product QFB metrics with the same weight equivalence. It is an explicit noncritical weighted product calculation, not a tensor-product assertion for cusp metrics.

## The zero-weight qualification

The side-fiber table (12) remains valid at weight zero: its shifted charge-two weights are $-1,0,1$, which avoid the charge-two thresholds. The side fiber itself has compact boundary fiber $T^3$, so its QFC Hodge complex has closed range in this case. In particular its degree-three harmonic coefficient space vanishes.

At the **outer** side cone, however, the six-dimensional fiber has the integer critical value $j=3$ at zero weight. The printed statement of the KR local cone theorem excludes that weight without regard to whether the corresponding fiber cohomology vanishes. Its zero-weight odd-fiber corollary cannot be applied directly because this side fiber is even dimensional.

If the local cone theorem is extended to a critical degree with a uniformly bounded fiber contraction and no degree-three fiber cohomology, the same proof above gives the zero-weight version of (1), including $\operatorname{WH}^5(Z_{22},0)_0=0$. The required extension must control the contraction on the truncated product domain $v<\delta w(z)$, not only on a rectangular product. This note does not infer it from continuity in $\epsilon$ or from vanishing at the two neighboring weights.

The noncritical result (17) already settles the product fiber's positive-weight exceptional comparison. A zero-weight argument for the actual monopole harmonic kernel remains a separate step unless another weighted-to-harmonic comparison is supplied.
