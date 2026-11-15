# The local chart for an arbitrary partition

Status on 2026-11-15: this note extends the physical gluing and differential arguments from the `(2,1,1)` example to every fixed partition of a fixed total charge. It proves the same estimates for arbitrary fixed compact internal-core families by retaining the charge weights and summing the individual core and pair terms. No charge-two-specific formula is used. The result retains the proposed-derivation and review status of [minimum-separation.md](minimum-separation.md) and [gluing-differential.md](gluing-differential.md); it does not attribute uniform multiscale gluing to the published partial compactification.

The full [entry](../ENTRY.md) was reread. This is the general local input used by [global-comparison.md](global-comparison.md). Reconstruction, local image recovery, and global fixed-partition injectivity remain the separate results named there.

## General statement

Fix positive integers

\[
\lambda=(k_1,\ldots,k_n),\qquad
\sum_i k_i=k,\qquad 2\le n\le k.
\tag{1}
\]

For each `i`, choose a compact internal family of centered charge-`k_i` monopoles of unit mass, retain its full framing phase, and cover it by finitely many smooth framed Coulomb-slice charts. Enlarge these compact families slightly when using local coordinate balls. Write `K` for the resulting finite collection of compact family data, including its fixed derivative bounds. Finite internal phase identifications are retained in the parameter space; they do not change any local tangent estimate.

There are constants `r₀,C,ε>0`, depending only on `k`, `λ`, and `K`, such that the following construction works for every ordered tuple of centers with

\[
r=\min_{i<j}|c_i-c_j|\ge r_0.
\tag{2}
\]

No upper bound on the centers or on a ratio of pair distances is imposed. The construction gives a smooth family `Ψ_λ` of exact mass-one framed monopoles, with a reference product metric `g₀`, satisfying

\[
(1-C\rho^{-1/2})|V|_0
\le |D\Psi_\lambda(V)|_{g_{\mathrm{mon}}}
\le(1+C\rho^{-1/2})|V|_0.
\tag{3}
\]

Here `ρ` is defined below. On normalized parameter balls of fixed radius `ε`, the family also has uniformly bounded first and second derivatives in one affine physical `H¹` space, after the framed parameter transport described in the original differential note. The constants are uniform over all the chosen compact families and full phase domains. They are independent of the largest separation and all separation ratios.

For `n=1` there is no separation parameter or gluing operation: the family is simply the given exact core with its translation and phase. Interpret the error in (3) as zero. The end constructions use `n≥2`.

## Smooth separation and mass

Put `N=n(n−1)/2` and define

\[
\rho(c)=\left(\sum_{i<j}d_{ij}^{-2}\right)^{-1/2},
\qquad d_{ij}=|c_i-c_j|.
\tag{4}
\]

The correct general comparison is

\[
\frac r{\sqrt N}\le\rho\le r.
\tag{5}
\]

Thus the `r/√3` bound for three clusters is replaced by `r/√(n(n−1)/2)`. For ordinary center velocities `v=(v_i)`, with the Euclidean product norm, set `a_ij=c_i−c_j` and `δ_ij v=v_i−v_j`. Direct differentiation gives

\[
D\rho[v]=\rho^3\sum_{i<j}
\frac{a_{ij}\cdot\delta_{ij}v}{d_{ij}^4},
\qquad |D\rho[v]|\le\sqrt2\,|v|.
\tag{6}
\]

Indeed `|δ_ij v|≤√2|v|` and `Σd_ij^−3≤(Σd_ij^−2)^(3/2)`. If `S_v=Σd_ij^−4 a_ij·δ_ij v`, then

\[
D^2\rho[v,w]
=3\rho^5 S_vS_w
+\rho^3\sum_{i<j}\left(
\frac{\delta_{ij}v\cdot\delta_{ij}w}{d_{ij}^4}
-4\frac{(a_{ij}\cdot\delta_{ij}v)
(a_{ij}\cdot\delta_{ij}w)}{d_{ij}^6}
\right).
\tag{7}
\]

Using `Σd_ij^−4≤ρ^−4` gives `|D²ρ[v,w]|≤16ρ^−1|v||w|`. The numerical constant is inessential. Choose the common cutoff length `ℓ=ρ/16`, with supports in `s_i=|x−c_i|≤2ℓ`. These balls are pairwise disjoint. For the translated cutoffs,

