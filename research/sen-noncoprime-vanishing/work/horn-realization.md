# Injectivity criterion for an actual product horn

The partial tubes in [actual-decay.md](actual-decay.md) provide local diffeomorphisms with bounded multiplicity, sufficient for their finite-sheet IMS argument. That result does not yet give the genuine product-horn atlas needed by the direct gcd-three Čech argument.

This note proves uniqueness of a sufficiently separated coarse grouping and gives a quantitative framed extraction criterion that would upgrade the partial tube to an embedding, modulo its prescribed finite identifications. The remaining condition is a uniform **inverse** extraction estimate for an escaping composite core. The existing forward overlap estimate does not establish it. The direct horn-based vanishing argument therefore remains conditional on this repair.

The global model comparison used in [energy-vanishing.md](energy-vanishing.md) is a separate route and does not depend on this horn repair.

## Source domain

Fix a proper charge partition $\lambda=(k_1,\ldots,k_n)$. On the ordered finite cover, the source consists of exact lower monopoles, coarse center positions, and the GM phase data. Write

\[
r(P)=\min_{A\ne B}|C_A(P)-C_B(P)|,\qquad
D(P)=\max_A D_A(P).
\]

Here $D_A$ contains the strong-field region of the $A$th lower monopole in its centered coordinates. Consider a smaller domain

\[
\mathcal H_{\delta,R_0}
=\{P:r(P)>R_0,\ D(P)<\delta r(P)\},
\tag{1}
\]

with fixed small $\delta$, lying with clearance inside the domain on which the partial tube map $\Psi_\lambda$ is defined. The known finite phase, deck, and equal-charge permutation relations are part of the source quotient.

For the direct gcd-three horn, $\lambda=(2q,q)$. The desired conclusion is that $\Psi_\lambda$ is injective on (1) after these finite identifications, and hence is a diffeomorphism onto its open image. The ordered source would then be a genuine finite cover with the stated group action, rather than an arbitrary finite-to-one parametrization.

## Uniqueness of the coarse grouping

Consider a finite set of physical strong-field components with two partitions into the same number $n$ of nonempty groups. Suppose every first group lies in a ball of radius $\delta r$ about its assigned center, and the centers are separated by at least $r$; the second grouping has the analogous bounds $\delta r'$ and $r'$.

If one group in the first partition meets two groups in the second, then

\[
(1-2\delta)r'\leq2\delta r.
\tag{2}
\]

Indeed, points from the two second groups lying in the first group are at distance at most $2\delta r$, while their second-group centers differ from those points by at most $\delta r'$ each.

If the two partitions are not a matching, equality of their numbers of groups forces a group of the second partition to meet two groups of the first as well. Thus also

\[
(1-2\delta)r\leq2\delta r'.
\]

These inequalities are incompatible when $\delta<1/4$. Hence the groupings agree up to a permutation. Fixed additive uncertainty in the physical strong-field neighborhoods can be absorbed by slightly increasing $\delta$ and then increasing $R_0$.

Individual positive magnetic charges identify the allowed relabeling. For three primitive groups, two different close-pair horns are therefore disjoint once their aperture is sufficiently small and the prescribed finite permutation quotient is taken.

This result identifies the groups, not the exact framed lower monopoles or their phase coordinates.

## A sufficient inverse extraction estimate

Suppose a gauge-natural coarse extraction associates to an actual monopole $m$ and its uniquely matched coarse groups a tuple of framed lower data $\mathcal R_\lambda(m)$. Translation and framing are retained in this tuple; they are not divided out before comparison.

The needed estimate is

\[
\operatorname{dist}_{\mathrm{fr},H^1}
\left(\mathcal R_\lambda(\Psi_\lambda(P)),
\operatorname{Data}_\lambda(P)\right)
\leq C\left(r(P)^{-1/2}+
\frac{D(P)+1}{r(P)^2}\right).
\tag{3}
\]

The distance is the sum of global physical $H^1$ distances after **based** gauge identifications, with a common mass normalization and common exterior eigenline convention. The constants must be uniform as the centered lower data escape subject to (1). Local uniform recovery then converts this small field distance into the intrinsic lower-moduli and center/phase parameter distance.

