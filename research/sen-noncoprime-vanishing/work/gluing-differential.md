# The differential of the minimum separation gluing map

Scope extension: [local-chart.md](local-chart.md) proves all estimates here for every fixed partition `(k₁,…,k_n)` and arbitrary fixed compact internal families. In particular `r/√3` becomes `r/√(n(n−1)/2)`, the normalized full parameter dimension is `Σ4k_i=4k`, and the physical `C²` constants depend only on the fixed families and charge.

Status on 2026-11-15: this note identifies the differential of the exact family constructed in [minimum-separation.md](minimum-separation.md) with its corrected core tangent frame, including position directions. It obtains a uniform two-sided metric estimate on the constructed parameter family. The derivation uses the explicit pregluing construction and its Sobolev correction from that note and awaits independent review. It establishes a local diffeomorphism onto the image. It does not establish global injectivity, asymptotic coverage, or the exact centered and deck coordinates.

## Parameter and smooth separation

Work first with framed monopoles and ordered cluster charges `(2,1,1)`. The charge-two internal datum lies in a fixed compact set. Local parameter charts include core shape, a fixed-period phase angle, and center `c_j`. Cover the compact internal set and phase circles by finitely many framed Coulomb-slice charts. Cover each pair-direction sphere by finitely many angular gauges.

Replace the nonsmooth smallest separation by

\[
\rho(c)=\left(\sum_{i<j}|c_i-c_j|^{-2}\right)^{-1/2}.
\tag{1}
\]

If `r=min d_ij`, then `r/√3≤ρ≤r`. For a position tangent `v=(v_j)`,

\[
D\rho[v]
=\rho^3\sum_{i<j}d_{ij}^{-3}
\widehat{(c_i-c_j)}\cdot(v_i-v_j),
\qquad |D\rho[v]|\le2|v|.
\tag{2}
\]

The inequality follows from `Σd_ij^−3≤(Σd_ij^−2)^(3/2)`. Use cutoff radius `ℓ=ρ/16`, with the cutoff supported in `s_j≤2ℓ`. These balls are disjoint. For `χ_j=χ(s_j/ℓ)`,

\[
|D_v\chi_j|\le C|v|/\rho,
\qquad
|d_xD_v\chi_j|\le C|v|/\rho^2.
\tag{3}
\]

All estimates in the minimum-separation construction persist after this replacement.

## Covariant parameter derivative

Derivatives of connection potentials in a Dirac-string gauge are not appropriate for metric estimates. Use a unitary connection on the family of bundles over physical `R³` and the parameter chart. If its parameter component is `Γ_V`, write the induced field derivative as

\[
\dot u_V=
\bigl(D_V A-d_A\Gamma_V,
D_V\Phi-[\Phi,\Gamma_V]\bigr),
\tag{4}
\]

with the corresponding induced covariant derivative on adjoint-valued corrections. A change of this parameter connection changes (4) by an infinitesimal gauge vector and leaves the moduli-space tangent unchanged.

For a translating core, the covariant derivative is

\[
t_{j,v}=(-\iota_{v_j}F_{A_j},-\nabla_{v_j}\Phi_j).
\tag{5}
\]

For an exterior Dirac field, the same formula gives a globally meaningful derivative with size `O(|v_j|s_j^−2)`. It follows from Cartan's formula: the ordinary derivative differs from (5) by the gauge term involving `ι_vA`. The universal Dirac connection, pulled back along `x−c_j`, supplies this parameter connection without a singular moving string.

