# A finite phase cover with clearance

Research date: 2026-11-15, sixth batch. This note implements the finite-cover route proposed in [bounded-descent.md](bounded-descent.md), first for \(\gcd(k,p)=2\). It gives a proposed deduction from the quantitative **local physical chart package** developed in the preceding notes. It does not assume a global QFB compactification. The component analytic constructions and the deduction await independent review.

The retained qualifications are explicit: gauge-natural phase-saturated charts, their uniform metric comparison and local recovery, the compact-core reconstruction, and the exact local deck endpoint are used as proved-in-the-notes inputs. Without those inputs, the covering argument alone is not a vanishing proof. The full research proposition, including larger gcd and the trivial character, is not concluded here.

## Local input and one prescription

For each partition \(\lambda=(k_1,\ldots,k_n)\), use the intrinsic centered core spaces and the generalized Gibbons–Manton phase bundle over the full ordered position configuration. The local package consists of [minimum-separation.md](minimum-separation.md), [gluing-differential.md](gluing-differential.md), [reconstruction.md](reconstruction.md), [chart-recovery.md](chart-recovery.md), and [phase-chart.md](phase-chart.md).

Its required consequence is the following. On a compact family \(K\) of internal core data, all sufficiently separated configurations admit an injective phase-saturated gluing map, modulo equal-charge permutations, with

\[
\tfrac12 g_0\le\Psi^*g\le2g_0.
\tag{1}
\]

The threshold may depend arbitrarily on \(K\). The model metric \(g_0\) is invariant under the independent framing phases. Both bounds in (1), rather than only phase velocity bounds, are required.

Fix the gluing prescription **before** enlarging \(K\). One way to make the compact restrictions compatible is to choose a smooth proper core-size function \(b\), invariant under rotation, framing, deck transformations, and equal-charge relabeling. Choose it large enough to contain the strong-field core and the required single-core matching collars. Such a smooth majorant can be chosen on the known smooth lower-charge moduli spaces, using compact-group averaging and a proper exhaustion. Use this same function in the pregluing recipe for every compact family. The physical energy inverse and its unique small correction are then the same construction on overlapping domains.

Each compact restriction of \(b\) has bounded derivatives. A continuous separation threshold \(S(\text{core data})\) can be majorized so that (1), the nonlinear correction, and fixed-type injectivity hold where \(r>S\). A phase-independent threshold is possible because the size conditions are gauge invariant. Thus the maps on enlarged compact families are literal restrictions of a single prescription; no new unproved transition is introduced by enlargement.

Using the intrinsic associated bundle avoids an infinite collection of position trivializations. On an ordered cover, the phase torus acts globally. Where equal-charge relabeling prevents a chosen phase path from descending, average its homotopy over the finite relabeling group. Every conjugate has the same diagonal deck endpoint and uniform bounds. This produces a well-defined operator on the quotient.

## Global normalization along a phase path

Let \(T\) be the global framing generator and let \(\vartheta=g(T,\cdot)/|T|^2\), as in [strong-centering.md](strong-centering.md). Its parallelness supplies the exact center and total-phase normalization.

A global logarithm of the total phase on a chart is unnecessary. Starting at a strongly centered point \(x\), let \(x_t\) be its image under the raw conjugated cluster-phase path in the framed space. Define

\[
\beta_t=k\int_0^t\vartheta(\dot x_s)\,ds,
\qquad
y_t=e^{-i\beta_t/k}\,\operatorname{Trans}_{-C(x_t)}x_t,
\tag{2}
\]

where \(C\) is the exact center and \(\beta_0=0\). Then \(y_t\) stays in the specified strongly centered cover. Formula (2) is a path integral of a global one-form, not a locally chosen logarithm.

The raw phase action commutes with diagonal framing and translation. Therefore (2) is the lift of its quotient isotopy and is a diffeomorphism at every time; its inverse is obtained from the reversed path. Its derivative on the horizontal space is the horizontal projection of the raw derivative. Equation (1) consequently bounds its pullback on forms and its generating vector field uniformly.

