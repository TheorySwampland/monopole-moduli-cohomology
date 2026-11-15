# Hardy estimates through hierarchical cluster channels

The lower-channel estimate needed in [channel-decay.md](channel-decay.md) follows in the exact spherical channel from an all-degree Dirac energy identity. It is the genuine inequality

\[
\|r^{-1}u\|_2\leq C\|(d+\delta)u\|_2,
\]

not an inference from the differently weighted estimate with $r$ on the derivative. More strongly, the exact channel has a uniform strip of weighted estimates. That strip removes weighted extended zero modes by a finite bootstrap, so a lower space with zero $L^2$ kernel can satisfy a global Hardy estimate even though its essential spectrum reaches zero.

An energy-adapted angular partition then absorbs the IMS error against the lower Hardy potential. This gives a finite induction scheme using physical cluster charts. The remaining application requires uniform operator-form comparisons on their hierarchical overlaps. It does not require a globally smooth QFB compactification as a formal input, but that chart comparison has not been proved here.

The entry was read in full. The related finite cover and clearance mechanism is [bounded-descent.md](bounded-descent.md). No bounded spectral inverse is assumed on a lower noncoprime factor.

The subsequent [weak operator comparison](operator-comparison.md) supplies a structured alternative to the small first-derivative metric estimate used below. Weighted reference Hodge projections transfer the strip under a pointwise-small metric error on resolved products, with GM curvature controlled by simultaneous pair estimates. Its actual-chart application retains the overlap and coverage hypotheses stated there.

## Exact all-degree cone estimate

Let $N\geq3$, let $\Gamma$ be a finite orthogonal group acting on $\mathbb R^N$, and let $E$ be a finite-dimensional unitary representation. Work with equivariant differential forms upstairs; this fixes the finite-quotient extension at angular singularities. The coefficients are flat. Let $D_0=d+\delta$ for the Euclidean metric.

For compactly supported forms away from the origin,

\[
\|D_0u\|_2^2=\|\nabla u\|_2^2.
\]

Apply the scalar Hardy inequality to each Cartesian form coefficient and sum. Averaging or restricting to the equivariant subspace preserves it, giving

\[
\boxed{\quad
\|D_0u\|_2^2\geq\frac{(N-2)^2}{4}\|r^{-1}u\|_2^2.
\quad}
\tag{1}
\]

This estimate holds in every total form degree. No closedness, coclosedness, or preservation of angular constraints by a cutoff is needed.

## A uniform weighted strip

The polar Dirac decomposition gives a useful stronger statement. Set $t=\log r$ and use the unitary normalization $U=r^{N/2}u$ in a Cartesian Clifford frame. Then

\[
D_0u=r^{-N/2-1}c(dr)(\partial_t+B)U,
\tag{2}
\]

where $B$ is a self-adjoint elliptic angular operator. Its relevant spectral bounds are

\[
\operatorname{spec}B
\subset(-\infty,-N/2]\ \cup\ [N/2-1,\infty).
\tag{3}
\]

Here is a direct way to check the gap needed in (3). An angular eigenvector gives a homogeneous $D_0$-solution. Since $D_0^2=-\Delta$ coefficientwise, its homogeneity is either $\gamma=l$ or $\gamma=2-N-l$, where $l\geq0$ is a spherical harmonic degree. The growing branch gives the normalized exponent $b=-\gamma-N/2\leq-N/2$. On the decaying branch, $l=0$ would give $u=r^{2-N}v$ for a constant Clifford vector $v$, but

\[
D_0(r^{2-N}v)=(2-N)r^{1-N}c(dr)v
\]

is nonzero unless $v=0$. Hence $l\geq1$ on the decaying Dirac branch, giving $b\geq N/2-1$. The complete angular spectral decomposition supplies (3). A finite quotient can remove eigenvectors but cannot introduce a new exponent.

