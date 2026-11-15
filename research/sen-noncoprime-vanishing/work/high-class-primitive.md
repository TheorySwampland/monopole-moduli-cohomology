# A decaying primitive for a high compact class

Research date: 2026-11-15. This note proves a functional-analytic consequence of the exterior Hardy strip in [actual-decay.md](actual-decay.md): a compactly supported closed form more than one degree above the middle has a coclosed, square-integrable primitive with a positive tail weight. The proof uses a homogeneous energy completion and the resolvent; it assumes no spectral gap at zero.

For monopoles, the strip is the research-derived input and retains the local physical and lower-charge assumptions stated in that note. The argument here does not add current-charge noncoprime vanishing as an assumption. The resulting primitive supplies the high compact-support branches needed by the finite-cover method. It does not, by itself, complete the all-sector vanishing argument.

## Statement

Let \((M,g)\) be a complete manifold of real dimension \(2h\), with a proper smooth function \(\rho\ge1\) satisfying \(|d\rho|\le C_\rho\). Work in one invariant finite-character sector. Assume the following two inputs.

1. For forms supported outside a fixed compact set, and uniformly for \(0\le a\le1\),

    \[
    \|\rho^a dv\|_2^2+\|\rho^a\delta v\|_2^2
    \ge\kappa^2\|\rho^{a-1}v\|_2^2.
    \tag{1}
    \]

2. The \(L^2\) harmonic kernel is concentrated in degree \(h\).

The second input is Hitchin's middle-degree concentration for the actual monopole metric. The first is used only in individual form degrees. A stronger weighted estimate for arbitrary mixed-degree Dirac solutions is unnecessary.

**Proposition.** Let \(c\in\Omega_c^\ell(M)\) be smooth and closed, with

\[
\ell>h+1.
\tag{2}
\]

Then there is a unique primitive in the weighted energy class, of pure degree \(\ell-1\), satisfying

\[
db=c,\qquad \delta b=0,\qquad \rho^{-1}b\in L^2.
\tag{3}
\]

It is smooth and in fact satisfies

\[
\rho^\gamma b\in L^2
\tag{4}
\]

for some \(\gamma>0\) depending on the strip constants. For \(c\) supported in a fixed compact set \(K_c\), the construction is linear and

\[
\|\rho^\gamma b\|_2\le C_{K_c}\|c\|_2.
\tag{5}
\]

Only the primitive's degree \(m=\ell-1>h\) and the source degree \(\ell>h\) enter the harmonic-kernel argument. This deliberately excludes a middle-degree compact class in a coprime sector.

## Compact remainder and the extended kernel

Set \(D=d+\delta\). In a single degree, \(du\) and \(\delta u\) have different degrees, so

\[
\|Du\|_2^2=\|du\|_2^2+\|\delta u\|_2^2.
\]

An inner cutoff in the \(a=0\) estimate gives, for compactly supported smooth degree-\(m\) forms,

\[
\|\rho^{-1}u\|_2
\le C\bigl(\|Du\|_2+\|u\|_{L^2(K)}\bigr),
\tag{6}
\]

with a fixed compact \(K\). Define

\[
\mathcal E_m=
\{u\in H^1_{\mathrm{loc}}(\Lambda^m):du=\delta u=0,
\ \rho^{-1}u\in L^2\}.
\tag{7}
\]

The bootstrap below proves

\[
\mathcal E_m=\mathcal H^m_{(2)}(M).
\tag{8}
\]

The compact remainder also makes this space finite dimensional. For \(u\in\mathcal E_m\), a far cutoff has commutator norm bounded by the \(\rho^{-1}L^2\) norm of \(u\) on an escaping annulus. It tends to zero. Hence (6) extends to \(u\) and yields

\[
\|\rho^{-1}u\|_2\le C\|u\|_{L^2(K)}.
\]

The unit ball in the weighted norm has bounded local \(H^1\) norm by elliptic regularity. Rellich gives a convergent subsequence on \(K\); applying the last inequality to differences makes it converge in the full weighted norm. A Hilbert space with compact unit ball is finite dimensional.

For \(m\ne h\), (8) and middle-degree concentration give \(\mathcal E_m=0\). A standard contradiction then removes the compact term in (6). If the resulting inequality failed, there would be compactly supported degree-\(m\) forms with weighted norm one and \(\|Du_j\|_2\to0\). Local elliptic estimates and Rellich give a weighted extended zero mode as a local limit. Equation (6) makes its compact restriction nonzero, contradicting \(\mathcal E_m=0\). Therefore

