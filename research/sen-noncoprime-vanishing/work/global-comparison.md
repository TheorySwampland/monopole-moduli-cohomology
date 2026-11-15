# A proposed global QFB comparison

Status on 2026-11-15: this note assembles a proposed construction of a global comparison from the local physical estimates developed in this unit. The new step is an induction retaining **open model parameter charts**, not merely their restrictions to ideal faces. Exact Jacobi substitution constructs their interior transition maps before the relative collar theorem is applied. With that strengthened induction, no separate collar-lift premise CL remains in the argument below. The conclusion depends on the proposed local gluing, reconstruction, differential, and overlap lemmas named explicitly here; it is not a theorem attributed to the announced FKS compactification, and the combined argument awaits independent review.

The full [entry](../ENTRY.md) and the current [status](../STATUS.md) were read. This note supersedes the outstanding-interface formulation in [global-model.md](global-model.md). It constructs a smooth reference model and a uniformly controlled interior identification. It does not assert a polyhomogeneous expansion, or smooth QFB extension, of the actual monopole metric.

## Statement and dependency

Let `M_k` be the centered framed charge-`k` monopole space, let `N_k` be its quotient by the global framing circle, and let `X_k→N_k` be the specified strongly centered finite cover. The comparison proposed here is

\[
F_k:\operatorname{int}\overline N_k\longrightarrow N_k,
\qquad
C_k^{-1}g_{0,k}\le F_k^*g_{\mathrm{mon}}\le C_k g_{0,k},
\tag{1}
\]

where `\overline N_k` is compact with the FKS iterated boundary fibrations and `g_{0,k}` is a smooth QFB metric. The map is a smooth diffeomorphism. The actual finite cover extends over `\overline N_k`, giving the analogous equivariant comparison on `\overline X_k`. A smooth total defining function `v_k` can be chosen so that

\[
v_k^{-1}\asymp 1+d_{g_{0,k}}(\,\cdot\,,K_0)
\asymp 1+d_{g_{\mathrm{mon}}}(F_k(\,\cdot\,),F_k(K_0))
\tag{2}
\]

for a compact core `K₀`. The constants may depend on `k` and the finitely many compact leaf-core families used in the construction. They do not depend on any ratio of cluster separations.

The local analytic inputs are the following specific results of this research record.

* [minimum-separation.md](minimum-separation.md) constructs exact gluing in the initial three-cluster example using a position-independent energy inverse. [local-chart.md](local-chart.md) proves the arbitrary-partition extension for every `(k₁,…,k_n)`, `Σk_i=k`, with arbitrary fixed compact internal families: the defect and correction have the same minimum-separation powers, and all constants depend only on the fixed families and charge.
* [gluing-differential.md](gluing-differential.md) gives the full horizontal differential and uniform local second derivative, including positions, mass changes, gauge projection, and the phase-bundle connection. [local-chart.md](local-chart.md), equations (20)–(32), proves those estimates in every partition, including all higher-charge internal directions and the full dimension count `Σ4k_i=4k`.
* [reconstruction.md](reconstruction.md), [chart-recovery.md](chart-recovery.md), and [coverage.md](coverage.md) give global physical closeness, uniform local image recovery, and a finite adaptive cover for arbitrary prescribed core-dependent separation thresholds.
* [phase-chart.md](phase-chart.md) gives fixed-partition injectivity on full phase domains, including the based framing constants; [strong-centering.md](strong-centering.md) fixes the center and the actual finite-cover generator.
* [cluster-overlap.md](cluster-overlap.md) gives the resolved direct-versus-iterated comparison with error `O(r^−1/2+R^−1/2+D/R²)`. The exterior reference retains the individual fine Dirac centers. Its parametric version, including the mass direction, is used here.

These inputs are proposed derivations, with the regularity hypotheses and proofs recorded in those notes. Treating just the published fixed-compact KS or Bielawski asymptotics as substitutes would not supply (1). Conversely, the construction below adds no assumption that the actual new-charge compactification already exists.