\[
|D\chi_i[V]|\le C\rho^{-1}|V|_0,
\quad |D^2\chi_i[V,W]|\le C\rho^{-2}|V|_0|W|_0,
\quad |d_xD\chi_i[V]|\le C\rho^{-2}|V|_0.
\tag{8}
\]

The product metric below controls the ordinary center norm uniformly, so (6)–(8) also hold in its normalized parameter norm, with a fixed constant.

Set

\[
m_i=1-\sum_{j\ne i}\frac{k_j}{2d_{ij}}.
\tag{9}
\]

For `r≥k`,

\[
1-\frac{k-k_i}{2r}\le m_i\le1,
\qquad m_i\in[1/2,1].
\tag{10}
\]

Mass rescaling preserves a fixed compact positive mass interval. In the chosen compact core charts all required core, multipole, and gauge bounds are therefore uniform. The center derivatives are

\[
Dm_i[v]=\frac12\sum_{j\ne i}k_j
\frac{a_{ij}\cdot\delta_{ij}v}{d_{ij}^3},
\qquad
|Dm_i[v]|\le Ck\rho^{-2}|v|,
\qquad
|D^2m_i[v,w]|\le Ck\rho^{-3}|v||w|.
\tag{11}
\]

In product coordinates all internal-shape and phase derivatives of `m_i` vanish. Mixed covariant terms in other normalized charts are bounded by the fixed chart and connection constants; they introduce no new scale. Choose `r₀` also large enough that `ℓ` exceeds every fixed core matching collar, and large enough for the inverse and nonlinear smallness requirements below.

## Matching each charged core

For every charge `k_i`, the standard compact-family monopole expansion has the same form: a Dirac leading term of charge `k_i`, a remainder `O(s_i^−2)` with the required derivatives, and rapid off-diagonal decay. Compactness makes these estimates uniform, including two internal parameter derivatives and the further physical derivatives used for `H¹`. Nothing in this statement requires `k_i=1` or `2`.

The common exterior scalar is

\[
\phi_D(x)=1-\sum_i\frac{k_i}{2|x-c_i|}.
\tag{12}
\]

On the `i`-th matching ball, let

\[
h_i(x)=-\sum_{j\ne i}\frac{k_j}{2|x-c_j|}
+\sum_{j\ne i}\frac{k_j}{2d_{ij}}.
\tag{13}
\]

Its center value vanishes. The radial-gauge abelian connection `b_i` with `db_i=*dh_i` satisfies

\[
|h_i|+|b_i|\le Ck,s_i r^{-2},
\qquad
|\nabla h_i|+|\nabla b_i|\le Ck r^{-2}
\quad(s_i\le r/8).
\tag{14}
\]

This follows by summing the harmonic derivatives; the total coefficient is `Σ_(j≠i)k_j≤k`. Every external Dirac line is trivial on this ball. The core eigenline and its self-Dirac line have the same magnetic charge `k_i`, so the matching is topologically the same as in the three-cluster construction. The global family retains the physical GM phase bundle, with its charge-weighted pair factors; a single global string gauge is not assumed.

Add `(b_i τ_i,h_i τ_i)` to the mass-adjusted exact core outside its fixed core collar, cutting this addition to zero inside that collar. The exact core equation gives the same residual as before,

\[
E_i=-*(b_i\wedge d_{A_i}\tau_i)-h_i d_{A_i}\tau_i.
\tag{15}
\]

The fixed collar and rapidly decaying part have `L^p` norms at most `C_K k r^−2`. At the radius-`ℓ` cutoff, the whole external harmonic pair has already been inserted and its constant term has been matched by (9). The remaining mismatch is the core's own `O(ℓ^−2)` multipole term. Its cutoff defect is `O(ℓ^−3)` on volume `O(ℓ³)`. This conclusion does not depend on how many other external cores there are.

The `n` matching regions are disjoint, so for `p∈{3/2,6/5,2}` the summed defect obeys

\[
\|E\|_p
\le C_K\left(\sum_{i=1}^n
\bigl(k^p r^{-2p}+\ell^{3-3p}\bigr)\right)^{1/p}
\le C_{k,K}\bigl(r^{-2}+\rho^{3/p-3}\bigr).
\tag{16}
\]