For \(g_\lambda=\gcd(k_1,\ldots,k_n)\), choose the reference path in the kernel of \(\sum k_jd\theta_j\), ending at simultaneous multiplication by \(\zeta^{g_\lambda}\). The small flat-mode differential estimate in the centering note makes \(\beta_1\) smaller than \(2\pi\), while the equal endpoint total phases make it an integral multiple of \(2\pi\). Thus \(\beta_1=0\), and

\[
y_1=\alpha_{\zeta^{g_\lambda}}x.
\tag{3}
\]

All partitions and their chosen integral phase generators form a finite list at fixed charge. Increase their separation thresholds so that one constant \(L=L(k)\) bounds the length of every normalized path, and one constant bounds its pullback operators in the finitely many degrees used below. On a nonresonant partition, division by

\[
\zeta^{p g_\lambda}-1\ne0
\]

gives the normalized Cartan contraction. The denominators have a positive lower bound over this finite list.

## Compact enlargement and actual clearance

Fix the target degree \(h=2k-2\), put \(m=h+4\), and choose a clearance increment

\[
a>2L+2.
\]

For one chart, choose compact internal families

\[
K^0\subset\operatorname{int}K^1\subset\cdots
\subset\operatorname{int}K^{m+2},
\]

with model-metric distance between successive finite boundaries larger than \(4a\). Closed fixed-radius neighborhoods of compact sets are compact in the complete lower-charge moduli spaces. Taking compact-group orbits and then metric neighborhoods preserves compactness and invariance.

Use the largest family to fix a threshold \(S_*\). At level \(r\), impose the separation inequality

\[
\min_{i\ne j}|c_i-c_j|
>S_*+b(m+2-r),
\tag{4}
\]

where \(b\) is larger than the model Lipschitz constant of minimum separation times \(4a\). Use the internal core domain \(\operatorname{int}K^r\), the full phases, and no artificial angular boundary in the position configuration. Let \(U^r\) be its actual strongly centered image.

Then

\[
\overline{N_a(U^r)}\subset U^{r+1}
\quad(0\le r\le m),
\tag{5}
\]

after slightly increasing the reserved margins. Here the neighborhood is taken in the **actual** monopole metric.

To prove (5), lift a path of actual length less than \(a\), starting in \(U^r\), through the inverse chart for the largest domain. By (1), its parameter length is at most \(2a\). It cannot cross the next internal boundary or the separation boundary in (4). Phases are compact, the internal family is compact, and the center coordinates along this finite-length path remain bounded. Hence a lift approaching the end of its interval has a limit strictly inside the larger parameter domain. Local recovery continues it. This prevents exit from \(U^{r+1}\).

This argument is valid near a resonant region as well. No distance from a putative boundary stratum is used. The reserves are fixed metric distances in compact internal families and fixed additive position margins; they do not shrink when one outer separation grows.

## A finite cofinal cover

Implement [coverage.md](coverage.md) with thresholds that already include the largest compact enlargement and every margin in (4). At a core radius \(R_j\), let \(K_{R_j}\) contain the possible reconstructed lower-charge core data, with a small open reserve. Enlarge it as above, compute its finite chart threshold, and choose

\[
\Gamma(R_j)\ge
\max\{8R_j,\ S_*(K_{R_j}^{m+2})+b(m+2)+C_{R_j}\}.
\tag{6}
\]

The final term absorbs the bounded change between strong-field centers and the reconstructed centered core positions. The next merging radius is

\[
R_{j+1}=4N(k)\Gamma(R_j).
\]

There are at most \(N(k)-1\) mergers. Thus only finitely many core radii, compact families, and charge partitions occur. The arbitrary dependence of the threshold on those families causes no infinite recursion: each new threshold is chosen after its preceding radius is fixed.