The published abstract inputs are FKS's many-body spaces and GM bundle construction, and the Kottke–Rochon interior-minimal ordered product. The relevant source labels are FKS `thm.mbs.bhs`, `lem.GM.bdy`, `E:GM_boundary_ident`, and the formal face formulas following `cpct.conj`; the proof of `cpct.conj` is deferred in that source. The ordered-product labels are `T:ord_prod`, `T:fibcorn_product`, `T:phi_metric`, and `P:product_tbdf`. The inspected versions are [FKS arXiv:1811.00601v2](https://arxiv.org/abs/1811.00601v2) and [Kottke–Rochon arXiv:2206.07262v3](https://arxiv.org/abs/2206.07262v3).

## The induction retains an open atlas

For every `a<k`, retain a centered framed compact model `\overline M_a`, its reduced model, and its comparison map. In addition to a smooth IBF structure, retain the following data.

1. All recursive face identifications and the smooth free framing action are fixed on entire flags. Equal-charge factors are literal copies. Lower products are the interior-minimal ordered products, before the total-face permutation quotient.
2. Every sufficiently far model collar has open parameter maps `Υ_T` with compact terminal cores, their physical Jacobi vectors, and the full phase lattice. On refining overlaps, their positions are related by exact barycentric substitution. Their phase transitions are maps of one common physical pair bundle. These are **model** charts, not inverse actual gluing maps.
3. A positive squared height `H_a` is exactly additive on those open collars:
   \[
   H_A=\sum_{B\text{ child of }A}H_B
   +\sum_B K_B|C_B-C_A|^2.
   \tag{3}
   \]
   A unit leaf has `H₁=κ>0`; there is no new constant at an internal vertex. The height is invariant under framing and allowed relabeling. It has an arbitrary smooth positive extension over the compact core, where no finer chart is assigned.
4. For any fixed tolerance needed at the next charge, the lower comparison can be chosen close in physical `C¹` to its local resolved gluing maps on sufficiently far refined overlap regions. The tolerance is chosen before the new-charge outer thresholds. The model collar germs and their exact position transitions are retained when the comparison is improved.

The last item does not demand arbitrarily accurate gluing on a prescribed compact band. The refined overlap bands are moved into the region where the gluing error is small. It also does not demand that actual transition maps become smooth at infinity.

The induction starts at `\overline M₁=S¹`, with `H₁=κ`, its actual identification, and no ideal face. At the new charge the construction below produces items 1–4 again. Attachment of the actual compact core happens only after the end map is one-sheeted, so no topology of an unknown filling is assumed.

## The complete clean face diagram

[face-diagram.md](face-diagram.md) verifies the strengthened formal induction, including its finite quotients. For a flag

\[
\lambda_0\prec\lambda_1\prec\cdots
\prec\lambda_{q-1}\prec\lambda_q=\nu,
\]

the common prequotient corner is

\[
\mathcal C_{\mathcal F}
=\overline M_{\lambda_0}
\times_{T_{\lambda_0}}\mathcal T_{\lambda_0\lambda_1}
\times_{T_{\lambda_1}}\cdots
\times_{T_{\lambda_{q-1}}}\mathcal T_{\lambda_{q-1}\nu}.
\tag{4}
\]

It is one balanced quotient by commuting intermediate tori, rather than a list of independently chosen associated-bundle isomorphisms. Its dimension is

\[
\dim\mathcal C_{\mathcal F}=4k-3r_\nu-q.
\tag{5}
\]

For one root this is `4k−3−q` before removing the framing circle. Every boundary hypersurface of (4) inserts a partition in the flag: an internal ordered-product boundary inserts a finest refinement; a many-body base boundary inserts an intermediate refinement. Conversely every insertion occurs. The corner normal monoid is `N^q`. Thus the diagram is complete and clean, including simultaneous refinements in several lower factors.

Use the single flag group

\[
G_{\mathcal F}
=\frac{\Omega_\nu\cap\bigcap_{i<q}\Sigma_{\lambda_i}}
{\Omega_{\lambda_0}}.
\tag{6}
\]

