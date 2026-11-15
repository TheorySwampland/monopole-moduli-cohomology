# Weighted product induction

Eighth-batch continuation: [global-comparison.md](global-comparison.md) supplies a proposed construction of the reference geometry, and [energy-vanishing.md](energy-vanishing.md) combines this weighted calculation with actual energy decay. The assembled proposed resolution is [output/proof.md](../output/proof.md). The historical scope statements below describe the stage at which this weighted induction was first derived.

## Status

This note develops a closed induction for common-conformal-factor weighted cohomology, rather than extrapolating the charge-four table. Under the full cluster compactification and local analytic hypotheses stated below, it gives the weighted middle-degree vanishing in every noncoprime character. For the trivial character, the existing KR decay theorem also closes the harmonic induction, conditionally on that geometry.

For a nontrivial noncoprime character, the weighted result does not yet imply harmonic vanishing: the printed weak two-dimensional-link exception in the KR decay theorem applies to an actually maximal face, whereas the maximal resonant face need not be maximal in the original compactification. That remaining analytic distinction is retained explicitly.

Fifth-batch continuation: [mixed-parametrix.md](mixed-parametrix.md) supplies a proposed terminal noncompact-fiber extension, and [conditional-vanishing.md](conditional-vanishing.md) assembles the resulting harmonic induction in every character. That assembly checks the general QFB assumptions directly and retains the global geometric hypothesis. The discussion below records the scope of the fourth-batch proof and why the extension was needed.

The entry and current status were read in full at the start of this batch. The calculations here extend [weight-recalculation.md](weight-recalculation.md), [product-fiber.md](product-fiber.md), and [charge-four.md](charge-four.md). The general angular coefficient calculation is in [angular-extension.md](angular-extension.md). The induction and its application await independent review.

## Geometric and coefficient hypothesis

Use the full FKS compactification and compatible QFB geometry, including the ordered product construction for products of lower-charge spaces. Work with a common total defining function `v` and the QFC metric `v²g_B`. Uniform multiweight `u` means `v^u` with the convention

\[
\|\omega\|_{v^uL^2}^2=\int v^{-2u}|\omega|^2\,d\operatorname{vol}.
\]

The induction uses the following geometric data and analytic properties.

* A boundary refinement by `e` new clusters has a sphere-configuration base of dimension `3e−1`, and a fiber given by the lower-charge product with `e` additional relative phase circles, including its finite phase quotient.
* The finite quotient and bounded circle averaging select the internal characters dictated by the common electric-to-magnetic ratio. The natural maps in low degree are the ordinary cluster cohomology classes and the residual phase classes.
* The KR local weighted cone calculation and its sheaf localization apply to the resulting product compactifications, with the induced common weights. Noncritical weights below avoid every scalar half-integer threshold.
* For a nontrivial selected character, the nonresonant phase homotopies are uniformly bounded on the weighted QFC graph complexes of the saturated local models, including their fiber boundaries. Consequently those local complexes are contractible. The bounded-excision mechanism in [transition.md](transition.md) is one way to implement the localization when the required phase bounds hold.

The last condition is unnecessary in the trivial-character `q=1` case: every partition is resonant. For nontrivial characters it is an explicit analytic hypothesis, not a consequence of the resonance arithmetic alone.

The primitive product coefficient line is taken with the natural FKS phase convention. Its internal degrees are even, so permutation introduces no graded minus sign. On the ordered configuration base it is trivial; the pair-exchange phase calculation in [cluster.md](cluster.md), with its even Gibbons–Manton Chern multiple, gives the trivial permutation action. This identifies the phase exterior-power coefficients used below. A different unidentified coefficient line cannot be substituted without recomputing the angular argument.

## Product and effective degree

Fix `q≥1` and `r` with `gcd(q,r)=1`. The trivial-character case is `q=1,r=0`. Let

\[
\mathbf m=(m_1,\ldots,m_\ell),\qquad
D=\sum_i m_i,\qquad
t=\sum_i(m_i-1)=D-\ell.
\]

Consider the selected product complex of

\[
P_{\mathbf m,c}
=\prod_{i=1}^{\ell} X_{qm_i}\times T^c,
\]

where the `i`th factor is in deck character `rm_i` modulo `qm_i`. Finite phase quotients may be used instead of this selected finite cover, as above. For `q=1`, this is equivalently the product of the deck quotients `M_{m_i}=X_{m_i}/μ_{m_i}` with `T^c`.

The selected ordinary cohomology of the internal product is one dimensional in degree

\[
I=\sum_i(2qm_i-2m_i)=2(q-1)D.
\tag{1}
\]

Its selected compact-support cohomology is one dimensional in degree `I+4t`. These are the Segal–Selby degree formulas, followed by Künneth. Including the external torus gives ordinary groups `ΛᵇCᶜ` in degrees `I+b` and compact-support groups `ΛᵇCᶜ` in degrees `I+4t+b`.

