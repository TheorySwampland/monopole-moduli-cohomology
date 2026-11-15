# A direct route for three primitive clusters

Research date: 2026-11-15. This note extends the finite-cover approach beyond gcd two. It derives an actual pair-end transgression with a square-integrable primitive, its uniform outer cutoff estimate, and the finite degree-three-to-six Čech/curvature complex. These supply a concrete route toward a primitive with at most linear growth in the outer scale. The bounded wall-to-core transfer for a general form remains to be constructed; no gcd-three vanishing theorem is claimed here.

Write

\[
k=3q,\qquad p=3s,\qquad \gcd(q,s)=1,
\qquad I=6q-6,\qquad h=I+4=6q-2.
\]

The target range has \(q\ge2\). The same relative algebra at \(q=1\) provides the charge-three model, but does not remove any geometric qualification by itself. All degrees in the finite complex below are written relative to \(I\).

## What the finite cover leaves

The nonresonant construction of [phase-cover.md](phase-cover.md) still applies. Its bounded primitive removes those pieces and leaves the two resonant types

\[
(q,q,q),\qquad (2q,q).
\tag{1}
\]

The finite cover has compact internal core families in each chart. Nevertheless, the two types must be joined: a triple of separated primitive cores can approach a pair collision in its normalized direction while the physical pair separation remains large. There is no single compact-core resonant tube as in the gcd-two argument.

After circle averaging on a coarse \((2q,q)\) tube, the selected internal characters are \(2s\) on \(X_{2q}\) and \(s\) on \(X_q\). Their compactly supported degrees are

\[
4q\quad\text{and}\quad2q-2,
\]

so the product compact class is in degree \(h\). A closed target form with compact internal support in an entire coarse tube projects to a relative degree-zero function. Such a function is constant, and the infinite outer volume forces it to vanish if it is \(L^2\).

This local observation must not be applied to an arbitrary restriction or to a cutoff piece. An internal cutoff produces an overlap trace; the projected coefficient can then vary with outer position. The exact transgression below records that missing term.

## An \(L^2\) primitive of the merged-pair compact class

First work on \(X_{2q}\) in character \(2s\). Put

\[
J=4q-4.
\]

The retained two-cluster end has primitive internal product \(X_q\times X_q\), with a compactly supported selected generator \(\gamma\) of degree \(J\). Normalize its pairing with a dual ordinary class to be nonzero. It can be chosen rotationally invariant and exchange-even, as in the fixed-support construction for gcd two.

Let \(r\) be the relative radius, \(\theta\) a relative-circle connection, and \(\sigma\) the normalized area form of the relative direction sphere. On the finite cover of the retained end, put

\[
z_{\mathrm{pair}}=\gamma\wedge\theta\wedge\sigma.
\tag{2}
\]

This is closed: \(d\gamma=0\), and \(d\theta\) is proportional to \(\sigma\), whose square vanishes on the two-sphere. Exchange reverses both \(\theta\) and \(\sigma\), so (2) descends with the required character. The finite-cover and normalization issues are the same fixed-compact-core ones handled in the phase-cover note.

The relative metric is uniformly equivalent to

\[
dr^2+r^2g_{S^2}+g_{S^1}
\]

on the support of \(\gamma\). Hence

\[
|z_{\mathrm{pair}}|\asymp r^{-2},\qquad
\int_{r>B}|z_{\mathrm{pair}}|^2\,d\operatorname{vol}
\le C/B.
\tag{3}
\]

Take a radial cutoff \(\chi\) which is zero before the actual retained chart begins and one for large \(r\). Extend internally by zero and define

\[
b_{\mathrm{pair}}=\chi(r)z_{\mathrm{pair}},\qquad
c_{\mathrm{pair}}=db_{\mathrm{pair}}=d\chi\wedge z_{\mathrm{pair}}.
\tag{4}
\]

The primitive is globally \(L^2\) on \(X_{2q}\), while \(c_{\mathrm{pair}}\) is compactly supported, closed, and has degree \(J+4=4q\).