\[
\boxed{\quad \|\rho^{-1}u\|_2\le C_m\|Du\|_2,
\qquad m\ne h.\quad}
\tag{9}
\]

The estimate extends to the ordinary \(L^2\) graph domain by the compactly supported graph core on a complete manifold.

If a nonzero extended kernel is present in another degree, compactly supported linear functionals dual to a basis supply the corresponding finite-dimensional remainder. The same contradiction proof gives (9) on their common kernel. That general construction is not needed here: condition (2) puts the entire argument in a degree where the extended kernel vanishes.

## Bootstrap from the energy weight

Here is the weight argument used in (8) and later in the proof. Suppose \(u\) has a single degree and satisfies

\[
du=\delta u=0
\quad\text{outside a compact set},
\qquad \rho^{a-1}u\in L^2,
\quad 0\le a\le1.
\]

Take an inner cutoff \(\chi\), with its transition outside the source, and a bounded truncated multiplier

\[
w_T=\min(\rho^\eta,T^\eta),
\qquad |dw_T|\le C\eta\rho^{-1}w_T.
\]

Apply (1) to \(\chi w_Tu\), initially with an additional far cutoff. At fixed \(T\), that cutoff is removed using the already known norm \(\rho^{a-1}u\in L^2\). The exterior differential and codifferential terms then come only from the multipliers. The wedge/contraction Clifford identity gives

