# Common conformal product contraction and the compact-support map

Two complementary mechanisms control mixed compact classes in common-conformal-factor products.

* A parameter-uniform Hardy estimate gives an actual weighted primitive for every closed product form lying in the top-degree summand of an ALF factor. It applies below the outer cone cutoff and throughout its exceptional-degree band.
* In the proposed general weighted product induction, the upper boundary connecting map is the ordinary orientation map, tensored with the external phase torus. This identifies exactly which compact-support classes are canceled by the retained upper boundary terms.

The first statement is a proved model estimate with a precise degree range. The second is a naturality calculation conditional on the boundary coefficient identification in the weighted induction. Neither supplies the full monopole compactification. The distinction between a top-factor right inverse and a chain contraction of an arbitrary multidegree product complex is retained below.

The full entry and current status were reread for this batch. The known two-pair construction is [product-fiber.md](product-fiber.md); the shifted charge-two weights are [weight-recalculation.md](weight-recalculation.md).

## Common conformal norm

Let a product QFB metric $g_B$ have dimension $N$. Choose

\[
R=(1+r_1^2+\cdots+r_\ell^2)^{1/2},\qquad
g_C=R^{-2}g_B,\qquad v=R^{-1}.
\]

For a degree-$j$ form, the weight convention of the unit gives

\[
\|\omega\|^2_{v^uL^2(g_C)}
=\int R^{2(j+u)-N}|\omega|_{g_B}^2\,d\operatorname{vol}_{g_B}.
\tag{1}
\]

Thus a primitive of degree $j-1$ gains a factor $R^{-2}$ in its squared norm. Write

\[
\lambda=j+u-\frac N2.
\tag{2}
\]

Below the outer cone cutoff, $\lambda<0$. In the exceptional-degree band

\[
j-1<\frac N2-u\leq j,
\]

one has $0\leq\lambda<1$.

## Parameter-uniform radial estimate

Freeze the other factor radii and write

\[
S=(1+\textstyle\sum_{i\ne1}r_i^2)^{1/2}\geq1.
\]

Suppose the distinguished end has physical radial volume $r^{\nu-1}\,dr$ with $\nu>2$, and its normalized angular top form has norm comparable to $r^{-(\nu-1)}$. For an ALF four-manifold, $\nu=3$. A top radial flux form and its primitive have the form

\[
\omega=f(r)\,dr\wedge\Omega,\qquad
\beta=F(r)\Omega,\qquad F'=f.
\]

The relevant one-dimensional inequality is

\[
\int_0^\infty r^{1-\nu}(S^2+r^2)^{\lambda-1}|F|^2\,dr
\leq\frac4{c^2}
\int_0^\infty r^{1-\nu}(S^2+r^2)^\lambda|F'|^2\,dr,
\tag{3}
\]

where

\[
\lambda<\frac\nu2,\qquad
c=\min(\nu-2,\nu-2\lambda)>0,\qquad F(0)=0.
\]

The same estimate holds starting at a positive end radius, with zero initial trace. A controlled nonzero initial trace contributes a controlled compact-core term.

To prove (3), set

\[
w=r^{1-\nu}(S^2+r^2)^{\lambda-1},\quad
v_1=r^{1-\nu}(S^2+r^2)^\lambda,\quad
Q=r^{2-\nu}(S^2+r^2)^{\lambda-1}.
\]

Direct differentiation gives

\[
-Q'\geq cw,\qquad
\frac{Q^2}{w}\leq v_1.
\]

For a compactly supported $F'$ and the anchored primitive, the boundary term at infinity vanishes because $2\lambda-\nu<0$. Integration by parts and Cauchy–Schwarz give

