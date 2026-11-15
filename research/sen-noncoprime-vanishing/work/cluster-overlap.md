# Comparison across cluster partitions

Sixth-batch continuation: [convexity.md](convexity.md) supplies the uniform target convexity and intrinsic averaging estimate discussed at the end of this note. [model-transfer.md](model-transfer.md) proves the reduced-cohomology transfer from a controlled global identification, without a smooth compactification of the actual metric. Construction of the global model and its coherent normal-coordinate lifts remains separate.

Research date: 2026-11-15, fifth batch. This note develops a quantitative comparison between direct gluing and a resolved iterated gluing construction. It also separates the exact Gibbons–Manton bundle cocycle from connection holonomy, and states what remains to construct a global model. The estimates below depend on the local reconstruction, differential, mass-parameter, and recovery estimates specified in the linked notes. Their combination is a proposed derivation awaiting independent review; it is not a completed construction of the actual compactification.

## What the supplied geometry proves

The distinction between boundary consistency and global realization matters here. In [FKS §4.4](../input/arxiv-1811.00601v2/source/mcasc.tex), Theorem `cpct.conj` asserts existence of the compactification as a manifold with corners and its iterated boundary fibration structure. The paragraph after the theorem explicitly defers its proof. Thus even the existence of the actual global fibred-corner topology is part of the announced theorem; one cannot regard it as established and supply only a metric estimate.

The preceding generalized Gibbons–Manton bundle discussion does prove a useful model identity, label `E:GM_boundary_ident`:

\[
\mathcal T_{\lambda\nu}|_{\partial_\mu\operatorname{FB}_{\lambda\nu}}
\cong
\mathcal T_{\lambda\mu}
\times_{\mathbb T^{\operatorname{row}(\mu)}}\mathcal T_{\mu\nu}.
\tag{1}
\]

Its proof splits the pairwise Chern-class sum according to whether two labels belong to the same intermediate block. This supplies consistent ideal bundle data, not actual collar charts.

The construction sought below is weaker than the full smooth metric-extension statement: an equivariant global diffeomorphism from the interior of a smooth fibred-corner model to the actual end, uniformly equivalent in the relevant metric. Such a comparison would suffice for transfer of reduced \(L^2\) cohomology. It need not show that the pulled-back monopole metric itself extends smoothly as a QFB metric.

## Two levels of scale

Let a fine partition consist of fixed compact internal cores of charges \(k_i\), at positions \(c_i\). Group these indices into coarse blocks \(A\). Write

\[
K_A=\sum_{i\in A}k_i,\qquad
C_A=K_A^{-1}\sum_{i\in A}k_i c_i,
\qquad y_i=c_i-C_A.
\]

Let \(r\) be the minimum fine separation, let \(D\) bound the diameters of the coarse groups, and let \(R\) be the minimum distance between their centers. Consider a hierarchical region

\[
r\gg1,\qquad D\le\sigma R,\qquad 0<\sigma<1/8.
\tag{2}
\]

The fine separations within one group may themselves have arbitrarily large ratios. Constants below depend on the total charge, the fixed compact leaf-core families, and \(\sigma\), but not on the ratios of distances.

There is a defect in the naïve comparison. If one treats an exact composite of diameter \(D\) as an arbitrary pointlike core in the old outer estimate, its multipole constants can grow with \(D\). An error bounded by \(C D R^{-1/2}\), for example, need not be small under only \(D/R\to0\). This is a real loss of uniformity in that estimate, not evidence of failure of the desired comparison.

The repair is to keep the individual fine Dirac centers in the outer reference field. The reconstruction result gives an exact composite a uniform inverse-square remainder relative to that resolved reference. Collapsing its multipoles prematurely is unnecessary.

## Resolved reference and mass cancellation

Use the single exterior scalar field

\[
\varphi_D(x)=1-\sum_i\frac{k_i}{2|x-c_i|}
\tag{3}
\]

throughout the comparison. For a coarse group \(A\), put

\[
\varphi_{\mathrm{out},A}(x)
=-\sum_{j\notin A}\frac{k_j}{2|x-c_j|},
\qquad
M_A=1+\varphi_{\mathrm{out},A}(C_A),
\]

and

\[
h_A(x)=\varphi_{\mathrm{out},A}(x)
-\varphi_{\mathrm{out},A}(C_A).
\tag{4}
\]

Glue the fine cores inside \(A\) to an exact charge-\(K_A\) monopole of mass \(M_A\). For large \(R\), all masses remain in a fixed positive compact interval. The leaf mass used by this inner construction is

