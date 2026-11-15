# Gauge-compatible reconstruction

Research date: 2026-11-15, fourth batch. This note develops a proposed proof of the exterior estimate (4) in [coverage.md](coverage.md), including the connection rather than only the Higgs norm. It then explains how the estimate upgrades fixed-ball core convergence to global physical-space \(H^1\) closeness to the pregluing family. The exterior abelian lemma is derived below. Its monopole application uses the stated weak-field regularity and standard core compactness inputs; it has not undergone independent review. It does not establish uniqueness of gluing coordinates, their full differential, or centered/deck-compatible overlap.

The useful construction is to remove the exponentially small nonabelian error by a global Helmholtz correction **before** extracting the individual Coulomb charges. This makes the individual charges exact and prevents small apparent charge errors from accumulating across arbitrary separation ratios.

## Setting and source input

Fix a total charge \(k\), a bound on the number of clusters \(n\le k\), and a fixed core radius \(R\). Let the core centers be \(c_1,\ldots,c_n\), put \(s_i(x)=|x-c_i|\), and assume

\[
r=\min_{i\ne j}|c_i-c_j|\longrightarrow\infty.
\]

All strong-field components assigned to the \(i\)-th cluster lie inside \(B(c_i,R/4)\). Enlarge \(R\), once and for all, to include the weak-field collars. The individual eigenline charges on the spheres are positive integers \(k_i\) with \(\sum_i k_i=k\).

On the exterior \(\Omega_R=\mathbb R^3\setminus\bigcup_i B(c_i,R)\), use

\[
\varphi=|\Phi|,\qquad \tau=\Phi/|\Phi|.
\]

The needed weak-field input is

\[
\varphi\ge m_0>0,\qquad
|\nabla_A^j(d_A\tau)|\le C_{R,j}\sum_i e^{-c s_i}
\quad(0\le j\le2),
\tag{1}
\]

together with uniform local derivative bounds for \((A,\Phi)\) on fixed-radius weak-field balls. All constants depend on \(k,R\), not the position ratios.

The zeroth-order exponential estimate follows from the commutator estimate in [FKS §5](../input/arxiv-1811.00601v2/source/mcasc.tex), label `eq:multipole`, since \(\varphi\) is bounded below there. Its weak-field estimates have label `eq:taubes.c.1.4`. The higher derivative version in (1) is the local elliptic upgrade: put the connection in a uniform weak-field Coulomb gauge on unit balls, differentiate the gauge-fixed Bogomolny system, and apply interior estimates to the off-diagonal equations. Equivalently, uniform higher derivative bounds and the exponentially small zeroth-order off-diagonal term give weaker exponential rates by local interpolation. A smaller positive \(c\) is sufficient throughout this note. This upgrade must be included in a formal proof; it is not an estimate for the global connection difference by itself.

The fixed-core compactness input used later is smooth convergence modulo gauge on fixed balls after translating each core, followed by identification of the limiting finite-energy mass-one monopole. This is the standard local monopole compactness underlying FKS's use of Atiyah–Hitchin Proposition 3.8. The tail argument below verifies the mass and individual charge of such a local limit rather than assuming them from the total charge alone.

## Exact abelian reduction

Use the positive eigenline \(L\) of \(\Phi\) on \(\Omega_R\). The connection induced by orthogonal projection to \(L\), together with its dual on \(L^{-1}\), defines a reducible connection \(A^{\mathrm{red}}\) preserving \(\tau\). Write

\[
A=A^{\mathrm{red}}+W.
\]

The off-diagonal form \(W\) is an algebraic linear function of \(d_A\tau\). In particular, (1) gives the same exponential bounds for \(W\) and its required derivatives.

Normalize the real eigenline curvature \(f\) so that

\[
df=0,\qquad \int_{S_i}f=2\pi k_i,
\]

where \(S_i\) is any sphere surrounding only the \(i\)-th core. Projecting the Bogomolny equation onto \(\tau\) gives

