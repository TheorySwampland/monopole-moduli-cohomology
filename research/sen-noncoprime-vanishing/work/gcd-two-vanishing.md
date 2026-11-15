# Direct vanishing in the gcd-two sector

## Status

This note assembles the direct bounded-primitive argument for the actual monopole metric in every sector with `gcd(k,p)=2`. It uses fixed-compact physical gluing charts and a finite clearance cover, rather than a global QFB compactification or a harmonic expansion at infinity.

The local physical chart package and its finite-cover implementation are research derivations in this unit and await independent review. The theorem below states their exact required consequence, then proves vanishing from it. No claim is made that the published FKS Part I already supplies those local uniform results.

The original research problem also includes larger gcd and the trivial character at high charge. Those sectors are not concluded by this argument.

## Local input lemma

Fix

\[
k=2q\ge4,\qquad p=2r,\qquad\gcd(q,r)=1,
\qquad h=2k-2=4q-2.
\]

The input is the following package on the actual strongly centered space `X_k`, with its complete monopole metric and the specified deck action.

1. For each proper charge partition and each compact internal core family, one gauge-natural gluing prescription gives phase-saturated charts for all sufficiently large minimum separations. The same prescription restricts consistently to smaller compact families. Its pullback metric is uniformly equivalent to the product/GM reference metric, with controlled local inverse and actual image recovery.
2. On a nonresonant chart, a bounded relative-phase path has the exact endpoint `α_{ζ^{g_λ}}`, where `g_λ` is the gcd of its cluster charges. Its generator and pullback on the required form degrees are uniformly bounded. Strong centering uses the exact center and total phase, not merely an asymptotic coordinate.
3. The adaptive merging construction produces a finite cofinal chart cover. A finite number of compact-core enlargements and additive separation reserves give actual metric clearance on successive levels. The reference construction and its actual images are invariant under rotations and the deck group.
4. The retained two-cluster tube has an exact, uniformly controlled finite-cover description on every fixed compact internal family. After strong centering, that cover is a finite union of `Z×E`, where `Z=X_q×X_q` and `E` is the relative phase circle bundle over `(R_*,∞)×S²`. Its internal transitions are finite deck and exchange transformations, and its continuous circle curvature belongs to `E`. The actual identification preserves rotation, exchange, and the character condition.

The arbitrary-partition local estimate is stated in [local-chart.md](local-chart.md). Its underlying constructions and the estimates supporting items 1–2 are developed in [minimum-separation.md](minimum-separation.md), [gluing-differential.md](gluing-differential.md), [reconstruction.md](reconstruction.md), [chart-recovery.md](chart-recovery.md), [phase-chart.md](phase-chart.md), and [strong-centering.md](strong-centering.md). The finite construction implementing items 3–4 from that local package is [phase-cover.md](phase-cover.md).

These are local physical requirements. A global manifold with fibered corners, a global QFB metric, uniformity in the charge, and identical phase actions on distinct overlaps are not assumptions of the direct argument.

## Proposed theorem

**Under the local input lemma, every smooth `L²` harmonic `h`-form on `X_k` in character `p` is zero.**

The proof below constructs an actual `L²` graph-domain primitive. Its analytic conclusion is therefore about the harmonic kernel of the actual metric, not merely ordinary cohomology or a model index.

## Nonresonant closed-input primitive

For a partition `λ=(k₁,…,kₙ)`, the phase path gives the chain identity

\[
(\zeta^{pg_\lambda}-1)\omega
=dK_\lambda\omega+K_\lambda d\omega.
\]

In the present sector, resonance requires every `kᵢ` to be divisible by `q`. The only proper resonant partition is therefore `(q,q)`.

Choose the finite nested clearance cover of phase-cover.md. For a nonempty intersection, a phase path from any one of its nonresonant members stays in the next larger intersection: its length is bounded and the next level contains a larger actual metric neighborhood. Dividing by `ζ^{pg_λ}−1` gives a bounded homotopy from forms on the larger intersection to forms on the smaller one. The finite list of partitions gives a uniform nonzero denominator.

The bounded Čech–de Rham descent in [bounded-descent.md](bounded-descent.md) then gives, for every globally defined closed selected `L²` form `ω` of degree `h`,

\[
d\eta_N=\omega\quad\text{on }N^2,
\qquad
\|\eta_N\|_{L^2(N^2)}\le C\|\omega\|_{L^2(X_k)}.
\tag{1}
\]