\[
\kappa^2\|\rho^{a-1}\chi w_Tu\|_2^2
\le C\eta^2\|\rho^{a-1}\chi w_Tu\|_2^2
+C_{\mathrm{inner}}\|u\|_{L^2(K')}^2.
\tag{10}
\]

Choose \(\eta>0\) small enough to absorb the first term, uniformly in \(a\). Letting \(T\to\infty\) improves the known exponent by \(\eta\).

Starting with \(a=0\), choose a small increment \(1/N\) and apply the estimate at \(a=0,1/N,\ldots,(N-1)/N\). After finitely many steps, \(u\in L^2\). Apply the \(a=1\) estimate once more with a small positive multiplier exponent \(\gamma\). It gives \(\rho^\gamma u\in L^2\).

All norms obtained in this bootstrap are bounded by a constant times the norm on the fixed inner compact set. This proves (8), and will give the uniform estimate (5).

Separate closedness and coclosedness are important in (10). The actual strip is a weighted Hodge-energy estimate. For a general mixed-degree solution of \(Du=0\), the two terms can cancel across degrees, and that equation alone should not be substituted for the two hypotheses without a separate argument. The construction below avoids this issue by remaining in one degree throughout.

## Energy completion and source solvability

Let \(m=\ell-1\). Complete \(C_c^\infty(\Lambda^m)\) in the norm

\[
\|u\|_{\mathscr E}=\|Du\|_2.
\]

Equation (9) realizes this completion as a space of distributions with \(\rho^{-1}u\in L^2\) and \(Du\in L^2\). The map \(D\) is an isometry from the completion onto the closure of \(D(C_c^\infty(\Lambda^m))\).

For the full self-adjoint Dirac operator, the closure of its compactly supported range is the orthogonal complement of its \(L^2\) kernel. In a fixed input degree, the range lies in two adjacent degrees and its cokernel is different. Rather than conflate those assertions, the following resolvent construction proves directly that the particular source \(c\) belongs to the required fixed-degree range closure.

Let \(\Delta\) be the nonnegative complete Hodge Laplacian, and define

\[
b_\varepsilon=\delta(\Delta+\varepsilon)^{-1}c,
\qquad \varepsilon>0.
\tag{11}
\]

This is an \(L^2\) degree-\(m\) form in the graph domain. The de Rham differential commutes with the resolvent on the Hilbert complex. Since \(dc=0\),

\[
\delta b_\varepsilon=0,
\qquad
db_\varepsilon
=\Delta(\Delta+\varepsilon)^{-1}c.
\tag{12}
\]

There is no harmonic component of \(c\) in degree \(\ell>h\). Spectral calculus therefore gives

\[
Db_\varepsilon\longrightarrow c
\quad\text{in }L^2.
\tag{13}
\]

In particular \(b_\varepsilon\) is Cauchy in the energy norm. Compactly supported graph approximation on a complete manifold puts every \(b_\varepsilon\) in the energy completion. Equation (9) then makes the family Cauchy in \(\rho L^2\), that is, after multiplication by \(\rho^{-1}\).

Its limit \(b\) has

\[
\rho^{-1}b\in L^2,
\qquad db=c,
\qquad\delta b=0,
\qquad
\|\rho^{-1}b\|_2\le C_m\|c\|_2.
\tag{14}
\]

The equations hold distributionally by local convergence. Local elliptic regularity makes \(b\) smooth. Its degree is exactly \(m\); no subsequent elimination of mixed harmonic components is needed.

If two solutions satisfy (3), their difference belongs to \(\mathcal E_m=0\), so the energy solution is unique. The construction is consequently linear. It commutes with every isometry preserving the sector, including the finite deck action; averaging may also be used for a prescribed finite symmetry of a family of representatives.

## Positive tail and truncation

Outside the fixed support of \(c\), the solution in (14) is separately closed and coclosed. Apply the finite bootstrap (10). Its initial compact norm is bounded by (14), because \(\rho\) is bounded on that compact set. This proves (4)–(5).

In particular,

\[
\|b\|_{\rho>R}\le C_{K_c}R^{-\gamma}\|c\|_2.
\tag{15}
\]

Take a cutoff \(\chi_R=\chi(\rho/R)\), equal to one before radius \(R\) and zero beyond \(2R\). For \(R\) beyond the support of \(c\),

\[
b_R=\chi_Rb,
\qquad db_R=c+e_R,
\qquad e_R=d\chi_R\wedge b,
\qquad de_R=0,
\tag{16}
\]

and

\[
\|b-b_R\|_2\le C R^{-\gamma}\|c\|_2,
\qquad
\|e_R\|_2\le C R^{-1-\gamma}\|c\|_2.
\tag{17}
\]

If \(R\) is an outer variable in a product tube, use \(\chi(\rho/(\delta R))\) and retain the full differential

\[
d\chi\!\left(\frac{\rho}{\delta R}\right)
=\chi'\!\left(\frac{\rho}{\delta R}\right)
\left(\frac{d\rho}{\delta R}-\frac{\rho\,dR}{\delta R^2}\right).
\tag{18}
\]

With bounded outer radius gradient, both terms satisfy (17), and

\[
\|\partial_Rb_R\|_2\le C R^{-1-\gamma}\|c\|_2.
\]

Thus an outer homotopy of size \(O(R)\) turns the truncation defect into \(O(R^{-\gamma})\). This is the positive exponent required by the finite-cover Neumann correction; no explicit angular orientation formula for the high class is needed.

The estimate is uniform on a finite-dimensional compactly supported class space: choose representatives supported in one compact set, apply the linear construction to their span, and use (5). Parameter-uniform versions require uniform strip and compact elliptic constants; a degenerating family is not covered merely by calling its parameter range compact.

## Monopole high classes and products

For charge \(k\), character \(p\), and \(d=\gcd(k,p)>1\), write

\[
I=2k-2d,\qquad t=d-1,\qquad h=2k-2.
\]

The high compact-support class lies in degree

\[
\ell=I+4t=2k+2d-4=h+2t.
\]

Since \(t\ge1\), condition (2) holds. The proposition therefore gives that class a decaying \(L^2\) primitive whenever the exterior strip at that charge has been established. Hitchin's off-middle-degree theorem supplies both kernel vanishings needed in (12)–(14); the unknown middle-degree noncoprime kernel is not used.

For a coarse product class, one lower noncoprime high factor is enough. Let \(c_i=db_i\) be its primitive from this proposition, and let the other factors \(\gamma_j\) be fixed compactly supported closed representatives. On a product or the relevant finite cover,

\[
c_i\boxtimes\gamma_2\boxtimes\cdots
=d\bigl(b_i\boxtimes\gamma_2\boxtimes\cdots\bigr).
\tag{19}
\]

Compact phase-torus forms may be included when they are closed in the vertical product complex. The other supports are fixed, so a product radius is comparable there to \(1+\rho_i\), and the positive tail exponent in (15) survives. Finite-group averaging preserves the equation and estimates.

If connection forms on a nontrivial outer phase bundle are used instead of closed vertical torus forms, their curvature terms must be retained in the total differential. Equation (19) supplies the vertical primitive; it does not erase those horizontal attachment maps. The finite collision/Čech construction remains responsible for them.

The shortcut therefore removes the need to build a separate explicit orientation-tail representative at every higher collision. It leaves the coherent multi-scale transfer and its graph-domain identifications as the next work for the all-gcd finite-cover route.