For $0\leq a\leq1$, put $V=e^{(a-1)t}U$. Compact support in $t$ and self-adjointness of $B$ give

\[
\begin{aligned}
\|r^aD_0u\|_2^2
&=\|(\partial_t+B+1-a)V\|_{L^2(dt)}^2\\
&=\|\partial_tV\|^2+\|(B+1-a)V\|^2.
\end{aligned}
\]

Equation (3) therefore gives

\[
\boxed{\quad
\|r^aD_0u\|_2
\geq \kappa_N(a)\|r^{a-1}u\|_2,\qquad
\kappa_N(a)=\min\left(\frac N2-1+a,\frac N2-a\right)
\geq\frac{N-2}{2}.
\quad}
\tag{4}
\]

In particular, $a=0$ is (1), and $a=1$ is the scale estimate. They are separate consequences of the angular gap. Commuting $r^{-1}$ through the $a=1$ estimate is not the proof of $a=0$.

For the primitive-cluster position cone, $N=3(d-1)$, so the entire strip has a lower constant at least $1/2$. The finite phase representation changes the equivariant subspace, not this lower bound.

## Perturbations and the massive complement

A sufficient regular-channel comparison is

\[
\|r^a(D-D_0)u\|
\leq\varepsilon\bigl(\|r^aD_0u\|+\|r^{a-1}u\|\bigr),
\qquad 0\leq a\leq1,
\tag{5}
\]

after identifying the metric Hilbert spaces, with a common small $\varepsilon$. Equations (4)–(5) imply the same weighted strip for $D$ with a smaller positive constant. A leading angular connection must be included in $D_0$; an order-$r^{-1}$ term cannot simply be discarded after rescaling.

On a regular primitive channel, the internal kernel component uses (4). The complementary internal component has the fixed gap supplied by a bounded coprime exterior contraction and compact-core elliptic theory, as described in the channel-decay note. That gap is stronger than a Hardy estimate. The exponentially accurate truncated projection allows the two components to be joined, provided their off-diagonal graph estimates and the geometric comparison are uniform on the channel. The present argument does not substitute a gap for a lower noncoprime factor whose threshold continuum reaches zero.

Uniform equivalence of metric tensors alone should not be confused with (5). The adjoint $\delta$ also depends on the metric identification and its derivatives. A direct comparison of the quadratic forms would suffice in place of (5), but one of these quantitative operator statements is needed.

## Compact core and the extended kernel

Let $s\geq1$ be a smooth proper radius on a complete lower factor, with bounded gradient, and suppose an exterior Hardy estimate has been obtained. An inner cutoff gives a global estimate with compact remainder:

\[
\|s^{-1}u\|
\leq C\bigl(\|Du\|+\|u\|_{L^2(K)}\bigr)
\tag{6}
\]

for a fixed compact set $K$. Define

\[
\mathcal E=
\{u\in H^1_{\mathrm{loc}}:Du=0,\ s^{-1}u\in L^2\}.
\tag{7}
\]

The compact remainder can be removed exactly when $\mathcal E=0$. To see the nontrivial direction, assume the global Hardy inequality fails and choose

\[
\|s^{-1}u_j\|=1,\qquad \|Du_j\|\longrightarrow0.
\]

Local elliptic estimates and the local lower bound on $s^{-1}$ give uniformly bounded local $H^1$ norms. Rellich supplies a locally strongly convergent subsequence. Its limit solves $Du=0$ and lies in the weighted space in (7); equation (6) makes the limit nonzero. Conversely, a nonzero element of (7), cut off at radius $R$, violates global Hardy because its commutator error is bounded by the weighted norm on the escaping annulus.

Thus zero ordinary $L^2$ kernel is not sufficient by itself. The needed extra assertion is

\[
\mathcal E\subset L^2\ker D.
\tag{8}
\]

The whole strip (4), propagated to the actual exterior, proves precisely (8).

## Finite bootstrap across the strip

Suppose the actual lower factor satisfies, outside a compact set,