The terminal charts at level zero cover the complement of a compact set in \(X_k\). The one-group alternative has bounded centered strong-field diameter and is compact by the same core compactness used in reconstruction. For every terminal multi-group configuration, reconstruction and local recovery put the actual monopole into the intended chart with the reserves in (6).

For a general character, split this finite index set into nonresonant and resonant members. Only their union is a cover of the entire end. The nonresonant subcollection alone is not asserted to be cofinal when \(\gcd(k,p)>1\).

## Nested intersections and the nonresonant operator

Let \(I_{\mathrm{nr}}\) denote the nonresonant indices and put

\[
N^r=\bigcup_{i\in I_{\mathrm{nr}}}U_i^r.
\]

For each nonempty intersection \(U_J^r\), choose any \(j\in J\) and use its nonresonant phase homotopy. It is defined on the phase-saturated \(j\)-chart. Starting at any point of the smaller intersection, its path has length at most \(L<a\). Equation (5) therefore gives

\[
F_t(U_J^r)\subset U_J^{r+1}.
\tag{7}
\]

The actions on different members need not agree. Nor must they preserve the smallest intersection. The deck endpoint is identical to the appropriate scalar on the selected character, so the operators in [bounded-descent.md](bounded-descent.md) are available with uniform bounds.

For the partition used in that descent, choose functions supported in \(U_i^3\), equal to one on \(U_i^2\), and with bounded gradient supplied by the clearance. Their sum is at least one on \(N^2\). Dividing by the sum gives a partition on \(N^2\) with a uniform gradient bound. Lipschitz distance cutoffs suffice on the maximal graph complex; smooth approximations can retain the bounds and support reserves. Averaging over the compact rotation group and the deck group preserves them.

There are \(h+1\) reserved levels from level three to level \(m=h+4\). The descent thus gives, for every globally defined closed selected \(L^2\) \(h\)-form \(\omega\), a primitive

\[
d\eta_N=\omega\quad\text{on }N^2,
\qquad
\|\eta_N\|_{L^2(N^2)}\le C\|\omega\|_{L^2(X_k)}.
\tag{8}
\]

The construction has finite propagation: each local phase operator moves support by at most \(L\), and at most \(h\) such operators occur in a collated term. This is useful if a primitive of a supported error is needed. No exact common phase action on overlaps has been introduced.

Choose a deck- and rotation-invariant cutoff \(\rho_N\), equal to one on \(N^0\), supported with positive clearance inside \(N^1\), and with bounded gradient. The clearance (5) permits such a distance cutoff. Extend \(\rho_N\eta_N\) by zero and put

\[
\beta=\omega-d(\rho_N\eta_N).
\tag{9}
\]

Then \(\beta\) is a closed \(L^2\) form with the same character, and it vanishes on \(N^0\). If \(\omega\) is rotationally invariant, average \(\eta_N\) before using (9), so \(\beta\) is invariant as well. This preserves the identity and norm bound because the regions and cutoffs are invariant.

## The single resonant tube when the gcd is two

Write \(k=2q\), \(p=2s\), with \(q\ge2\) and \(\gcd(q,s)=1\). The resonance calculation leaves only the partition \((q,q)\). Every resonant member of the finite cover has compact internal core data. Their finite union is contained in a single larger compact family for that partition.

Use the same fixed gluing prescription on a still larger compact family and increase its outer separation threshold. Portions of the earlier resonant charts with outer separation below the new threshold are compact: their internal data, phases, relative direction, and bounded relative radius all range in compact sets. Enlarge the discarded compact subset of \(X_k\) accordingly.

Outside this compact subset, the support of \(\beta\) in (9) lies in one actual resonant tube and has a fixed compact internal support \(K_0\). This follows from the cofinal cover by \(N^0\) and the resonant level-zero members; the latter have clearance inside the larger resonant tube. In particular, the transition support of \(d\rho_N\) does not escape to an unbounded internal fiber: any end point outside \(N^0\) belongs to one of those compact-core resonant members.

