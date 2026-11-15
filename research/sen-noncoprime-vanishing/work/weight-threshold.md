# A weight threshold in the supplied KR source

## Finding

There is a concrete incompatibility between the weighted norm defined in the supplied Kottke–Rochon source and the full range of weights asserted in its equation `mms.1`. Degree zero already detects the issue. This note records that calculation and its immediate scope; it does not claim that Sen’s conjecture is false or that all results of the paper fail.

The issue arose while computing the weighted cohomology of the `(2,2)` fiber. It must be resolved before using the source’s small-charge weighted tables at shifted weights crossing `1/2`.

## Definition and volume

The [supplied source](../input/arxiv-2103.16655v3/source/QFBL2.tex), equation `wl2.4` near line 558, defines

\[
\|\omega\|_{x^aL^2(g)}^2
=\int x^{-2a}|\omega|_g^2\,d\operatorname{vol}_g.
\tag{1}
\]

For the four-dimensional charge-two strongly centered space, or its finite quotient, the ALF end has two expanding base directions and one bounded circle direction. With `x=1/r`, the conformally related fibered cusp metric has the form, up to uniform equivalence,

\[
g_{\mathrm{fc}}
=\frac{dx^2}{x^2}+g_B+x^2\eta^2.
\]

Here `dim B=2`. Therefore

\[
d\operatorname{vol}_{g_{\mathrm{fc}}}
\asymp x\frac{dx}{x}\,d\operatorname{vol}_B\,d\theta.
\tag{2}
\]

This exponent also follows by multiplying the ALF volume `r²dr` by the four-dimensional conformal factor `r⁻⁴`.

## The decisive degree-zero calculation

A weakly closed zero-form on a connected manifold is constant. Equations (1) and (2) give

\[
\|1\|_{x^aL^2(g_{\mathrm{fc}})}^2
\asymp\int_0^\delta x^{1-2a}\frac{dx}{x}.
\]

Thus

\[
\operatorname{WH}^0(X_2,g_{\mathrm{fc}},x^a)
=\begin{cases}
\mathbb C,&a<1/2,\\
0,&a\ge1/2.
\end{cases}
\tag{3}
\]

The compact part contributes a finite integral and does not change the threshold. Passing to a finite cover or quotient changes only a constant volume factor. There is no alternative representative of a degree-zero class that can avoid (3).

Equation `mms.1` near source line 1583 asserts the cohomology of `S⁴` or `CP²` at both weights `±ε` throughout `0<ε<1`. Taking the positive weight `ε=3/4` would give nonzero degree-zero cohomology there, whereas (3) gives zero. The displayed range is therefore incompatible with the norm convention and metric asymptotics written in the same source.

Replacing the range `0<ε<1` by a range below `1/2` resolves this particular degree-zero conflict. It does not automatically repair the subsequent calculation, which deliberately shifts weights by `±1/2`.

## The total-phase circle

The same source writes the charge-two centered cover as `X₂×S¹` and uses the QFC metric

\[
g_{\widetilde N_2,\mathrm{fc}}
=g_{X_2,\mathrm{fc}}+x^2d\theta_0^2
\]

in `mms.3`. Consequently

\[
d\operatorname{vol}_{g_{\widetilde N_2,\mathrm{fc}}}
\asymp x^2\frac{dx}{x},
\qquad |d\theta_0|\asymp x^{-1}.
\]

The constant total-phase one-form has squared weighted norm proportional to

\[
\int_0^\delta x^{-2a}\frac{dx}{x},
\tag{4}
\]

which diverges for `a≥0`.

This conclusion is not limited to that representative. A closed one-form with nonzero total-phase period has the same period on every circle over the connected base. Cauchy–Schwarz on a circle of QFC length comparable to `x` bounds its circlewise squared norm below by a positive constant times `x⁻¹`. Integrating over the remaining directions gives the same divergence (4).

Hence the natural map from positive-weight degree-one cohomology to ordinary cohomology has no class with nonzero total-phase period. Since `X₂` is simply connected, this eliminates the entire ordinary degree-one image on the centered cover.

This period argument alone does not exclude a weighted degree-one class that is ordinarily exact. It does show that the phase summand cannot persist as the ordinary circle class at positive weight. In the warped-product formula `mms.4`, the summand supposed to provide it is

\[
\operatorname{WH}^0(X_2,g_{\mathrm{fc}},x^{\epsilon+1/2}),
\]

and (3) says that this summand is zero for every `ε>0`.

## Scope of the correction

The following conclusions are established by the direct calculation.

* The full `0<ε<1` range in `mms.1` cannot hold under the displayed norm convention.
* The positive-weight total-phase contribution used in `mms.4` crosses the degree-zero threshold and cannot be replaced by `H⁰(CP²)`.
* Weighted tables or product-fiber arguments using that replacement require recalculation at the actual shifted weights.

The local radial identities and trace estimates used in [trace-extension.md](trace-extension.md) were derived directly from the metric and norm, and do not rely on that replacement. The odd-character compact-support comparison in [the gcd-two route](gcd-two.md) also does not use this invariant degree-zero table.

The source’s later stated kernel in Lemma 6.6 depends on weighted identifications in this part of the argument. Its precise dimension and its representatives should therefore be treated as a source claim pending a corrected weight calculation. This note does not determine whether that later kernel is absent, smaller, or still present by a different argument.

A subsequent [weight recalculation](weight-recalculation.md) derives the noncritical charge-two table from the compact-circle cone, computes the centered charge-two shifts, and follows their conditional effect on the degree-five `N₃` group. That longer continuation awaits independent review. The direct degree-zero contradiction established here does not depend on it.

A tentative side-face table for `X₂×T²` was also discussed during this batch. Its application to the product-QFC geometry of the `(2,2)` fiber remains separate from the recalculation above; a tensor product of independently conformally rescaled factors is not sufficient.