\[
m_i^{\mathrm{in}}=M_A-\sum_{j\in A,\,j\ne i}
\frac{k_j}{2|c_i-c_j|}.
\]

The direct fine gluing instead uses

\[
m_i^{\mathrm{dir}}=1-\sum_{j\ne i}\frac{k_j}{2|c_i-c_j|}.
\]

Their difference is exactly

\[
\delta_i=m_i^{\mathrm{dir}}-m_i^{\mathrm{in}}=h_A(c_i),
\qquad |\delta_i|\le C D/R^2.
\tag{5}
\]

This equality is the needed cancellation. Near the \(i\)-th core,

\[
h_A(x)=\delta_i+\bigl(h_A(x)-h_A(c_i)\bigr).
\]

The constant part changes the core mass, while the second part is the external harmonic variation based at that fine center. Combining the latter with the inner external pair gives exactly the harmonic pair appearing in direct fine gluing.

One must subtract the constant mass tail before taking an \(H^1\) norm. For a compact family of single leaf cores \(C_i(m)=(A_i(m),\Phi_i(m))\), let \(T_i=(0,\chi_i\tau_i)\), with \(\chi_i=0\) on a fixed inner core and \(\chi_i=1\) outside a fixed collar. After eigenline identification on the exterior,

\[
\partial_m C_i(m)-T_i\in H^1,
\qquad
\|\partial_m C_i(m)-T_i\|_{H^1}\le C.
\tag{6}
\]

The mass derivative of the Coulomb coefficient is zero; its remaining tail is inverse-square. Compact core data and a compact positive mass interval give the uniform constant. Equation (6) bounds the mass-shape discrepancy in (5) by \(C|\delta_i|\), rather than by \(C|\delta_i|r^{3/2}\). The latter incorrect bound would result from estimating two unmatched constant Higgs tails separately.

External abelian connection potentials based at \(C_A\) and at \(c_i\) have the same curvature. Their difference on a common core ball is an exact one-form. Use their exact gauge identification, with its constant value recorded as the leaf framing phase. This is a bundle identification, not an additional connection error to estimate in \(L^2\).

## Uniform outer defect

The exact inner composite has strong-field components confined to fixed-radius balls around the fine cores, once the inner correction is small. This follows from the small global \(H^1\) correction, the weak-field background, and the strong-field definition by unit-ball curvature energy. It is not necessary to enclose the composite in one fixed-radius ball.

Apply [reconstruction.md](reconstruction.md) to the inner composite using those fine balls. Relative to its resolved multi-Dirac field, its remainder and derivative obey

\[
|b_A(x)|\le C\sum_{i\in A}|x-c_i|^{-2},\qquad
|\nabla b_A(x)|\le C\sum_{i\in A}|x-c_i|^{-3},
\tag{7}
\]

with constants independent of \(D\) and the inner ratios.

Add the full pair \((b_A^{\mathrm{out}}\tau_A,h_A\tau_A)\) on the weak region of the composite, cutting this addition to zero only on fixed collars around its fine strong cores. Here \(db_A^{\mathrm{out}}=*dh_A\), in a radial gauge based at \(C_A\). On the group region,

\[
|h_A|+|b_A^{\mathrm{out}}|
\le C(D+s)/R^2,
\qquad |dh_A|+|db_A^{\mathrm{out}}|\le C/R^2,
\]

where \(s\) denotes distance from a nearby fine core. Multiplication by the exponentially small off-diagonal part gives a defect of size \(C(D+1)/R^2\) in the required physical source norms. The fixed fine collars have the same bound.

Cut off to the resolved exterior field at radius comparable to \(R\) around the coarse group. On that annulus, (7) is \(O(R^{-2})\), with derivative \(O(R^{-3})\). Its cutoff defect is therefore \(O(R^{-3})\) on volume \(O(R^3)\), just as in the minimum-separation calculation. Consequently

\[
\|E_{\mathrm{out}}\|_{6/5}+\|E_{\mathrm{out}}\|_2
\le C\left(R^{-1/2}+D/R^2\right),
\]

and

\[
\|E_{\mathrm{out}}\|_{3/2}
\le C\left(R^{-1}+D/R^2\right).
\tag{8}
\]

Since \(D\le\sigma R\), the extra term is harmless. The position-independent physical inverse then corrects this resolved outer background to an exact monopole with

\[
\|a_{\mathrm{out}}\|_{H^1}
\le C\left(R^{-1/2}+D/R^2\right).
\tag{9}
\]

