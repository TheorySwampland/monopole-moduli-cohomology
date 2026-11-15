# Exact free cluster heat flux

Status on 2026-11-15: the free quotient model is computed exactly, including its relative circle and exchange action. Its integrated outer heat flux is \(-1\) for the natural even internal line. Transfer to the smooth monopole metric is unproved. In particular, the quotient model has a singular core, and its small-time contribution cannot be identified with a smooth monopole bulk term.

This develops the boundary statement in [index.md](index.md). The calculation uses the ordinary heat kernel on a flat covering space and a finite-group projector. It does not impose an artificial boundary condition at a finite cluster separation.

## Two-cluster model

Let

\[
X=\mathbb R^3_x\times S^1_L,\qquad
g_0=|dx|^2+d\theta^2,\qquad \theta\in\mathbb R/L\mathbb Z,
\]

and let

\[
\sigma(x,\theta)=(-x,-\theta).
\]

We work on complex de Rham forms on \(X\). The projection to exchange character \(\varepsilon\in\{+1,-1\}\) is

\[
Q_\varepsilon=\frac{1+\varepsilon\sigma^*}{2}.
\]

For the charge-\(4\), character-\(2\) channel, the proposed internal factor is the tensor product of the two charge-\(2\) odd-character harmonic form lines. Each internal form has degree \(2\). Interchanging the factors therefore has Koszul sign \((-1)^{2\cdot2}=+1\), and their tensor product has even degree \(4\). The model uses \(\varepsilon=+1\), provided there is no additional phase or deck holonomy in the actual exchange lift. That last proviso is separate from the even-degree calculation.

The internal tensor factor has dimension one and even parity, so it multiplies the relative de Rham supertrace by \(+1\). The model retains both circle-harmonic degrees, \(1\) and \(d\theta\); dropping the latter would give an incorrect factor of two.

## Exact circle cancellation

The scalar circle heat kernel is

