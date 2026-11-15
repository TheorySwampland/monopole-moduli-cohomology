# Weak metric transfer on hierarchical cluster products

The Hodge-energy comparison can avoid differentiating the monopole metric error. On a reference product $\mathbb R^n\times F$, $n\geq3$, weighted Hodge projections and order-minus-one potentials give a weak-adjoint identity that transfers the entire Hardy strip under a sufficiently small **pointwise** metric perturbation. The complete factor $F$ may have zero-energy continuous spectrum and need not have a gap.

This addresses the scale problem in the direct Dirac comparison: an $O(r_{\min}^{-1/2})$ metric error need not have derivative $o(R^{-1})$, and applying it to an internal harmonic form can produce an order-one internal derivative. The weak identity below has no derivative of the metric coefficient. A fixed small error is enough, even when an internal separation remains fixed above a large threshold while the outer radius tends to infinity.

The comparison is local on a physical tree chart. Its geometric input is the relative metric estimate from [gluing-differential.md](gluing-differential.md) and the resolved chart comparison in [cluster-overlap.md](cluster-overlap.md). Those constructions remain proposed geometric derivations awaiting review. No global fibred-corner compactification is assumed in the operator lemma.

## Reference product with an arbitrary complete factor

Let

\[
M_0=\mathbb R^n_x\times F,\qquad n\geq3,
\qquad g_0=g_{\mathbb R^n}+g_F.
\]

The factor $F$ is any complete Riemannian manifold with its usual self-adjoint Hodge complex; compact tori and finite-dimensional coefficient spaces can be included. Put $r=|x|$. Let $\Delta_0$ be the product Hodge Laplacian and define, initially on compactly supported forms,

\[
K=\delta_0\Delta_0^{-1},\qquad
K^*=d\Delta_0^{-1},\qquad
P=d\Delta_0^{-1}\delta_0.
\tag{1}
\]

There is no $L^2$ harmonic kernel on this product because the Euclidean factor has no $L^2$ zero mode. The inverse in (1) can be understood through the heat integral; the compositions defining the Hodge projections are bounded even though $\Delta_0^{-1}$ itself is not a bounded $L^2$ operator.

Uniformly for $0\leq a\leq1$,

\[
\begin{aligned}
\|r^{a-1}Kf\|+\|r^{a-1}K^*f\|
&\leq C_K\|r^af\|,\\
\|r^{a-1}Pv\|
&\leq C_P\|r^{a-1}v\|.
\end{aligned}
\tag{2}
\]

The constants do not require a spectral gap for $\Delta_F$.

To prove this, regard the operators as kernels in $x$ with values in bounded operators on $L^2\Omega^*(F)$. The heat formula is

\[
\Delta_0^{-1}(x,y)
=\int_0^\infty h_t(x-y)e^{-t\Delta_F}\,dt.
\]

Functional calculus gives

\[
\|e^{-t\Delta_F}\|\leq1,\qquad
\|d_Fe^{-t\Delta_F}\|+\|\delta_Fe^{-t\Delta_F}\|
\leq Ct^{-1/2},
\]

and a second de Rham derivative contributes at most $Ct^{-1}$. Combining these with the Euclidean heat kernel gives

\[
\|K(x,y)\|+\|K^*(x,y)\|\leq C|x-y|^{1-n},
\]

\[
\|P(x,y)\|\leq C|x-y|^{-n}\quad(x\ne y),
\qquad \|P\|_{L^2\to L^2}\leq1.
\tag{3}
\]

An elementary dyadic-annulus argument proves (2). For $K$, the two far-annulus decay exponents are

\[
\frac n2-a,\qquad \frac n2+a-1.
\]

For $P$, they are $n/2-(a-1)$ and $n/2+(a-1)$. Each is uniformly positive on $a\in[0,1]$ when $n\geq3$. Thus the far-annulus matrix is summable. On adjacent annuli, the truncated order-minus-one kernel has $L^1$ norm of order $r$, canceled by the one-power difference between the weights; for $P$, use its unweighted $L^2$ bound. This proof works for Hilbert-valued kernels and hence for arbitrary $F$.

The same statements hold on a finite equivariant quotient by restriction to the corresponding subspace. In particular, they apply to the flat finite permutation coefficient system in a primitive channel.

## The weak-adjoint identity

Let $g$ be another metric on the same open product region. Encode its degree-$j$ inner product, including volume density, by a positive endomorphism $G_j$ relative to $g_0$:

\[
(\alpha,\beta)_g=(G_j\alpha,\beta)_0.
\]