The total diagonal action is free. At the first outer scale where a purported stabilizer moves child blocks, the normalized labeled centers are distinct and detect it; repeating inside fixed children leaves only `Ω_(λ₀)`. This argument uses the total resolved configuration, not an isolated lower product. An exchange can fix `(u,u)` in a product of two internal relative configurations, so an independently unordered lower product is not a valid smooth replacement. Distinct translated faces of the same partition dimension are nonincident, preventing quotient self-crossings of hypersurfaces.

The phase normalization is essential. The physical pair line is the pullback of the complex tangent line `TS²`, of Chern number two, matching the factor two in FKS `e22.7.10.18`. It is the square of the Chern-number-one Hopf line. Reversal identifies this physical line with its dual and squares to the identity. A Chern-number-one antipodal lift may square to `−1` and cannot be used for the strict permutation argument without retaining its central quotient. All uses below of the common pair bundle refer to the physical even-Chern line and the full inherited phase lattice.

Each directed pair factor belongs to its first separating vertex. Tensor grouping and `Σ_(i∈A,j∈B)k_i k_j=K_AK_B` give all flag identifications through one labeled product. Jacobi decompositions come from one centered vector space, and the ordered-product associators are the unique projection-preserving maps. Consequently all deletion diagrams, including the pentagon, commute exactly. This supplies the strict diagram required by [collar-realization.md](collar-realization.md), not merely the pairwise FKS bundle identity.

## Constructing the protected positive germs

The following construction is the new content needed beyond the strict face diagram. It also specifies which data the relative collar theorem is allowed to change.

Start on a piece of a single face with lower core tuple `z=(z_B)` and an outer weighted, centered angular configuration `ω=(ω_B)`, normalized by `Σ_B K_B|ω_B|²=1`. Put

\[
b^2=\sum_B H_B(z_B),\qquad
R=b\sqrt{x^{-2}-1},\qquad
C_B=C_A+R\omega_B,
\quad 0<x<\delta.
\tag{7}
\]

The variable `R` here is the outer Jacobi norm. On a compact free angular chart it is uniformly comparable to the outer separation; further angular degenerations are represented by the resolved base charts. Equation (7) defines the **positive** model germ, not just its value at `x=0`.

If a lower point `z_B` enters a retained lower chart `Υ_S`, expose its already defined internal positions `u_i`, compact terminal cores, and phases. Substitute

\[
c_i=C_B+u_i,
\qquad \sum_{i\subset B} k_i u_i=0.
\tag{8}
\]

Define the competing finer chart by taking the exact weighted Jacobi coordinates of these same `c_i` and the same terminal cores. In particular, its outer scale, angular variables, and lower-product ratios are **computed** from (8); they are not separately chosen collar retractions. For a sequence of refinements, flatten recursively. Weighted variance gives

\[
H_A=\sum_{i\text{ terminal}}H_i
 +\sum_i k_i|c_i-C_A|^2,
\tag{9}
\]

independently of the order of substitution. The common leaf centers recover each grouping by weighted averaging, so these transition maps have explicit inverses.

This constructs a strict transition on any common terminal refinement. If two refinement descriptions overlap, expose the union of their retained splitting charts. The lower induction makes this operation consistent wherever a lower core has two descriptions. An incompatible pair of strongly isolated hierarchies can instead be given disjoint germs: nonnested overlapping isolated clusters would imply both `diam A≤δ diam B` and `diam B≤δ diam A`. For `δ<1` this is impossible. The finite clean face diagram also permits shrinking nonincident face neighborhoods apart. Thus an actual multiple overlap has a compatible common refinement, not a choice of an unproved new-charge decomposition.

The position cocycle is now literal. If `B_T` is the weighted Jacobi isometry associated with a tree, the transition between two fully exposed trees is `B_S B_T^t`. Compositions telescope. When terminal cores remain unexposed, the same assertion uses the already retained lower `Υ` transition for that core. The proof is by charge and by the finite number of exposed vertices; it never substitutes an actual inverse gluing chart for `Υ`.