\[
K_{S^1}(t;\theta,\theta')
=\frac1L\sum_{n\in\mathbb Z}
\exp\left(-\frac{4\pi^2n^2t}{L^2}\right)
\exp\left(\frac{2\pi i n(\theta-\theta')}{L}\right).
\]

Its reflection trace is exactly

\[
\int_0^L K_{S^1}(t;\theta,-\theta)\,d\theta=1
\qquad(t>0).
\tag{1}
\]

Indeed, integration kills every nonzero Fourier mode. Equivalently, reflection maps mode \(n\) to mode \(-n\), so it has no trace on a nonzero mode pair. This is an exact identity at every time, not an approximation by the lowest Fourier mode.

On circle forms, reflection has eigenvalues \(+1\) on degree zero and \(-1\) on degree one. Consequently its de Rham supertrace is \(2\) times (1). The untwisted circle supertrace is zero. These facts explain why the circle radius disappears from the calculation while its fermionic degree remains essential.

If instead the relative circle carries a reflection-compatible antiperiodic flat line, its Fourier labels are \(n+\tfrac12\); none are fixed by reflection. The analogous reflection trace is zero. Thus the result below assumes the trivial relative circle holonomy appropriate to the proposed zero-relative-momentum channel. Determining that holonomy from the actual character and gluing action is part of the geometric identification.

## Localized supertrace

Let \(\rho:[0,\infty)\to[0,1]\) be smooth, equal to one near zero, compactly supported, and nonincreasing. Set \(\chi_R(x,\theta)=\rho(|x|/R)\). Let \(D_0=d+d_{g_0}^*\) and \(\Delta_0=D_0^2\). Define

\[
F_{R,\varepsilon}(t)
=\operatorname{Str}\left(
\chi_R^{1/2}Q_\varepsilon e^{-t\Delta_0}\chi_R^{1/2}
\right).
\tag{2}
\]

In the parallel frame of \(\Lambda^*T^*X\), the identity term has fiber supertrace \((1-1)^4=0\). The derivative of \(\sigma\) is \(-I_4\), so the twisted fiber supertrace is

\[
\sum_{j=0}^4(-1)^j(-1)^j\binom4j=16.
\]

The Euclidean scalar kernel at the reflected point is

\[
K_{\mathbb R^3}(t;x,-x)
=(4\pi t)^{-3/2}\exp(-|x|^2/t).
\]

Combining this expression with (1) and the factor \(1/2\) in \(Q_\varepsilon\) gives the exact formula

\[
F_{R,\varepsilon}(t)
=8\varepsilon(4\pi t)^{-3/2}
\int_{\mathbb R^3}\rho(|x|/R)e^{-|x|^2/t}\,dx.
\tag{3}
\]

After \(x=Ry\) and \(t=R^2\tau\),

\[
F_{R,\varepsilon}(R^2\tau)
=\varepsilon\Phi_\rho(\tau),\qquad
\Phi_\rho(\tau)
=(\pi\tau)^{-3/2}
\int_{\mathbb R^3}\rho(|y|)e^{-|y|^2/\tau}\,dy.
\tag{4}
\]

Equivalently,

\[
\Phi_\rho(\tau)
=\frac4{\sqrt\pi}\int_0^\infty
\rho(\sqrt\tau\,u)u^2e^{-u^2}\,du.
\]

Hence \(\Phi_\rho(0+)=1\), \(\Phi_\rho(\infty)=0\), and \(\Phi_\rho\) is nonincreasing. At fixed \(R\),

\[
\lim_{t\downarrow0}F_{R,\varepsilon}(t)=\varepsilon,
\qquad
\lim_{t\to\infty}F_{R,\varepsilon}(t)=0.
\tag{5}
\]

The large-time limit also agrees with absence of \(L^2\) harmonic forms on the flat covering space: after Fourier transformation in \(x\), a harmonic form would be supported at zero Euclidean frequency, a null set for an \(L^2\) transform.

## Annular flux and ordered limit

The localized derivative identity from [index.md](index.md) gives

\[
q_{R,\varepsilon}(t):=
\frac12\operatorname{Str}_{\mathrm{loc}}
\left(Q_\varepsilon[D_0,\chi_R]D_0e^{-t\Delta_0}\right)
=F'_{R,\varepsilon}(t).
\tag{6}
\]

The commutator is supported in the annulus where \(\rho'(|x|/R)\ne0\), away from the singular core of the quotient. Equations (4)–(6) give

\[
q_{R,\varepsilon}(R^2\tau)
=\frac{\varepsilon}{R^2}\Phi_\rho'(\tau),
\qquad
\lim_{T\to\infty}\lim_{a\downarrow0}
\int_a^Tq_{R,\varepsilon}(t)\,dt=-\varepsilon.
\tag{7}
\]

This result holds for each \(R\); taking \(R\to\infty\) afterward leaves it unchanged. The integral is absolutely convergent because \(\Phi_\rho\) is monotone. The dominant time scale is \(t\sim R^2\).

For a sharp ball cutoff, obtained as a smooth-cutoff limit, (3) becomes

\[
F_{R,\varepsilon}(t)
=\varepsilon\left[
\operatorname{erf}\left(\frac R{\sqrt t}\right)
-\frac{2R}{\sqrt{\pi t}}e^{-R^2/t}
\right],
\tag{8}
\]

and

\[
q_{R,\varepsilon}(t)
=-\frac{2\varepsilon R^3}{\sqrt\pi\,t^{5/2}}
e^{-R^2/t}.
\tag{9}
\]

Substituting \(u=R^2/t\) in the integral of (9) gives

\[
\int_0^\infty q_{R,\varepsilon}(t)\,dt
=-\frac{2\varepsilon}{\sqrt\pi}
\int_0^\infty u^{1/2}e^{-u}\,du
=-\varepsilon.
\]

Thus the natural even line gives outer defect \(-1\) exactly. The scaled sharp-cutoff integrand is \(-2\varepsilon\pi^{-1/2}\tau^{-5/2}e^{-1/\tau}\), exponentially small at zero and integrable at infinity.

The exhaustion and long-time limits do not commute:

\[
\lim_{R\to\infty}\lim_{t\to\infty}F_{R,\varepsilon}(t)=0,
\qquad
\lim_{t\to\infty}\lim_{R\to\infty}F_{R,\varepsilon}(t)=\varepsilon.
\]

Removing the cutoff at fixed time would therefore lose precisely the defect of interest.

## Singular core and exterior restriction

The exchange involution fixes \((0,0)\) and \((0,L/2)\). The quotient of the full covering space is an orbifold, whereas exchange acts freely on \(\{|x|>r_0\}\times S^1\) for every \(r_0>0\). The two fixed points account for the short-time value in (5): before projection, each has de Rham Lefschetz contribution \(+1\); the exchange projector multiplies their sum by \(\varepsilon/2\).

This model fixed-point term must not be confused with the small-time term of a free deck action on the smooth monopole space. In the relative character identity of [index.md](index.md), the latter small-time terms cancel. Only the model's annular current is proposed as a comparison for the asymptotic flux, after the actual channel identification has been justified.

The distinction is visible without any asymptotic argument. For a shell cutoff \(\chi_R-\chi_{r_0}\), using the same full-cover heat kernel,

\[
F_{\mathrm{shell}}(t)
=F_{R,\varepsilon}(t)-F_{r_0,\varepsilon}(t),
\]

so both endpoint limits vanish and the integrated total shell current is zero. Its outer current is \(-\varepsilon\), while its subtracted inner current is \(+\varepsilon\). Deleting the model core does not eliminate the need to account for the inner end.

Likewise, replacing the full-cover heat kernel by the heat kernel of an exterior boundary-value problem is a new problem. Different conditions at \(|x|=r_0\) can change the kernel and its threshold behavior. No such replacement is made here.

## General identical-cluster model

The same exact calculation extends to \(d\ge2\). This extension was supplied by the root research agent during the present batch.

Let \(V=\{(a_1,\ldots,a_d)\in\mathbb R^d:\sum a_i=0\}\), let \(\Lambda\subset V\) be a full permutation-invariant lattice, and set

\[
E=V\otimes\mathbb R^3,\qquad T=V/\Lambda,
\qquad X_d=E\times T.
\]

Use permutation-invariant flat metrics, the natural \(S_d\) action, and its invariant projector. Assume the internal line has even parity, trivial permutation character, and no additional torus holonomy. The tangent representation is four copies of \(V\). For \(\pi\in S_d\), its de Rham fiber supertrace is

\[
\det(1-\pi|_V)^4.
\]

If \(\pi\) has more than one cycle, it has a fixed vector in \(V\), so this factor vanishes pointwise at every finite spatial cutoff. No product of an infinite volume with zero is used.

If \(\pi\) is a \(d\)-cycle, then \(\det(1-\pi|_V)=d\). Only the zero Fourier lattice vector is fixed by \(\pi\), hence the scalar torus equivariant heat trace is exactly \(1\). The full spatial Gaussian integral is

\[
\int_E(4\pi t)^{-3(d-1)/2}
e^{-|x-\pi x|^2/(4t)}\,dx=d^{-3}.
\]

Each \(d\)-cycle therefore contributes \(d^4d^{-3}=d\); averaging over \(S_d\) gives \((d-1)!d/d!=1\). At any compact spatial cutoff equal to one near zero, the small-time limit is \(1\) and the large-time limit is \(0\). The integrated outer current is again \(-1\).

For a cutoff obtained by dilation, the supertrace depends exactly on \(t/R^2\). Its large-scaled-time decay is \(O(\tau^{-3(d-1)/2})\), and the differentiated current has one additional inverse power. This provides an exact general-\(d\) realization of the free value suggested by [Dorey–Hollowood–Khoze, equation (2.9) and §3](https://arxiv.org/pdf/hep-th/0105090v1). Its singular-core and channel-identification limitations are the same as for \(d=2\).

## Negative-mass ALF comparison

The following scaling analysis identifies a sufficient direction of attack; it is not a heat-kernel comparison theorem.

On an ordered two-cluster end, write a negative-mass ALF model schematically as

\[
g=V\,|dx|^2+\ell^2V^{-1}\eta^2,\qquad
V=1-\frac a r+O(r^{-2}),\qquad
\eta=d\theta+A,\qquad |dA|=O(r^{-2}).
\]

The expression is used only for sufficiently large \(r\), where \(V>0\). The parameter \(\ell\) is fixed. The circle bundle can be topologically nontrivial. Nevertheless, circle-invariant forms admit the global decomposition

\[
\omega=\alpha+\eta\wedge\beta,
\]

with base forms \(\alpha,\beta\), and

\[
d\omega=d\alpha+dA\wedge\beta-\eta\wedge d\beta.
\]

Thus on the zero-circle-mode bundle the circle curvature enters \(D\) as a zeroth-order term of size \(O(r^{-2})\). After a unitary identification of the volume densities and form metrics, the expected difference from the flat zero-mode de Rham operator has the form

\[
D_{\mathrm{eff}}-D_{\mathrm{flat}}
=O(r^{-1})\partial_x+O(r^{-2}),
\tag{10}
\]

with corresponding derivative bounds. Under \(x=Ry\), the rescaled operator \(D_R=R\mathcal U_R^{-1}D_{\mathrm{eff}}\mathcal U_R\) then satisfies

\[
D_R-D_{\mathrm{flat}}=O(R^{-1})
\]

in coefficients on each fixed annulus \(0<c\le|y|\le C\). The ordinary \(1/r\) ALF metric correction and \(1/r^2\) circle curvature are subcritical in this sense. A nontrivial circle Chern class does not by itself create an order-one angular connection on the two-dimensional bundle spanned by \(1\) and \(\eta\).

By contrast, an effective Berry connection with Cartesian coefficients \(O(r^{-1})\) enters \(D\) at critical size, and a potential \(O(r^{-2})\) enters \(\Delta\) at critical size. Either can survive the rescaling and alter the limiting heat flux.

For a normalized real one-dimensional internal harmonic line, the local Berry coefficient \(\langle\psi,d\psi\rangle\) is zero. The ordered separation space \(\mathbb R^3\setminus\{0\}\) is simply connected, which removes flat real-line holonomy there. A discrete exchange sign can still survive on the quotient. More significantly, vanishing of the Berry coefficient does not remove a possible Born–Huang contribution \(\|(1-\Pi)d\psi\|^2\): angular variation of the internal projection of size \(O(r^{-1})\) would produce a critical \(O(r^{-2})\) term. An estimate such as \(\nabla\Pi=O(r^{-2})\) would make this particular term subcritical.

Rotation invariance of the charge-\(2\) harmonic form makes an angularly constant leading internal line plausible. A uniform gap in the relevant internal symmetry sector would help justify perturbation of that projection. Such a gap is an additional analytic statement; it does not follow from one-dimensionality of the kernel alone.

Exact cancellation of nonzero circle modes persists for any operator that commutes with an exact circle action and whose exchange lift maps Fourier weight \(m\) to \(-m\): the exchange-twisted trace has no diagonal block for \(m\ne0\). This does not remove the untwisted part of a curved de Rham heat trace, and approximate circle symmetry requires error estimates. It also does not establish that the actual relative character difference reduces to this exchange projection.

## Shrinking-core obstruction

Convergence of coefficients on scaled annuli is weaker than convergence of the relevant heat kernels. The original compact core shrinks to the origin after dilation. Its limiting operator domain can retain threshold information.

An elementary scalar example makes the issue precise. In the radial sector of the three-dimensional exterior \(r\ge r_0\), set \(u(r)=rf(r)\). The radial Laplacian becomes \(-u''\). A condition

\[
u'(r_0)=h\,u(r_0)
\]

rescales to

\[
\partial_yu(r_0/R)=Rh\,u(r_0/R).
\]

For a fixed positive \(h\), the limiting condition at zero is Dirichlet. For \(h=0\), it remains Neumann, and the zero-energy solution \(u=\mathrm{constant}\), or \(f=1/r\), is a threshold resonance. The same exterior differential expression can therefore have different limiting heat kernels depending on data at a shrinking core. This is an illustration of the missing domain control, not a claim that such a resonance exists in the monopole channel.

The free or Friedrichs limiting channel must be established, together with its appropriate bundle and exchange action; it cannot be inferred solely from (10).

## Sufficient transfer estimate

Suppose the actual character difference has first been reduced to the proposed channel and its complement with controlled errors. Write its annular current as \(q_R^{\mathrm{actual}}(t)\) and define

\[
J_R(\tau)=R^2q_R^{\mathrm{actual}}(R^2\tau).
\]

A sufficient transfer statement is

\[
\int_0^\infty
\left|J_R(\tau)-\Phi_\rho'(\tau)\right|\,d\tau
\longrightarrow0.
\tag{11}
\]

It would imply that the actual channel flux tends to \(-1\). A usable proof could establish convergence on every compact interval \([\epsilon,S]\subset(0,\infty)\), plus uniform bounds of the form

\[
|J_R(\tau)|\le C\tau^{-N}e^{-c/\tau}
\quad(0<\tau\le1),\qquad
|J_R(\tau)|\le C\tau^{-1-\delta}
\quad(\tau\ge1),
\]

for some \(\delta>0\), and corresponding control of all discarded channels. The exact sharp-ball model has \(\delta=3/2\). The small-time bound is natural for a twisted kernel whose reflected points have separation comparable to \(R\) on the cutoff annulus; it is not automatic for every term of the actual relative-character heat kernel.

What is still needed is a uniform projected heat analysis that proves the correct limiting extension, eliminates critical internal terms, handles nested degeneration, and controls the large-time tail. The exact circle trace removes a substantial free-model calculation. It does not remove these threshold estimates.

## Source and resume point

The explicit Gaussian and Fourier calculations in this note are derived here. The interpretation as the monopole index defect is motivated by [Dorey–Hollowood–Khoze, §3](https://arxiv.org/pdf/hep-th/0105090v1); the actual kernel-index reduction and the qualification on the coprime reference are recorded in [index.md](index.md). The ALF scaling discussion was developed with the `alf_scaling` research subagent in this batch.

The next concrete target is to identify the actual exchange lift and relative circle holonomy on the tensor product of the two charge-\(2\) harmonic lines, then prove a projected operator comparison stronger than annular coefficient convergence. A theorem supplying (11), with the nonchannel contribution controlled, would finish the missing boundary computation for this route. No such theorem is claimed here.