This construction uses a resolved exterior matching scheme. It should not be confused with a claim that the original point-core outer construction already has these constants when its internal data escape to infinity.

## Parametric reconstruction and the mass direction

For the first-derivative comparison, differentiate the reconstruction construction, not merely its final pointwise inequality. A normalized tangent to the exact inner family has uniform local elliptic bounds near every fixed fine core by [gluing-differential.md](gluing-differential.md). On the weak region, the linearized massive equations give the corresponding derivative bounds for the exponentially decaying error \(e\) in the abelian reduction.

The global Helmholtz correction is linear in that error. The sphere single-layer operator has a uniformly bounded inverse; differentiating its equation gives

\[
\partial\sigma
=S^{-1}\bigl(\partial f-(\partial S)\sigma\bigr).
\]

The differentiated off-diagonal kernel is bounded by \(C/r^2\) on physical unit position directions. Individual charges are constant, so their derivatives are zero exactly. Thus subtracting the moving Coulomb centers again leaves parameterwise inverse-square remainders with uniform constants. The radial homotopy construction differentiates under its convergent integral. This gives the parameter version of (7), including the derivative bounds needed in the outer annuli.

This argument requires the stated local elliptic bounds and weak-field linearized estimates; differentiating an unspecified gauge or an existential tail bound would not suffice. The construction fixes the exterior gauge and records its constant inner phases, so the parameter comparison is gauge-compatible.

A varying inner mass needs one extra observation. The leading term of \(\partial_M\Phi\) is constant and is not in \(L^3\). Nonetheless the derivative of the physical inverse remains uniformly controlled. On the weak exterior, \(\partial_M\Phi=\tau+O(s^{-2})\) and

\[
\|[\tau,u]\|_2\le m_0^{-1}\|[\Phi,u]\|_2.
\]

Thus its leading commutator is controlled by the energy norm. The remainder and \(\partial_M A\) have uniformly bounded \(L^3\) norms. On the finitely many fixed core balls, use \(u\in L^6\) and their bounded volume. Differentiated Lax–Milgram gives the \(L^2\) derivative of the right inverse; the elliptic upgrade only needs the differentiated equation's source in \(L^2\), where the leading constant commutator is bounded. It does not require that commutator to map \(L^2\) into \(L^{6/5}\).

Consequently the inner correction admits the mass derivative estimate used in the comparison,

\[
\|\partial_M a_{\mathrm{in}}\|_{H^1}\le C r^{-1/2}.
\tag{10}
\]

The masses in (4) have position derivatives \(O(R^{-2})\), and differentiating (5) gives \(O(R^{-2}+D/R^3)\). These are compatible with the normalized parameter bounds.

## Direct versus iterated output

Identify both constructions using the same resolved exterior line bundle and compatible core framing phases. Before their final corrections, the differences are the inner corrections, the mass-shape terms in (6), and cutoff versions of those terms. The harmonic scalar and abelian connection reference terms cancel by (3)–(5). A derivative of a cutoff adds an inverse separation factor and does not worsen the \(H^1\) estimate.

Let \(\Psi_{\mathrm{fine}}\) denote direct fine gluing, and \(\Psi_T\) the resolved two-level construction. The estimates above give the proposed comparison

\[
\|\Psi_T-\Psi_{\mathrm{fine}}\|_{H^1}
\le C\eta,
\qquad
\|D\Psi_T-D\Psi_{\mathrm{fine}}\|_{H^1}
\le C\eta,
\]

where

\[
\eta=r^{-1/2}+R^{-1/2}+D/R^2.
\tag{11}
\]

The difference is understood after the specified based gauge identifications and the common parameter transport. The derivative norm is on physical unit parameter directions, including the phase-bundle horizontal position directions. In particular, (11) is not obtained by differentiating a gauge-dependent coordinate difference with no transport convention.

For a finite nested tree the same calculation is repeated at each internal node. The total charge bounds the number of nodes. One obtains a sum of the corresponding inverse-square-root separation errors and child-diameter/parent-separation-squared terms. No ratio of largest to smallest separation appears except through these explicitly small hierarchical terms.

The error in (11) tends to zero in the normalized interior geometry. This alone does not show smooth extension in inverse-radius corner coordinates: a term \(r^{-1/2}\) need not be smooth in \(r^{-1}\). The metric-comparison route should retain this distinction.

## Actual transition on the overlap

Use the local recovery theorem to define the nearby branch

\[
T=\Psi_{\mathrm{fine}}^{-1}\circ\Psi_T.
\]