\[
*f=d\varphi+e,
\tag{2}
\]

where \(e\) is quadratic in \(W\), equivalently in \(d_A\tau\). Its precise sign depends on the Lie-algebra normalization and is irrelevant below. The facts used are that (2) is exact, \(f\) is closed, and

\[
|\nabla^j e|\le C_{R,j}\sum_i e^{-c s_i}
\quad(0\le j\le2).
\tag{3}
\]

The scalar multipole coefficients appearing in an approximate expansion of \(\varphi\) are not used as substitutes for the integers \(k_i\).

## A flux-preserving Helmholtz correction

Extend \(e\) to a smooth one-form \(\widetilde e\) on all of \(\mathbb R^3\), setting it to zero inside the core balls and interpolating on fixed collars. It agrees with \(e\) outside radius \(2R\). The collars are disjoint once \(r>8R\). One can retain bounds of the form (3) with constants depending on \(R\); in particular, all required \(L^1\) norms and derivatives are bounded independently of the positions.

Let \(\Delta_0=\sum_a\partial_a^2\), with fundamental solution \(\Gamma(x)=-1/(4\pi|x|)\). Define

\[
w=-\Delta_0^{-1}\operatorname{div}\widetilde e.
\tag{4}
\]

Integration by parts expresses \(w\) as a convolution with \(\nabla\Gamma\), so it has dipole decay rather than a Coulomb term. More precisely, outside the radius-\(2R\) balls,

\[
|\nabla^j w(x)|\le C_{R,j}\sum_i s_i^{-2-j}
\quad(0\le j\le2).
\tag{5}
\]

To see the uniformity, split \(\widetilde e\) into finitely many smooth terms exponentially localized about the individual centers. For a given center, integrate the convolution where \(|y-c_i|\le s_i(x)/2\), using the \(L^1\) bound and kernel decay. On the complement the source is exponentially small. For differentiated kernels use their cancellation against the local Taylor expansion of \(\widetilde e\); (3) controls the resulting integrable singularity. Summing over at most \(k\) centers proves (5). No configuration diameter enters.

Closedness of \(f\) and (2) imply \(\Delta_0\varphi=-\operatorname{div}e\). Consequently

\[
\varphi_H=\varphi-w
\]

is harmonic outside the radius-\(2R\) balls and tends to one at infinity. More importantly,

\[
\operatorname{div}(dw+\widetilde e)=0
\quad\text{on all of }\mathbb R^3.
\]

The divergence theorem therefore gives zero flux for this correction through **each** core sphere, not merely through a sphere surrounding all cores. From (2),

\[
\int_{S_i}*d\varphi_H
=\int_{S_i}\bigl(f-*(dw+e)\bigr)
=2\pi k_i.
\tag{6}
\]

This is the exact individual-flux matching needed for uniform reconstruction.

## Uniform harmonic multipole lemma

**Lemma.** Fix a radius \(a>0\), a bound \(n\le k\), and uniform smooth bounds on the traces of a harmonic function \(u\) on the spheres \(\partial B(c_i,a)\). Suppose \(u\to0\) at infinity, the balls have minimum separation \(r\) sufficiently large compared with \(a,k\), and

\[
\int_{\partial B(c_i,a)}*du=2\pi k_i.
\]

Then, for \(s_i\ge2a\),

\[
\left|\nabla^j\left(u+\sum_i\frac{k_i}{2s_i}\right)\right|
\le C_{a,j}\sum_i s_i^{-2-j}.
\tag{7}
\]

Here the constant is independent of all position ratios.

**Proof.** Represent the exterior Dirichlet solution by single layers,

\[
u(x)=\sum_i u_i(x),\qquad
u_i(x)=\int_{\partial B(c_i,a)}\Gamma(x-y)\sigma_i(y)\,dS_y.
\tag{8}
\]