The tube is uniformly equivalent to its fixed-core two-cluster model by (1). A larger fixed compact internal support can always be accommodated by increasing its outer separation threshold; the additionally discarded bounded-radius part is again compact.

## A finite-support internal contraction

Let \(Z=X_q\times X_q\), and take the equal primitive internal character pair selected by the relative circle-zero mode. Its compactly supported cohomology is a single line in degree

\[
t=4q-4=h-2,
\tag{10}
\]

by Segal–Selby and Künneth. This topological input does not require an internal \(L^2\) spectral gap.

For a given invariant compact support \(K_0\), choose an invariant compact smooth domain \(D_0\) containing it in its interior. Include a compact representative \(\gamma\) of the line in (10). Relative Hodge theory on \(D_0\) gives a bounded chain homotopy and a finite-dimensional relative cohomology projection. For each projected basis class \(\alpha_j\), write its image in \(H_c^*(Z)\) as \(c_j[\gamma]\), with \(c_j=0\) outside degree \(t\). The difference has a compactly supported primitive in \(Z\).

Only finitely many primitives are needed. Put their supports, the original domain, and \(\gamma\) inside a larger invariant compact domain \(D_1\). Adding those finite-rank corrections to the relative Hodge homotopy gives

\[
H:\Omega_{c,d}^*(D_0)\longrightarrow\Omega_{c,d}^{*-1}(D_1),
\qquad
d_ZH+Hd_Z=1-\Pi,
\tag{11}
\]

where \(\Pi\) is a rank-one chain map in degree \(t\). It is bounded on these fixed compact \(L^2\) complexes. Relative zero extension is understood in the graph domain; compactly supported regularization gives the same identity if smooth representatives are desired.

Average the construction over rotation, equal-factor exchange, and finite deck actions. The representative \(\gamma\) can be chosen rotationally invariant and exchange-even because its cohomology line has those actions. Its nontrivial internal deck character is retained by character projection, not erased by unweighted averaging of the representative. The operator average is by conjugation. Its support remains in a compact invariant enlargement.

Equation (11) only concerns inputs supported in the prescribed compact domain. It does not claim a global bounded compact-support contraction on all of the noncompact \(Z\).

## The bundle differential and circle-first order

The two-cluster model admits a particularly useful finite-cover description. Write each centered core as \((X_q\times S^1)/\mu_q\). Associating these to the GM principal \(\mathbb T^2\) bundle gives

\[
(X_q\times X_q\times Q_1\times Q_2)/(\mu_q\times\mu_q).
\]

The two phase bundles have opposite Chern classes; their product is the trivial total-phase line, with the compatible total-phase connection. Fixing total phase leaves a finite union of spaces

\[
Z\times P_{\mathrm{rel}},
\]

followed by finite deck and exchange identifications. Here \(P_{\mathrm{rel}}\) is the relative circle bundle over \((R_*,\infty)\times S^2\). Continuous bundle transitions act on the relative circle factor; the internal transitions are finite deck actions. On this cover the differential is the graded product differential. All curvature of the relative circle bundle is already part of its intrinsic differential \(d_E\). Thus the equivariant internal operator (11) commutes with horizontal transport in the graded sense. No curvature term acting on the internal core is being silently discarded.

There is an actual normalization issue behind this model identification. On the **ordered** fixed-core cover, the base sphere is simply connected, and generators of the fundamental group can be chosen in the compact internal domain and the phase circles, with bounded reference length independent of the outer radius. The error between the pulled-back exact total-phase differential and the model one is uniformly small. Its periods are integral multiples of \(2\pi\); increasing \(R_*\) makes the finitely many generating periods zero. Therefore the ratio of exact and reference total phase has a global real lift on this fixed-core cover. Exact center subtraction and the corresponding diagonal phase correction identify the reference-level parameter space with the actual strongly centered chart. Diagonal equivariance makes this correction invertible, and the differential comparison bounds it and its inverse.

