# Low energy condition for the relative two cluster model

Status on 2026-11-15: a model link calculation and a precise source applicability test. The calculation supplies the angular spectral condition in an existing low energy theorem for a compact circle fiber. It does not identify the full monopole channel with that operator or prove vanishing.

## Purpose

The [relative heat route](index.md) needs control at heat times comparable to cluster separation squared and beyond. The [exact free model](heat-model.md) makes the desired flux explicit, but convergence of coefficients on a rescaled annulus does not by itself establish convergence of the heat operator, its domain at the shrinking core, or its integrated long-time tail.

A natural tool is Kottke–Rochon's [*Low energy limit for the resolvent of some fibered boundary operators*, arXiv:2009.10108v3](https://arxiv.org/abs/2009.10108v3). The version inspected is dated 2021-11-22. Its author source, `fb_lowenergy.tex`, was downloaded to a temporary directory and inspected directly. This note uses the theorem as a candidate tool, rather than relying on the paper's abstract.

## Exact source requirement

The paper works with a compact boundary fibration having closed base and fiber, a metric product-type to order two, and a smooth bundle of vertical Dirac kernels. Its main condition is invertibility of the indicial family on the strip \(\operatorname{Re}\lambda\in[-1,0]\). For the Hodge–de Rham operator, the sufficient criterion in the introduction reduces this to specified cohomology vanishing and spectral bounds on the base with coefficients in the vertical harmonic bundle.

Source locators are Definition 1.1 (`phi.7`), the main theorem (`int.9`), its Hodge corollary (`int.12`, equation `int.12b`), and the detailed statements in §7 (`le.46`–`le.48`). The kernel-bundle hypothesis is `dt.4`. The metric-order condition is an actual assumption, not a consequence of the phrase “ALF.”

For base dimension two, the sufficient Hodge criterion is

\[
H^1(Y;\mathscr H)=0,
\qquad
\operatorname{Spec}(\Delta_{Y,\mathscr H}|_{\Omega^1})>\tfrac34,
\tag{1}
\]

where \(\mathscr H\) is the flat bundle of fiberwise harmonic forms. Conditions indexed by nonintegral form degrees in the source have no content. Formula (1) is the specialization used below; it should not be transplanted to a different base dimension.

## Relative circle and exchange

In the equal two-cluster model the ordered relative direction is \(S^2\), and exchange is antipodal. The base of unordered directions is therefore \(Y=\mathbb{RP}^2\). Exchange reverses the relative circle. Its harmonic zero-form is invariant and its harmonic one-form changes sign. Thus the full vertical harmonic bundle in the untwisted model is

\[
\mathscr H=\underline{\mathbb C}\oplus\mathfrak o,
\tag{2}
\]

with \(\mathfrak o\) the sign, equivalently orientation, local system on \(\mathbb{RP}^2\). Tensoring with an exchange-even internal harmonic line leaves (2) unchanged. The explicit phase model for that line is in [the cluster note](cluster.md).

This statement concerns the cohomology of the relative circle bundle. A nonzero Chern class does not change its Gauss–Manin action on \(H^0(S^1)\) and \(H^1(S^1)\). It does affect the total differential through curvature terms, so (2) is not a declaration that the complete circle bundle is a product.

## Link calculation

Pullback to the two-fold cover computes cohomology with either local system as a corresponding antipodal eigenspace on \(S^2\). The only ordinary cohomology of \(S^2\) lies in degrees zero and two, with antipodal eigenvalues \(+1\) and \(-1\), respectively. Hence

\[
H^1(\mathbb{RP}^2;\underline{\mathbb C})
=H^1(\mathbb{RP}^2;\mathfrak o)=0.
\tag{3}
\]

For the unit round sphere, every one-form is an exact or coexact spherical mode. A scalar spherical harmonic of degree \(\ell\ge1\) has eigenvalue \(\ell(\ell+1)\); its differential and Hodge dual have the same eigenvalue. These exhaust the one-form spectrum because there is no harmonic one-form on \(S^2\). Thus every positive one-form eigenvalue is at least two.

Restricting to either antipodal eigenspace can only remove eigenvalues. In fact degree-one spherical harmonics show that the value two remains: their exact one-forms are antipodal-odd, while their coexact one-forms are antipodal-even because antipodal pullback reverses the orientation and anticommutes with the Hodge star on one-forms. Therefore

\[
\inf\operatorname{Spec}(\Delta_{Y,\underline{\mathbb C}}|_{\Omega^1})
=\inf\operatorname{Spec}(\Delta_{Y,\mathfrak o}|_{\Omega^1})=2>\tfrac34.
\tag{4}
\]

Equations (3)–(4) verify (1) for the standard relative link. An overall mass factor in \(dr^2+r^2g_{S^2}\) is removed by rescaling the radial coordinate, so it does not change this link spectrum. Arbitrary changes of the angular metric are a different matter and must preserve the stated spectral inequality if this particular criterion is used.

## What this does and does not supply

For a complete, compact-fiber, product-type-to-order-two circle-boundary model with the data above, the quoted theorem supplies a low energy pseudodifferential description. The angular cohomology and spectral hypothesis are not a new obstruction in that model. The theorem describes a resolvent; a flux evaluation would still have to extract the relevant kernel coefficient and justify the ordered integral in [the index note](index.md).

The actual \((q,q)\) monopole end has additional noncompact internal moduli factors. Applying the compact-fiber theorem to it would require a separate reduction to the internal harmonic line and a uniformly controlled inverse on the complementary internal space. Existence of a single internal harmonic form is insufficient: the complementary spectral estimate, dependence of the projection on the relative coordinate, and behavior when an internal cluster degenerates all matter.

There is a further metric-order issue. In the usual radial variable, a Taub–NUT coefficient \(V=1-c/r\) differs from its product limit at order \(r^{-1}\), whereas the theorem assumes a product-type metric modulo order \(r^{-2}\) in its fiber-boundary cotangent frame. The necessary coordinate or operator normalization has not been established here. Alternatively, an equivariantly uniformly equivalent product-type metric may be used for a reduced \(L^2\)-cohomology argument, if such a global comparison is proved. That change preserves cohomology but does not identify the original and modified heat kernels term by term.

Finally, a good indicial model is not a substitute for checking the actual limiting domain at a shrinking core. The scalar half-line example in [the heat-model note](heat-model.md) makes this failure concrete. The present calculation supports a precise next step: derive the projected monopole operator, including its domain and lower-order channel terms, and compare it with a model satisfying the hypotheses above.