After increasing `r₀` so that `ρ≥1`, this is

\[
\boxed{\quad
\|E\|_{3/2}\le C_{k,K}\rho^{-1},\qquad
\|E\|_{6/5}\le C_{k,K}\rho^{-1/2},\qquad
\|E\|_2\le C_{k,K}\rho^{-3/2}.
\quad}
\tag{17}
\]

By (5), the same powers of `r` hold with different constants depending on `k`. The pregluing curvature and covariant Higgs derivative are uniformly bounded: on core regions use compactness, on annuli use (14) and the multipole bounds, and on the exterior sum the finitely many Dirac tails. No largest-separation parameter enters these estimates.

## Inverse and nonlinear correction

The physical Weitzenböck identity, the error estimate `|C(E)u|≤c|E||u|`, scalar Sobolev, and Kato's inequality do not refer to a cluster partition. For the approximate field, choose `r₀` so that `cS²||E||_(3/2)≤1/2`. The same Lax–Milgram inverse then satisfies

\[
LQf=f,\qquad
\|Qf\|_2\le\sqrt2 S\|f\|_{6/5},\qquad
\|Qf\|_X\le C_{k,K}\|f\|_Y,
\tag{18}
\]

where `X=L²∩H¹_A` with norm `||a||₂+||∇_A a||₂`, and `Y=L²∩L^(6/5)`. The first constant is independent even of the partition; the second uses the fixed curvature bounds. The right-inverse range is perpendicular to the exact or approximate distributional `L²` kernel as in the original note. No unweighted spectral gap is introduced.

The algebraic nonlinear term is the same `SU(2)` quadratic expression for every charge. Sobolev and interpolation give `||N(a)||_Y≤C||a||_X²` and its bilinear difference bound. Consequently the same contraction solves

\[
a=-Q(E+N(a)),\qquad
\|a\|_X\le C_{k,K}\rho^{-1/2}.
\tag{19}
\]

Smoothness, finite energy, and preservation of total mass and charge follow exactly as in the original construction. Increasing the number or charges of the cores changes the fixed constants and the required threshold, not the function spaces or the contraction argument.

## Full tangent and dimension

At mass `m_i`, a charge-`k_i` core has `4k_i−4` internal directions, one fixed-period phase direction, and three translation directions. The parameter dimension is therefore

\[
\sum_i\bigl((4k_i-4)+1+3\bigr)
=\sum_i4k_i=4k,
\tag{20}
\]

equal to the dimension of the full framed charge-`k` monopole space. The mass is not an additional independent parameter; it is the function (9) of the positions. Charge-one internal dimension is zero, and all other internal dimensions are retained. The translation-centered restriction removes three directions; quotienting the global phase removes one more, as required for dimension `4k−4`.

For the Gibbons–Manton horizontal phase velocity `σ_i=dot θ_i+β_i(v)`, the exact core normalization is

\[
\|t_{i,v}\|_2^2=2\pi m_i k_i|v_i|^2,
\qquad
\|\partial_{\theta_i}\|_2^2=2\pi k_i/m_i.
\tag{21}
\]

Take the product norm of the fixed-mass internal metrics, these translation blocks, and these horizontal phase blocks as `g₀`. Because `m_i∈[1/2,1]` and the core charts are compact, `|V|₀=1` bounds every component velocity uniformly. The GM potential on a finite angular gauge cover satisfies

\[
|\beta_i(v)|\le C\sum_{j\ne i}
k_j\frac{|v_i-v_j|}{d_{ij}}
\le C_k\rho^{-1}|v|,
\qquad
|D\beta_i[v,w]|\le C_k\rho^{-2}|v||w|.
\tag{22}
\]

For fixed `k` the product of the finitely many pair-direction gauge covers is finite. These estimates concern the physical pair connection with the full phase lattice; no phase square root is taken.

The fixed-mass zero modes `t_i(V_i)` have uniformly bounded core Sobolev norms and tails `O((1+s_i)^−2)|V_i|`. For translations use the covariant representative `(-ι_(v_i)F_(A_i),−∇_(v_i)Φ_i)`, which avoids moving-string derivatives. Put `JV=Σ_i χ_i t_i(V_i)`. Disjoint supports and the tail integral give