Rotation preserves that lift after fixing its additive constant. Finite deck and exchange actions preserve it after compatible constants are chosen on the finitely many components: on a connected component the difference is a constant integral multiple of \(2\pi\), and a finite-order stabilizer forces that integer to vanish. Thus the retained finite-cover map is equivariant. Under the injectivity input for the associated-bundle chart, it is a genuine finite cover of the actual retained region; pullback and finite-group averaging have bounded norms. This argument is only for a fixed compact internal domain. It does not supply a global logarithm on all of the noncompact cluster space.

If a different associated-bundle description is used, this factorization must be checked or replaced by the curvature-corrected construction in [compact-fiber-contraction.md](compact-fiber-contraction.md).

The order of contraction matters. Nonzero relative Fourier modes in the global \(p\) sector can carry different internal characters. First remove them using the intrinsic circle operator

\[
K_\theta=\mathcal L_V^{-1}\iota_V(1-P_0),
\qquad dK_\theta+K_\theta d=1-P_0,
\tag{12}
\]

where \(P_0\) is circle averaging. The circle has bounded length, so \(K_\theta\) is uniformly bounded. Only on \(P_0\) are the two internal characters forced to be equal and primitive; apply (11) there. With the graded convention,

\[
K=K_\theta+H P_0,
\qquad dK+Kd=1-\Pi P_0.
\tag{13}
\]

No normalization such as \(H^2=0\) is needed for this identity. The output support stays inside the fixed larger internal domain \(D_1\).

The remaining relative degree in a total degree-\(h\) form is two. As proved in [symmetry.md](symmetry.md), every rotationally invariant circle-zero relative two-form is a combination of \(dr\wedge\theta\) and the sphere area form; both are exchange-odd. The internal line in (10) is exchange-even. Therefore, for the invariant form \(\beta\),

\[
\Pi P_0\beta=0,
\qquad d(K\beta)=\beta.
\tag{14}
\]

Enlarge the actual resonant chart to contain \(D_1\) and increase \(R_*\) if necessary. Equation (14) then supplies an actual \(L^2\) primitive on the resonant end, with compact internal support. Uniform equivalence of the fixed-core metrics is sufficient for its norm bound. Extension by zero in the internal direction is legitimate because of that support. Only a finite outer-radius cutoff remains.

## Proposed gcd-two consequence

Let \(\omega\) be a target harmonic form with \(\gcd(k,p)=2\). Hitchin supplies its rotational invariance. Equations (8)–(9) give a controlled primitive on the nonresonant union and a closed remainder supported in the fixed-core resonant tube. Equations (11)–(14) give a controlled primitive for that remainder sufficiently far out. Cut off in the outer radius. The error has compact support because the internal support, relative phase, direction, and remaining radius interval are compact.

Hence \(\omega\) differs from a global \(L^2\) exact form by a compactly supported closed form of degree \(h\) and character \(p\). Segal–Selby gives

\[
H_c^h(X_k)_p=0
\qquad\text{when }\gcd(k,p)=2.
\]

The compact remainder has a compactly supported primitive. Thus \(\omega\) has a global \(L^2\) primitive and must vanish by completeness and coclosedness.

This is a proposed deduction of actual gcd-two vanishing from the local physical chart package, without a global QFB compactification hypothesis. Its substantive geometric dependence is that the gauge-natural prescriptions and their compact enlargements have the uniform injectivity, recovery, metric, and exact endpoint properties stated above. Those properties are the preceding research derivations, not a claim that FKS Part I already proves them. The common two-cluster finite-cover identification is also essential to (13).

For larger gcd, the cofinal cover still separates nonresonant from resonant members, and the former have the bounded operator (8). There are then several resonant partitions and higher-dimensional relative complexes. The single-tube support reduction and the relative two-form parity argument no longer apply. For \(p=0\), every partition is resonant. No conclusion for those remaining sectors follows from this cover alone.