The physical dimension is

\[
N=\sum_i4(qm_i-1)+c=2I+4t+c.
\tag{2}
\]

Thus, after the internal degree shift `I`, the dimension entering the conformal norm is `4t+c`. This equality is the reason the same weighted formula can apply to every common ratio `r/q`.

Throughout the induction take

\[
u\notin\tfrac12\mathbb Z.
\tag{3}
\]

This sufficient exclusion avoids all integer radial cutoffs in all fibers, and is preserved by the torus weight shifts. No zero-weight limiting argument is used.

## Proposed weighted product theorem

For `t>0`, under the preceding hypotheses, the selected weighted cohomology is the direct sum of the following groups:

\[
\boxed{
\begin{aligned}
\operatorname{WH}^{I+b}(P_{\mathbf m,c},u)
&\supseteq\Lambda^b\mathbb C^c
&&\text{exactly when }b<\frac{t+c}{2}-u,\\
\operatorname{WH}^{I+4t+b}(P_{\mathbf m,c},u)
&\supseteq\Lambda^b\mathbb C^c
&&\text{exactly when }b>\frac{c-t}{2}-u,
\end{aligned}}
\tag{4}
\]

for `0≤b≤c`, with no other groups. Each displayed occurrence is the full indicated summand. The two degree families do not overlap in the range in which they are retained: a high degree exceeds the upper edge of the low range by more than `3t`.

The low summands map isomorphically to their ordinary cohomology classes. The high summands are supplied by the natural compact-support map and have zero image in ordinary cohomology when `t>0`.

For `t=0`, every internal factor is a primitive coprime charge-`q` factor. Its selected boundary complex is acyclic under the nonresonant contraction hypothesis. Compact-support, weighted, and ordinary selected cohomology are then isomorphic, in degree `I`, for every weight considered. With `T^c`, all degrees `I+b` occur with coefficient `ΛᵇCᶜ`. For `q=1` this is simply the cohomology of the compact torus.

## Reduction of the external torus

It is enough to prove (4) for `c=0`; the arbitrary `c` case follows by an exact warped-product calculation.

The common QFC metric on an external product is

\[
g_{P,C}=g_{Z,C}+v^2g_{T^c},
\qquad Z=P_{\mathbf m,0}.
\]

On torus harmonic degree `b`, the torus volume factor `v^c` and form norm factor `v^{-2b}` shift the internal weight from `u` to

\[
u+b-c/2.
\]

Compact-torus harmonic decomposition and bounded contraction of nonzero Fourier modes give

\[
\operatorname{WH}^{j}(P_{\mathbf m,c},u)
\cong
\bigoplus_{b=0}^{c}
\operatorname{WH}^{j-b}(Z,u+b-c/2)
\otimes\Lambda^b\mathbb C^c.
\tag{5}
\]

This uses a single conformal factor and is not Künneth for separately rescaled internal factors.

The `c=0` claim is particularly simple:

\[
\operatorname{WH}^{I}(Z,u)=\mathbb C
\quad\Longleftrightarrow\quad u<t/2,
\]

\[
\operatorname{WH}^{I+4t}(Z,u)=\mathbb C
\quad\Longleftrightarrow\quad u>-t/2,
\tag{6}
\]

with no other degrees. Substituting (6) into (5) gives exactly (4). The proof below inducts on `t` and uses (5) for the lower-`t` boundary fibers, so this reduction is compatible with the induction.

## Refinement preserves the low cutoff

Suppose an internal boundary refinement creates `e≥1` additional clusters. In a resonant refinement, its fiber has parameters

\[
t'=t-e,\qquad c'=c+e,
\qquad I'=I.
\tag{7}
\]

The internal degree is unchanged because the sum of the scaled cluster sizes is unchanged. In particular,

\[
t'+c'=t+c.
\]

Set

\[
L=\frac{t+c}{2}-u.
\]

By the lower-`t` product formula, the fiber’s low classes occur in degrees `I+b` with `b<L`. Its high classes occur in degrees `I+4t'+b`, with

\[
b>\frac{c'-t'}2-u=L-t'.
\]

Every high degree therefore satisfies

\[
j>I+L+3t'.
\tag{8}
\]

The outer cone cutoff for this fiber is

\[
J_{\mathrm{cut}}
=\frac{2I+4t'+c'}2-u
=I+L+\frac32t'.
\tag{9}
\]

If `t'>0`, all low classes lie strictly below (9), while all high classes lie above it. More strongly, the first excluded integer degree is at most `J_cut+1`, and (8) exceeds that value by at least `3t'/2−1≥1/2`. Thus the exceptional comparison group in the KR local cone theorem is zero.