On the compact core family, choose the parameter connection so that fixed-mass shape, phase, and translation derivatives are the horizontal zero modes `t_j`. The needed decaying gauge corrections have abelian `O(s_j^−1)` leading term and rapidly decaying off-diagonal part. This is the usual framed Coulomb-slice gauge: the scalar gauge inverse has its decaying `s^−1` leading solution, and constants are bounded uniformly on the compact core family. Fixed core gauges and exterior Dirac gauges may be joined in the cutoff annuli. Their leading mismatch is abelian `O(|V|/s_j)`; the derivative of the cutoff therefore contributes `O(|V|/ρ²)`, with `L²` norm `O(|V|ρ^−1/2)`. The leading Higgs commutator is zero because that mismatch is abelian. This last observation is necessary: estimating the commutator by `|Φ||Γ|` would give a spurious growing bound.

## Phase bundle and normalization

The Gibbons–Manton phase connection has curvature formed from the pullbacks of the Dirac curvature by the difference maps `c_j−c_i`. In a fixed angular gauge its coefficients satisfy

\[
|\beta_j(v)|\le C\sum_{i\ne j}\frac{|v_j-v_i|}{d_{ij}}
\le C|v|/\rho.
\tag{6}
\]

For example, the north and south Dirac potentials `(cos θ∓1)dφ` have norm `O(d^−1)` on angular patches whose closures avoid the excluded pole. Their first derivatives and curvature have norm `O(d^−2)`. A finite angular cover gives the same bounds for transition-gauge derivatives. Thus (6) is uniform even when the separation ratios diverge.

The correct phase angle has period `2π` independent of mass. If the source phase coordinate is `t`, whose period is `2π/m`, use `θ=mt`. The core translation and phase norms are respectively

\[
\|t_{j,v}\|_2^2=2\pi m_jk_j|v_j|^2,
\qquad
\|\partial_{\theta_j}\|_2^2=2\pi k_j/m_j.
\tag{7}
\]

In the tangent decomposition use horizontal phase velocity `σ_j=\dot θ_j+β_j(v)`. Let `g₀` be the direct sum of the fixed-mass core metrics using this connection. If `|V|₀=1`, then the position velocities, horizontal phase velocities, and internal core velocities are uniformly bounded. The masses belong to `[1/2,1]`, and the internal data are compact. The phase torus acts isometrically on `g₀`.

## Derivative of the pregluing field

Let `ū=(Ā,Φ̄)` denote the matched pregluing field and put

\[
J V=\sum_j\chi_j t_j(V).
\]

The modes in this expression are the fixed-mass core zero modes determined by `V`; mass changes are treated separately. The following calculation proves

\[
\boxed{\ \|\dot{\bar u}_V-JV\|_2
\le C\rho^{-1/2}|V|_0\ }.
\tag{8}
\]

There are five contributions.

* The mass derivatives obey

    \[
    Dm_j[v]=\sum_{i\ne j}\frac{k_i(c_j-c_i)\cdot(v_j-v_i)}{2d_{ij}^3},
    \qquad |Dm_j[v]|\le C\rho^{-2}|V|_0.
    \]

    The mass derivative of the Higgs field tends to a constant and is not globally `L²`. Its restriction to a radius-`O(ρ)` ball has norm at most `Cρ^(3/2)`. Thus its actual coefficient gives `O(ρ^−1/2)|V|₀`. The exterior harmonic field is varied simultaneously; no isolated infinite-volume mass derivative is used.

* In moving coordinates `y=x−c_j`, the derivative of the external harmonic variation `h_j(y;c)` is `O(|v||y|ρ^−3)`. Passing back to fixed physical coordinates adds `−v_j·∂_y h_j=O(|v|ρ^−2)`. The radial-gauge connection potential has the same bounds. On the radius-`O(ρ)` balls their `L²` contribution is therefore `O(ρ^−1/2)|V|₀`. Derivatives of the normalized core direction have rapid off-diagonal decay and cause only smaller core-supported errors.

* On the interpolation annulus, the core-plus-external-pair mismatch with the global Dirac field is `O(ρ^−2)`. Multiplication by `D_Vχ_j=O(|V|₀/ρ)` gives `O(|V|₀ρ^−3)`, whose `L²` norm is `O(|V|₀ρ^−3/2)`.

