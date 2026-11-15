# Decay at a maximal resonant face

Status on 2026-11-15, fourth research batch: the exact normal-operator mechanism permitting compact fibers to be replaced by a restricted, fully elliptic noncompact fiber is identified below. A spectral gap alone is insufficient. A uniform mixed parametrix or the stated weighted Schur-complement estimate remains to be proved before this extension can bridge weighted cohomology and harmonic forms. This note does not assert an extension of KR's published theorem as an established result.

Fifth-batch continuation: [mixed-parametrix.md](mixed-parametrix.md) supplies a proposed terminal-face construction, with rapid inner residuals and the low-energy continuation. It addresses the specific missing construction recorded here. The new argument retains the announced geometry and awaits review; the fourth-batch discussion below records why the additional theorem is needed.

The full [entry](../ENTRY.md) and [status](../STATUS.md) were reread. The question concerns the character \(p\) of charge \(k=dq\), with \(p=dp_0\) and \(\gcd(q,p_0)=1\). The maximal resonant partition is \((q,\ldots,q)\), with \(d\) parts. Its fiber contains primitive charge-\(q\) factors and a relative phase torus, although that face need not be maximal in the full geometric boundary poset.

## Source location

The inspected companion source is [Kottke–Rochon, Quasi-fibered boundary pseudodifferential operators, arXiv:2103.16650v3](https://arxiv.org/html/2103.16650v3), version dated 2024-10-20. Its author source was downloaded to `/tmp/sen-kr-210316650/QFBop.tex`.

Theorem 17.5 uses the weakened maximal-to-submaximal link condition specifically when proving Assumption 9.3, which requires a finite-rank vertical harmonic bundle and additional internal decay. It cites the compact-fiber kernel-expansion result of [KR, arXiv:2009.10108v3](https://arxiv.org/pdf/2009.10108v3). That version calls the result Corollary 2.16, source label `dt.22`; the QFB paper cites the published numbering, Corollary 3.16. Its input is the weighted parametrix of Theorem 2.9, not merely the low-energy resolvent theorem.

Useful source labels in `QFBop.tex` are `su.7` and `su.7b` for Assumption 9.3, `do.46` for Assumption 9.11, `do.26` for the indicial assumption, `do.27d` for Lemma 9.44, and `HdR.4`–`HdR.6` for the link conditions and Theorem 17.5. The direct compact-fiber normal split occurs in §9, Step 1, source equations `do.31`–`do.32d`; the compatibility needed at nonmaximal faces occurs in Step 3.

## Why the stated theorem does not apply directly

For a link of dimension two, the strong condition

\[
\left|a-\frac{\dim F}{2}\right|\le1
\Longrightarrow H^a(F;\mathscr H)=0
\]

removes degrees \(0,1,2\). The weakened condition with strict inequality removes only degree \(1\). On the spherical two-cluster link, the endpoint degrees can remain nonzero. Scaling the angular metric cannot remove their cohomological indicial roots.

The published relaxation is attached to the actual geometric relation “maximal face above submaximal face.” A character projection that contracts finer strata does not change that relation. It may change the analytic normal operators, which is the mechanism investigated here, but the relaxation cannot be invoked by relabeling the face.

Assumption 9.3 also requires more than finite-dimensionality. In geometric fiber norms it asks, schematically,

\[
\ker D_{v,i}\subset
\left(\prod_{H_j>H_i}x_j^{1/2}\right)L^2_{\mathrm{QFB}},
\]

with conormal control. In the general inductive proof, this weighted kernel statement and the suspended inverse with compatible corner expansions are separate inputs. One cannot replace both by a Hilbert-space gap without further argument.

## What a bounded phase homotopy proves

Suppose a smooth end or normal model has a bounded degree-minus-one operator \(K\), preserving the relevant test-form domain, with

\[
dK+Kd=1,\qquad \|K\|\le C.
\]

For a compactly supported smooth form \(u\), integration by parts gives

\[
\begin{split}
\|u\|^2
&=\langle Ku,d^*u\rangle+\langle du,K^*u\rangle\\
&\le\sqrt2C\|u\|\bigl(\|du\|^2+\|d^*u\|^2\bigr)^{1/2}.
\end{split}
\]

Therefore

\[
\|Du\|\ge(\sqrt2C)^{-1}\|u\|,
\qquad D=d+d^*.
\tag{1}
\]

For a self-adjoint complete normal operator, (1) implies invertibility: the range is closed, its orthogonal complement is the kernel, and the kernel is zero. Uniform homotopies on all relevant normal families therefore give uniform normal invertibility.

This distinguishes two uses of the phase argument. A bounded contraction only on cohomology classes does not give (1); the identity must hold on the graph complex with uniform norm bounds. Conversely, such a graph-complex contraction is stronger than an assertion that reduced cohomology vanishes.

If every internal normal model of the primitive character is invertible in the restricted QFB calculus, its Hodge operator \(A\) is fully elliptic there. The QFB Fredholm/parametrix theorem then supplies a finite-dimensional kernel, a generalized inverse in the calculus, and rapid decay of kernel elements at all internal faces. These conclusions are conditional on realizing the finite-character restriction in a compatible equivariant or flat-bundle calculus and proving the uniform normal bounds; the character arithmetic alone does not establish them.

## Product primitive fiber

In the zero-relative-momentum branch of the \((q,\ldots,q)\) fiber, every primitive factor has character \(p_0\). Suppose the restricted charge-\(q\) operator has finite-rank kernel and positive gap \(\gamma_q\) above zero. For the exact product fiber, the square is a sum of nonnegative factor squares and the relative torus Laplacian:

\[
A^2=\sum_{j=1}^d D_{q,p_0,j}^2+\Delta_{T^{d-1}}.
\]

The tensor product of the internal kernels and torus harmonic forms is its kernel. Its complement has gap at least

\[
\gamma^2=\min\{\gamma_q^2,\lambda_1(T^{d-1})\}>0.
\tag{2}
\]

Finite isometric quotients preserve the estimate. Additional nonzero relative momentum branches have a torus mass, but their precise character decomposition and a uniform lower bound must be established for the actual fiber. A product model with fixed phase metric makes (2) immediate; varying geometry requires a uniform family statement.

The resulting harmonic projection has rapid decay in every primitive internal direction if the factor projections do. Its torus component is smooth on a compact torus. This is the correct candidate for the analytic role played by a compact maximal fiber.

## Exact normal inverse

Let \(A\) be a self-adjoint restricted vertical operator, \(P=\Pi_{\ker A}\), and \(Q=1-P\). Assume the normal horizontal Clifford action anticommutes with \(A\) and preserves the decomposition. The Fourier-transformed normal operator is

\[
\widehat N(\xi)=A+i\,c(\xi),\qquad
\widehat N(\xi)^2=A^2+|\xi|^2.
\]

For \(\xi\ne0\), its inverse splits exactly as

\[
\widehat N(\xi)^{-1}
=\underbrace{(A+i\,c(\xi))(A^2+|\xi|^2)^{-1}Q}_{R_Q(\xi)}
+\frac{i\,c(\xi)}{|\xi|^2}P.
\tag{3}
\]

The gap makes \(R_Q(\xi)\) smooth in operator norm near \(\xi=0\), with a Taylor expansion obtained from

\[
(A^2+|\xi|^2)^{-1}Q
=A^{-2}Q\sum_{n\ge0}(-|\xi|^2A^{-2}Q)^n
\qquad(|\xi|<\gamma).
\]

All low-energy singular behavior in (3) is therefore in the finite-rank term. Its inverse Fourier transform is the Euclidean Dirac Green kernel tensored with \(P\), precisely the term used for compact fibers in the source construction.

This proves the normal-operator split without compactness of the fiber. It does not yet prove that the two terms belong to the required global kernel calculus.

## The stronger replacement for compactness

The following hypotheses identify the needed replacement for the compact fiber.

* The restricted vertical \(A\) is a smooth uniformly fully elliptic QFB family, with constant finite kernel rank and a uniform gap on \(Q\).
* \(P\), together with its relevant base derivatives, is a smoothing kernel rapidly vanishing at all internal boundary faces.
* The generalized inverse \(G_v=(A|_Q)^{-1}\) and the suspended family \(R_Q(\xi)\) satisfy parameter-dependent QFB symbol bounds, including uniformity at all internal corners.
* The outer product-type expansion holds with coefficients and derivatives controlled in this internal calculus.
* Normal restriction commutes with outer freezing, suspension, and the required compositions.

These hypotheses yield a concrete compatibility calculation. At any internal face \(F\), rapid decay gives \(N_F(P)=0\). Consequently

\[
N_F(R_Q(\xi))
=\bigl(N_F(A)+i\,c(\xi)\bigr)^{-1}.
\tag{4}
\]

Full ellipticity makes the right side regular jointly at \(\xi=0\) and the internal face. At an intersection of internal faces, successive normal restrictions give the inverse of the corresponding iterated normal operator. If the normal maps commute, the inverse is unique, so the corner models agree.

The finite-rank singular term in (3) has zero normal at every internal face. Thus neither branch creates an extra low-energy corner: the finite-rank branch vanishes there, and the complement has an invertible model. This is the actual operator-level reason that the face can behave as analytically terminal in the restricted problem.

The geometric faces must nevertheless remain in the construction. Their complementary normal errors have to be solved. Calling them “removed” cannot substitute for (4).

## Parametrix step that remains

With (3)–(4), the compact-fiber normal inversion carries over formally. The remaining compact-fiber proof operations have the following replacements:

| Operation | Needed noncompact-fiber input |
| --- | --- |
| Invert the normal operator on the orthogonal complement | The parameter-dependent fully elliptic inverse \(R_Q(\xi)\) |
| Correct off-kernel coefficients using \(A^{-1}\) | The generalized inverse preserves the rapid internal ideal |
| Mellin-invert the kernel block | The same finite-rank indicial family as in the compact-fiber problem |
| Compose corrections and sum residual series | Mixed outer fiber-boundary and internal QFB composition with uniform parameter estimates |
| Conclude compactness and kernel expansion | A smoothing remainder vanishing at every outer and internal normal face |

A remainder decaying only in the outer variable need not be compact in the noncompact vertical variable. This is the point missed by a gap-only replacement. Rapid decay of \(P\) controls the kernel branch but not an arbitrary residual in the \(Q\) branch.

The existing QFB double and triple spaces already encode the internal faces; one possible proof is to carry out the outer correction there and use full ellipticity to remove every remaining internal normal error. The normal compatibility (4) shows no new spectral obstruction to this approach. A completed construction, with its mapping properties and remainder weights, has not been written here. The existing compact-fiber corollary cannot be cited as if it already proves this mixed statement.

## A decay-only alternative

For the immediate harmonic-decay application, a block reduction may be shorter than reproducing the full mixed parametrix. Let \(x\) be the outer defining function. Suppose one has, on appropriate weighted Sobolev spaces and after a controlled identification,

\[
PDP=xD_b+x^2A_{00},\qquad
PDQ=xA_{01},\qquad QDP=xA_{10},
\tag{5}
\]

and an inverse \(G\) for a specified complementary end problem \(QDQ\), with uniform weighted bounds and compatibility with the internal faces. A parametrix with controlled rapidly vanishing remainders would also suffice for an asymptotic argument, but then the equations below hold modulo those errors; an unspecified generalized inverse does not give the displayed exact identity. In the inverse case, eliminating the complement of a homogeneous solution gives

\[
u_Q=-GxA_{10}u_P,
\]

and the exact Schur complement is

\[
0=\left(xD_b+x^2A_{00}-xA_{01}GxA_{10}\right)u_P
=x[D_b+xC]u_P,
\qquad C=A_{00}-x^{-1}A_{01}GxA_{10}.
\tag{6}
\]

The weighted bounds required here include boundedness of \(x^{-1}Gx\) and of the conjugated composition defining \(C\), on the indicated graph/Sobolev scales. One must not commute \(G\) through \(x\) without justification. Under these bounds the finite-rank indicial family in (6) is exactly \(I(D_b,\lambda)\), and the complement gains an outer power. In particular, the noncompact primitive fiber does not itself move the cohomological endpoint roots responsible for the weak-link question.

Here is the elementary bootstrap behind this alternative. If \(u_P\in x^\alpha H_b^s\) and the correction in brackets after \(D_b\) maps the relevant spaces boundedly, the right side of \(D_bu_P=-xCu_P\) lies in \(x^{\alpha+1}H_b^{s-1}\). Mellin inversion on a line \(\operatorname{Re}\lambda=\beta\), with \(\alpha<\beta<\alpha+1\), improves the weight whenever no indicial root lies between the original and new lines. Crossing a root produces its usual residue term. Iteration gives the same finite-rank expansion as in the compact-fiber problem, provided the base is closed or its own corner calculus and domains have already been controlled.

This identifies exactly what must be checked to transfer the compact-fiber weak-link argument: the expansion and its residue coefficients must be controlled in the internal weighted spaces; the same total-degree projection used in KR must eliminate the excluded leading terms. A bare spectral gap does not imply (5), the weighted properties of \(G\), or this residue control.

For an adjacent merge of two primitive clusters, the relative angular link is closed of dimension two, so this decay-only argument is a particularly focused candidate. For an arbitrary resonant face the base has collision corners, and the corresponding compatibility cannot be omitted.

## Consequence for the all-gcd route

The primitive factors provide a plausible analytic base case: their coprime character should make all finer internal normal models coercive, and hence make the restricted vertical problem fully elliptic. Conditional on that realization, formula (3) supplies the same normal inversion as a compact fiber, and (4) explains how it can coexist with the finer geometric faces.

This is stronger evidence than saying that finite-character projection makes the face maximal. It still leaves an explicit theorem to prove: a compact-fiber kernel-decay statement for a uniformly fully elliptic noncompact fiber with rapid kernel projection and compatible mixed remainder estimates. The missing theorem, or its block version (5)–(6), is the bridge required before applying the weakened two-dimensional link condition at a merely maximal resonant face.

The next concrete task is to establish those uniform family and weighted block estimates for the \((q,\ldots,q)\) fiber under the announced FKS geometry, retaining every finer boundary face in the normal construction. If that succeeds, one must then repeat KR's degree-filtered residue argument and its low-energy induction; the normal split alone does not complete the all-charge decay theorem.

No repository input was changed and no commit was made. The compact-fiber proof inspection and mixed-corner analysis were developed with the `alf_scaling` subagent during this batch.