### Smoothness through the corner

For an ordered flag use the variables of [tree-basicness.md](tree-basicness.md):

\[
L_j^2=Q_0+\sum_{a\le j}|z_a|^2,
\qquad t_1=L_1^{-1},\qquad
t_j=L_{j-1}/L_j\quad(j\ge2).
\tag{10}
\]

The normalized Jacobi coordinates are products of the `t` variables and square roots of `1−t_j²`. They are smooth on a sufficiently small resolved flag chart. Refinement is the exact identity `L_a/L_b=(L_a/L_c)(L_c/L_b)`. The ordered-product category resolves simultaneous lower escapes, so (10) is used on its ordered charts, not on an unresolved Cartesian product.

For `l>j` the intrinsic base ratio on `H_j={t_j=0}` satisfies

\[
\sigma_l^{(j)}
=t_l\sqrt{\frac{1-e_{j,l-1}}{1-e_{j,l}}},
\qquad
t_l|_{H_j}=\phi_j^*\sigma_l^{(j)},
\tag{11}
\]

where `e_(j,l)=∏_(a=j)^l t_a²` for `j≥2`, and `e_(1,l)=Q₀∏_(a=1)^l t_a²`. The second equality is exact on the entire face neighborhood, including its remaining corners. Thus the transition extends smoothly to the required corner structure and the calibrated functions have exactly the base pullbacks needed for normalized IBF collars.

In particular the common inverse height

\[
v=H_A^{-1/2}=\prod_a t_a
\tag{12}
\]

is already a smooth total defining function on these germs. At an intermediate face it factors as the fiber total function, its own normal, and the remaining outer normals. The shorter formula `v=xw` applies at the terminal outer step. No arbitrary rescaling of a defining function is used to establish physical agreement.

### The bundle on the positive germ

Over a common terminal parameter domain use the physical pair lines at the exact differences `c_i−c_j`. Give every tree description a map `I_T` into this one labeled bundle, with the full intermediate phase lattices retained. Its transition is `I_S^−1I_T`, so every higher cocycle telescopes. At a collapsed level its restriction is the balanced quotient (4).

The pair line at a coarse difference and the product of fine pair lines have isomorphic restrictions near the hierarchical boundary, not equal finite-scale connections. A relative extension makes the bundle choice precise. On a normal box `H_I×Q`, `Q=[0,ε)^I`, the protected union `U` of smaller face strips can be chosen invariant under `t↦st`. Both `U` and `Q` retract to the zero face. Radial transport for one auxiliary connection identifies the already fixed bundle on `H_I×U` with the pullback of its zero-face bundle. Extend that pullback across `Q` and keep the original identification on a smaller protected union.

If the radial identification differs from an already prescribed one by a torus gauge `g(h,t)`, choose a smooth contraction `r(t)=s(t)t∈U`, equal to `t` on the smaller protected union, and extend the discrepancy by `g(h,r(t))`. Thus no new relative bundle obstruction appears in filling the normal box. Use invariant radial data and an averaged auxiliary connection for the finite permutation action; do not average torus-valued gauges. Work before the finite quotient and then divide by its already proved free action.

At the deepest exposed chart the common pair bundle is given directly. The preceding relative extension installs it at each successively less refined chart while retaining all already fixed open overlaps. This is a finite induction over the strict flag diagram. It is not an assertion that independently chosen transports are associative. Phase changes introduced outside protected strips are smooth and agree with the prescribed boundary values. Their physical displacement is bounded and tends to zero on shrinking strips; the phase direction has bounded length. Unlike a position shear, such a correction cannot be amplified by an unbounded separation.

### Realization without changing positions

The positive germs just constructed agree as full open germs, with explicit inverses and the strict cocycle, before applying a collar theorem. Apply the relative realization in [collar-realization.md](collar-realization.md), keeping smaller protected germs fixed. On a single-face region outside all competing refinements, continue to use (7) as its position definition; the free extension concerns compact core coordinates and the bundle trivialization. On angular overlaps the common many-body blowdown defines the same positions. This installs the exact position maps throughout the finite collar cover.