\[
c\int w|F|^2
\leq2\left(\int w|F|^2\right)^{1/2}
\left(\int v_1|F'|^2\right)^{1/2}.
\]

Density gives (3) on the resulting weighted domain. Its constant is independent of $S$, so it is uniform when the other factors are arbitrarily far away. For $\nu=3$ and $\lambda<1$, one can take $c=1$.

The upper threshold is substantive. A nonzero total flux forces $F$ to have a nonzero constant tail. Its primitive norm then contains $\int^\infty r^{2\lambda-\nu-1}\,dr$, which diverges for $\lambda\geq\nu/2$. Thus no factorwise right inverse with this domain can extend across that threshold for arbitrary compact top forms. This is a statement about the factorwise inverse, not a counterexample to exactness by some other primitive on a larger product.

## Top-degree ALF right inverse

The flux estimate extends beyond a single fixed compact representative. On a product-type ALF end, write a top form as

\[
\omega=dr\wedge\bigl(f(r)\Omega+\eta_\perp(r)\bigr),
\qquad \int_{\text{link}}\eta_\perp(r)=0.
\]

The mean part uses (3). For the zero-mean part, choose an angular primitive $\gamma_r$ satisfying

\[
d_{\mathrm{link}}\gamma_r=\eta_\perp(r),\qquad
\|\gamma_r\|_{\mathrm{link},r}\leq Cr\,
\|\eta_\perp(r)\|_{\mathrm{link},r}.
\tag{4}
\]

The estimate follows from the link Poincaré bound: fiberwise nonzero circle modes have a bounded inverse, while the remaining base modes have inverse scale at most $r$. Equivalently, the first positive scalar eigenvalue on the ALF link is bounded below by a constant times $r^{-2}$. The primitive $-dr\wedge\gamma_r$ differentiates to $dr\wedge\eta_\perp(r)$; its radial derivative contributes no additional term. Since

\[
\frac r{(S^2+r^2)^{1/2}}\leq1,
\]

(4) has exactly the one-degree conformal gain required by (1).

On a fixed compact core, an ordinary bounded top-degree right inverse and its boundary trace can be chosen by compact elliptic theory. Matching that trace to the end adds a fixed flux tail. For $\lambda<\nu/2$, this tail obeys

\[
\int_1^\infty r^{1-\nu}(S^2+r^2)^{\lambda-1}\,dr
\leq C_\lambda S^{2\lambda-2}.
\tag{5}
\]

The source norm on the compact core is comparable to $S^{2\lambda}$ times its ordinary norm. Thus the core matching is also uniform in $S$. A finite collar adjustment does not change this estimate.

These constructions give a linear top-degree right inverse $K_{\mathrm{top}}$, independent of $S$, such that

\[
d_YK_{\mathrm{top}}\omega=\omega,
\]

\[
\int_Y(S^2+r^2)^{\lambda-1}|K_{\mathrm{top}}\omega|^2\,d\operatorname{vol}_Y
\leq C_\lambda
\int_Y(S^2+r^2)^\lambda|\omega|^2\,d\operatorname{vol}_Y.
\tag{6}
\]

The hypotheses are the controlled ALF end, its angular Poincaré estimate, and a fixed smooth compact core. Uniform metric equivalence preserves (6). The known charge-two ALF factor satisfies these model requirements. Averaging the construction over its finite deck symmetry preserves the estimate and supplies an even-character right inverse.

## Exactness of mixed top-factor forms

Let $\omega$ be a closed form on $Y\times Z$ lying entirely in top degree on the distinguished ALF factor $Y$. Extend $K_{\mathrm{top}}$ in the other variable, with the usual product sign convention. The operator is independent of the other radii and commutes with their exterior derivative. Since $d_Y\omega=0$ automatically in top degree and $d_Z\omega=0$ follows from total closedness,

\[
d(K_{\mathrm{top}}\omega)=\omega.
\]

Fubini and (6) show that the primitive is in the same common-conformal weighted graph complex whenever $\lambda<\nu/2$. This applies in particular to a compact top form $\tau$ on the even charge-two factor tensored with any closed form on the remaining factors. It is not necessary to infer exactness from the integrability of a preferred representative.

For the example $Y_2\times Y_5\times S^1$, the dimension is $N=21$. At weight zero, $\tau_4\otimes1$ has $\lambda=4-21/2=-13/2$, safely in the range of (6). A primitive has degree three. If the other factor has physical volume growth $r_2^{11}\,dr_2$, and the ALF flux primitive has squared radial density $r_1^{-2}\,dr_1$, its two large-radius regions give respectively

\[
\begin{array}{c|c}
r_1\geq r_2& r_1^{-15}\,r_1^{-2}\,r_1^{12}\,dr_1
=r_1^{-5}\,dr_1,\\
r_2\geq r_1& r_2^{-15}\,r_2^{11}\,dr_2
=r_2^{-4}\,dr_2.
\end{array}
\]

Both converge. In this example even the compact representative can be integrable; the decisive fact is that its ordinary primitive remains admissible.

There is a scope limit. Equation (6) is a right inverse on the top-factor summand. An arbitrary closed total form can have components in several factor degrees whose derivatives cancel. Eliminating all such components requires a chain-compatible factor decomposition or a full deformation retraction. Likewise, compact-support classes of a higher-charge factor need not be top-degree forms. The Hardy lemma does not alone construct their primitives.

## The general upper boundary map

The weighted product induction uses products

\[
P=M\times T^c,\qquad
M=\prod_{i=1}^{\ell}\mathcal M_{m_i}^0,\qquad
t=\sum_i(m_i-1)>0.
\]

Their dimensions are $\dim M=4t$ and $\dim P=4t+c$. In the trivial character, ordinary cohomology of each internal factor is concentrated in degree zero and compact-support cohomology in its top degree. Thus

\[
H^*(P)=\Lambda^*\mathbb C^c,\qquad
H_c^{4t+b}(P)=\Lambda^b\mathbb C^c.
\tag{7}
\]

Assume the inductive local calculation has identified the boundary coefficient sheaves on the sphere quotient with the retained exterior powers of

\[
W=\bigoplus_i V_{m_i}\oplus\mathbb C^c,
\qquad H=\prod_i S_{m_i}.
\]

The angular sphere has dimension $3t-1$ and orientation character

\[
\chi=\bigotimes_i\operatorname{sgn}_{S_{m_i}}.
\]

Taking $H$ invariants gives the two possible boundary coefficient contributions:

\[
(\Lambda^aW)^H=\Lambda^a\mathbb C^c,\qquad
(\Lambda^aW\otimes\chi)^H=\Lambda^{a-t}\mathbb C^c.
\tag{8}
\]

The second contribution is the upper angular class. Its internal phase degree is $t$, so together with the angular degree $3t-1$ it is the boundary orientation class of $M$, of degree $4t-1$.

Normalize that boundary class $\beta$ by its period on an oriented large boundary. The connecting homomorphism is represented by a radial cutoff:

\[
\delta[\beta]=[d\chi_R\wedge\beta],\qquad
\int_Md\chi_R\wedge\beta=1
\]

after choosing the compatible orientation. Hence

\[
\delta:H^{4t-1}(\text{end }M)\longrightarrow H_c^{4t}(M)
\]

is nonzero and therefore an isomorphism on this one-dimensional orientation summand. Tensoring with external phase forms gives

\[
\delta:\Lambda^b\mathbb C^c
[\text{boundary degree }4t+b-1]
\xrightarrow{\ \cong\ }
H_c^{4t+b}(P).
\tag{9}
\]

This map is natural, not merely a dimension match. On the regular angular locus the product of an angular top form and all internal phase forms is closed: every circle-curvature term would exceed the angular dimension. The global boundary orientation extends this local expression over the resolved faces.

Permuting two equal internal blocks produces the same sign on their angular orientation and on their internal phase orientation; the two signs cancel. This agrees with swapping oriented factors of real dimension $4(m_i-1)$. Thus (9) has no additional block-exchange sign; its remaining representation is the natural action on $\Lambda^b\mathbb C^c$.

## Which compact class is canceled

Write

\[
L=\frac{t+c}{2}-u.
\]

In the proposed inductive boundary calculation, an exterior degree $a$ survives exactly when $a<L$. The upper term paired with compact-support phase degree $b$ has $a=t+b$. Consequently the connecting isomorphism (9) is present precisely when

\[
b<\frac{c-t}{2}-u.
\tag{10}
\]

Those compact-support classes are canceled. Compact classes with the reverse strict inequality have no retained upper partner. This explains the high-degree range of the proposed product formula.

The low boundary classes are also natural: they are represented by the actual external torus forms. Their common-conformal integrability condition is $b<L$. For example, using the physical volume exponent $3t$, their radial norm is proportional to

\[
\int^\infty R^{2b-t-c+2u-1}\,dR,
\]

which has exactly that threshold. In the full iterated setting the same conclusion can be checked by the inductive local tests. These global closed phase forms cannot support a nonzero transgression into an upper boundary class. Upper angular classes have no outgoing differential to a higher angular degree. Therefore the connecting-map interpretation is compatible with the boundary spectral sequence, rather than presuming its splitting.

This argument excludes equality in (10) and in $a<L$. At equality the radial primitive can have logarithmic behavior and nonclosed range. It should be handled separately, not by assigning one side's strict inequality to the endpoint.

## Shift to a nontrivial noncoprime character

For blocks of magnetic charge $qm_i$ and electric character $rm_i$, with $\gcd(q,r)=1$, put $D=\sum_im_i$ and $\ell$ equal to the number of blocks. The ordinary internal degree and compact-support degree are

\[
I_i=2(q-1)m_i,\qquad I_i+4(m_i-1).
\]

For the product, $I=2(q-1)D$ and

\[
N=4qD-4\ell+c,\qquad N-2I=4(D-\ell)+c=4t+c.
\tag{11}
\]

Thus, once a uniformly controlled projection onto the primitive internal character lines is available, the common-conformal weight algebra is exactly the trivial-character algebra above, shifted by $I$.

The primitive line is in even degree, so its product has no graded permutation sign. To normalize the upper connecting map, pair a primitive ordinary class of character $r$ with a compact dual class of character $-r$, using the nonzero coprime compact-support comparison. After normalizing that pairing to one, the effective connecting map is again the orientation map (9).

Equation (11) and this pairing identify what a noncoprime extension needs. They do not establish the uniformly bounded primitive projection or its compatibility with every nested cluster face. The weighted product induction must supply that comparison, or replace it with a direct characterwise sheaf argument. The estimate (6) controls the charge-two top-factor component of this problem and gives a concrete analytic test for more general proposed contractions.