Here `N²` is the specified enlarged nonresonant union. The construction needs only closed input forms; it does not assume a global chain contraction on arbitrary forms. Different local phase actions need not coincide, since each descent identity is used on its own nested intersection.

There are only finitely many descent steps and compact enlargements at fixed `k`. The adaptive merging threshold is chosen after the largest compact family needed at that step is fixed, so its arbitrary core dependence does not create an infinite cover.

## Excision to one compact-core tube

Let `ω` now be harmonic in the target sector. Hitchin’s isometry result gives invariance under spatial rotations. Choose the nested cover and cutoffs invariant under rotations and the finite deck action. Averaging the primitive in (1) over rotations preserves its derivative, character, and norm bound.

Take a cutoff `ρ_N` equal to one on the smaller nonresonant union `N⁰`, supported with clearance inside `N¹⊂N²`, and with bounded actual gradient. Extend `ρ_Nη_N` by zero and set

\[
\beta=\omega-d(\rho_N\eta_N).
\tag{2}
\]

Then `β` is closed and `L²`, has the same character, is rotationally invariant, and vanishes on `N⁰`. Both terms in `d(ρ_Nη_N)=ρ_Nω+dρ_N∧η_N` are `L²`.

Outside a compact set, the cofinal cover consists of `N⁰` and finitely many `(q,q)` compact-core members. Their internal compact families fit into one larger compact family for the same prescription. Increasing its separation threshold discards only a compact part: internal core data, phases, direction, and bounded relative radius all range over compact sets there.

Thus, sufficiently far out, `β` is supported in one actual retained tube, with fixed compact internal support `K₀⊂Z`. The support of the cutoff error in (2) does not escape internally: an end point outside `N⁰` belongs to a retained compact-core member. Clearance puts this support inside the larger tube, away from its lateral boundary.

This support statement is the finite-cover replacement for a global compactification. It is not inferred from the formal existence of a `(q,q)` boundary face.

## The retained finite cover

Write each centered core as `(X_q×S¹)/μ_q` and use the GM phase bundle. On the ordered two-cluster direction sphere, the two phase bundles have opposite Chern classes and their total-phase product is trivial. Fixing total phase leaves a relative circle bundle `E`, followed by the finite deck and equal-cluster exchange identifications.

Item 4 of the local input requires the actual strong-centered tube to be identified with this reference level. In the finite-cover construction, the difference of actual and reference flat total-phase differentials has integral periods. On a fixed compact internal domain and the ordered `S²` base, the fundamental generators can be chosen from finitely many compact internal loops and bounded phase circles. The small differential error forces those integer periods to be zero for sufficiently large separation. A real logarithm therefore exists on that fixed-domain cover; exact center and phase adjustment gives the claimed identification. Compatible component constants preserve the finite deck and exchange actions.

The fixed-partition injectivity and recovery in the local package make this a genuine finite covering of the retained actual image, with uniformly bounded pullback and finite averaging. It is not merely a description of a formal boundary model. If this strong-centered finite-cover identification is not established, it remains a required condition and the argument stops at (2).

Pull back `β` to this cover. The full differential is the graded product differential `d_Z+d_E`. Curvature of the relative circle is included in `d_E`; no internal continuous connection term is discarded. If an alternative description has genuine internal curvature, the finite correction in [compact-fiber-contraction.md](compact-fiber-contraction.md) is available under its stronger normalized contraction input, but the preferred cover does not require it.

## Circle-first compact internal primitive

The circle-zero projection is denoted by `P₀`. First use the intrinsic bounded circle homotopy

\[
K_\theta=\mathcal L_V^{-1}\iota_V(1-P_0),
\qquad dK_\theta+K_\theta d=1-P_0.
\tag{3}
\]

This order is essential. Nonzero relative Fourier modes can induce different internal characters. Only on `P₀β` does the finite phase quotient force both internal characters to equal the primitive character `r`.

In that selected internal sector, Segal–Selby and Künneth give

\[
H_c^*(Z)_{(r,r)}=\mathbb C[t],
\qquad t=4q-4=h-2.
\]

The fixed-support construction in phase-cover.md supplies an equivariant bounded operator

\[
H:\Omega_{c,d}^*(D_0)
\longrightarrow\Omega_{c,d}^{*-1}(D_1),
\qquad d_ZH+Hd_Z=1-\Pi,
\tag{4}
\]