Its compact-support class is nonzero. To justify the global dual class, take a compact internal representative in the opposite character with nonzero pairing against \(\gamma\). It defines a closed degree-\(J\) form on the whole sufficiently distant end by the same internal zero extension. The end restriction sequence is surjective from \(H^J(X_{2q})_{-2s}\) because \(H_c^{J+1}(X_{2q})_{-2s}=0\). Thus this end class is the restriction of a global ordinary class. Pairing (4) with it factors into the nonzero internal pairing and the relative integral of \(d\chi\wedge\theta\wedge\sigma\). Since Segal–Selby gives a one-dimensional \(H_c^{J+4}(X_{2q})_{2s}\), it generates that group. Every other compact representative of that class differs by the differential of a compactly supported form. Thus every such representative also has an \(L^2\) primitive with the tail (2), after changing its compact part.

There is no contradiction with nontrivial compactly supported cohomology: the primitive in (4) is not compactly supported. Nor does this use an internal \(L^2\) spectral gap. It follows from the explicit retained end, ordinary compact-support pairing, and the inverse-square tail.

Tensoring with a compact primitive charge-\(q\) class produces the degree-\(h\) coarse compact generator and its degree-\(h-1\) primitive on the internal product \(X_{2q}\times X_q\).

## Exact transgression in an outer triple chart

Let \(R\) be the separation of the merged pair from the third primitive cluster. Fix a small constant \(\delta>0\). Choose \(\tau\) equal to one below one and zero above two, and set

\[
b_R=\tau\!\left(\frac r{\delta R}\right)b_{\mathrm{pair}}.
\]

For sufficiently large \(R\), the cutoff equals one on the support of \(c_{\mathrm{pair}}\). The full exterior differential, including the outer radius, gives the exact identity

\[
db_R=c_{\mathrm{pair}}+e_R,
\qquad
e_R=d\tau\!\left(\frac r{\delta R}\right)
\wedge b_{\mathrm{pair}}.
\tag{5}
\]

In particular,

\[
d\tau\!\left(\frac r{\delta R}\right)
=\tau'\!\left(\frac r{\delta R}\right)
\left(\frac{dr}{\delta R}-\frac r{\delta R^2}dR\right).
\tag{6}
\]

Both terms in (6) must be retained. The error is closed because its support is disjoint from that of \(c_{\mathrm{pair}}\).

The inner-pair estimates on an outer slice are

\[
\|b_R\|_2\le C,\qquad
\|b_{\mathrm{pair}}-b_R\|_2\le C R^{-1/2},
\]

\[
\|e_R\|_2+\|\partial_R b_R\|_2
\le C R^{-3/2}.
\tag{7}
\]

Indeed, the shell has inner volume of order \(R^3\), the form in (2) has size \(R^{-2}\), and the cutoff derivative contributes \(R^{-1}\). The constants are independent of an additional larger scale. They remain valid after tensoring the third compact primitive core.

Pairing the restriction of (5) to an outer slice with the dual ordinary internal class gives

\[
\int e_R=-\int c_{\mathrm{pair}},
\tag{8}
\]

with the same normalization. Thus \(e_R\) is the oppositely signed fine collision Thom representative. It is not an error whose topological role can be discarded.

If \(f\) is an outer coefficient, the full identity is

\[
d(fb_R)=f(c_{\mathrm{pair}}+e_R)+df\wedge b_R.
\tag{9}
\]

This shows explicitly how a varying coarse coefficient is coupled to its fine trace. It explains why the simple “closed coefficient is constant” argument only applies after a justified compact-support transfer.

On an outer dyadic annulus, the \(L^2\) norm of \(f e_R\) is at most \(C R^{-3/2}\) times the norm of \(f c_{\mathrm{pair}}\), with the common outer measure included. A subsequent angular primitive of size \(O(R)\) therefore turns this particular remainder into a term of size \(O(R^{-1/2})\). This is the useful quantitative direction of (5); inversion of the shrinking Thom representative is not needed.

## The invariant finite Čech/curvature complex

For three primitive points, the ordered normalized configuration is \(S^5\) minus three disjoint collision spheres. The quotient collision stratum is \(S^2\), with normal link \(\mathbb{RP}^2\). There is no further triple-collision stratum on this unit sphere.