\[
\bigl|\|JV\|_2-|V|_0\bigr|
\le C_{k,K}\rho^{-1}|V|_0.
\tag{23}
\]

The cutoff commutator, added harmonic pair, and small correction satisfy

\[
\|L_{\mathrm{exact}}JV\|_{6/5}
\le C_{k,K}\rho^{-1/2}|V|_0.
\tag{24}
\]

For example the interior harmonic perturbation times a zero-mode tail is bounded by `C r^−2 s_i^−1|V_i|`, whose `L^(6/5)` norm to radius `O(ρ)` is `O(ρ^−1/2)|V_i|`. The annular commutator has size `O(ρ^−3)|V_i|`; the exact correction contributes at most `C||a||₃||JV||₂`. Summing component velocities costs at most `√n|V|₀`, hence only a charge-dependent constant.

Let `P` be projection to the exact gauge-fixed `L²` kernel. Then

\[
TV=JV-Q_{\mathrm{exact}}L_{\mathrm{exact}}JV=PJV,
\qquad
\|TV-JV\|_2\le C_{k,K}\rho^{-1/2}|V|_0.
\tag{25}
\]

Equations (20), (23), and (25) give a near-isometric full tangent frame, not merely a bound on phase velocities.

## Differentiating the chosen family

The derivative ledger of [gluing-differential.md](gluing-differential.md) consists of one term per core or pair. For clarity its general bounds are recorded here. Use its unitary family connection, and write `bar u` for the approximate field. For a normalized tangent `V`, the difference between its covariant derivative and `JV` has the following contributions.

| Contribution | Physical `L²` bound |
| --- | --- |
| `Dm_i·∂_(m_i)u_i`, with its constant Higgs part restricted to the matching ball | `Cρ^−2 ρ^(3/2)|V|₀` |
| Derivative of the external harmonic pair, including the fixed-coordinate translation term | `Cρ^−1/2|V|₀` |
| Derivative of the large cutoff times the matched multipole remainder | `Cρ^−3/2|V|₀` |
| Exterior covariant Dirac translation tails | `Cρ^−1/2|V|₀` |
| Joined core/exterior gauge action and GM phase-connection change | `Cρ^−1/2|V|₀` |

The constants in each row include at most `n` cores or `N` pair terms, with `n≤k`. Thus

\[
\|D_V\bar u-JV\|_2\le C_{k,K}\rho^{-1/2}|V|_0,
\qquad
\|D_V\bar u\|_3\le C_{k,K}|V|_0.
\tag{26}
\]

The gauge interpolation uses the action of its abelian `O(s_i^−1)` generator, with `O(s_i^−2)` derivative; the generator itself is not required to lie in `L²`. The leading Higgs commutator vanishes. This observation holds for every charged core and prevents a false growing error.

Differentiating the **matched defect** (15) and its cutoff, rather than unmatched constant tails, gives

\[
\|D_VE\|_Y\le C_{k,K}\rho^{-1/2}|V|_0.
\tag{27}
\]

Compact internal and phase derivatives preserve the annular order `ρ^−3`; position derivatives improve it or differentiate a smooth cutoff. The `L³` bound in (26) bounds the differentiated energy form. Differentiated Lax–Milgram and the elliptic upgrade give the same uniform derivative of `Q:Y→X`, and the differentiated fixed-point equation yields

\[
\|D_Va\|_X\le C_{k,K}\rho^{-1/2}|V|_0.
\tag{28}
\]

The exact field derivative `ξ_V=D_Vbar u+D_Va` therefore differs from `JV` in `L²` by `Cρ^−1/2|V|₀`. Its moduli representative is `Pξ_V`. Since `P` is a contraction and `TV=PJV`,

\[
\|D\Psi_\lambda(V)-TV\|_2
\le C_{k,K}\rho^{-1/2}|V|_0.
\tag{29}
\]

Combining this with (23)–(25) proves (3). The dimension count (20) makes the constructed map a local diffeomorphism for large enough `r₀`. Translation equivariance permits exact centering by the parallel translation quotient; on the weighted zero-center parameter slice the reference frame is horizontal, so the lower bound survives. This does not require a bound on the absolute center shift of the full-framed output.

## Uniform second derivative

