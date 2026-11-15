# Relative index and regulator at zero energy

Status on 2026-11-15, third research batch: a static relative-index theorem supplies a possible substitute for the long-time heat comparison, provided extended zero modes are controlled. Two exact regulator examples prove that neither zero regulated index nor one-parity concentration of the unregulated kernel suffices for passage to zero mass. No new monopole vanishing sector is proved.

The full [entry](../ENTRY.md) and [status](../STATUS.md) were reread before this batch. The free heat calculation in [heat-model.md](heat-model.md) is used as established model input rather than recomputed.

## An applicable relative-index framework

For a graded Dirac-type operator \(D\), nonparabolicity at infinity means that some compact \(K\) has the following property: for every relatively compact \(U\subset M\setminus K\),

\[
c_U\|u\|_{L^2(U)}\leq\|Du\|_{L^2(M\setminus K)},
\qquad u\in C_c^\infty(M\setminus K).
\tag{1}
\]

Define \(W\) by completing compactly supported sections in the norm \((\|u\|_{L^2(K)}^2+\|Du\|_{L^2}^2)^{1/2}\). Carron's theorem makes \(D:W\to L^2\) Fredholm under (1), even when zero lies in the essential spectrum on the ordinary \(L^2\) domain. See [Carron, A topological criterion for the existence of half-bound states](https://www.math.sciences.univ-nantes.fr/~carron/half_bound_states.pdf), Definition 1.1 and Proposition 1.2, printed p. 758. This is a change of functional domain, not a spectral gap assertion.

Write

\[
h_\infty^+(D)
=\dim\bigl(\ker_WD^+/\ker_{L^2}D^+\bigr).
\]

The extended index satisfies

\[
I_e(D^+)=I_{L^2}(D^+)+h_\infty^+(D).
\tag{2}
\]

For nonparabolic operators \(D_1,D_0\) identified isometrically outside compact sets \(K_1,K_0\), the relative theorem gives

\[
I_e(D_1^+)-I_e(D_0^+)
=\int_{K_1}\alpha_{D_1^+}-\int_{K_0}\alpha_{D_0^+}.
\tag{3}
\]