Use the standard two-dimensional representation \(V\) of \(S_3\). The computations in [critical.md](critical.md) and [collision-complex.md](collision-complex.md) give the following normalized generators:

| Generator | Relative degree | Origin |
| --- | --- | --- |
| \(z\) | 3 | Fine invariant residue \(\Theta\in(H^2\otimes V)^{S_3}\) |
| \(c\) | 4 | Coarse merged-pair compact class |
| \(b\) | 4 | Fine \((H^2\otimes\Lambda^2V)^{S_3}\) |
| \(a\) | 5 | Fine \((H^4\otimes V)^{S_3}\) |
| \(u\) | 5 | Coarse class \(c\) times the outer phase connection |
| \(v\) | 6 | Coarse class \(c\) times the outer sphere area |

The residue isomorphisms identify \(z\) with the pair link generator and \(a\) with that generator times the outer sphere class. Consequently their Čech connecting maps to \(c\) and \(v\) are nonzero. Equation (8) fixes the first map's normalization. The outer phase-circle curvature gives a nonzero map \(u\to v\). Rescale generators to make these three coefficients one.

The fine curvature calculation gives a nonzero \(b\to a\) component. But the total Čech differential must square to zero. It follows that the corrected degree-four-to-five arrow is

\[
Dz=c,\qquad Db=a-u,\qquad
Da=v,\qquad Du=v,
\qquad Dc=Dv=0.
\tag{10}
\]

The \(-u\) term is essential. Keeping only the fine curvature arrow \(b\to a\), while retaining the nonzero collision residue \(a\to v\), would violate \(D^2=0\). This is the connection between the fine curvature calculation and the coarse attachment, rather than an optional sign choice.

In the bases \(z\), \((c,b)\), \((a,u)\), \(v\), the matrices are

\[
D_3=\binom10,\qquad
D_4=\begin{pmatrix}0&1\\0&-1\end{pmatrix},\qquad
D_5=\begin{pmatrix}1&1\end{pmatrix}.
\tag{11}
\]

Thus \(\ker D_4=\operatorname{im}D_3\): the target relative degree four is exact. Also \(\ker D_5=\operatorname{im}D_4\). Replacing \(a\) by \(a-u\) displays the exact pairs \(z\to c\), \(b\to(a-u)\), and \(u\to v\). The coarse class \(c\theta_{\mathrm{out}}\sigma_{\mathrm{out}}\) remains in relative degree seven, consistent with the top class of the filled angular model.

Equation (10) is a finite chain normalization derived from the nonzero connecting and curvature maps. It does not claim that the six displayed symbols, with no differential-form corrections, form a literal subcomplex of arbitrary chosen connection forms. Those corrections are part of the bounded transfer problem.

## Why the relevant estimate can be linear

In the filled spherical coefficient model, the torus exterior degrees are \(a=0,1,2\), and the coefficients are \(\Lambda^aV\). The required angular degrees for target forms and their primitives are

\[
4-a\quad\text{and}\quad3-a.
\]

All lie strictly between zero and five. The finite-quotient spherical cohomology calculation therefore has no harmonic component in either range. A unit-sphere angular Hodge homotopy is bounded; under radius \(R\), its degree-minus-one norm grows by at most \(C R\).

The residue block (10) does not force a worse bound in target degree. Its target closed component \(c\) is removed by the square-integrable pair primitive (4). The degree-four fine generator \(b\) has the nonzero outgoing component \(a-u\), so it is excluded by closedness after exact transfer. One does not need to invert the entire degree-five-to-six curvature map \(u\to v\) in order to solve for a degree-four primitive. Such an indiscriminate inversion could introduce an unnecessary \(R^2\) factor.

The critical radial class associated with \(z\) cannot be ignored on the punctured fine configuration. Its normal collision residue is nonzero, and its unfilled radial complex can have nonclosed range. Equations (5) and (10) explain the candidate removal mechanism: retain the coarse compact class and its trace, then contract their exact pair. Declaring the punctured angular coefficient acyclic before this operation would be incorrect.