\[
\|s^{a-1}v\|\leq C_*\|s^aDv\|,
\qquad 0\leq a\leq1,
\tag{9}
\]

with a uniform constant. Let $u\in\mathcal E$. Choose a fixed inner cutoff $\chi$ and a bounded truncated multiplier

\[
w_T=\min(s^\eta,T^\eta),
\]

smoothed with the bound $|dw_T|\leq C\eta s^{-1}w_T$. Apply (9) at the current exponent $a$ to $\chi w_Tu$. Since $Du=0$,

\[
\|s^{a-1}\chi w_Tu\|
\leq C_*C\eta\|s^{a-1}\chi w_Tu\|
+C_{\mathrm{inner}}.
\]

At fixed $T$, a far cutoff can be removed using the already known norm $\|s^{a-1}u\|$. Choose $\eta$ so that $C_*C\eta<1/2$, absorb the first term, and let $T\to\infty$. This improves $s^{a-1}u\in L^2$ to $s^{a+\eta-1}u\in L^2$.

Beginning at $a=0$, finitely many steps reach $a=1$. Thus $u\in L^2$, proving (8). Combining this with (6), zero lower $L^2$ kernel gives

\[
\boxed{\quad
\|s^{-1}u\|\leq C_{\mathrm{low}}\|D_{\mathrm{low}}u\|.
\quad}
\tag{10}
\]

This reasoning handles a zero-energy continuum. It excludes weighted extended zero modes rather than postulating a positive spectral gap. The argument is uniform in a compact parameter family when the exterior strip, local elliptic constants, and absence of kernel are uniform. A degenerating parameter family must be treated as another channel, not included by an unsupported compactness assertion.

## Why a simple logarithmic partition needs care

Let $R$ be an outer scale, let $s\leq\delta R$ be a merged-cluster internal radius, and put $z=R/s$. A coarse product channel satisfying (10) has energy potential of order $z^2$ after multiplication by $R$. A regular primitive channel has a fixed positive scale potential.

A cutoff varying linearly across a long interval of $\log(s/R)$ has derivative of order $1/(Ls)$. It is tempting to absorb its IMS cost using the coarse potential. Near the point where the coarse cutoff itself tends to zero, however, the localized coarse lower bound contains its square while the derivative need not. Merely making $L$ large does not justify this pointwise comparison.

An adapted two-channel partition avoids the issue. Let

\[
\chi_{\mathrm f}=\cos\theta,\qquad
\chi_{\mathrm c}=\sin\theta,\qquad
x=\log(\delta R/s)\geq0.
\]

Assume the fine-channel constant is $\kappa>0$ and the coarse Hardy constant in energy form is $\eta_0^2$. The desired cutoff condition is

\[
R^2(|d\chi_{\mathrm f}|^2+|d\chi_{\mathrm c}|^2)
\leq\rho\left(
\kappa^2\chi_{\mathrm f}^2+
\eta_0^2z^2\chi_{\mathrm c}^2\right),
\qquad 0<\rho<1.
\tag{11}
\]

Because $|R\,dx|\leq C z$, it suffices to choose $\theta$ with

\[
|\theta'|\leq c_0\left(
\kappa\delta e^{-x}\cos\theta+
\eta_0\sin\theta\right).
\tag{12}
\]

Choose $c_0$ small compared with $\sqrt\rho/C$. Squaring (12) proves (11), up to a fixed factor absorbed in $c_0$.

Such a smooth finite transition exists. Start at $\theta=0$ with a forcing factor flat at $x=0$ multiplying the first term in (12). This creates a positive seed. The second term then grows that seed to $\pi/4$ in finite logarithmic distance. Once $\theta\geq\pi/4$, a smooth final interpolation to $\pi/2$, spread over a sufficiently long fixed interval, satisfies the same bound with a harmless universal change in $c_0$. The transition length is finite and depends only on the channel constants and $\delta$.