After rescaling each sphere to the unit sphere, the diagonal single-layer operator is a fixed invertible elliptic operator. The off-diagonal operator has norm at most \(C_k a/r\) between the corresponding Hölder spaces; its kernels are evaluated between disjoint spheres and their derivatives satisfy the same separation bound. A Neumann series therefore solves the boundary equation with uniform density bounds. This is a finite-component inversion; moving one sphere arbitrarily far away only decreases its off-diagonal terms.

The other layers are harmonic throughout the \(i\)-th ball. The flux of the self layer equals its total density, so

\[
\int\sigma_i\,dS=2\pi k_i.
\]

Subtract this exact monopole term in (8). The mean-value estimate for the Newton kernel gives

\[
\left|\nabla^j\left(u_i+\frac{k_i}{2s_i}\right)\right|
\le C_j s_i^{-2-j}
\int |y-c_i|\,|\sigma_i(y)|\,dS_y.
\]

The moment is uniformly bounded by the density estimate, proving (7).

Apply the lemma to \(u=\varphi_H-1\), with \(a=2R\). Uniform boundary regularity follows from the weak-field estimates and (5). Combining (5)–(7) gives

\[
\varphi_D=1-\sum_i\frac{k_i}{2s_i},\qquad
|\nabla^j(\varphi-\varphi_D)|
\le C_{R,j}\sum_i s_i^{-2-j}
\quad(0\le j\le2).
\tag{9}
\]

This derivation uses exact eigenline fluxes rather than an assertion that Taubes's approximate coefficients are individually quantized.

## Connection potential with the same uniformity

Let \(f_D=*d\varphi_D\). Split

\[
f-f_D
=*d(\varphi_H-\varphi_D)+*(dw+\widetilde e)
\tag{10}
\]

on the common exterior.

For the second summand, identify one-forms with vector fields and define the global Coulomb potential

\[
a_e=-\operatorname{curl}\Delta_0^{-1}\widetilde e.
\tag{11}
\]

The identity \(\operatorname{curl}\operatorname{curl}=\nabla\operatorname{div}-\Delta_0\) yields

\[
\operatorname{curl}a_e=dw+\widetilde e,
\qquad \operatorname{div}a_e=0.
\]

Its kernel is again a derivative of \(\Gamma\). The proof of (5) gives

\[
|a_e|\le C_R\sum_i s_i^{-2},\qquad
|\nabla a_e|\le C_R\sum_i s_i^{-3}.
\tag{12}
\]

For the first summand in (10), write

\[
v_i=u_i+\frac{k_i}{2s_i},\qquad F_i=*dv_i.
\]

Each \(F_i\) is closed outside its own fixed ball, has zero flux, and satisfies \(|F_i|\le C_Rs_i^{-3}\), \(|\nabla F_i|\le C_Rs_i^{-4}\). Radial homotopy from infinity about \(c_i\) gives a smooth one-form there. In coordinates \(y=x-c_i\), it is

\[
(a_i)_b(y)=-\int_1^\infty t\,y^a(F_i)_{ab}(ty)\,dt.
\tag{13}
\]

The integral converges because the integrand is \(O(t^{-2}s_i^{-2})\); its derivative has the same integrability with one extra inverse power of \(s_i\). The limiting pullback of \(F_i\) at infinity is zero, so the homotopy identity gives \(da_i=F_i\). Thus

\[
|a_i|\le C_Rs_i^{-2},\qquad
|\nabla a_i|\le C_Rs_i^{-3}.
\]

The sum

\[
a=a_e+\sum_i a_i
\]

therefore satisfies

\[
\boxed{\quad da=f-f_D,\qquad
|a(x)|\le C_R\sum_i s_i^{-2},\qquad
|\nabla a(x)|\le C_R\sum_i s_i^{-3}.\quad}
\tag{14}
\]

This is a potential for the difference of two connections on the same line bundle. It is not a globally defined Dirac potential for either connection separately, and it introduces no Dirac-string estimate.

## Bundle and framing identification

