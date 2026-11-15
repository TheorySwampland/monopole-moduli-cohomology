# Exactness and primitive control

Research date: 2026-11-15. This note records a rigorous reduction and an analytic criterion, followed by a conditional connection to the character-filtered QFC route. It does not prove the full proposition in the input.

## Topological reduction

Write

\[
X_k=\widetilde{\mathcal M}_k^0,\qquad h=2k-2,\qquad \dim_{\mathbb R}X_k=2h,
\qquad d=\gcd(k,p).
\]

The Segal–Selby character computation gives

\[
H^j(X_k;\mathbb C)_p\cong
\begin{cases}
\mathbb C,&j=2k-2d,\\
0,&j\ne 2k-2d.
\end{cases}
\tag{1}
\]

This includes \(p=0\), where \(d=k\) and the sole degree is zero. The original reference is Segal–Selby, *The cohomology of the space of magnetic monopoles*, Communications in Mathematical Physics 177 (1996), 775–787, DOI [10.1007/BF02099547](https://doi.org/10.1007/BF02099547). A primary-source corroboration with the explicit gcd formula is Farb–Wolfson, [*Topology and arithmetic of resultants, II: moduli spaces of magnetic monopoles*](https://math.uchicago.edu/~farb/papers/Monopoles.pdf), Theorem 1.1 and §4, interpreted through its comparison theorem; its introduction identifies the complex-topological computation with Segal–Selby. The relevant middle-degree consequence is also used in [Kottke–Rochon, introduction](../input/arxiv-2103.16655v3/source/QFBL2.tex), around lines 277–285.

Poincaré duality pairs character \(p\) with character \(-p\). Since their gcd with \(k\) agrees, (1) gives

\[
H_c^j(X_k;\mathbb C)_p\cong
\begin{cases}
\mathbb C,&j=2k+2d-4,\\
0,&j\ne 2k+2d-4.
\end{cases}
\tag{2}
\]

Consequently, for every noncoprime character,

\[
H^h(X_k)_p=H_c^h(X_k)_p=0.
\tag{3}
\]

If \(\omega\) is a form in the target harmonic kernel, ordinary de Rham theory therefore supplies a smooth \((h-1)\)-form \(\eta\) with \(d\eta=\omega\). Projecting \(\eta\) by

\[
P_p\eta=\frac1k\sum_{\zeta\in\mu_k}\zeta^{-p}\alpha_\zeta^*\eta
\]

preserves this equation and imposes the required character. No growth bound on \(\eta\) follows from ordinary exactness.

Thus the missing implication is very precise: an ordinarily exact harmonic form must have a primitive with sufficient control at infinity. Neither (3) nor the vanishing of the image of compactly supported cohomology proves that implication.

## Cutoff criterion

The following statement requires only a complete Riemannian manifold and is independent of monopole compactification.

**Proposition.** Let \(\omega\) be a smooth \(L^2\), coclosed form on a complete Riemannian manifold. Suppose \(\omega=d\eta\), where \(\eta\) is smooth. Fix a distance function \(r\) from a point and let \(A_R=\{R<r<2R\}\). If

\[
\sup_{R\ge R_0}\frac{\|\eta\|_{L^2(A_R)}}R<\infty,
\tag{4}
\]

then \(\omega=0\). More generally, it suffices that a sequence \(R_j\to\infty\) satisfies

\[
\frac{\|\eta\|_{L^2(A_{R_j})}\|\omega\|_{L^2(A_{R_j})}}{R_j}\longrightarrow0.
\tag{5}
\]

**Proof.** Take compactly supported Lipschitz cutoffs \(\chi_R\), equal to one on \(r\le R\), zero on \(r\ge2R\), and satisfying \(|d\chi_R|\le C/R\). Completeness makes their supports compact. Smooth approximation, or weak integration by parts, permits their use against smooth \(\eta\) and coclosed \(\omega\). Since \(\chi_R^2\eta\) is compactly supported,

\[
0=\langle d(\chi_R^2\eta),\omega\rangle
=\|\chi_R\omega\|_{L^2}^2
+2\langle\chi_R\,d\chi_R\wedge\eta,\omega\rangle.
\]

Therefore

\[
\|\chi_R\omega\|_{L^2}^2
\le\frac{2C}{R}\|\eta\|_{L^2(A_R)}\|\omega\|_{L^2(A_R)}.
\tag{6}
\]

The last norm tends to zero because \(\omega\in L^2\). Under (4), or along the sequence in (5), the right side tends to zero. Dominated convergence gives \(\|\omega\|_{L^2}=0\).

A convenient stronger condition is

\[
\frac{\eta}{1+r}\in L^2.
\tag{7}
\]

Indeed, \(R^{-1}\|\eta\|_{L^2(A_R)}\le(2+R^{-1})\|\eta/(1+r)\|_{L^2(A_R)}\). Condition (4) is an annular \(L^2\) bound; it must not be confused with a pointwise bound \(|\eta|=O(r)\), which is generally far too weak on an infinite-volume manifold.

Applied to (3), this gives an unconditional sufficient criterion for each sector in the research problem: construct a global character-\(p\) primitive satisfying (4). The construction remains open here.

## Hyperkähler limitation

Hitchin's restrictions put monopole \(L^2\) harmonic forms in middle degree, primitive and of type \((k-1,k-1)\) for each complex structure. They do not control primitives of those harmonic forms. The direct counterexample to a general injection into ordinary cohomology appears in [Hitchin, *\(L^2\)-cohomology of hyperkähler quotients*, §3.1](https://arxiv.org/pdf/math/9909002), pp. 7–8 of the preprint.

On Taub–NUT, put

\[
g=V\,d\mathbf x^2+V^{-1}(d\tau+A)^2,
\qquad V=1+\frac{a}{r},\qquad dA=*_{\mathbb R^3}dV,
\]

and

\[
\eta=V^{-1}(d\tau+A),\qquad
\omega=d\eta=-V^{-2}dV\wedge(d\tau+A)+V^{-1}*_{\mathbb R^3}dV.
\tag{8}
\]

The form \(\eta\) is globally defined as the metric dual of the circle Killing field, including the apparent coordinate singularity at the nut. With the orientation used by Hitchin, \(\omega\) is anti-self-dual and closed, hence harmonic. It is nonzero and square-integrable although Taub–NUT is diffeomorphic to \(\mathbb R^4\), so its ordinary class is zero.

The rate calculation explains exactly why (4) fails. At infinity, \(|\eta|_g\asymp1\), \(|\omega|_g\asymp r^{-2}\), and the radial volume density is comparable to \(r^2dr\). Hence

\[
\|\eta\|_{L^2(A_R)}\asymp R^{3/2},\qquad
\|\omega\|_{L^2(A_R)}\asymp R^{-1/2}.
\]

The right side of (6) is only bounded by a nonzero constant; it need not tend to zero. Moreover, \(\eta/(1+r)\notin L^2\). These rates are a calculation from (8), rather than an additional claimed theorem about monopoles.

For the proposed \((2,2)\) cluster end at charge four, two internal degree-two bound-state forms leave relative degree two in total degree six. Thus a relative ALF form of the type in (8) is a useful warning about possible end behavior. This observation does not construct a monopole harmonic form: a form on an asymptotic model need not extend across the actual interior, and the monopole exchange local system can eliminate the model's candidate class.

## Character-filtered conformal route

The current parallel route addresses \(d=2\) under the FKS geometric compactification assumptions. Write \(k=2q\) and \(p=2s\), with \(\gcd(q,s)=1\). Its arithmetic filter leaves only the two-cluster type \((q,q)\). The following records the topology behind that route and the analytic conditions it must supply.

For \(d=2\), (1)–(2) say that ordinary character cohomology is concentrated in degree \(h-2\), while compactly supported character cohomology is concentrated in degree \(h+2\). Let \(E\) denote a neighborhood of infinity in a collar compactification. The long exact sequence

\[
\cdots\longrightarrow H_c^{h-2}(X_k)_p
\longrightarrow H^{h-2}(X_k)_p
\longrightarrow H^{h-2}(E)_p
\longrightarrow H_c^{h-1}(X_k)_p\longrightarrow\cdots
\]

therefore yields

\[
H^{h-2}(E)_p\cong\mathbb C.
\tag{9}
\]

The ordered surviving fiber has a finite cover \(X_q\times X_q\times S^1\). In the selected internal coprime characters, its ordinary cohomology is a line in each of degrees \(h-2\) and \(h-1\); the product compact-support-to-ordinary map is an isomorphism on these lines. The base of unordered relative two-cluster directions is \(\mathbb RP^2\).

**Conditional implication.** Suppose the ordinary end complex is supported only on this closed stratum, and the degree-\(h-2\) fiber line defines a rank-one local system \(\mathscr L\) on \(\mathbb RP^2\). Because the fiber has no lower selected cohomology, its lowest total end cohomology is

\[
H^{h-2}(E)_p=H^0(\mathbb RP^2;\mathscr L).
\]

Equation (9) forces \(\mathscr L\) to be trivial. This determines the exchange sign without a separate choice of a lift of block exchange.

The surviving fiber dimension is \(4k-7=2h-3\). If the characterwise QFC local calculation of Kottke–Rochon applies at weight zero, its cone cutoff retains degrees strictly below \((2h-3)/2=h-3/2\); it keeps the line in degree \(h-2\) and removes the line in degree \(h-1\). The resulting degree-\(h\) end group would therefore be

\[
H^2(\mathbb RP^2;\mathscr L)=H^2(\mathbb RP^2;\mathbb C)=0.
\tag{10}
\]

Together with \(H_c^h(X_k)_p=0\), the QFC end sequence would give global middle-degree vanishing. Middle-degree closed-and-coclosed \(L^2\) forms are conformally invariant, so this would return the desired vanishing for the QFB monopole metric in these sectors.

The relevant source statements are [Kottke–Rochon's local theorem and QFC corollary](../input/arxiv-2103.16655v3/source/QFBL2.tex), labels `wl2.26`, `sa.8`, and `l2qfc.1`, around lines 1016–1125. The published corollary assumes odd link dimensions at every stratum. Here some excluded strata have even-dimensional fibers, so a characterwise proof is required; merely quoting that corollary is insufficient.

## Homotopy requirement

For clarity, the sufficient bounded homotopy statement needed by the preceding route is as follows. On a saturated local chart, let \(F_t\), \(0\le t\le1\), join the identity to a deck power \(A_\zeta^e\). Let \(Y_t\) generate this isotopy. Assume

\[
\sup_t\|F_t^*\|_{L^2\to L^2}<\infty,
\qquad \sup_{t,x}|Y_t(x)|_{g_{\mathrm{QFC}}}<\infty,
\tag{11}
\]

with the corresponding weight ratios uniformly controlled if weighted spaces are used. Then

\[
K\alpha=\int_0^1F_t^*(\iota_{Y_t}\alpha)\,dt
\]

is bounded on \(L^2\) and satisfies

\[
dK+Kd=(A_\zeta^e)^*-\mathrm{Id}.
\tag{12}
\]

On the character-\(p\) summand, \(\zeta^{pe}\ne1\) makes (12) a chain contraction, including the maximal \(d\)-domain by approximation. Thus a generic critical weight at a nonresonant even-dimensional link need not be an obstruction.

A QFB-bounded generator is QFC-bounded after \(g_{\mathrm{QFC}}=v^2g_{\mathrm{QFB}}\), provided \(v\) is bounded and the isotopy preserves it up to bounded ratios. One can choose torus-invariant boundary functions by averaging. The same condition must be established for the induced fiber metric, with its own total boundary function.

There is a separate globalization issue: bounded derivatives of the partition of unity in the QFB metric do not automatically give bounded derivatives in the QFC metric, because \(|d\chi|_{g_{\mathrm{QFC}}}=v^{-1}|d\chi|_{g_{\mathrm{QFB}}}\). A proof should use the local complex on the collapsed stratified space and compatible bounded partitions, rather than silently reuse the original FKS partition. This is a precise requirement for the proposed conditional argument, not a disproof of that argument.

The general noncoprime problem, especially \(p=0\) and \(d>2\), retains multiple resonant cluster types. The single-stratum reasoning leading to (9)–(10) does not apply to those sectors.
