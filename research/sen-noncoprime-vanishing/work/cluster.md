# Cluster resonance and exchange parity

The bounded-torus argument isolates the unresolved boundary channels by the integer $d=\gcd(k,p)$. Its surviving integer partitions are exactly the partitions of $d$, multiplied by $q=k/d$. In particular, $d=2$ has one surviving face, $(q,q)$, and no surviving proper refinement. An explicit phase quotient shows that the product of its two primitive internal harmonic forms is exchange-even, whereas adjoining the relative circle one-form makes it exchange-odd. These are algebraic statements about the cluster model; their application to the actual $L^2$ complex retains the metric and gluing hypotheses announced in Fritzsch–Kottke–Singer (FKS).

The proposed general-$d$ coefficient calculation at the end of this note has now been carried out in [configuration.md](configuration.md). It has nonzero strict-cutoff terms starting at $d=6$, so permutation symmetry and that cutoff alone do not prove vanishing. [critical.md](critical.md) identifies the role of collision residues in the first critical case.

## Source and status

* [FKS, §4.1 and §6](../input/arxiv-1811.00601v2/source/mcasc.tex) fixes the strongly centered cover through the resultant, the deck action, and the group $G_a$ used below. The exact locations are the resultant description around source lines 1565–1585 and the group and homotopy argument around lines 2410–2420.
* FKS §4.3, equation `e22.7.10.18`, defines the Gibbons–Manton circle bundles; §4.4 describes their permutation lift. These provide the bundle model for the exchange calculation. The full metric compactification remains an announced geometric input.
* [Hitchin, Theorem 3 and §3.1](https://arxiv.org/pdf/math/9909002) supplies the linear-growth isometry principle and an explicit Taub–NUT harmonic form. The exterior calculations below are direct calculations, rather than a vanishing theorem inferred from that reference.

The resonance lemma, phase quotient, and displayed product-model computations below have complete elementary derivations. A comparison between these models and the full monopole Hodge complex has not been established here. The target all-$k$ vanishing proposition remains unresolved.

## Resonance lemma

Let $a=(k_1,\ldots,k_n)$ be a proper integer partition of $k$, with $n\geq2$, and write

\[
g_a=\gcd(k_1,\ldots,k_n),\qquad d=\gcd(k,p),\qquad q=k/d.
\]

FKS uses the compact group

\[
G_a=\left\{(z_1,\ldots,z_n)\in(S^1)^n:\prod_jz_j^{k_j}=1\right\},
\qquad \pi_0(G_a)\cong\mu_{g_a}.
\]

The diagonal element $(\zeta,\ldots,\zeta)$, with $\zeta=e^{2\pi i/k}$, gives the global deck generator. Its $g_a$-th power lies in $G_a^0$. A character-$p$ closed form $\omega$ therefore satisfies, whenever the bounded homotopy of FKS is available,

\[
(\zeta^{pg_a}-1)\omega=dK\omega,
\]

where $K$ is the homotopy operator. If $\zeta^{pg_a}\ne1$, this produces a primitive in the same $L^2$ complex. Thus only partitions with

\[
k\mid pg_a
\tag{1}
\]

can survive this particular argument. This is a necessary condition for a surviving boundary channel, not a claim that every such channel contributes an actual harmonic form.

Write $p=dr$. For $p\ne0$, $\gcd(q,r)=1$, and (1) is equivalent to $q\mid g_a$. For $p=0$, $d=k$ and $q=1$, so the same conclusion holds. Therefore the equivalent resonance condition is

\[
q\mid k_j\quad\hbox{for every }j.
\tag{2}
\]

Consequently the integer partitions surviving the homotopy are exactly

\[
(k_1,\ldots,k_n)=q(m_1,\ldots,m_n),\qquad \sum_jm_j=d.
\tag{3}
\]

Multiplication by $q$ preserves and reflects refinement, so the poset of surviving **integer partition types** is isomorphic to the proper integer partition poset of $d$. This assertion does not identify the complete incidence structure of set-partition faces: FKS explicitly distinguishes those structures when equal-sized blocks can be grouped in different ways.

| Global sector | $d$ | $q$ | Surviving proper integer partition |
| --- | --- | --- | --- |
| $k=4,p=2$ | 2 | 2 | $2+2$ |
| $k=4,p=0$ | 4 | 1 | Every proper partition of 4 |
| $k=6,p=2,4$ | 2 | 3 | $3+3$ |
| $k=6,p=3$ | 3 | 2 | $2+4, 2+2+2$ |
| $k=8,p=4$ | 4 | 2 | $2+6, 4+4, 2+2+4, 2+2+2+2$ |

## Relative phase energy

The same arithmetic appears in a leading product phase metric. Let $P=p+sk$ be an integral lift of the total electric character and let the cluster Fourier charges be $n_j\in\mathbb Z$, with $\sum_jn_j=P$. For phase kinetic coefficients proportional to $k_j$, removing the total phase leaves a nonnegative relative contribution proportional to

\[
E_{\mathrm{rel}}=\sum_j\frac{n_j^2}{k_j}-\frac{P^2}{k}
=\sum_j\frac{(n_j-Pk_j/k)^2}{k_j}.
\tag{4}
\]

Its zero set has $n_j=Pk_j/k$ for all $j$, possible precisely when (2) holds. On a surviving partition $k_j=qm_j$, its internal characters are

\[
n_j\equiv rm_j\pmod{qm_j},\qquad \gcd(qm_j,rm_j)=m_j.
\tag{5}
\]

Equation (4) is a computation in the leading phase metric, not a coercivity estimate for the actual Hodge Laplacian. Form-valued connection terms, the internal spectrum, and metric remainders still require control.

If the lower-charge Sen prediction is assumed for the internal factors in (5), a factor with $m_j>1$ has no internal $L^2$ kernel. The remaining fully separated zero channel consists of $d$ identical primitive clusters of magnetic charge $q$ and electric character $r$. This conditional reduction explains why $p=0$, for which $q=1$, retains the full many-cluster difficulty.

## Exact phase quotient for two equal clusters

Write $X_q=\widetilde{\mathcal M}_q^0$, and let $a$ be its deck generator with $a^q=1$. The centered framed space has the phase presentation

\[
N_q\cong(X_q\times S^1_t)/\langle (u,t)\mapsto(a^{-1}u,t+2\pi/q)\rangle.
\tag{6}
\]

Here the quotient convention comes from the map $(u,t)\mapsto e^{it}u$. It agrees with the FKS deck action by scaling the numerator of the rational map.

For two clusters the strong total-phase constraint is $e^{iq(t_1+t_2)}=1$. The $q$ sheets can be identified by (6), leaving the sheet $t_1=\theta,t_2=-\theta$. Its fiber model is

\[
Z_q=(X_q\times X_q\times S^1_\theta)/\langle h\rangle,
\qquad
h(u_1,u_2,\theta)=(a^{-1}u_1,au_2,\theta+2\pi/q).
\tag{7}
\]

The global charge-$2q$ deck generator adds $\pi/q$ to both original phase coordinates. Restoring the selected sheet gives

\[
\delta(u_1,u_2,\theta)=(u_1,au_2,\theta+\pi/q).
\tag{8}
\]

The exchange lift preserves the selected sheet and is

\[
\tau(u_1,u_2,\theta)=(u_2,u_1,-\theta).
\tag{9}
\]

It satisfies $\tau^2=1$, and $\delta\tau=h\tau\delta$, so $\delta$ and $\tau$ commute on the quotient. These formulas exhibit the lift rather than assuming its sign.

Let $\eta_{s_j}$ be an internal form with $a^*\eta_{s_j}=e^{2\pi i s_j/q}\eta_{s_j}$. For a relative-circle-invariant product, invariance under $h$ imposes $s_1=s_2\pmod q$, while global character $p=2r$ imposes $s_2=r\pmod q$. Hence the zero channel is exactly the product of the two internal character-$r$ spaces.

When $\gcd(2q,2r)=2$, $\gcd(q,r)=1$. If the internal coprime theorem is available, each factor has one harmonic form of degree $2q-2$. For their product $\eta=\eta_r\boxtimes\eta_r$, the graded permutation sign is

\[
(-1)^{(2q-2)^2}=+1,
\qquad \tau^*\eta=\eta,
\qquad \tau^*(\eta\wedge d\theta)=-\eta\wedge d\theta.
\tag{10}
\]

For $q=2$, the internal input is the established charge-two result. For larger $q$, use of the FKS coprime argument retains its geometric hypothesis.

## Bundle gluing over the exchange sphere

The ordered relative direction is $S^2$, with exchange given by its antipodal map $A$. For two charge-$q$ blocks, the FKS formula

\[
\omega_i=2\sum_{j\text{ in the other block}}\pi_{ij}^*\omega
\]

gives the two phase circle bundles Chern classes $+2q$ and $-2q$. Thus they can be represented as $L^{2q}$ over $n\in S^2$ and $L^{2q}$ over $-n$, where $L$ is a Hopf line. The determinant pairing $L_n\otimes L_{-n}\to\mathbb C$ changes sign on interchanging its factors. Its $2q$-th power is exchange-even. Consequently the product phase line has an exchange-equivariant trivialization in this natural Gibbons–Manton model; for equal electric lift $r$, the exchange factor remains $(-1)^{2qr}=+1$.

This computation is consistent with (9)–(10), including base gluing. It supplies no new proof that the actual monopole end is identified with this model to the analytic order required for Hodge theory. That comparison remains part of the geometric input.

## Threshold degree and exterior model

For $d$ primitive clusters, the internal product has degree

\[
\sum_{j=1}^d(2q-2)=2(k-d).
\]

The target degree $2k-2$ therefore requires relative degree $2(d-1)$, exactly the middle degree of the $4(d-1)$-dimensional relative position-and-phase space. Degree counting alone cannot eliminate the threshold channel.

For two clusters, even the product exterior model $(\mathbb R^3\setminus B_R)\times S^1$ has nonzero relative middle-degree forms

\[
F_\pm=d(r^{-1})\wedge d\theta\ \pm\ *_3d(r^{-1}).
\tag{11}
\]

Both summands are closed and coclosed for the product metric. They have norm $O(r^{-2})$, and

\[
\int_R^\infty |F_\pm|^2r^2\,dr<\infty.
\]

These are forms on an exterior model, not global monopole harmonic forms. They show that decay and zero relative phase energy do not alone imply vanishing. The analogous circle-invariant Taub–NUT form is $d[V^{-1}(d\theta+A)]$, with $dA=*_3dV$, as computed by Hitchin in §3.1.

Under $(\mathbf x,\theta)\mapsto(-\mathbf x,-\theta)$, each form in (11) is odd: $d(r^{-1})$ is fixed, $d\theta$ changes sign, and the angular area form changes sign under the antipodal map. Thus these rotationally invariant radial modes cannot descend after tensoring with the even internal product in (10).

This is useful evidence for the $d=2$ route. To turn it into an analytic proof one still needs a justified expansion or estimate for the projected harmonic form, control of the complementary internal spectrum, and a global topology comparison. A scalar Hardy inequality is insufficient because it does not address the form-valued curvature term or matching to the interior. The cohomological implementation developed in [the gcd-two argument](gcd-two.md) is an alternative to proving such a radial estimate directly.

## Proposed continuation for larger gcd

After assuming lower-charge noncoprime vanishing and the appropriate cluster comparison, the surviving primitive internal product is permutation-even because every factor has even degree. The residual torus has dimension $d-1$, and its cohomology carries the exterior powers of the standard permutation representation. The resulting model resembles a system of $d$ identical primitive dyons with zero relative electric charge.

There is a concrete representation-theoretic calculation to attempt in this model. The primitive-cluster fiber has dimension $4(k-d)+(d-1)=4k-3d-1$ and internal cohomological degree $2(k-d)$. At weight zero, the formal QFC cone cutoff retains a relative torus degree $a$ only when

\[
2(k-d)+a<\frac{4k-3d-1}{2},
\qquad\hbox{equivalently}\qquad a<\frac{d-1}{2}.
\]

Reaching the target degree then requires base degree $b=2d-2-a$ on the normalized unordered configuration space of $d$ points in $\mathbb R^3$, with coefficients in the exterior power $\Lambda^a V$ of the standard $(d-1)$-dimensional permutation representation. For odd $d$, the equality case $a=(d-1)/2$ is critical. This calculation describes a proposed model complex: it does not establish its extension over the collision strata or its identification with actual weighted cohomology.

This suggests a reduction from the $(k,p)$ problem to a trivial-character effective $d$-particle complex. No global chain equivalence, equality of reduced $L^2$ cohomology, or heat-kernel comparison is supplied by the arithmetic. Nested collision faces, the phase-bundle connection, and the interior matching can alter the result. Establishing such a comparison is the principal missing lemma for this route; for $p=0$, it would still leave $d=k$ and require a genuinely new vanishing argument.