This construction reserves a whole physical overlap

\[
\delta e^{-L}R\lesssim s\lesssim\delta R.
\]

For large $R$, its lower endpoint is still outside any fixed inner core. The nested clearance construction of bounded descent can reserve the necessary larger chart domains. No identical phase action on the two smallest overlapping charts is required for this energy partition.

## IMS absorption for the whole strip

For $0\leq a\leq1$, define

\[
Q_a(u)=\|R^a du\|^2+\|R^a\delta u\|^2.
\]

The weighted IMS identity is

\[
Q_a(\chi_{\mathrm f}u)+Q_a(\chi_{\mathrm c}u)
=Q_a(u)+
\int R^{2a}(|d\chi_{\mathrm f}|^2+|d\chi_{\mathrm c}|^2)|u|^2.
\tag{13}
\]

The fine strip and coarse lower Hardy estimate give local lower bounds by

\[
V_a(u)=\int R^{2a-2}
\left(\kappa^2\chi_{\mathrm f}^2+
\eta_0^2z^2\chi_{\mathrm c}^2\right)|u|^2.
\]

Equation (11) bounds the IMS error by $\rho V_a(u)$. Hence

\[
Q_a(u)\geq(1-\rho)V_a(u)
\geq c\|R^{a-1}u\|^2,
\qquad 0\leq a\leq1.
\tag{14}
\]

The cutoff is independent of $a$, so the entire strip propagates at once.

In an exact product, the coarse estimate follows by freezing the outer variables, applying (10) in the lower factor, and using the product Hodge energy decomposition. If a chosen global radius varies mildly in the lower variable, the sufficient condition

\[
|d_{\mathrm{low}}R|\leq C s/R
\]

produces an error at most $C\delta^2$ times the coarse Hardy norm for $s\leq\delta R$. This is absorbed by reducing $\delta$. A uniformly small metric/form comparison error can likewise be absorbed before the IMS step.

Multiple collision regions can be organized by a finite hierarchy of these two-channel refinements. At fixed charge there are finitely many proper merger types. At each stage choose the IMS tolerance smaller than a prescribed fraction of the previous positive constant. Equations (11)–(14) then retain a positive constant after finitely many stages. Intersections require the corresponding enlarged chart and local estimate; the argument does not infer those from the combinatorics of the partitions alone.

## What the induction would establish

For a merger of two or more primitive clusters of charge $q$ and character $r$, the merged lower factor has charges $(qm,rm)$ with $m>1$. Its selected sector is noncoprime. If its vanishing has already been obtained at lower magnetic charge, the compact-core argument above turns its exterior strip into the global Hardy estimate (10). That is exactly the input needed for the next coarse channel.

The inductive analytic structure is therefore:

1. Prove the all-degree strip on regular primitive channels, including the massive complement.
2. Use lower-charge strip estimates and the already established lower vanishing to obtain their global Hardy inequalities.
3. Join the regular and merged channels with the adapted IMS partition.
4. Remove compact-core remainders when needed, using the finite weighted bootstrap.

For the current charge, the $a=1$ endpoint of (14) supplies the exterior scale coercivity used in the channel-decay note. Its cutoff argument then gives a positive weight for every $L^2$ harmonic form.

The unresolved geometric input is now specific: implement the enlarged physical overlap charts with uniform radius gradients and uniform Hodge-form comparison on the region where a coarse internal factor itself escapes. Bounds on fixed compact internal families do not prove that comparison. The finite quotient angular domain and the primitive projection must also be realized by these charts. Those are actual operator/domain requirements; zero lower harmonic kernel, weighted cohomology dimensions, and bounded coordinate velocities do not replace them.

Thus the threshold continuum and the placement of the Hardy weight are no longer unexplained formal obstacles. The note gives a conditional finite energy induction without a global smooth compactification. It does not claim that all of its physical-chart hypotheses have yet been established for the monopole metric.