The closed smaller-box argument in the realization theorem gives a Hausdorff collar: identification chains reduce to the common refined box and no nonincident branch is identified. Equations (10)–(11) permit the normalized IBF product structure on this already constructed collar. Its flows need not preserve the physical blowdown off a face, and are not used to define it.

This order matters. A smooth change fixing every normal coordinate can still rotate an inner Jacobi vector by an outer normal and move its endpoint an unbounded distance. The present construction rules that out by fixing (8), rather than by appealing to boundary basicness. It produces items 1–3 of the induction at the new charge.

## Actual parameter lifts and their norm

Cover each compactified lower fiber by compact-core pieces and its retained end charts, recursively. After this finite expansion, every chart `Υ_T` has only terminal core factors in fixed compact families. Insert the lower comparison maps into those factors, use the exact physical centers (8), and use the common pair-bundle identifications. Let `β_T` denote this lift. If `λ(T)` is its terminal partition, define

\[
f_T=\pi_{\mathrm{cen}}\circ\Psi_{\lambda(T)}\circ\beta_T,
\tag{13a}
\]

using **one direct gluing prescription per terminal partition**, restricted to these compact families. Here each full-framed gluing output is projected by `π_cen` to the exact translation-centered space before any averaging. Translation is the parallel Euclidean factor of the actual metric. This quotient contracts distances, and its differential is the orthogonal projection to the translation-horizontal subspace. On the charge-weighted centered parameter slice, the reference tangent frame is horizontal; the full gluing differential estimate therefore retains its uniform lower bound after projection. No estimate for the absolute translation-center shift of the unprojected output is assumed.

The prescription is independent of the parenthesization of the tree. Pure reassociation, with the same terminal data and common phase identification, therefore gives identical actual maps. The auxiliary resolved iterated construction is needed only to compare a terminal coarse core with its protected finer representation. No actual local map here requires a gluing theorem with a noncompact terminal core.

Fixed-partition injectivity also descends to this centered restriction. If two projected outputs coincide, their full outputs differ by a translation. Translation equivariance expresses this as equality of full gluing outputs with one parameter tuple translated. Full fixed-partition injectivity identifies those parameter tuples; their common charge-weighted zero-center condition forces the translation to vanish. Thus centering introduces neither an additional local kernel nor a new global branch.

There is one mass correction before insertion. A physical mass-`M` rescaling divides internal lengths by `M`. Therefore dilate the lower **model** Jacobi vectors by `M` before applying the lower comparison and physical mass scaling. Call this model operation `D_M`. On the calibrated collar it is exact scaling of those vectors; extend its generating radial field invariantly over the compact core. Its norm is `O(√H)` and its normalized derivative is bounded. Since `|M−1|≤C/R`,

\[
d(D_Mz,z)\le C\frac{D+1}{R},
\qquad |D M[V]|\le C R^{-2}|V|.
\tag{13}
\]

On the actual fine positions the dilation followed by mass rescaling cancels. Formula (15) of [normal-calibration.md](normal-calibration.md) is the explicit charge-two normal transformation. It does not change the height identity of the underlying model.

At every vertex the constant mass mismatch is cancelled before taking a physical norm:

\[
m_i^{\rm dir}-m_i^{\rm in}
=E_A(c_i)-E_A(C_A),
\qquad
m_i^{\rm in}+[E_A(x)-E_A(C_A)]
=m_i^{\rm dir}+[E_A(x)-E_A(c_i)].
\tag{14}
\]

The discrepancy is `O(D/R²)`, and its derivative is `O(R^−2+D/R³)`. The finite-scale change in the pair connection has the transgression estimate

\[
|\beta(V)|\le C\frac{D}{R^2}|V|
\tag{15}
\]

from the direction homotopy `D₀+t a`. These are the mass and phase terms needed in the resolved comparison; no independently chosen phase-root or holonomy correction enters its cocycle.