The exterior derivative is unchanged, and its adjoint obeys, distributionally,

\[
\delta_g=G_{j-1}^{-1}\delta_0G_j.
\tag{4}
\]

The reference Hodge identity and (4) give the exact formula

\[
\boxed{\quad
u=Kdu+K^*G_{j-1}\delta_gu-P(G_j-I)u.
\quad}
\tag{5}
\]

In particular, the last term is the bounded Hodge projection applied to a coefficient multiplication. It is not an estimate of $\nabla G_j$.

If $\|G_j-I\|_\infty\leq\varepsilon$, equations (2) and (5) imply

\[
(1-C_P\varepsilon)\|r^{a-1}u\|_0
\leq C_K\bigl(\|r^adu\|_0+
\|G_{j-1}\|_\infty\|r^a\delta_gu\|_0\bigr).
\tag{6}
\]

For sufficiently small $\varepsilon$, uniform equivalence of the two norms therefore gives

\[
\boxed{\quad
\|r^{a-1}u\|_g
\leq C\left(\|r^adu\|_g+\|r^a\delta_gu\|_g\right),
\qquad 0\leq a\leq1.
\quad}
\tag{7}
\]

No first derivative of $G_j$ appears. The assertion is valid on the weak adjoint domain, not only for coefficient functions with a pointwise derivative bound.

For a test form compactly supported in a product chart, extend that form by zero to the reference product. Extend $G-I$ by a bounded small multiplication outside its support, using a cutoff if desired. Formula (5) then proves the local estimate. The cutoff derivative of the metric extension is irrelevant because it is never estimated separately.

This does not assert that arbitrary uniformly equivalent metrics preserve a Hardy estimate. The reference weighted projection bound in (2) is essential, and the smallness threshold depends on it.

## The actual size of the metric perturbation

The fine gluing estimate gives

\[
(1-C\rho^{-1/2})|V|_0
\leq|D\Psi(V)|_{\mathrm{mon}}
\leq(1+C\rho^{-1/2})|V|_0.
\tag{8}
\]

On a local phase gauge, the GM connection has physical coefficient $O(\rho^{-1})$. Replacing the bounded positive core masses by fixed masses adds another $O(\rho^{-1})$ relative error. Hence the pulled-back metric is pointwise close to the fixed complete core product, Euclidean position metric, and constant phase metric. On compact internal sets this is a direct consequence of (8).

When a composite internal datum escapes, use the resolved iterated chart instead. The common fine parameter transport in the cluster-overlap note gives

\[
\|D\Psi_T-D\Psi_{\mathrm{fine}}\|
\leq C\eta,\qquad
\eta=r_{\min}^{-1/2}+R^{-1/2}+D/R^2.
\tag{9}
\]

The inner exact gluing differential has the same two-sided norm comparison with its fine tangent product. Comparing the corresponding Gram forms and conjugating by this uniformly invertible inner differential gives the same $O(\eta)$ relative metric error against the coarse product with its **exact** lower-charge factors. This uses only the displayed first derivative comparison, not a small second derivative difference.

The mass of an exact composite can be fixed by the usual Bogomolny rescaling. In mass-one internal coordinates its metric changes by a scalar factor uniformly close to one. Differentiating that coordinate choice in an outer position produces a cross coefficient of size at most $C(1+D)/R^2$, already compatible with (9). Estimating an unmatched constant Higgs mass tail in $L^2$ would not give this conclusion; the resolved mass cancellation is used.

For a finite tree, sum these errors over its nodes. At fixed charge the number of nodes is bounded. Choosing every gluing threshold sufficiently large makes the total relative error smaller than the absorption threshold in (6). An internal node need not move farther out as the outer radius increases: a fixed sufficiently small error is enough for the weak metric transfer.

These conclusions retain the uniform resolved-reference and parametric reconstruction hypotheses used to establish (9). They do not follow from a comparison whose constant grows with the composite diameter.

## The strong coarse potential

The Euclidean variable in the reference theorem can be any resolved subcluster position block. Put all remaining position variables, complete leaf moduli, and bounded phase factors into $F$. If the chosen subcluster has at least two resolved children, its position block has dimension at least three.

Thus the unweighted case of (7) gives

\[
\|s^{-1}v\|_g\leq C\|D_gv\|_g
\tag{10}
\]

on that resolved physical chart, with no restriction on the threshold spectrum of the other factors.

To obtain the weighted coarse potential, apply (10) to $R^au$, where $R$ is the parent radius and $0\leq a\leq1$. If $|dR|\leq C$, then