The exterior of finitely many disjoint three-balls has \(H^1=0\), while its second cohomology is generated by the individual sphere classes. Equation (6) implies that the actual eigenline and the multi-Dirac eigenline have the same first Chern class on every generator. They are therefore isomorphic. Choose an isomorphism compatible with the prescribed total framing at infinity.

In this identification, the difference \(a_0\) of the actual reduced connection and the Dirac connection is a global one-form and has \(da_0=f-f_D\). By (14), \(a_0-a\) is closed. Hence

\[
a_0-a=d\chi.
\]

The ordinary framed asymptotic condition ensures that \(\chi\) has a constant limit at infinity; subtract that constant. The gauge \(e^{-i\chi}\) is then an allowed framed gauge and puts the reduced connection difference in the form (14). FKS §4.1, around the definition of \(\mathcal C_{\mathrm{Fr}}\), specifies the fixed \(O(r^{-1})\) data and the \(O(r^{-2})\) remainder used here.

Restoring the exponentially small \(W\), and identifying \(\tau\) with the reference eigenline direction, gives a gauge-compatible full field difference \(b\) from the multi-Dirac field satisfying

\[
\boxed{\quad |b|\le C_R\sum_i s_i^{-2},\qquad
|\nabla_{A_D}b|\le C_R\sum_i s_i^{-3}.\quad}
\tag{15}
\]

Changing the covariant derivative from \(A_D\) to a reference pregluing connection with the same estimate changes only lower-order products and preserves (15).

The role of the individual charges cannot be dropped. Equal total charge alone permits a nonzero charge transfer between two holes; its connection/Higgs difference has Coulomb-order terms near those holes. With arbitrarily separated holes those terms do not obey a position-independent \(L^2\) tail bound.

## From local core convergence to a global Sobolev estimate

Consider a sequence of actual monopoles with the stated fixed core bound and \(r\to\infty\). After translating each core and passing to a subsequence, standard local gauge compactness gives smooth limits on every fixed ball. Equation (9) shows that each limit has mass one: contributions from the other cores vanish on fixed balls, and the remaining tail is \(1-k_i/(2s_i)+O_R(s_i^{-2})\). The eigenline degree on a fixed weak-field sphere is stable under convergence, so the limiting charge is exactly \(k_i\). Finite energy follows from the uniform total energy bound and exhaustion.

Take these exact lower-charge monopoles as the limiting core data. Centering a limiting core can move its chosen center by a bounded amount; this changes the exterior Coulomb field only by a dipole term and does not affect (15). The centered data lie in a fixed compact core family. For the finite-separation pregluing, use the mass adjustment and full external harmonic pair from [minimum-separation.md](minimum-separation.md). On fixed core balls its mass adjustment tends to zero. Outside a fixed larger core ball, its difference from the same multi-Dirac field also obeys (15), uniformly in \(r\): the mass correction and the constant external potential cancel exactly in that construction.

It remains to match the gauges, rather than merely subtract fields written in unrelated local trivializations. On a weak-field collar around the \(i\)-th core, first make the local core identification align the actual and model Higgs directions. Since both are bounded away from zero and already close, this requires a small smooth off-diagonal gauge adjustment. The mismatch with the exterior identification is then a \(\mathrm U(1)\) map on a spherical collar. It has a real logarithm because the collar is simply connected.

Let that logarithm be \(\chi_i\). The difference of the two reduced connections controls \(d\chi_i\). On a collar of radius \(\rho\), the exterior estimates and local convergence give

\[
|d\chi_i|\le C_R\rho^{-2}+\varepsilon_{\rho}(r),\qquad
|\nabla d\chi_i|\le C_R\rho^{-3}+\varepsilon_{\rho}(r),
\tag{16}
\]

where \(\varepsilon_{\rho}(r)\to0\) for each fixed \(\rho\). Subtract a constant phase \(\theta_i\). Poincaré's estimate on the fixed-shape collar gives

\[
|\chi_i-\theta_i|\le C_R\rho^{-1}+C\rho\,\varepsilon_{\rho}(r).
\]