If $\Psi_\lambda(P)=\Psi_\lambda(Q)$, grouping uniqueness makes the extraction on the left of (3) the same tuple for both descriptions. The outer scales are comparable after matching the groups. Consequently,

\[
d_{\mathcal P}(P,Q)
\leq C\left(r^{-1/2}+\frac{D(P)+D(Q)+1}{r^2}\right)
\longrightarrow0
\tag{4}
\]

as $r\to\infty$, uniformly under $D(P),D(Q)\leq C\delta r$.

For sufficiently large $R_0$, (4) lies inside the uniform local inverse radius. Both parameters then lie in one normalized source ball. The partial tube is a small $C^1$ perturbation of a locally injective resolved chart there, and hence is injective on that ball. This proves global injectivity on (1), modulo the finite relations.

The same argument applies to the averaged partial map: its distance from each local exact outer map is of the order on the right of (3), and local field charts convert that target distance to based $H^1$ distance. Thus a locally Lipschitz extraction satisfying (3) for the local recipes also handles their intrinsic mean.

Once injectivity holds, restrictions to smaller horns are literal restrictions of a single map. The balanced overlap with the fine chart is an actual smooth transition map. Its coefficient and phase interpretation must use the common resolved bundle and exact deck normalization; arbitrary finite-sheet averaging would not supply that interpretation.

## Why full harmonic stripping is necessary

Removing only the constant external mass is insufficient on a horn with escaping internal diameter. The remaining external harmonic variation has size

\[
|h_{\mathrm{out}}(x)-h_{\mathrm{out}}(C_A)|
\leq C|x-C_A|/r^2.
\]

On a ball of radius $D$, its $L^2$ size can be of order

\[
\frac{D^{5/2}}{r^2}.
\tag{5}
\]

For $D=\delta r$, this is $\delta^{5/2}r^{1/2}$, which grows. Thus the fixed-core inverse argument cannot be made uniform by subtracting the mass and treating the remaining harmonic field as a small Sobolev perturbation.

The extraction must remove the entire external abelian harmonic pair, including its connection, before applying the lower gauge-slice recovery. Its constant part must be matched to the lower mass normalization, and its framing constants must be retained.

There is a useful linear annular calculation. For a scalar harmonic function on a buffered annulus of radius $r$, its spherical-harmonic expansion splits into regular terms $a_l s^l$ and decaying terms $b_l s^{-l-1}$. On a fixed-ratio annulus, the two radial families have a uniformly separated angle after normalization; high $l$ terms concentrate at opposite ends, while the finitely many low modes have an invertible fixed Gram matrix. Therefore the interior/exterior harmonic projections are uniformly bounded in the scaled Sobolev norms. After rescaling, the buffered $H^1$ estimates have constants independent of $r$.

This supplies a scalar part of the proposed stripping operator. It does not by itself prove (3) for the monopole connection and its based framing.

## The exact remaining condition

The repair still needs a single gauge-natural construction, on the union of horn images, with all of the following properties:

* It identifies the exterior eigenline and removes its nonabelian error in a way locally Lipschitz in physical $H^1$.
* It splits the full abelian harmonic pair into the inner and outer components using buffered coarse annuli, with the exact individual charges.
* It matches the constant mass terms before taking a global Sobolev norm and retains the inner framing phase through a based gauge identification.
* Applied to an exact generated monopole, it recovers its lower **exact** input with the uniform bound (3), including the parameter dependence needed to handle the averaged map.

The resolved forward construction starts with a known lower monopole and proves that two outer recipes for that same input are close. In (3) the lower input is unknown and must be recovered from the output. Equality of two outputs does not make their lower inputs identical in advance. Applying the forward cancellation before this inverse step would be circular.

The current uniform lower recovery theorem starts after a based global $H^1$ bound has been supplied. It can finish (4), but it cannot replace (3). Likewise, local diffeomorphism and bounded multiplicity alone allow a nontrivial covering and do not provide the horn atlas.

The strongest conclusion here is therefore the grouping theorem and the explicit injectivity criterion. The direct gcd-three proof should retain a horn-realization hypothesis until the uniform framed harmonic stripping estimate is constructed, or until a separate proper covering and one-sheet argument is completed on the horn. This gap does not alter the finite-sheet IMS estimate already used for actual energy decay.