* The covariant exterior Dirac derivative is bounded by `CΣ_j|v_j|s_j^−2`. Its norm outside the cutoff balls is `O(|V|₀ρ^−1/2)`, since `∫_ρ^∞s^−4s²ds=ρ^−1`. Summing finitely many centers introduces no dependence on their relative distances.

* The interpolated parameter-gauge term has the `O(|V|₀ρ^−1/2)` norm described after (5). Changing between ordinary coordinate and Gibbons–Manton horizontal phase velocities adds at most `C|V|₀/ρ` by (6)–(7).

The fixed core collars have smaller errors, bounded by `C|V|₀ρ^−2`. This accounts for every term in the derivative of the explicit pregluing construction and proves (8).

The same calculation in `L³`, rather than `L²`, gives

\[
\|\dot{\bar u}_V\|_3\le C|V|_0.
\tag{9}
\]

For instance, the localized mass term has norm `O(ρ^−1)|V|₀`, and a Dirac translation tail has exterior `L³` norm `O(ρ^−1)|V|₀`. The main core modes have bounded `L³` norm by compactness. Equation (9) supplies the operator-derivative estimate needed in the next step.

## Differentiated defect and correction

Write `E=*F_(Ā)−d_(Ā)Φ̄`. For a normalized parameter tangent, including position directions,

\[
\|D_VE\|_{L^2\cap L^{6/5}}
\le C\rho^{-1/2}|V|_0.
\tag{10}
\]

To obtain this estimate, differentiate the matched defect formula, not the unmatched core field. On the fixed core collars, external-field and mass derivatives are `O(|V|₀ρ^−2)`. On the large interpolation annuli the defect is `O(ρ^−3)`; internal and phase differentiation preserve that order, while position differentiation and differentiating the smooth radius give terms of order `O(|V|₀ρ^−4)` or smaller. All remaining core-direction derivatives are rapidly decaying. Taking the annular `L^(6/5)` norm gives at worst `ρ^−3ρ^(5/2)=ρ^−1/2`. Covariant parameter differentiation adds commutators with the chosen bounded local gauge connection and does not worsen these orders.

For the background linearized operator, (9) implies

\[
\|(D_VL)u\|_2\le C|V|_0\|u\|_6,
\qquad
\|(D_VL)b\|_{6/5}\le C|V|_0\|b\|_2.
\tag{11}
\]

The differentiated energy-form argument in [minimum-separation.md](minimum-separation.md) now applies to every parameter direction. It gives a uniform derivative bound for the right inverse `Q:Y→X`. Differentiating

\[
a=-Q(E+N(a))
\]

and absorbing the quadratic derivative yields

\[
\boxed{\ \|D_Va\|_X\le C\rho^{-1/2}|V|_0\ }.
\tag{12}
\]

The correction and parameter derivatives are taken with the same unitary family connection. Thus the covariant derivative of the exact field `u=ū+a` is `ξ_V=\dot{ū}_V+D_Va`, with no omitted gauge derivative. Combining (8) and (12) gives

\[
\|\xi_V-JV\|_2\le C\rho^{-1/2}|V|_0.
\tag{13}
\]

## Identification after gauge projection

Let `P` be the orthogonal projection onto the `L²` kernel of the exact gauge-fixed operator. The exact-family derivative satisfies the linearized Bogomolny equation. Its representative in the monopole moduli metric is therefore `Pξ_V`. The physical-space right inverse in the preceding note has range perpendicular to the kernel, so its corrected frame is exactly

\[
T V=JV-Q_{\mathrm{exact}}L_{\mathrm{exact}}JV=PJV.
\]

Consequently (13) implies

\[
\boxed{\ \|D\Psi(V)-TV\|_2
=\|P\xi_V-PJV\|_2
\le C\rho^{-1/2}|V|_0\ }.
\tag{14}
\]

Projection is a contraction; no separate estimate of a differentiated global Coulomb gauge is needed at this step.