Choose fixed-radius normalized local coordinates on the enlarged compact core families, phase circles, and center directions. The radius can be chosen uniformly: the core and angular covers are finite, (10) stays in a fixed mass interval, and moving centers by a fixed small amount preserves the required separation reserve. Let `X_*` be the affine `H¹` space using the background at the center of this parameter ball.

Equations (7)–(8) control second cutoff derivatives. Equation (11) gives the localized second-mass term the bound `Cρ^−3 ρ^(3/2)=Cρ^−3/2`; a product of two first mass derivatives is smaller. A second exterior covariant translation derivative is `O(s_i^−3)`. Two internal or phase derivatives of a compact-core family retain the `O(s_i^−2)` tail after framing identification. The phase connection derivatives are controlled by (22). Summing these terms proves

\[
\|D^2\bar u[V,W]\|_{X_*}
+\|D^2\bar u[V,W]\|_3
\le C_{k,K}|V|_0|W|_0,
\qquad
\|D^2E[V,W]\|_Y
\le C_{k,K}\rho^{-1/2}|V|_0|W|_0.
\tag{30}
\]

Every differentiated energy-form term is then bounded by the same product of parameter norms and energy norms. This includes the products of two first operator derivatives, controlled by their `L³` coefficients. Uniform coercivity from (17)–(18) gives the twice-differentiated Lax–Milgram solution. The differentiated identity `LQ=1` gives the `Y→X_*` upgrade. In the twice-differentiated fixed-point equation, the term containing `N'(a)D²a` is absorbed, and every other term contains `E`, a derivative of `E`, or a first derivative of `a`. Therefore

\[
\|D^2a[V,W]\|_{X_*}
\le C_{k,K}\rho^{-1/2}|V|_0|W|_0.
\tag{31}
\]

Together with (26), (28), and (30), this gives the precise local family bound

\[
\Psi_{\lambda,\mathrm{field}}(z)
-\Psi_{\lambda,\mathrm{field}}(z_*)\in X_*,
\qquad
\|D\Psi_{\lambda,\mathrm{field}}\|_{X_*}
+\|D^2\Psi_{\lambda,\mathrm{field}}\|_{X_*}
\le C_{k,K}
\tag{32}
\]

on a fixed-radius parameter ball. The derivatives are in the chosen common representative; equivalently use the covariant Hessian with its uniformly bounded coordinate correction. The difference between moving and fixed background `H¹` norms is controlled by the connection difference in `L³` and Sobolev, as in the original note.

Running the correction in one higher physical Sobolev order also gives

\[
\|F_{A_{\mathrm{exact}}}\|_3
+\|d_{A_{\mathrm{exact}}}\Phi_{\mathrm{exact}}\|_3
\le C_{k,K},
\tag{33}
\]

since the core contributions and inverse-square Dirac tails are finite sums, and the correction satisfies the same `H²` estimate as before. This is the uniform coefficient input used in the separate gauge-slice recovery argument.

## What is and is not charge-specific

The original `(2,1,1)` restriction was a choice of the first transition under study. Its proof used only compact-family smoothness and tails for each exact core, fixed positive mass bounds, universal `SU(2)` algebra and Euclidean Sobolev inequalities, disjoint matching balls, and finite sums of weighted Dirac fields. All of those properties hold for every fixed `k_i`. No Atiyah–Hitchin formula, charge-two harmonic form, charge-two symmetry, or absence of higher-charge internal moduli enters the construction. Higher-charge internal directions are included in (20), (26), and (30).

The allowed dependence is important: `C_{k,K}` and `r₀(k,K)` can increase when a compact family is enlarged. This note does not assert a uniform constant on an escaping internal family. The global construction covers compactified lower fibers recursively by finitely many compact terminal pieces, then chooses the corresponding outer thresholds. It never applies this statement with an unrestricted noncompact terminal core.

Thus (3), (17), (19), and (32) hold for every fixed partition (1), with constants independent of all separation ratios. This supplies the previously unstated all-partition scope of the local metric construction. Coverage, fixed-partition global injectivity, and coherent global assembly still use their separate derivations; they do not follow from this local-diffeomorphism statement alone.

The standard core input is the general-charge monopole expansion and deformation theory used in [Kottke–Singer, arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1), with exact source locators recorded in the two original notes. The summed estimates and their arbitrary-partition scope are the derivation supplied here.