where `K₀⊂int D₀`, `D₁` is a larger fixed compact domain, and `Π` is a rank-one chain map in degree `t`. It is obtained from relative Hodge theory on `D₀` and finitely many compactly supported primitives that correct the extra relative cohomology classes. It does not require an internal `L²` spectral gap or the high-charge coprime harmonic theorem.

The representative of `Π` is rotationally invariant and exchange-even. Each primitive factor has even degree `2q−2`, so interchange gives a positive graded sign. Its finite internal character is retained by projection; it is not removed by averaging the representative over the deck group.

Since the internal transitions on the preferred cover are finite and the continuous curvature is relative, (3)–(4) give

\[
K=K_\theta+HP_0,
\qquad dK+Kd=1-\Pi P_0.
\tag{5}
\]

Only the specified compact support is used in (4). Enlarge the actual retained chart to contain `D₁`; any additionally discarded bounded-radius part is compact. No global bounded contraction on all of `Z` is asserted.

## Exact symmetry removes the projection

The remaining relative degree in `ΠP₀β` is two. On the relative circle bundle choose a rotation-invariant connection `θ` with

\[
\tau^*\theta=-\theta,
\qquad \tau^*\sigma=-\sigma,
\qquad \tau^*R=R,
\]

where `σ` is the sphere area form and `τ` exchanges the clusters. Every rotation-invariant, circle-zero relative two-form is

\[
a(R)dR\wedge\theta+b(R)\sigma.
\]

Both terms are exchange-odd. The internal line is exchange-even, while the lifted actual form is invariant under the exchange identification. Therefore

\[
\Pi P_0\beta=0.
\tag{6}
\]

This is an identity for the complete projected form, not merely its leading asymptotic coefficient. The connection may have nonzero curvature, and the radial coefficients are arbitrary.

Equations (5)–(6) give a primitive on the retained end,

\[
d\eta_R=\beta,
\qquad \eta_R=K\beta,
\qquad \|\eta_R\|_{L^2}\le C\|\beta\|_{L^2}.
\tag{7}
\]

The operator is equivariant under the finite identifications, or its primitive can be averaged over them. Uniform equivalence of the fixed-core reference metric and the actual metric transfers the bound. Compact internal support permits weak extension by zero across the tube’s lateral boundary.

## Removing the compact remainder

Choose an outer-radius cutoff `χ_R` equal to one sufficiently far out and supported where (7) is valid. The form

\[
\eta=\rho_N\eta_N+\chi_R\eta_R
\]

is a global `L²` graph-domain form. Its error

\[
\gamma=\omega-d\eta
\]

is closed and compactly supported. The cutoff transition is compact because the internal support, phase, direction, and its bounded radius interval are all compact.

In the target character,

\[
H_c^h(X_k)_p=0
\qquad\text{when }\gcd(k,p)=2.
\tag{8}
\]

Thus `γ` has a compactly supported primitive. If graph-domain zero extension has produced only a weak compactly supported form, first use compactly supported de Rham regularization. The regularization homotopy and the smooth compact primitive are both `L²` on that compact region. Averaging retains the selected character.

Consequently `ω` has a global `L²` primitive, denoted by \(\widetilde\eta\). Completeness and coclosedness give

\[
\|\omega\|^2=\langle\omega,d\widetilde\eta\rangle=0.
\]

This proves the theorem from the local input lemma.

## Evidential boundary

The functional-analytic part constructs primitives with controlled norms and uses the actual harmonic symmetries. Its geometric inputs are the local uniform chart properties and their finite clearance/phase-cover construction. The current phase-cover note supplies a proposed construction of the finite cofinal cover and retained finite cover from that local package; it does not leave an additional global QFB hypothesis hidden in the theorem.

The underlying local physical lemmas remain research derivations awaiting independent review. If their gauge-natural global prescription, fixed-type injectivity, recovery, uniform metric comparison, or exact phase normalization fails, this assembly does not prove actual-metric vanishing. These are the precise dependencies, rather than a claim that the result follows from published asymptotics on fixed compact sets alone.

For `gcd(k,p)>2`, several resonant partitions remain and the retained relative middle-degree space is higher dimensional. For high-charge `p=0`, all partitions are resonant. The single-tube support reduction and relative two-form parity used here do not settle those cases. The full original proposition therefore remains a separate goal.