Choose local reference norms consisting of the lower product metric, weighted Euclidean position terms, and bounded phase lengths. Exact weighted Jacobi transformations are orthogonal on the position block. The ordered-product metric theorem identifies the internal blocks with QFB tangent frames, and (15) bounds the connection changes. Consequently these norms are uniformly equivalent on the canonical overlaps, independently of scale ratios. A partition on the compact model combines their smooth positive QFB quadratic forms into `g₀`. This proves

\[
C^{-1}|V|_{g_0}\le|D\beta_T V|_{g_T}\le C|V|_{g_0}.
\tag{16}
\]

The constants in (16) incorporate the lower comparison bounds; each fixed charge has finite tree depth. The full local gluing differential then gives uniform upper and lower bounds for `Df_T`.

## Overlap estimate and tolerance order

Consider two active charts and expose their common terminal refinement. At a vertex write `r_A` for its inner minimum separation, `R_A` for the relevant outer separation, and `D_A` for the inner diameter. The terminal cores belong to fixed compact families. Pure reassociation contributes zero. A nontrivial change replaces a terminal coarse core `F_A(z_A)` by the retained fine representation of `z_A`. Since that coarse core is terminal on one side, it remains in a fixed compact reserve on this overlap. Apply [cluster-overlap.md](cluster-overlap.md) to this replacement and telescope over the finitely many vertices. Replacing a lower comparison by its local exact gluing map costs its prescribed physical `C¹` tolerance `τ_A`.

That replacement is legitimate in the derivative estimate. Uniform local recovery expresses a nearby lower output as a nearby exact gluing parameter, with parameter displacement and derivative bounded by `Cτ_A`. The direct maps in (13a) have the uniform local `C²` bounds of [gluing-differential.md](gluing-differential.md). Inserting the recovered compact-core parameter therefore changes both their output and differential by `Cτ_A`. The resolved comparison is used with its recorded first-derivative estimate; no extra uniform second derivative for gluing an arbitrary escaping composite is required. If the chosen direct coarse prescription differs from the resolved auxiliary prescription on its exterior annulus, the usual compact-family tail comparison adds `C_K R_A^−1/2`. The family `K` is fixed on that overlap, and its constant is absorbed by the subsequent outer threshold. This is exactly where compactness is used; the same assertion for an unrestricted noncompact coarse core would be unjustified.

After parallel transport in the target's uniform convexity ball, the resulting bounds can be written conservatively as

\[
\begin{split}
d(f_T,f_U)&\le C\left(\sum_A\tau_A+
\sum_A(r_A^{-1/2}+R_A^{-1/2}+D_A/R_A^2)
+\sum_A D_A/R_A\right),\\
\|Df_T-\operatorname{PT}Df_U\|&\le
C\left(\sum_A\tau_A+
\sum_A(r_A^{-1/2}+R_A^{-1/2}+D_A/R_A^2)
+\sum_A D_A/R_A\right).
\end{split}
\tag{17}
\]

The last sum allows the bounded mass-compensation and smooth phase-interpolation changes. The exactly matched position part itself has no `D_A/R_A` displacement. This conservative bound suffices because all hierarchy widths can be chosen small. It contains no positive power of the largest-to-smallest separation ratio.

The cutoff derivative must be included in the choice of parameters. For a hierarchy cutoff with fixed profile `χ(D/(δR))`, its physical derivative satisfies

\[
|d\chi|_{g_0}\le C/(\delta R),
\qquad
(D/R)|d\chi|_{g_0}\le C/R
\quad\text{on its transition region}.
\tag{18}
\]

Choose comparable small widths `δ` at the finitely many active vertices; then cross terms between their `O(δ)` discrepancies and cutoff gradients have the same bound up to a fixed finite factor. Terms `τ_A/(δR)` and `r_A^−1/2/(δR)` are made small by the subsequent separation thresholds. It would be incorrect to use an abstract `O(δ^−1)` gradient bound and then infer smallness from an `O(δ)` discrepancy.