There is also a curvature qualification. The actual fine GM curvature is singular in unit-sphere coordinates near a collision, with size set by the physical pair separation \(r\), not by \(R\) alone. A uniform \(O(R^{-2})\) curvature estimate is valid away from collision tubes but cannot be used throughout them. The pair transfer is needed precisely there.

## A bounded extension target

A sufficient next lemma is now explicit. On each large outer annulus, transfer the actual selected de Rham complex to the filled angular coefficient complex together with the finite block (10), using operators with the following bounds:

* Fixed-compact-core contractions are uniformly bounded in physical \(L^2\).
* The pair residue-to-compact map is implemented by (5), retaining its fine Thom term and the \(dR\) term in (6).
* The remaining residue-free normal forms admit a bounded extension across the shrinking angular collision tubes.
* Angular homotopies have norm at most \(C R\), and all remainder operators after those homotopies have norm tending to zero, or are exact finite-rank terms already included in (10).

There is a useful elementary extension estimate behind the third item. On a normal annulus \(\epsilon<\rho<2\epsilon\) in \(\mathbb R^3\), a closed form whose normal sphere-top residue is zero has a normal Poincaré homotopy of norm \(O(\epsilon)\), after retaining its degree-zero component. Multiplying that primitive by a cutoff costs \(O(\epsilon^{-1})\), so the closed filling has a norm bounded independently of \(\epsilon\). The same argument is equivariant for the normal transposition and includes the appropriate sign coefficient. In the present application the top residue is first paired with \(c\) by (5); it must not simply be assumed zero.

What is still needed is the **joint** transfer on arbitrary form components, including the circle curvature and the exact overlap restrictions. The bounded extension for a flat normal coefficient complex alone does not identify the full monopole graph domain with the filled-sphere domain. The explicit matrices and the primitive of \(c\) establish the finite obstruction calculation, but not that operator identification.

## Actual geometric scope

The three pair-collision spheres are disjoint. This makes a concrete geometric implementation possible: use the fine triple chart away from three angular tubes and resolved nested \((2q,q)\) charts in those tubes. The latter retain the fine Dirac centers, as in [cluster-overlap.md](cluster-overlap.md), so the metric bounds do not deteriorate when \(r/R\to0\).

At a fixed large inner radius \(B\), the resolved nested chart and the ordinary compact-core coarse chart have a small actual transition. A cutoff isotopy of that transition can join them on \(B<r<2B\); the displacement and derivative estimates are of order \(B^{-1/2}+R^{-1/2}\). This describes a finite collision-horn construction, not a use of the announced full compactification. Its phase and restriction maps still need to be assembled with the bounded transfer above. Exact actual overlap maps, rather than their leading approximations, should be used in the Čech differential.

The fine-chart radial construction on the domain \(R>R_{\min}(\vartheta)\) is being developed separately. Its lower endpoint is a fixed physical pair-separation wall, not a fixed angular cutoff. The wall-to-core map required there is exactly the residue/transgression map represented by (5) and (10).

## Primitive criterion and current conclusion

Suppose the transfer just specified produces an end primitive \(\eta\) with

\[
d\eta=\omega,
\qquad
\left\|\frac{\eta}{1+R}\right\|_2\le C\|\omega\|_2,
\tag{12}
\]

or the corresponding uniformly controlled annular estimate. The outer radius can be patched from the cluster coordinates to a proper function with bounded gradient; charge-weighted center identities and the controlled transitions give the needed local bounds. Such a function may replace distance in the cutoff argument of [primitive.md](primitive.md).

A cutoff of the end primitive leaves a compactly supported closed target-degree remainder. Since \(H_c^h(X_k)_p=0\) for gcd three, that remainder has a compactly supported primitive. Equation (12), or the annular criterion, then forces every target harmonic form to vanish. There is no need to upgrade all intermediate primitives to global unweighted \(L^2\).

The concrete new progress is the generator-level \(L^2\) primitive (4), the exact cutoff and norm estimates (5)–(8), and the differential-compatible cancellation (10)–(11). The remaining obstacle is a bounded wall-to-core transfer realizing that finite complex on general forms with the actual phase-bundle differential. This is narrower than a global QFB compactification theorem, but it has not been completed here.