\[
\|R^as^{-1}u\|
\leq C\|R^aD_gu\|+Ca\|R^{a-1}u\|.
\]

On $s\leq\delta R$, the last term is at most $Ca\delta\|R^as^{-1}u\|$. Reducing $\delta$ absorbs it and yields

\[
\boxed{\quad
\|R^as^{-1}u\|\leq C'\|R^aD_gu\|,
\qquad 0\leq a\leq1.
\quad}
\tag{11}
\]

There is no need to prove a separate weighted Hodge-projection theorem for the combined weight $R^a/s$.

If the merged lower factor is unresolved inside a fixed compact core, (10) is not supplied by a nonexistent Euclidean coordinate block. That region uses the lower global Hardy inequality and compact-core argument in [channel-hardy.md](channel-hardy.md). If the lower factor escapes, resolve it into its own tree and apply (10) there. This is a finite hierarchy at fixed charge.

## Keeping the GM bundle

A nontrivial phase bundle cannot globally be replaced by a flat product just because its connection coefficients are small on angular gauges. The invariant sector and the nonzero Fourier sector provide a useful reference construction that keeps this distinction.

On the phase-invariant sector, a connection identifies forms with base forms valued in the exterior algebra of the phase space. Its exterior differential is

\[
d_{\mathrm{inv}}=d_0+C,\qquad
C=\sum_i F_i\wedge\iota_i,
\tag{12}
\]

where $F_i$ are the GM curvatures. On a regular node of radius $s$,

\[
|C|\leq C_0s^{-2}.
\]

Use the flat-coefficient $K,K^*,P$ in (1), but retain $C$ in the actual differential. The weak identity becomes

\[
u=K d_{\mathrm{inv}}u
+K^*G_{j-1}\delta_{g,\mathrm{inv}}u
-P(G_j-I)u
-KCu-K^*C^*G_ju.
\tag{13}
\]

The new terms are bounded in the Hardy norm by

\[
C\sup(s|C|)\,\|s^{a-1}u\|.
\]

They are absorbed once the node's minimum radius is large. This uses curvature, not a global trivialization of the torus bundle. The flat coefficient system still records finite permutation and deck monodromy.

Treating all fine curvatures as a single error at the largest radius would give $R\,r_{\min}^{-2}$, which need not be small. One option is to keep child curvatures in the exact factor $F$ and estimate only the current node's outer curvature by $O(s^{-2})$. The common GM tree identifications and their $O(D/R^2)$ connection discrepancy in the overlap note provide that local bundle comparison. The simultaneous pair estimate below gives another option and avoids choosing a smallest pair.

## Nonzero Fourier sector and metric mixing

The nonzero Fourier reference sector has a bounded contraction without any curvature-smallness requirement. On a character $m\ne0$, choose the vertical vector field $V_m$ so that its Lie derivative is the identity times $i$, and use the Cartan homotopy $K_m=i^{-1}\iota_{V_m}$. The fixed torus periods and bounded reference circle lengths give a uniform operator norm, since the nonzero frequencies have a positive charge-dependent lower bound. Thus

\[
dK_m+K_md=1.
\]

Pairing this identity with a test form in the reference metric gives a uniform positive lower bound for its Hodge energy. Orthogonality of the Fourier decomposition gives the same bound on their direct sum. No gap for the complete internal factor is used.

For a complete auxiliary reference, retain the principal bundle over the ordered collision-free configuration space, keep the torus metric bounded, and modify the base metric only where a pair separation is below $s_0$. Smooth logarithmic radial barriers near the deleted pair diagonals make the base complete. The Kaluza–Klein total space is then complete, and the circle action remains isometric and bounded. The reference agrees with the physical product region where all pair distances exceed $s_0$. There is no collapse of a circle in this auxiliary completion, so the bounded Cartan contraction still applies. Its curvature need not remain small in the auxiliary region.

Its Hodge potentials are bounded on $L^2$. They are also bounded on weights $\rho^b$, $-1\leq b\leq0$, where $\rho=s$ on the physical region and is smoothly saturated below $s_0/2$ in the auxiliary region. Conjugation changes the Dirac operator by

\[
-b\,c(d\log\rho),\qquad |d\log\rho|\leq C/s_0.
\]

A Neumann argument gives the weighted inverse, and the identity for the Hodge projection obtained by composing $d$ with that inverse gives its weighted bound. The extra term from conjugating $d$ is again bounded by $C/s_0$. The potential estimate with one power of gain follows from $\rho^{-1}\leq2s_0^{-1}$.