The corrected-frame estimate and the cutoff tail estimate give

\[
\bigl|\|TV\|_2-|V|_0\bigr|
\le C\rho^{-1/2}|V|_0.
\]

Together with (14), this proves

\[
\boxed{
(1-C\rho^{-1/2})|V|_0
\le |D\Psi(V)|_{g_{\mathrm{mon}}}
\le(1+C\rho^{-1/2})|V|_0.
}
\tag{15}
\]

Equivalently, the pulled-back monopole metric is uniformly equivalent to `g₀`, with relative error `O(ρ^−1/2)`. The constants depend on the compact core family and fixed charges, but not on the ratio of the largest separation to the smallest one. Parameter and target dimensions agree, so `Ψ` is a local diffeomorphism for sufficiently large `ρ`.

One can replace the core mass `m_j` by one in the reference metric at an additional relative error `O(ρ^−1)`: the masses differ from one by that amount, and the compact family of core metrics depends smoothly on mass. This smaller error is absorbed by (15).

## Consequence for phase pullback

The phase action is an isometry of `g₀`. On any region where the gluing map gives an actual chart containing the relevant phase orbit, (15) therefore gives uniformly bounded differential and inverse differential for the conjugated phase action. Volume Jacobians and pullback operators on forms of every fixed degree are uniformly bounded. The phase generator also has uniformly bounded monopole length, by (7) and (15).

This supplies the local metric estimate sought in [transition.md](transition.md). It is not a claim that these charts already cover the required end or patch to the desired action. Local diffeomorphism does not settle possible multiple parameterizations, and the strongly centered cover requires an exact identification of the endpoint deck map. Those questions are separate from (15).

## Uniform second derivative

The construction also has the local regularity needed for a quantitative inverse-function argument. Fix a parameter point `z_*` with large separation. Choose normalized local coordinates on the compact core factors, fixed-period phase coordinates, and ordinary center coordinates with the Gibbons–Manton connection above. There are constants `ε>0` and `C`, independent of separation ratios and of `ρ(z_*)`, such that on `|z−z_*|<ε`, after based unitary parameter transport, the exact field family satisfies

\[
\Psi_{\mathrm{field}}(z)-\Psi_{\mathrm{field}}(z_*)\in X_*,
\qquad
\|D\Psi_{\mathrm{field}}\|_{X_*}
+\|D^2\Psi_{\mathrm{field}}\|_{X_*}\le C,
\tag{16}
\]

where `||b||_(X_*)=||b||₂+||∇_(Ā(z_*))b||₂`. The norm on parameter tensors is the normalized coordinate norm, uniformly equivalent to `g₀` on the ball. In invariant notation, `D²` is replaced by the covariant Hessian for the parameter connection and `g₀`; the difference is a uniformly bounded Christoffel term times `DΨ`. Equation (16) is an estimate for representatives in one affine Sobolev space, not an undefined difference of tangent vectors at different moduli points.

Here are the estimates proving it. Differentiating (1) again gives

\[
|D^2\rho[v,w]|\le C|v||w|/\rho,
\qquad
|D^2m_j[v,w]|\le C|v||w|/\rho^3.
\]

Thus the second derivative of a cutoff is `O(|v||w|/ρ²)`. The localized `D²m_j·∂_mΦ_j` term has `L²` norm `O(ρ^−3/2)|v||w|`; the `Dm_j Dm_j·∂²_mΦ_j` term is smaller. Exterior second covariant translation derivatives are `O(|v||w|s_j^−3)`. Compact core second derivatives are bounded in the relevant Sobolev norms, with their abelian tails at worst `O(s_j^−2)`. The phase connection has first derivative `O(ρ^−2)` in the angular gauges. These facts give

\[
\|D^2\bar u[V,W]\|_{X_*}
+\|D^2\bar u[V,W]\|_3\le C|V|_0|W|_0,
\qquad
\|D^2E[V,W]\|_Y\le C\rho^{-1/2}|V|_0|W|_0.
\tag{17}
\]