Interpolate this nonconstant part across a collar of thickness comparable to \(\rho\). Its gauge derivative has the same \(O(\rho^{-2})\) size as (16), and its second derivative has \(O(\rho^{-3})\) size, up to terms tending to zero at fixed \(\rho\). The constants \(\theta_i\) are precisely the independent cluster framing phases. They should be incorporated into the gluing data rather than forced to be zero by a framed gauge at infinity. This agrees with the phase description in Kottke–Singer `dirac.tex`, Proposition `p1.25.10.15`.

The resulting global identification is framed at infinity and compatible with the chosen core gauges. The exterior difference between the actual monopole and its pregluing background has the bounds (15). Therefore

\[
\|b\|_{L^2(\Omega_\rho)}\le C_R\rho^{-1/2},\qquad
\|\nabla b\|_{L^2(\Omega_\rho)}\le C_R\rho^{-3/2}.
\tag{17}
\]

The collar interpolation obeys the same estimates, plus an error tending to zero for fixed \(\rho\). On the finite union of core balls, smooth local convergence makes the \(H^1\) difference tend to zero. Thus the order of choices is valid:

1. Choose \(\rho\) so that the uniform tails in (17) and the collar error are smaller than a prescribed tolerance.
2. Keep \(\rho\) fixed and increase the minimum separation so that the local convergence errors are smaller than that tolerance.

No convergence on expanding balls and no bound on the largest separation are required.

## Reconstruction consequence and scope

Subject to the explicit weak-field regularity and standard core compactness inputs above, the argument gives the following qualitative reconstruction assertion:

For every fixed core bound and every \(\epsilon>0\), all sufficiently separated actual monopoles admit cluster parameters and a framed gauge identification for which their difference from the corresponding mass-adjusted pregluing field has global physical-space \(H^1\) norm less than \(\epsilon\). The separation threshold depends on the core bound and \(\epsilon\), and is independent of the ratios of separations.

The uniform quantifier follows by contradiction: a failing sequence with minimum separation tending to infinity has a subsequence with the core limits just used, and (17) then forces the forbidden small norm. This is the norm assertion isolated in [coverage.md](coverage.md). It is stronger than local compactness alone because the exterior connection and the collar phases have been controlled.

The passage from small distance to membership in a particular gluing image is developed in [chart-recovery.md](chart-recovery.md), using a quantitative gauge slice, finite-dimensional kernel adjustment, and normal uniqueness. The [minimum-separation inverse](minimum-separation.md) and [full gluing differential](gluing-differential.md) supply its uniform estimates. This is local image recovery; global injectivity modulo parameter ambiguities and coherent overlap remain separate. [strong-centering.md](strong-centering.md) treats the local center and exact deck endpoint under an injective phase-chart hypothesis.

The most important new estimate here is (14): a ratio-independent global potential for the reduced curvature difference. Its proof avoids both an uncontrolled global Coulomb estimate on a degenerating many-hole domain and the substitution of approximate scalar multipole coefficients for exact individual magnetic charges.

## Source locator

* [FKS author source](../input/arxiv-1811.00601v2/source/mcasc.tex), §4.1 for framing, §5 labels `eq:taubes.c.1.4` and `eq:multipole` for weak-field and off-diagonal control, and the individual-charge decomposition.
* [Kottke–Singer, arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1), author source `single.tex`, labels `e12.25.10.15`, `e11.25.10.15`, `e11a.25.10.15`, and `e19.25.10.15`, for eigenline reduction and Dirac tails; `dirac.tex`, Proposition `p1.25.10.15`, for the framed abelian connection and the independent inner-boundary phases. The retained temporary source used in this batch is `/tmp/sen-ks1512/`.

The Helmholtz correction, multi-sphere layer inversion, radial homotopy potential, and their combination into (14)–(17) are derivations in this research note. They are not attributed to a published uniform multiscale reconstruction theorem.