The actual metric need not be phase invariant. Let $\Pi_0,\Pi_1$ be the invariant and nonzero Fourier projections for the reference measure. Project the weak identity onto these two spaces before estimating: use (13) on $\Pi_0u$ and the massive reference Hodge identity on $\Pi_1u$. The weak adjoint relation involves $\Pi_iG_ju$, rather than $G_j\Pi_iu$. The resulting error is the bounded reference projection applied to $\Pi_i(G_j-I)u$, plus the invariant curvature terms. It is controlled by the same pointwise metric error. No derivative of an actual-metric Fourier projection is introduced.

This supplies a local bundle reference estimate using a complete auxiliary phase bundle. It is not a claim that a single global flat phase product exists, or that the auxiliary completion is a monopole compactification.

## Simultaneous pair absorption

There is a useful uniform refinement on a fully resolved chart. Let $r_i$, $1\leq i\leq J$, denote its finitely many pair distances, and suppose $r_i\geq s_0$. In the invariant connection complex,

\[
|C|\leq C\sum_{i=1}^Jr_i^{-2}.
\tag{14}
\]

Let $V_C=C_0\sum_i r_i^{-2}$ be a scalar upper bound for both $|C|$ and $|C^*|$. Using this scalar bound is important: a form annihilated by $C$ need not be annihilated by $C^*$.

For each pair, choose its mass-normalized difference vector as the Euclidean variable $x\in\mathbb R^3$ in the reference lemma. All other position variables and complete internal factors belong to $F$. Combining the invariant weak identity with the massive reference estimate gives

\[
H_i:=\|r_i^{-1}u\|
\leq A\bigl(\|du\|+\|\delta_gu\|\bigr)
+B\varepsilon H_i+C\|V_Cu\|.
\tag{15}
\]

Reference Fourier projections commute with the pair radii. Thus the estimate applies to the full form, including metric mixing between Fourier sectors.

Equation (14) gives

\[
\|V_Cu\|\leq \frac C{s_0}\sum_iH_i.
\]

Sum (15) over the finite set of pairs. Choose $\varepsilon$ below the reference metric-absorption threshold and then choose $s_0$ larger than the resulting charge-dependent constant times $J$. This proves

\[
\boxed{\quad
\sum_i\|r_i^{-1}u\|
\leq C_J\bigl(\|du\|+\|\delta_gu\|\bigr).
\quad}
\tag{16}
\]

Neither a choice of the smallest pair nor a bound on the ratio of largest to smallest separation is used.

The outer strip follows as well. Apply (16) to $R^au$, $0\leq a\leq1$, and use $|dR|\leq C$:

\[
\sum_i\|R^ar_i^{-1}u\|
\leq C_J\left(
\|R^adu\|+\|R^a\delta_gu\|+\|R^{a-1}u\|\right).
\]

Therefore

\[
\|R^aV_Cu\|\leq\frac{C}{s_0}\left(
\|R^adu\|+\|R^a\delta_gu\|+\|R^{a-1}u\|\right).
\tag{17}
\]

Insert (17) into the weak identity using the full outer Euclidean position vector. Increasing $s_0$ absorbs the last term and gives the outer Hardy strip on the actual metric, with the GM curvature retained. This replaces the invalid bound by $R\,r_{\min}^{-2}$.

Finally, for a resolved merged group of diameter $s$, a pair inside that group has $r_i\leq Cs$. Equation (16) gives its unweighted $s^{-1}$ estimate, and the commutator absorption on $s\leq\delta R$ gives (11). Thus the strong coarse potential and the outer strip are compatible on the same resolved overlap.

## Finite hierarchical use and limitation

The estimates above provide the local comparison needed by the energy-adapted IMS partition in channel-hardy.md:

* a regular node has the actual-metric outer Hardy strip;
* a resolved merged node has the stronger potential (11);
* internal curvatures stay in complete child factors, while current-node curvature is a small lower-order term;
* pointwise metric errors sum over finitely many tree levels and can be made uniformly small.

The remaining assembly uses the actual enlarged chart domains, a smooth controlled radius, and the finite hierarchy of partitions already specified in the overlap and descent notes. The local estimates do not prove those charts cover the end or that their inverses have the required global uniqueness. Those geometric statements retain their own arguments and hypotheses.

The new operator conclusion is narrower and concrete: on such resolved physical overlaps, one need not strengthen an $O(r_{\min}^{-1/2})$ metric error to an $o(R^{-1})$ first-derivative error. Weighted reference Hodge projections allow weak-adjoint absorption at the correct scale. The threshold continuum in an internal factor is compatible with this comparison.