The second defect estimate follows by the same collar and annulus calculation as (10). Differentiating in compact internal directions preserves the `O(ρ^−3)` annular bound; position derivatives improve it. The parameter-gauge interpolation adds only derivatives of abelian `s^−1` gauge tails, whose gauge-action images have `s^−2` tails and bounded `H¹` norm. One must bound that gauge-action image rather than require the gauge parameter itself to be `L²`.

For completeness, differentiate the energy form twice. Besides the terms containing `D²L`, its second derivative contains pairings such as `⟨(D_VL)^*u,(D_WL)^*v⟩`. By (9), (17), and Sobolev, every term is bounded by `C|V|₀|W|₀||u||_𝔈||v||_𝔈`. The form remains uniformly coercive. Twice-differentiated Lax–Milgram therefore gives a uniform bound for `D²Q:L^(6/5)→L²`. Differentiating `LQ=1` twice and using the first-order elliptic estimate upgrades this to `D²Q:Y→X_*`. The second derivative of the fixed-point equation then gives, after absorbing the small term `QN'(a)D²a`,

\[
\|D^2a[V,W]\|_{X_*}
\le C\rho^{-1/2}|V|_0|W|_0.
\tag{18}
\]

All remaining terms contain either `E`, a derivative of `E`, or a first derivative of `a`; their preceding bounds are `O(ρ^−1/2)` or smaller. Equations (17)–(18) prove (16). Fixed-background and moving-background `H¹` norms are uniformly equivalent on the chosen parameter ball: the connection difference is `O(ε)` in `L³`, and its product with a section is controlled by Sobolev. The based parameter transports have bounded decaying gauge generators and derivatives, so replacing covariant derivatives by derivatives in this fixed local representative preserves the estimate.

There is also a useful uniform coefficient bound for a subsequent gauge-slice argument. Running the same correction in one higher Sobolev order gives `||a||_(H²_A)≤Cρ^−1/2`. Indeed, commutation of `L` with a physical covariant derivative has coefficients bounded by `|F_Ā|+|d_ĀΦ̄|`, yielding `Q:(H¹∩L^(6/5))→H²_A`; the defect has the required derivative bound, and the quadratic term is bounded in `H¹` by the `H²` norm squared. Consequently

\[
\|F_{A_{\mathrm{exact}}}\|_3
+\|d_{A_{\mathrm{exact}}}\Phi_{\mathrm{exact}}\|_3\le C.
\tag{19}
\]

The pregluing bound follows from compact cores and inverse-square Dirac tails; the correction follows from `∇_Āa∈L³` and `a²∈L³`. This statement does not assume the gauge parameter is in `L²`.

Equations (15)–(16) provide a uniform inverse derivative and a uniform Lipschitz bound for the differential in local representatives. They can be used in a gauge-slice recovery argument. Such an argument must still remove the gauge direction and match the resulting solution to the selected correction slice; the estimates alone do not assert chart coverage.

## Source and scope

The source is [Kottke–Singer, arXiv:1512.02979v1](https://arxiv.org/abs/1512.02979v1), already inspected in the earlier batch. In its author source, `metric.tex` in the subsection “Infinitesimal translations” gives the moving-center horizontal lift and covariant derivative used in (5); `ideal.tex` gives the Gibbons–Manton factor curvature; `bogoscat.tex`, equation `e5.6.8.15`, gives the translation and phase normalization. Compact-core Coulomb slices and their decaying gauge corrections are the same local ingredients used in that gluing construction.

The uniform minimum-separation differentiation, smooth radius, norm ledger, and estimate (15) are developed here. They depend on the preceding note's pregluing and nonlinear estimates and have not been independently reviewed. No claim of global asymptotic coverage or a complete corner compactification is attributed to this calculation.