If `t'=0`, the primitive fiber has selected cohomology `ΛᵇC^{c'}` in degree `I+b`, and its map to ordinary cohomology is an isomorphism by the base case. The cone theorem retains precisely `b<L`, and its exceptional comparison remains injective.

Consequently, at every resonant boundary stratum the local cohomology consists exactly of the low phase classes

\[
\Lambda^b\mathbb C^{c'},\qquad
\deg=I+b,\qquad b<L.
\tag{10}
\]

There is no independent high compact-support term left in the outer cone. This is the general version of the product calculation that removed the spurious `(2,2)` mixed compact-pair class.

The critical value of the ordinary fiber cutoff does vary with the stratum, but the actual weighted low range in (10) does not. The high branch is separated from the exceptional degree by the explicit gap above; this is the mechanism that the naive ordinary-cohomology truncation misses.

## The boundary coefficient sheaf for the internal product

Now set `c=0`. The maximal resonant configuration boundary of the internal product is

\[
Y_{\mathbf m}
=S^{3t-1}/H,
\qquad H=\prod_iS_{m_i}.
\]

The normal representation is

\[
W=\bigoplus_iV_{m_i},\qquad\dim W=t.
\]

For a nontrivial character, the selected boundary complex is supported on this closed union of resonant strata; all other stalks are acyclic. A resonant collision subgroup `H′⊂H` gives

\[
(\Lambda^bW)^{H'}\cong\Lambda^b\mathbb C^e,
\]

where `e` is the number of new relative clusters. The phase classes in (10), and their natural maps under grouping, have exactly these attachments. Hence the cohomology sheaves of the weighted boundary complex are

\[
\mathscr H^{I+b}(\mathscr B_u)
=\mathscr E_b
:=(\pi_*\mathbb C_{S^{3t-1}}\otimes\Lambda^bW)^H,
\qquad b<L=t/2-u,
\tag{11}
\]

and zero otherwise. As before, this statement identifies the cohomology sheaves and allows the actual curvature extension data between them.

The finite quotient theorem gives

\[
H^a(Y_{\mathbf m};\mathscr E_b)
\cong
\left(H^a(S^{3t-1})\otimes\Lambda^bW\right)^H.
\]

Its only nonzero entries are

\[
(a,b)=(0,0),\qquad(a,b)=(3t-1,t),
\tag{12}
\]

each one dimensional. The second entry uses the normal orientation character `⊗ᵢsgn`, which agrees with `det W`. There is no possible spectral-sequence differential between these two entries: an arrow from the degree-zero base row to the top base row would require a negative target fiber degree.

Thus the weighted boundary hypercohomology is

\[
\begin{aligned}
\mathbb H^{I}(\mathscr B_u)&=\mathbb C
&&\text{if }u<t/2,\\
\mathbb H^{I+4t-1}(\mathscr B_u)&=\mathbb C
&&\text{if }u<-t/2,
\end{aligned}
\tag{13}
\]

with no other groups.

## The connecting map closes the induction

The ordinary selected cohomology of `Z=P_{m,0}` is `C` in degree `I`, and its compact-support cohomology is `C` in degree `I+4t`. Its ordinary end therefore has one group in degree `I` and one in degree `I+4t−1`.

The natural map from the weighted boundary complex to the ordinary end complex is an isomorphism on every retained low fiber class, by the inductive naturality statement. Applied to (12), it identifies the corresponding nonzero boundary classes in (13) with these ordinary end classes.

For the upper class, the ordinary relative connecting map is an isomorphism

\[
H^{I+4t-1}(\text{end }Z)_{\mathrm{selected}}
\overset{\delta}{\longrightarrow}
H_c^{I+4t}(Z)_{\mathrm{selected}}.
\tag{14}
\]

One can normalize this map explicitly. For `q=1`, the upper class is the effective boundary orientation: its angular degree is `3t−1` and its internal phase degree is `t`. A cutoff representative `dχ∧β` has integral one after normalizing the period of `β`. For general `q`, pairing the primitive internal class with its normalized compact-support dual reduces the same calculation to that effective orientation. The map is therefore nonzero and has the stated normalization, not merely compatible dimensions. The corresponding product connecting-map construction and a separate explicit radial primitive estimate are recorded in [product-contraction.md](product-contraction.md).

Naturality of the relative sequence gives the same connecting map for the upper weighted boundary class whenever it is retained. Hence it removes the compact-support class exactly when `u<−t/2`; otherwise that compact-support class survives. The lower boundary class maps to `H_c^{I+1}(Z)=0` and yields the ordinary low class exactly when `u<t/2`.

The weighted relative long exact sequence now proves (6). Combined with the torus decomposition (5), it proves (4) and closes the induction on `t`.

For `q=1`, this is an induction using only the full product/cluster geometry and the local KR cone theorem. For `q>1`, it also uses the explicit nonresonant contraction hypothesis and the selected coefficient identification stated at the beginning. No local comparison kernel is discarded without a degree estimate: the gap (8)–(9) treats every noncompact lower-`t` fiber, and the primitive base case supplies the remaining injective maps.

## Every noncoprime weighted middle group

Apply the theorem to one factor with

\[
k=qd,\qquad p=rd,\qquad d=\gcd(k,p)>1,
\qquad t=d-1,\qquad c=0,
\qquad I=2k-2d.
\]

The only possible selected weighted degrees are `I` and `I+4t`. The target degree is

\[
2k-2=I+2t,
\]

strictly between them. Therefore, under the hypotheses of the weighted induction,

\[
\boxed{
\operatorname{WH}^{2k-2}_{\mathrm{QFC}}(X_k,u)_p=0
\quad(d>1,\ u\notin\tfrac12\mathbb Z).}
\tag{15}
\]

For sufficiently small positive weight, both endpoint groups are present, while the middle group remains zero. For `d=1`, the base case instead gives the expected single middle-degree selected class; that case is not asserted to vanish.

## Conditional harmonic induction for the trivial character

For `p=0`, work on the smooth deck quotient `M_k`. The weighted theorem applies with `q=1` and requires no nonresonant excision. It gives positive-weight middle vanishing for every charge.

The harmonic comparison can be obtained from the printed KR decay theorem by induction on `k`, beginning with the established charge-two trivial-character vanishing. At charge `k≥3`, every nonmaximal cluster partition contains a lower-charge factor of charge at least two. Its trivial-character reduced `L²` cohomology is zero by induction. After compact phase averaging and the finite quotient, the whole nonmaximal fiber harmonic bundle is therefore zero.

Only the actually maximal all-unit-cluster face remains. Its fiber is `T^{k−1}`, its base is `S^{3k−4}/S_k`, and its coefficient representation is `Λ*V_k`. The spherical middle-extension calculation has no kernel in the base degrees tested by `qfb.12a`, because `3k−4≥5` and those degrees are strictly between zero and top.

A lower stratum with `n` clusters has normal-link dimension

\[
3(k-n)-1.
\]

If `k−n=1`, this is two, and the lower face is submaximal. The permitted weaker condition `qfb.12aa` tests only link degree one, which vanishes. If `k−n≥2`, the link dimension is at least five and the strong tested middle degrees are again strictly between zero and top of a finite normal-sphere quotient. All tests vanish for the restricted coefficient representations. Finally `qfb.12b` is automatic, because every lower fiber has an empty set of harmonic degrees.

Under the exact/product-type geometric hypotheses of that theorem, there is a uniformly equivalent QFB metric for which the harmonic forms gain a positive power `v^δ`. Choose a noncritical

\[
0<\epsilon<\min(\delta,1/2).
\]

An `L²` harmonic middle-degree form is also harmonic for the complete conformally related QFC metric, with the same norm. Formula (15) gives a primitive in `v^εL²(g_QFC)`, hence in unweighted `L²(g_QFC)`. Orthogonality to the image of `d` makes the harmonic form zero. Uniform metric equivalence transfers vanishing back to the monopole metric.

This proves the proposed conditional statement

\[
\boxed{\mathcal H^{2k-2}_{(2)}(X_k)_0=0\quad\text{for every }k\ge2,}
\]

under the full announced geometric input and the referenced analytic theorems. It extends the charge-four conditional route to the entire trivial-character family, but does not remove that geometric condition.

## Remaining nontrivial-character harmonic comparison

For `q>1`, the maximal resonant face consists of `d` primitive charge-`q` clusters. Its fiber is noncompact and can have nonzero selected coprime `L²` cohomology. It is not an actually maximal face of the original compactification: those primitive clusters can split into nonresonant configurations.

Consequently the printed KR theorem does not automatically permit its weak two-dimensional-link exception. Applying the strong condition there would demand the vanishing of degrees zero and two as well as degree one, and the spherical coefficient model can have the endpoint groups. Cohomological elimination of the nonresonant faces is not, by itself, an operator-level promotion of the resonant face to a compact maximal fiber.

Thus (15) leaves a specific analytic step for the nontrivial noncoprime harmonic sectors: establish the needed positive-weight gain, or a valid alternative injection of the harmonic kernel into the positive-weight complex. A possible extension uses the spectral gap above the primitive coprime fiber kernel after bounded excision, but the relevant parametrix and domain argument must be supplied. No such theorem is assumed in the harmonic conclusion above.

The original task remains all charges and all noncoprime characters for the actual metric. The weighted induction and the conditional trivial-character harmonic induction advance that objective without replacing the remaining nontrivial-character and geometric requirements.
