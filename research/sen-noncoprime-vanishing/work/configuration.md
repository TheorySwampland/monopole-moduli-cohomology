# Configuration cohomology in the primitive cluster model

The ordinary configuration-space term proposed at the end of [the cluster exploration](cluster.md) does **not** vanish throughout the allowed range. Its first nonzero term occurs for six primitive clusters:

\[
\dim\left(H^8(\operatorname{Conf}_6(\mathbb R^3);\mathbb C)
\otimes\Lambda^2V_6\right)^{S_6}=3,
\qquad 2<\frac{6-1}{2}.
\]

Here $V_d$ is the standard $(d-1)$-dimensional representation of $S_d$. In fact, for every $d\geq6$,

\[
\dim\left(H^{2d-4}(\operatorname{Conf}_d(\mathbb R^3))
\otimes\Lambda^2V_d\right)^{S_d}
=2\left\lfloor\frac{d-1}{2}\right\rfloor-1.
\tag{1}
\]

This rules out a general vanishing argument based only on the open configuration space, permutation symmetry, and the proposed cone cutoff. It does not contradict Sen vanishing: the actual boundary complex must also impose its extension across collision strata and its metric integrability conditions. The computation makes that missing comparison substantive.

[The angular-extension note](angular-extension.md) computes a finite-quotient middle extension that removes these ordinary-cohomology terms. Its identification with the coupled monopole QFC complex remains unproved.

## Object and source

Write $C_d=\operatorname{Conf}_d(\mathbb R^3)$ for the ordered configuration of $d$ distinct points, and $B_d=C_d/S_d$. Removing the center and fixing the overall positive scale gives an $S_d$-equivariantly homotopy equivalent space: the removed factors are $\mathbb R^3$ and $\mathbb R_{>0}$. For an $S_d$ representation $W$, the associated local system on $B_d$ has ordinary cohomology

\[
H^b(B_d;W)\cong\left(H^b(C_d;\mathbb C)\otimes W\right)^{S_d}.
\tag{2}
\]

All representations considered here are self-dual, so the convention of using $W$ or $W^*$ in the associated bundle does not change the dimensions.

The primary representation-theoretic source is Hersh–Reiner, *Representation Stability for Cohomology of Configuration Spaces in $\mathbb R^d$*, [author PDF](https://www-users.cse.umn.edu/~reiner/Papers/configspaces_IMRN.pdf), [arXiv:1505.04196](https://arxiv.org/abs/1505.04196), DOI [10.1093/imrn/rnw060](https://doi.org/10.1093/imrn/rnw060). Definition 2.6, equations (24)–(25), defines the higher Lie modules; Theorem 2.7 identifies the odd-dimensional configuration cohomology with these modules. Theorem 2.17, equation (32), gives the generating function used in the code. The configuration-space identification is attributed there to Sundaram–Welker, Theorem 4.4(iii), DOI [10.1090/S0002-9947-97-01565-1](https://doi.org/10.1090/S0002-9947-97-01565-1).

The formulas below are deductions from that representation identity. They apply to ordinary cohomology of the open configuration space. They do not identify the intersection, weighted, or reduced $L^2$ cohomology of a resolved collision space.

## Representation formula

Let $L_r=\operatorname{Ind}_{C_r}^{S_r}\chi_r$ be the multilinear free Lie representation, where $\chi_r$ is a primitive character of the cyclic group. If a partition $\lambda$ has $m_r$ parts of size $r$, its higher Lie module has Frobenius characteristic

\[
\operatorname{ch}L_\lambda=\prod_{r\geq1}h_{m_r}[\ell_r],
\qquad
\ell_r=\operatorname{ch}L_r
=\frac1r\sum_{s\mid r}\mu(s)p_s^{r/s}.
\tag{3}
\]

For ambient dimension three,

\[
H^{2j}(C_d;\mathbb C)
\cong\bigoplus_{\substack{\lambda\vdash d\\ \ell(\lambda)=d-j}}L_\lambda,
\qquad H^{2j+1}(C_d;\mathbb C)=0.
\tag{4}
\]

The symmetric powers $h_{m_r}$ in (3) are essential: equal-sized blocks are interchanged symmetrically. The sign in the calculation below instead comes from taking an exterior power of $V_d$.

The proposed target term has base degree

\[
b=2d-2-a,\qquad 0\leq a<\frac{d-1}{2}.
\tag{5}
\]

Odd $a$ gives odd $b$ and hence vanishing by (4). For $a=2s$, the contributing partitions have

\[
j=d-1-s,\qquad \ell(\lambda)=s+1.
\tag{6}
\]

Thus the computation can be organized by a small number of blocks even when $d$ is large. At $a=0$, (4) reduces to $L_d$, which has no invariant vector for $d>1$.

## Proof of the first nonzero term

Frobenius reciprocity gives an elementary hook formula. An $r$-cycle has eigenvalues $\zeta,\zeta^2,\ldots,\zeta^{r-1}$ on $V_r$, where $\zeta=e^{2\pi i/r}$. Therefore

\[
\langle L_r,\Lambda^a V_r\rangle
=\#\left\{A\subset\{1,\ldots,r-1\}:|A|=a,\quad
\sum_{i\in A}i\equiv1\pmod r\right\}.
\tag{7}
\]