For compact-core cutoffs, first fix bounded-gradient profiles and reserve bands. One may use a profile of the lower height, whose physical gradient is bounded as proved below; translating or enlarging the reserve does not increase that gradient bound. Choose the lower overlap tolerances after these profile bounds, then place their refined bands beyond the corresponding calibration and gluing thresholds. Any remaining compact constants are absorbed by the finite adaptive cover and by increasing its separation thresholds.

Thus the order is: fix finite combinatorics and cutoff profiles, choose a small common hierarchy width, choose lower tolerances, and then enlarge the finite core reserves and separation thresholds. The adaptive covering argument permits arbitrary core-dependent thresholds. This yields a finite subordinate partition `χ_T` such that the derivative discrepancy and the actual weighted partition cost

\[
\sum_U d(f_T,f_U)|d\chi_U|_{g_0}
\tag{19}
\]

are as small as prescribed. No bound independent of all tolerances is asserted for an unweighted abstract `Σ|dχ_U|`.

This proves the quantitative part of CL from the protected open construction. It also produces item 4 of the induction: the eventual averaged map remains as close as prescribed to each local map on a sufficiently far refined overlap, with the error budget chosen for the next charge.

## Averaging and identifying the end

[convexity.md](convexity.md) supplies a uniform convexity radius from the actual injective local recovery charts and Bielawski's sectional-curvature bound. The latter is Corollary 4.2 and Remark 4.1 in [math/0702889v1](https://arxiv.org/abs/math/0702889v1), printed page 11. On the common convex ball define

\[
F(z)=\operatorname*{argmin}_y
\frac12\sum_T\chi_T(z)d(y,f_T(z))^2.
\tag{20}
\]

The intrinsic mean is unique and respects isometries. Its differential differs from an active `Df_T` by a quantity bounded by the derivative discrepancy, a quadratic curvature term, and (19). The choices above make this smaller than half the local lower differential bound. Hence `F` is a local diffeomorphism with uniform differential and inverse bounds. All data can be chosen invariant under framing and allowed permutations, so the mean is equivariant. No derivative estimate for the difference between the actual metric and a reference metric is used here.

Retain a compact smooth inner boundary of the model collar. The function `H_k=v_k^−2` has compact sublevels in that collar and detects every ideal face. In a canonical finite chart, `H_k→∞` implies that some exact Jacobi separation tends to infinity. The fixed-core gluing estimate retains nonzero charge near its constituent core centers; therefore the actual image leaves every compact monopole set. Since the mean stays a uniformly bounded distance from each active image, `F` has the same escape property. It is proper with the inner boundary included.

Conversely the adaptive actual cover, followed by uniform local recovery, represents every sufficiently far actual monopole by the same finite compact terminal families. Through the lower inverse comparisons and the mass compensation, these parameters occur in the model collar domains with reserve. The actual point is therefore a uniformly bounded distance from `F`'s image. [end-assembly.md](end-assembly.md) then gives actual exterior surjectivity: the boundary of the proper image is contained in the image of the compact inner boundary, so a missing sufficiently distant point would have unbounded distance from the image.

The all-unit face is connected; every other face meets it by further refinement. The formal collar therefore has connected sufficiently high tails. Properness and exterior surjectivity give a finite covering of one actual exterior after bounded complementary components are included in the compact core.

Reserve a small generic open all-unit angular patch and keep its **full phase torus**. Arrange that one fixed all-unit chart has weight one on a smaller patch. For the actual points obtained by gluing centers `R a_i`, with a generic fixed shape and all pair distances comparable, every preimage must eventually lie in that patch. A compact higher-charge terminal core contradicts charge detection in fixed balls around these separated unit cores; a genuine hierarchical corner contradicts comparability of the pair distances. Exact positions force the surviving normalized shape to be the reserved one. Full phases remain in the chart, and fixed-partition framed injectivity gives a singleton fiber. Thus the covering has one sheet.