The sum \(h_\infty^++h_\infty^-\) is invariant under such compact changes; its separate parity components need not be. Thus (3) becomes an ordinary \(L^2\) relative-index formula when this sum is zero. These are the results of [Carron, Un théorème de l'indice relatif](https://www.numdam.org/item/TSG_1996-1997__15__193_0.pdf), §8, printed pp. 200–201. The cited theorem requires an actual identification of the operators at infinity, rather than only a common leading asymptotic expression.

## Relative character lemma

Here is a direct consequence useful for the monopole problem.

Let \(Y_0,Y_1\) be complete manifolds with identified ends and let \(L_{i,p},L_{i,p_*}\) be unitary flat line bundles, identified pairwise on those ends. Assume the twisted de Rham operators satisfy (1), the end identifications are isometric, and neither parity has an extended non-\(L^2\) zero mode. Then

\[
I_{L^2}(Y_1;L_{1,p})-I_{L^2}(Y_1;L_{1,p_*})
=I_{L^2}(Y_0;L_{0,p})-I_{L^2}(Y_0;L_{0,p_*}).
\tag{4}
\]

Indeed, the local index form for each rank-one flat twist of the de Rham Euler operator is the same Euler form. Apply (3) for \(p\) and for \(p_*\), then subtract. The compact-region integrals cancel. The vanishing of the extended correction makes the resulting identity an identity of actual kernel indices.

Without the last assumption, the exact correction to (4) is

\[
\begin{split}
\Delta I_1-\Delta I_0
={}&-h_{1,p}^++h_{0,p}^+
 +h_{1,p_*}^+-h_{0,p_*}^+,\\
\Delta I_i:={}&I_{L^2}(Y_i;L_{i,p})-I_{L^2}(Y_i;L_{i,p_*}).
\end{split}
\tag{5}
\]

Thus equality of local index densities cancels compact contributions, but does not cancel the parity-resolved half-bound correction. Equation (5) is a finite-dimensional static obstruction rather than a reformulation of a time-integrated heat-flux limit.

For the Sen problem, the \(p\)-sector on the universal cover is equivalently a flat-line-twisted complex on the quotient, up to the harmless choice of inverse character convention. Formula (4) would make the difference from a coprime reference insensitive to compact filling changes once the twisted end and its extended modes are identified. It does not identify those ends or supply the no-half-bound hypothesis for the monopole metric.

## Compact metric change

A simpler fact is available without any relative-index theorem. Suppose two complete metrics on the same manifold satisfy

\[
C^{-1}g_0\leq g_1\leq Cg_0
\]

uniformly, and use the same flat bundle and differential. In each degree their \(L^2\) norms are equivalent. The maximal distributional domain of \(d\), its closed subspace of cocycles, and the closure of its image are therefore the same sets with equivalent norms. The identity induces an isomorphism of reduced \(L^2\) cohomology. If the finite deck action is the same, this isomorphism respects every character.

Consequently, compactly supported metric changes preserve every characterwise reduced \(L^2\) Betti number, even at zero essential spectrum. The complete Hodge theorem converts this into equality of harmonic dimensions. This observation permits a convenient uniformly equivalent metric on the same space; it does not permit a change of topology, a different flat bundle, or replacement by an orbifold model.

For an ALF end, changing the \(1/r\) coefficient while retaining the same circle bundle may be a uniformly equivalent metric change. Replacing that bundle by a product circle is a different operation and is not authorized by this lemma. In the full monopole space, the uniform equivalence must also hold when internal clusters degenerate.

## Why flat transverse dimension helps

For the complete flat product \(\mathbb R^m\times T\), with compact flat torus \(T\) and \(m>2\), the de Rham operator has neither \(L^2\) zero modes nor \(W\)-zero modes.

For the torus-zero sector, its energy is the Euclidean gradient energy coefficientwise. The homogeneous Sobolev inequality on \(\mathbb R^m\) excludes a nonzero parallel form from the energy completion. Equivalently, a parallel coefficient has positive capacity on every fixed ball and cannot be approximated locally by compactly supported sections whose Dirac energy tends to zero. Nonzero torus Fourier modes have a positive gap. Fourier decomposition then excludes all remaining harmonic coefficients. Averaging under a finite isometry group preserves these conclusions on the invariant subspace of the smooth cover.

In the identical-cluster model, \(m=3(d-1)>2\) for every \(d\ge2\). This favorable fact is stronger than the scalar observation that some harmonic functions on an exterior domain have finite Dirichlet energy: a scalar function such as \(1/r\) is not a zero mode of \(d+d^*\).

The relative theorem therefore controls arbitrary compact modifications of a genuinely identified smooth flat-product end without introducing a half-bound correction. It offers a way to bypass a detailed long-time heat comparison in that setting. It does not automatically apply to the monopole end:

* The actual end is not exactly the product operator, and the circle bundle may be nontrivial. A static indicial or Hardy estimate must justify the required deformation and extended-domain comparison.
* The two-cluster free quotient has compact orbifold singularities. Carron's cited statement is for smooth complete manifolds; an appropriate smooth comparison or equivariant formulation must be supplied before applying it to this model.
* For \(d\ge3\), the free permutation quotient has collision strata extending to infinity. Resolving their geometry is not a compact cobordism. Those strata encode precisely the nested-cluster issue.
* An internal harmonic projection can add the critical connection or potential identified in [heat-model.md](heat-model.md). The flat transverse dimension alone does not exclude these terms.

The useful static target is consequently a no-half-bound theorem for the full projected end, including collision strata. If obtained, it would replace the long-time portion of the heat argument by a finite-dimensional domain statement.

## A zero regulator index can miss an even threshold kernel

The following explicit one-dimensional Dirac example disproves an abstract inference that would otherwise be tempting: a family of Fredholm regulators with index zero, converging to an operator whose kernel has only even parity, need not have a zero kernel in the limit.

Choose \(a>1/4\) and set

\[
A_0=\frac d{dx}+\frac{2ax}{1+x^2},\qquad
D_0=\begin{pmatrix}0&A_0^*\\A_0&0\end{pmatrix}
\]

on \(L^2(\mathbb R)\oplus L^2(\mathbb R)\), with the first summand even. Direct solution gives

\[
\ker A_0=\mathbb C(1+x^2)^{-a},\qquad
\ker A_0^*=0.
\]

The first solution is square integrable because its squared tail is \(|x|^{-4a}\). The adjoint solution \((1+x^2)^a\) is not square integrable. Since the potential tends to zero, translated long-wavelength test sections give Weyl sequences at zero. Thus \(D_0\) is not Fredholm on its ordinary \(L^2\) domain, but its kernel index is \(1\), entirely in even parity.

For \(m>0\), put \(A_m=A_0+m\) and form \(D_m\) in the same way. Both asymptotic masses equal \(m\), so \(D_m\) is Fredholm. More explicitly, with \(w(x)=2ax/(1+x^2)\), the two diagonal entries of \(D_m^2\) are \(-\partial_x^2+(m+w)^2\mp w'\). Outside a sufficiently large compact set their potentials are at least \(m^2/2\), giving coercivity at infinity for each fixed \(m\). The two possible zero modes are

\[
u_m(x)=e^{-mx}(1+x^2)^{-a},\qquad
v_m(x)=e^{mx}(1+x^2)^a.
\]

The first diverges at negative infinity and the second at positive infinity. Hence

\[
\ker D_m=0,\qquad \operatorname{ind}D_m^+=0
\quad(m>0),
\qquad I_{L^2}(D_0^+)=1.
\tag{6}
\]

Moreover \(\|D_m-D_0\|=m\). The resolvent identity gives norm-resolvent convergence away from the real axis. Even this convergence does not imply continuity of the zero-energy kernel projection.

There are no regulated zero modes in this example, so a no-escape assertion about regulated zero modes is vacuous. A successful upper bound on the unregulated kernel also needs persistence of its threshold classes, not merely tightness of any regulated kernel. This example is a Dirac-type obstruction, not a counterexample to Sen's conjecture or to a theorem using additional hyperkähler structure.

## An explicit escaping cluster state

The reverse failure occurs in exactly the free two-cluster model. Let \(X=\mathbb R^3\times S^1_L\), let \(\sigma(x,\theta)=(-x,-\theta)\), and impose exchange invariance with the even internal line of [heat-model.md](heat-model.md). For an invariant real function \(f\), set

\[
d_m=d+m\,df\wedge,\qquad
D_m=d_m+d_m^*=D+m(df\wedge+\iota_{\nabla f}).
\]

With \(f=r^2/2\),

\[
D_m^2=-\sum_{j=1}^3\partial_{x_j}^2+m^2r^2+m(2N_x-3)+\Delta_{S^1},
\]

where \(N_x\) is the Euclidean form degree. Its only Euclidean zero mode is the scalar Gaussian

\[
u_m(x)=(m/\pi)^{3/4}e^{-mr^2/2}.
\]

Tensoring with the circle zero modes gives \(u_m\otimes1\) and \(u_m\otimes d\theta\). Exchange preserves the first and negates the second. The invariant quotient therefore has one even zero mode and Fredholm index \(+1\), for every \(m>0\). At \(m=0\), the free \(L^2\) kernel is zero.

Its normalized mass in \(r\le R\) is

\[
M_m(R)=\operatorname{erf}(\sqrt mR)
-\frac2{\sqrt\pi}\sqrt mR\,e^{-mR^2}
\le\frac4{3\sqrt\pi}(\sqrt mR)^3.
\tag{7}
\]

For fixed \(R\), this tends to zero. The state escapes at radius \(m^{-1/2}\). The relative model has an orbifold core, but this phenomenon is not caused by orbifold singularities: the ordinary Witten oscillator on smooth \(\mathbb R^n\) also has a normalized even Gaussian for every positive mass and no unregulated \(L^2\) kernel.

The same mechanism survives with a bounded asymptotic mass. Take \(f=\sqrt{1+r^2}\). Its Hessian is positive, and the Euclidean Witten Laplacian can be written as its nonnegative scalar factor plus \(2m\operatorname{Hess}(f)\) acting on positive form degree. Hence its only Euclidean zero mode is proportional to \(e^{-mf}\). The circle and exchange argument again give quotient index \(+1\). Since \(|df|\to1\) and \(\operatorname{Hess}f\to0\), the square has essential threshold \(m^2\), so this is Fredholm for each fixed positive \(m\).

If \(Z_m=\int_{\mathbb R^3}e^{-2m\sqrt{1+r^2}}dx\), the inequalities \(r\le\sqrt{1+r^2}\le r+1\) yield

\[
e^{-2m}\pi m^{-3}\le Z_m\le\pi m^{-3},\qquad
M_m(R)\le\frac43e^{2m}(mR)^3\to0.
\tag{8}
\]

Here the escape scale is \(m^{-1}\). Coercivity at infinity is not uniform as the regulator is removed.

Giving the reference circle antiperiodic flat holonomy removes both circle zero modes. Its regulated kernel is then zero for every \(m>0\), while the periodic exchange-invariant channel has index \(+1\). At \(m=0\), both free kernels vanish. Thus even a relative subtraction between resonant and nonresonant channels need not cancel the escaping regulator state.

Hitchin's degree restriction applies to the undeformed de Rham operator. It does not apply to these Witten ground states, whose relative degree is zero rather than the desired middle degree two. The regulator changes the equations to which the hyperkähler argument applies.

## What a regulator proof would still require

For a bounded perturbation \(D_m=D+mA\), normalized solutions of \(D_m\psi_m=0\) obey \(\|D\psi_m\|\le m\|A\|\). If these solutions are uniformly tight in \(L^2\), local elliptic compactness produces subsequences converging strongly globally to nonzero solutions of \(D\psi=0\). This supplies persistence of regulated states into the unregulated kernel. The example (7) violates tightness, while (6) shows that tightness of regulated states alone cannot bound the unregulated kernel from above.

A route to vanishing from a zero regulated index therefore needs a separate injectivity or persistence statement for the unregulated target classes, together with the appropriate parity control for the regulated operator. Witten's chain map alone does not supply it:

\[
T_m=e^{-mf},\qquad d_mT_m=T_md.
\]

For \(f\ge0\), \(T_m\) is bounded on \(L^2\), but its inverse \(e^{mf}\) is generally unbounded. It need not induce an injection on reduced \(L^2\) cohomology. In particular, ordinary exactness of the target classes does not make such injectivity automatic.

There is also no continuous flat interpolation between the global deck characters on the quotient: \(\operatorname{Hom}(\mathbb Z_k,U(1))=\mu_k\) is discrete. A continuous change of relative-circle holonomy on an end must be justified as an extension of bundles and operators; it is not a continuous family of the original global flat deck twists.

## Research consequence

The useful new positive route is (4): prove nonparabolicity and absence of extended non-\(L^2\) zero modes for a sufficiently precise projected monopole end, then compute relative character indices by compact comparison. This can replace long-time heat estimates with static domain and end-identification results. The flat transverse model gives encouraging no-half-bound input, but collision geometry and the true internal projection remain essential.

The useful negative result is stronger than a warning about formal exchange of limits. Equation (6) gives zero Fredholm regulator index with a nonzero even threshold kernel; equations (7)–(8) give an explicit escaped state, including one that survives relative subtraction. A Callias or Witten regulator must account for both directions of kernel discontinuity.

The next step for this route is a static Hardy/indicial estimate for the projected \(2+2\) de Rham operator that identifies its \(W\)-kernel with its \(L^2\)-kernel, followed by a smooth same-end comparison retaining the circle bundle and exchange lift. The regulator computations suggest no shortcut around that estimate. No commit was made for this note.