Replacing the primitive character by its dual changes $1$ to $-1$ and leaves this count unchanged. In particular,

\[
\langle L_r,V_r\rangle=1,\qquad
\langle L_r,\Lambda^2V_r\rangle
=\left\lfloor\frac{r-2}{2}\right\rfloor
\quad(r\geq2).
\tag{8}
\]

For $a=2$, equation (6) leaves exactly the two-block partitions of $d$. Their contributions are as follows.

* For type $(d-1,1)$, restriction gives $V_d=V_{d-1}\oplus\mathbf1$. Thus $\Lambda^2V_d=\Lambda^2V_{d-1}\oplus V_{d-1}$, contributing $\lfloor(d-1)/2\rfloor$.
* For an unequal pair $r+s=d$ with $r,s\geq2$, restriction gives $V_d=V_r\oplus V_s\oplus\mathbf1$. In $\Lambda^2V_d$, only $V_r\otimes V_s$ can pair with $L_r\otimes L_s$, because neither Lie factor has invariants. Its multiplicity is one by (8). There are $\lfloor(d-3)/2\rfloor$ such pairs.
* For an equal pair $r=r$, the corresponding cross term in $\Lambda^2(V_r\oplus V_r)$ changes by **minus** the flip when the blocks are exchanged. The two Lie factors in $h_2[\ell_r]$ exchange by the ordinary flip. Each standard representation occurs once, so these exchange signs disagree and the contribution is zero.

Adding these contributions proves (1), in fact for every $d\geq3$ where the exterior degree exists. The strict cutoff admits $a=2$ exactly when $d\geq6$. For $2\leq d\leq5$, only $a=0$ or odd $a$ is permitted, and both vanish. This proves that $d=6$ is the first possible term, without relying on finite enumeration.

For $d=6$, the nonzero contributions are two from the partition $(5,1)$ and one from $(4,2)$; $(3,3)$ contributes zero.

## Exact generating computation

The full coefficient calculation uses

\[
\mathcal F(u;p_1,p_2,\ldots)
=\sum_{d,j}\operatorname{ch}H^{2j}(C_d)\,u^{d-j}
=\prod_{\ell\geq1}(1-p_\ell)^{-A_\ell(u)},
\qquad
A_\ell(u)=\frac1\ell\sum_{r\mid\ell}\mu(r)u^{\ell/r}.
\tag{9}
\]

For a permutation of cycle type $\lambda$, the exterior character satisfies

\[
\sum_{a=0}^{d-1}\operatorname{tr}(\sigma\mid\Lambda^aV_d)t^a
=\frac{\prod_{\ell\in\lambda}(1-(-t)^\ell)}{1+t}.
\tag{10}
\]

Consequently the exact multiplicity is

\[
M(d,j,a)=
[x^d u^{d-j}t^a]\,
\frac{\mathcal F\bigl(u;\ p_\ell=x^\ell(1-(-t)^\ell)\bigr)}{1+t}.
\tag{11}
\]

The degree-zero-in-$x$ term is irrelevant because $d\geq1$. Formula (11) avoids constructing the large matrices of the full configuration representation.

[The program](configuration/character.py) expands the logarithm of (9) and exponentiates it using exact rational arithmetic. It also requires extracted multiplicities to be nonnegative integers. [The stored output](configuration/result.json) covers $2\leq d\leq24$, including the equality case of the cutoff separately.

Each run also compares the entire computed $a=2$ family with the independent two-block formula (1), and checks the two direct triple-cluster standard-representation multiplicities. The output records the checked range. These checks validate those specified parts of the calculation; they do not constitute a proof of every higher-exterior-degree row. From the repository root:

    uv run research/sen-noncoprime-vanishing/work/configuration/character.py --maximum 24 --output research/sen-noncoprime-vanishing/work/configuration/result.json

Some strict-cutoff values are:

| $d$ | $a=0$ | $a=2$ | $a=4$ | $a=6$ |
| --- | --- | --- | --- | --- |
| 2–5 | 0 | Excluded | Excluded | Excluded |
| 6 | 0 | 3 | Excluded | Excluded |
| 7 | 0 | 5 | Excluded | Excluded |
| 8 | 0 | 5 | Excluded | Excluded |
| 9 | 0 | 7 | Excluded | Excluded |
| 10 | 0 | 7 | 36 | Excluded |
| 11 | 0 | 9 | 60 | Excluded |
| 12 | 0 | 9 | 84 | Excluded |
| 13 | 0 | 11 | 124 | Excluded |
| 14 | 0 | 11 | 164 | 362 |
| 15 | 0 | 13 | 222 | 639 |
| 16 | 0 | 13 | 282 | 1036 |

All permitted odd $a$ have zero multiplicity. Higher positive rows are computational results from (11); the family $a=2$ has the separate proof above.

## Triple collision and the curvature class

The critical triple-cluster calculation needs a degree shifted by the radial complex, so it is not the $a=1,b=3$ row of (5). In this case

\[
H^2(C_3)=V_3\oplus\operatorname{sgn},\qquad
H^4(C_3)=V_3,
\]

and therefore

\[
H^2(B_3;V_3)\cong\mathbb C,\qquad
H^4(B_3;V_3)\cong\mathbb C.
\tag{12}
\]

The first equality can be seen directly from the three oriented edge classes $e_{12},e_{13},e_{23}$, with $e_{ji}=-e_{ij}$. They span $\Lambda^2\mathbb C^3=V_3\oplus\operatorname{sgn}$.

Writing $\varepsilon_i$ for the standard coordinate vectors, a nonzero invariant representative is

\[
\Theta=\sum_{i<j}e_{ij}\otimes(\varepsilon_i-\varepsilon_j).
\tag{13}
\]

It is proportional to the Gibbons–Manton curvature vector. To examine the formal torus-bundle transgression, let $t_i$ be the relative torus generators with $\sum_it_i=0$, and put $c_i=\sum_{j\ne i}e_{ij}$. Up to the common magnetic-charge factor, the model differential is $D(t_i)=c_i$ and $D(e_{ij})=0$. Then $\Theta=\sum_i c_i t_i$, and

\[
D\Theta=\sum_i c_i^2=0.
\tag{14}
\]

Indeed, with $A=e_{12},B=e_{13},C=e_{23}$, the Arnold relation is $AB-AC+BC=0$, and $\sum_i c_i^2=2(AB-AC+BC)$. There is no incoming invariant in $H^0(C_3)\otimes\Lambda^2V_3$, since $\Lambda^2V_3=\operatorname{sgn}$. Thus this particular class is not removed by the first torus transgression on the open configuration space.

Its collision residue is nonzero. On a small normal two-sphere around the collision $x_i=x_j$, normalize $\int e_{ij}=1$. The other edge classes have zero residue, so

\[
\operatorname{Res}_{ij}\Theta=\varepsilon_i-\varepsilon_j.
\tag{15}
\]

For the ordinary three-dimensional conic normal metric, an angular representative $e_{ij}$ has norm of order $\rho^{-2}$ and radial volume $\rho^2\,d\rho$, giving divergent squared integral $\int_0^\epsilon\rho^{-2}\,d\rho$. This calculation explains why an ordinary cohomology class can disappear when one imposes a collision extension. The actual QFC fiber weights and torus degeneration must be included before using this estimate as an analytic assertion about monopoles.

## Six-cluster curvature bound

The same exact character computation gives the following dimensions of the invariant spaces around the first positive term:

\[
\underbrace{\left(H^6(C_6)\otimes\Lambda^3V_6\right)^{S_6}}_{\dim=3}
\xrightarrow{D}
\underbrace{\left(H^8(C_6)\otimes\Lambda^2V_6\right)^{S_6}}_{\dim=3}
\xrightarrow{D}
\underbrace{\left(H^{10}(C_6)\otimes V_6\right)^{S_6}}_{\dim=1}.
\tag{16}
\]

If one simply truncates the relative torus degree by $a<5/2$, the incoming term is removed. The outgoing map can have rank at most one, leaving a kernel of dimension at least two. Thus even the first Gibbons–Manton curvature differential cannot make this naively truncated open-configuration complex vanish. The exact ranks of the maps in (16) are not needed for this conclusion and have not been computed here.

The relevant continuation is to compute the extension and residue maps at collision strata, or a replacement sheaf that carries the actual weighted local complex. A general theorem eliminating the bare invariant terms is false; any successful all-$d$ argument must explain how those additional boundary data remove or pair the explicit classes found here.