These are precisely the hypotheses and the singleton argument of [end-assembly.md](end-assembly.md); local injectivity alone is not being used to infer global degree. Cut the actual end along a compact smooth hypersurface and attach the **actual** compact core by this end diffeomorphism. The result is a compact smooth model whose interior is globally identified with the actual centered framed space. Extend `H_k` positively and invariantly across this compact attachment. Keep all calibrated end germs unchanged. This completes the induction at charge `k`.

## Framing reduction and the finite cover

The framing circle is free on the formal boundary by the balanced-bundle description and lower induction. A compensating finite permutation would fix the resolved configuration and is excluded by (6). Invariant collars and the actual compact attachment retain this free action. Quotient the global comparison to obtain (1) on `N_k`; comparison of quotient norms follows by taking the infimum over the corresponding vertical tangent direction.

Now extend the **actual specified** cover `X_k→N_k` across `\overline N_k`. Inclusion of the interior of a compact manifold with corners is a homotopy equivalence, by an inward push. Covering-space classification therefore extends the finite cover. Locally it is a disjoint union of ordinary corner charts, so the extension is smooth and the deck action is free. The IBF structure and QFB metric lift through this genuine covering. This avoids assuming that a separately guessed boundary phase action has no fixed points.

The cover character and generator are the actual ones, fixed on the interior and by the phase-path normalization in [strong-centering.md](strong-centering.md). Thus the comparison transfers the requested character sectors, not just the ungraded de Rham complex.

## Height and distance

The height in (9) also supplies the quantitative radius used by the weighted analytic argument. Write `h=√H`. In a physical product frame,

\[
|dh|\le C,
\tag{21}
\]

by Cauchy–Schwarz, the lower bounds `|dh_i|≤C`, and the exact sum of weighted Jacobi squares. The phase derivatives vanish. The uniform frame equivalence extends (21) across every canonical overlap. Compact extension changes only the constant. Hence `h≤C(1+d(·,K₀))`.

For the reverse inequality, first contract the internal cores, using the lower inductive paths at cost at most `CΣ_i h_i`. Move the finitely many Jacobi configurations to fixed reference configurations and then inward, merging a closest cluster when its separation reaches the fixed merger band. In three dimensions a path avoiding finitely many other fixed-radius cluster balls can be taken of length at most a charge-dependent multiple of the current configuration diameter; if a new collision band is encountered, merge there instead. At most `k−1` mergers occur. Each merger is represented by an existing lower collar chart and then its compact core. Horizontal phase transport costs only the position length; residual phase adjustment has bounded cost at fixed charge. This produces a path into `K₀` with

\[
\operatorname{length}\le
C_k\left(1+\sum_i h_i+\sum_A|z_A|\right)
\le C'_k h.
\tag{22}
\]

The finite sum is controlled by the square sum (9), and its number of terms is bounded by the charge. Equations (21)–(22) prove the first equivalence in (2); (1) proves the second. The same argument, with a finite additional compact path if needed, holds on the extended strong cover.

## Scope of the proposed closure

The strengthened induction constructs the protected interior parameter germs, their exact position cocycle, the physical phase bundle, the calibrated total height, and their relative collar realization. It therefore supplies the formerly separate CL input. Quantitative resolved overlaps, cutoff estimates, intrinsic averaging, and the one-sheeted end argument then give (1)–(2). The conclusion uses only uniform metric comparison on the actual interior, not the unproved smooth metric asymptotics of the full FKS theorem.

There is no further unnamed atlas or finite-quotient premise in this assembly. Its mathematical status remains that of a **proposed proof depending on the new local analytic and reconstruction derivations listed at the start**. Those component arguments and the strengthened open-atlas induction require independent review before the original conjectural statement can be treated as established. In particular, replacing the open construction (7)–(9) by face agreement alone, or replacing the physical pair line by an unqualified Hopf square root, would reopen a real gap.

The global comparison is the geometric input to [model-transfer.md](model-transfer.md) and [energy-vanishing.md](energy-vanishing.md). Those notes make the analytic implication separately; no harmonic conclusion is inferred merely from the existence of the model face diagram.