The proposed fixed-type injectivity/extraction argument in [phase-chart.md](phase-chart.md) supplies the relevant phase-saturated inverse, making this branch unambiguous subject to that argument's inputs. The quantitative inverse function theorem, (11), and the uniform \(C^2\) bounds give

\[
|T-\operatorname{Id}|+\|DT-\operatorname{Id}\|\le C\eta.
\tag{12}
\]

The derivative estimate follows by differentiating the exact transition equation and using the inverse horizontal differential. Uniform Lipschitz control of that differential compares its value at \(T(t)\) to its value at \(t\).

These actual transition maps satisfy the cocycle identity wherever all are defined because they are compositions of the same actual chart maps and their inverses. This is an exact identity; no approximate phase cocycle is substituted for it.

## Phase bundle coherence

At the ideal level, use the pairwise Hopf-line construction as the common reference bundle over ordered fine configuration space and its many-body resolution. A tree only groups the pair factors according to the first vertex separating their labels. Tensor-product associativity and

\[
\sum_{i\in A,j\in B}k_i k_j=K_AK_B
\tag{13}
\]

give the correct coarse tensor powers. This realizes the Chern-class splitting behind (1) with a common bundle, rather than choosing unrelated bundle isomorphisms separately on each overlap.

At finite scale a fine cross-group direction and its coarse direction are connected by

\[
n_{ij}(u)=
\frac{C_A-C_B+u(y_i-y_j)}
{|C_A-C_B+u(y_i-y_j)|},\qquad 0\le u\le1.
\]

Under (2) this avoids antipodal ambiguity and defines a smooth parallel-transport identification of the corresponding Hopf lines. The connection discrepancy is the curvature transgression along this homotopy. On a physical unit position vector \(V\),

\[
|\beta(V)|\le C D R^{-2}|V|.
\tag{14}
\]

There can be nonzero holonomy between two different paths through direction space. Thus separately chosen parallel transports are not strictly associative. To impose an exact model cocycle, choose for each tree an identification \(I_T\) with the same fine universal bundle and use \(I_U^{-1}I_T\) as the transition. These transitions satisfy the cocycle identically. Equation (14) controls their connections; it does not claim that the connections are equal.

The phase-torus actions commute with these bundle identifications. Their finite permutation and centered/deck normalizations must still be matched to the actual chart normalization. The integer-period argument in [strong-centering.md](strong-centering.md) controls the local deck endpoint, while actual chart inverses give exact transition cocycles on the interior.

## Remaining global realization

There is now a concrete separation between two global tasks.

First, construct a **common abstract collar**. An inductive candidate uses lower-charge model compactifications as fibers, the standard resolved many-body bases, and the common pairwise GM bundle. Its boundary face identifications must have compatible collars and exact higher cocycles. Tree coordinate changes in this construction are model coordinate changes; they should not be defined by assuming that the actual gluing transitions already extend smoothly to the boundary. FKS supplies the face and bundle consistency pattern, but its announced theorem does not discharge this collar-realization step for the present argument.

Second, patch the actual maps on that model and prove the resulting map is a proper degree-one global comparison. If the abstract collar has a finite model-metric-controlled partition of unity, and the actual images of all active tree maps lie in a uniformly convex ball, their weighted Riemannian center of mass defines a candidate global map. The derivative of the partition contributes a product of a bounded cutoff derivative and the small inter-map distance in (11). Therefore (11), (12), and a uniform convexity scale would give a local diffeomorphism uniformly equivalent to the model metric.

A uniform convexity scale should be proved, not inferred from chart notation alone. The available analytic route is to bound the second fundamental form using the physical inverse on quadratic tangent sources and to bound the gauge-quotient curvature using the scalar gauge inverse. Together with the local recovery radius, this gives the geometric input needed for such averaging. Alternatively the patching lemma can state a uniform convexity radius as an explicit hypothesis.

Local diffeomorphism and small overlap errors still do not prove global injectivity or properness. A sequence escaping in model cluster scale must escape the actual compact core, and two distant model descriptions of the same monopole must be identified by framed cluster extraction and the finite permutation relation. Those are global statements, even after (12).

The useful weaker target is therefore precise: realize the compatible abstract collar, patch the uniformly close equivariant tree maps, and prove the patched map is a proper degree-one diffeomorphism. A smooth QFB metric can then be chosen on the model, and uniform equivalence transfers reduced \(L^2\) cohomology to the actual monopole metric. Full smooth asymptotics of the latter are not required for that transfer. These last global steps have not been completed in this note.
