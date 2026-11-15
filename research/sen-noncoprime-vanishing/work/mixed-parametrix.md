# Terminal resonant face parametrix

Status on 2026-11-15, fifth research batch: this note gives a conditional construction, using the existing QFB calculus, for the terminal resonant face needed in the decay induction. It replaces the unresolved mixed-calculus step in [resonant-decay.md](resonant-decay.md) by an inner-flat residual construction. The argument is new work awaiting independent review. Its monopole application retains the full announced FKS geometry and the product-type metric choices specified below.

The full [entry](../ENTRY.md) and [status](../STATUS.md) were reread. No unconditional compactification or metric theorem is asserted here.

## Statement

Let \(M\) be a compact manifold with fibered corners, with a complete product-type QFB metric, and let \(D\) be its twisted Hodge–de Rham operator. Work in a smooth unitary flat bundle, so no nonlocal character projector is being regarded as an ordinary differential operator.

Assume there is one distinguished boundary hypersurface \(H\), or a disjoint finite family of such hypersurfaces, with the following properties.

* Its base \(Y\) is closed of dimension \(b\). Its fibers \(Z\) may have fibered corners.
* The normal operators at every other boundary hypersurface are uniformly fully elliptic and invertible, including their iterated normal families at intersections with \(H\).
* The vertical family \(A\) at \(H\) is self-adjoint, fully elliptic on \(Z\), and has constant finite kernel rank. The product-normal Clifford action anticommutes with \(A\).
* The metric and operator satisfy the product-type-to-order-two hypotheses used in the KR construction. All data depend smoothly on any compact auxiliary parameter space.

Let \(P\) project to \(\ker A\), and let \(I(D_b,\lambda)\) be the finite-rank outer indicial family. After the usual density conjugation, denote the operator by \(D_\phi\), with outer Hilbert density \(dx/x\) and fiber Hilbert space \(L^2(Z)\). If \(\delta\) is not a critical weight and

\[
(\delta-\mu,\delta+\mu)\cap\operatorname{Crit}(D_b)=\varnothing,
\qquad \mu>0,
\]

then there is a right parametrix

\[
(x^{-\delta}D_\phi x^\delta)Q_\delta=1-R_\delta
\tag{1}
\]

with the same outer index bounds as the compact-fiber parametrix:

| Face | \(Q_\delta\), order \(-1\) | \(R_\delta\), order \(-\infty\) |
| --- | --- | --- |
| Outer left face | \(\operatorname{Re}\ge\mu\) | Rapid |
| Outer right face | \(\operatorname{Re}\ge b+\mu\) | \(\operatorname{Re}\ge b+\mu\) |
| Outer fiber-boundary face | \(\operatorname{Re}\ge b\) | Rapid |
| Outer normal/front face | \(\operatorname{Re}\ge0\) | Rapid |
| Every inner face | The small QFB part may have its usual normal term; the added outer corrections are rapid | Rapid |

At an equality in the table, the leading term has no logarithmic multiplicity, as in the compact-fiber construction. The order-\(b\) outer term factors through \(P\) on both sides. Every low-order coefficient at the outer right face has the same right kernel projection property as in the compact-fiber theorem.

It follows that weighted harmonic kernels are finite-dimensional and have outer polyhomogeneous expansions, with coefficients rapidly decaying at every internal face. In particular, if

\[
u\in x^\alpha L^2_b,\qquad D_\phi u=0,
\qquad
(\alpha-\mu,\alpha+\mu)\cap\operatorname{Crit}(D_b)=\varnothing,
\]

the leading outer term has order at least \(x^{\alpha+\mu}\). The same conclusion holds uniformly in the auxiliary parameters.

The proof below establishes the operations and index preservation needed for this statement. It is a terminal-face theorem: it does not pretend that every resonant face of a general cluster space is fully elliptic.

## Source framework

The tools used are [KR, arXiv:2103.16650v3](https://arxiv.org/html/2103.16650v3), Proposition 6.7, Corollary 6.9, Theorem 7.10, the composition theorem of §5, and the compatible normal maps of §6. The outer construction is the one in [KR, arXiv:2009.10108v3](https://arxiv.org/pdf/2009.10108v3), Theorem 2.9 and Corollaries 2.15–2.16, source labels `dt.10`, `dt.19`, `dt.22`. The latter corollary is cited with published numbering 3.16 in the QFB paper.

The important restriction is that only one unresolved outer face remains when the outer construction begins. The obstruction discussed before the proof of QFB Theorem 9.18 concerns competing non-fully-elliptic faces; it does not occur when all further errors have already been placed in an ideal flat at the inner faces.

## Primitive character as a flat bundle

Under the announced FKS construction, the beginning of §6 identifies the compactification of the strongly centered space with the finite universal cover of the reduced compactification. This is a genuine covering of manifolds with corners. Its deck action is free at the boundary as well as in the interior. The character restriction is therefore the ordinary de Rham operator twisted by a smooth flat line on the quotient compactification.

For a primitive charge \(q\) and character \(p_0\) with \(\gcd(q,p_0)=1\), take a proper partition \((q_1,\ldots,q_n)\) and put \(g=\gcd(q_1,\ldots,q_n)<q\). Choose integers \(m_j\) with \(\sum q_jm_j=-g\), and set

\[
v_j=g/q+m_j,
\qquad \sum q_jv_j=0.
\]

The path \(\Phi_t=\exp(2\pi it(v_1,\ldots,v_n))\) in the connected relative-phase torus ends at the deck action \(A_\zeta^g\). In character \(p_0\), its endpoint is the scalar \(e^{2\pi ip_0g/q}\ne1\).

The FKS product-normal metric and bounded factor phase generators give a uniform bound on the path generator \(X=2\pi\sum v_jT_j\) on the entire normal fiber, including its internal degenerations. Cartan's formula therefore supplies

\[
K=(e^{2\pi ip_0g/q}-1)^{-1}
\int_0^1\Phi_t^*\iota_X\,dt,
\qquad dK+Kd=1,
\qquad \|K\|\le C.
\]

For test forms,

\[
\|u\|^2
=\langle Ku,d^*u\rangle+\langle du,K^*u\rangle
\le\sqrt2C\|u\|\|Du\|.
\tag{2}
\]

The same construction applies at every iterated normal, with a common positive coercivity constant because only finitely many partition types occur at fixed charge. Averaging over finite cluster permutation groups preserves the identity and bound. The normal Clifford square then gives

\[
\widehat N(D)(\xi)^2=D_v^2+|\xi|^2,
\qquad
\|\widehat N(D)(\xi)^{-1}\|
\le(c^2+|\xi|^2)^{-1/2}.
\]

Induction on the finite boundary depth, using KR Theorem 9.3 and the fully elliptic suspended inverse theorem, proves full ellipticity of the primitive twisted operator. This step uses the announced global product-normal metric, not only an estimate on a compact set of internal monopoles.

For the whole maximal-resonant fiber \((q,\ldots,q)\) in charge \(k=dq\), character \(p=dp_0\), every internal boundary refines at least one \(q\)-block. The gcd \(g'\) of all refined charges is a proper divisor of \(q\). Thus \(k\nmid pg'\), and the same normal contraction proves full ellipticity of the selected vertical operator, including its relative phase torus. No separate Fourier-zero restriction is required for this full-ellipticity statement.

## Rapid projection and generalized inverse

Let \(A\) be this self-adjoint fully elliptic vertical family. The QFB parametrix has residuals rapidly vanishing at all boundary faces. Applying it to a kernel element shows that the element is smooth and rapidly decaying. Hence its finite-rank orthogonal projection \(P\) has a kernel rapid in both fiber variables at every internal face.

The operator \(A+P\) is invertible and has the same principal and normal symbols as \(A\). By inverse closure in the small QFB calculus,

\[
G_v=(A+P)^{-1}-P\in\Psi^{-1}_{\mathrm{QFB}}(Z),
\qquad AG_v=G_vA=1-P.
\tag{3}
\]

It preserves all fixed polynomially weighted QFB Sobolev spaces, gaining one derivative. It also preserves the rapid ideal. Constant kernel rank and smooth dependence give smooth spectral projections and generalized inverses. To see rapid decay after parameter differentiation, differentiate \(A\psi=0\): the right side \(-(\partial A)\psi\) is rapid, and (3), together with a choice of kernel gauge, makes \(\partial\psi\) rapid. Iteration proves the same statement for every parameter derivative. Compact parameter sets make the relevant constants uniform.

## A genuine suspended inverse

Write \(Q=1-P\). The operator-norm formula

\[
R_Q(\xi)=(A+i c(\xi))(A^2+|\xi|^2)^{-1}Q
\]

is useful, but it is preferable not to infer a joint pseudodifferential symbol class merely by tensoring a fiber projection with the identity in suspension variables. A low-frequency stabilization gives a direct construction inside the existing calculus.

Choose a smooth radial function \(\chi(\xi)\), equal to one near zero and compactly supported, and set

\[
B(\xi)=A+i c(\xi)+i\chi(\xi)P.
\tag{4}
\]

The added term is a very residual suspended QFB family: it is compactly supported in Fourier variables and rapid in both internal variables. On \(Q\), the operator has the vertical gap. On \(P\), it is \(i c(\xi)+i\chi(\xi)\), whose singular values are \((|\xi|^2+\chi(\xi)^2)^{1/2}\). Thus (4) is invertible for every \(\xi\), with a uniform bound \(C\langle\xi\rangle^{-1}\).

At an internal face, \(P\) has zero normal, so the normal of (4) is the invertible suspended normal of \(A\). Its joint principal symbol is also invertible. Proposition 6.7 and Corollary 6.9 apply in their suspended form and give

\[
B^{-1}\in\Psi^{-1}_{\mathrm{QFB,sus}}.
\tag{5}
\]

This proves the required parameter-dependent symbol estimates and compatibility at every inner corner. In particular, for the complementary block and graph Sobolev spaces of \(A\),

\[
\|\partial_\xi^\beta R_Q(\xi)\|_{H_A^s\to H_A^{s+j}}
\le C_{s,\beta,j}\langle\xi\rangle^{j-1-|\beta|},
\qquad j=0,1.
\]

The weighted QFB versions follow from (5), and differentiation of the family inverse gives the corresponding base-parameter estimates.

The inverse of the original normal operator is

\[
\widehat N(D)(\xi)^{-1}
=B(\xi)^{-1}
+\left[
\frac{i c(\xi)}{|\xi|^2}
-(i c(\xi)+i\chi(\xi))^{-1}
\right]P.
\tag{6}
\]

The bracket is supported at low Fourier frequency and has only the Euclidean Dirac singularity at \(\xi=0\). For \(b+1>1\), its inverse Fourier transform is smooth at finite suspension variable and has the usual leading order \(|u|^{-b}\) at suspension infinity. Its internal coefficient is rapid. At every finer face, the correction has zero normal, whereas the first term restricts to the inverse of the corresponding normal operator. Successive restrictions commute and agree by uniqueness.

Thus (6) supplies both the normal inverse and its actual calculus membership, rather than only an \(L^2\) inverse norm.

## The inner-flat ideal

In the existing QFB double space, let \(\mathcal J_\infty\) denote kernels rapidly vanishing at every face recording escape in an internal fiber variable. Outer left, right, fiber-boundary and normal faces may have prescribed polyhomogeneous index sets.

Three properties follow directly from the QFB composition formula and the normal exact sequences.

1. Multiplication by any fixed finite power or logarithm of an internal defining function preserves \(\mathcal J_\infty\).
2. Composition with a small QFB operator, or a fully elliptic inverse of the type (5), preserves this ideal whenever the outer index sets make the composition defined. Every internal pushforward loses only a fixed finite density power, and arbitrary-order vanishing absorbs that loss.
3. A compatible outer normal kernel in \(\mathcal J_\infty\) has a lift with the same property. Taylor extension and Borel summation can be performed in the Fréchet space of internally rapid kernels. Its inner normal data are zero, so there is no corner conflict.

These statements are not a new calculus. They restrict the composition and extension operations already used in KR to an invariant rapid ideal. In particular, the issue of a noncompact residual in an uncontrolled fiber variable is excluded by construction.

The outer physical radial variable can be a total defining function \(v=x\rho\), where \(\rho\) is a product of internal defining functions. Replacing \(v^\lambda(\log v)^j\) by its expression in \(x\) multiplies the coefficients by finite powers and logarithms of \(\rho\). Property 1 shows that this does not change the rapid-ideal argument. It is therefore compatible with the corner-dependent radial normalization of QFB geometry.

## Remove the inner normal error first

Begin with symbolic inversion of \(D\). Before treating the unresolved outer face, prescribe the inverse at every other normal face. These prescribed inverses are compatible on all their intersections because they are inverses of the compatible iterated normal operators.

The proof of Proposition 6.7 now applies with the product of only the inner defining functions. After the first correction, the residual has one extra inner boundary order and one extra pseudodifferential order. Repeated correction gives arbitrarily high inner order and arbitrarily negative differential order. Borel summation yields

\[
D Q_0=1-R_0,
\qquad R_0\in\Psi^{-\infty}\cap\mathcal J_\infty.
\tag{7}
\]

Only the outer normal error remains. This operation does not require an inverse at that outer face; the unrestricted outer normal coefficient is the data to be corrected next. Errors supported in the compact interior are already rapidly residual and are harmless.

This is the step absent from the earlier assumption-only discussion. After (7), every subsequent outer correction can be kept internally rapid, so it never reintroduces a normal error at an inner face.

## Outer correction with unchanged index bounds

At the outer front face, multiply the normal of \(R_0\) by (6). Both terms preserve \(\mathcal J_\infty\). Lift the result in that ideal. The leading added term at the outer fiber-boundary face has order \(b\) and factors through \(P\); the resulting error there begins at order \(b+1\).

Now follow the finite-rank outer Mellin construction. On the kernel block, invert \(I(D_b,\lambda)\) on a line avoiding its discrete critical weights. On the complementary block, correct the coefficient with \(G_v\). The latter preserves the rapid ideal by (3). The same operations apply to successive powers and logarithms at the outer left face. Mellin poles introduce the usual residue logarithms and no additional internal indicial equation.

The resulting intermediate residual \(R_4\) has outer indices

\[
\mathcal R_4(L)=\varnothing,\qquad
\operatorname{Re}\mathcal R_4(R)\ge b+\mu,\qquad
\mathcal R_4(F)\ge1,\qquad
\mathcal R_4(B)\ge b+2,
\tag{8}
\]

and is in \(\mathcal J_\infty\). Here \(F\) is the outer normal face and \(B\) the outer fiber-boundary face. These are the compact-fiber bounds after its left-expansion correction.

The QFB composition formula restricted to this ideal has exactly the compact-fiber outer density loss: the only nonrapid contributions are at the outer faces. Thus powers of \(R_4\) improve the indices at \(F\) and \(B\), while the right-face lower bound remains \(b+\mu\). All inner indices remain infinite. An asymptotic Neumann sum eliminates the expansions at \(F\) and \(B\), giving (1) and the table in the statement.

This explains why corrections at different geometric faces do not compete here. The other faces have already been corrected, and every new term has zero Taylor series there. The general multiple-resonant-face problem is subsequently handled by the original depth induction, not by asserting this simplification for all faces at once.

## Mapping and kernel conclusion

The residual bounds are sufficient for the same adjoint identity as in the compact-fiber proof. With the weight chosen there,

\[
x^\delta u=(xR^*x^{-1})x^\delta u
\]

for a harmonic section. The operator on the right has a polyhomogeneous outer expansion and is rapid in all internal variables. The QFB mapping theorem and the positive outer weight imply compactness on the corresponding weighted \(L^2_b\) space. Its image gains the stated outer weight, and all internal polynomial weights are allowed.

This proves finite-dimensionality, outer polyhomogeneity and the leading-order bound. Repeated differentiation uses the same estimates; the uniform parameter calculus gives the family statement. The conclusion supplies the weighted internal kernel estimate needed in Assumption 9.3 whenever the compact-fiber residue conditions supply it.

The degree-residue argument is unchanged. Each leading coefficient belongs to the finite-rank kernel block and is annihilated by the corresponding indicial family. The horizontal degree and vertical harmonic degree are exactly the ones in KR's formula. If the projection on total degrees that can occur in the \(L^2\) kernel kills a critical indicial coefficient, that coefficient is zero. There is no additional residue from an internal face because the entire coefficient and all complementary corrections are internally rapid.

## The critical two-cluster case

For the primitive-pair end, \(b=2\). Harmonic coefficient degrees zero and two give indicial roots

\[
\lambda=\frac12,\qquad \lambda=-\frac32.
\tag{9}
\]

They must not be declared absent merely because the primitive projection is rapid. At the QFB weight \(\delta=-1/2\), the strip in Assumption 9.14 is centered at \(-1\); its required left width greater than \(1/2\) crosses the second root. Thus the general theorem at that weight cannot supply this base case directly.

There are two correct uses of the construction.

First, for decay of the original \(L^2\) kernel alone, use the general QFB theorem with \(\delta=0\). Its strip is centered at \(-1/2\), and the roots (9) have distance one. After scaling away positive angular eigenvalues, one may choose \(1/2<\mu_L=\mu_R<1\). Corollary 9.28 then gives a positive gain \(\epsilon<\mu_L-1/2\). In the gcd-two sector all other proper faces are nonresonant, so their normal inverses are small-calculus inverses. The primitive normal inverse (6) and rapid \(P\) supply the other hypotheses. This gives the conditional gcd-two decay base case without claiming that the \(\delta=-1/2\) strip holds.

Second, when this two-cluster operator occurs as a lower-charge vertical family in a higher-depth argument, the weighted calculation together with the preceding positive gain gives its zero \(L^2\) kernel. The terminal parametrix proved above works at every noncritical weight, not only the restricted strips of the general QFB theorem. Its expansion shows that the relevant adjacent weighted kernels agree when no root is crossed.

The compact-fiber low-energy assumption asks for an indicial gap around \([-1,0]\) and extra decay of actual kernel elements. Equation (9) allows such a gap with any sufficiently small \(\epsilon<1/2\); when the actual kernel is zero, its extra-decay requirement is vacuous. Hence the weak two-dimensional-link condition is sufficient here, after the positive spectrum has been scaled appropriately.

## Low-energy and suspended continuation

The same inner-flat construction extends the compact-fiber low-energy proof needed for this terminal family. All new low-energy outer corrections have finite-rank kernel coefficients or are obtained from a uniformly invertible complementary family. The primitive complementary family remains gapped jointly in the Fourier and spectral parameters; its stabilizing low-frequency correction is again very residual in the inner variables.

Use the existing \(\mathscr K,\mathrm{QFB}\) double and triple spaces. First remove inner normal errors, uniformly in the spectral parameter, including its zero boundary. Then carry out the compact-fiber low-energy corrections in \(\mathcal J_\infty\). Their outer index sets and composition inequalities are unchanged: every additional inner contribution has infinite order. Inverse Fourier transformation in suspension variables preserves this ideal and gives the compatible suspended inverse required by Assumption 9.11.

For clarity, the quantitative outer margin is the one in the compact-fiber source, `le.46b`:

\[
\nu=\min\{\epsilon,\epsilon_1-1\}>0,
\qquad
\operatorname{ord}_{L_0}G\ge\nu,
\qquad
\operatorname{ord}_{R_0}G\ge b+1+\nu.
\]

The other required bounds are order at least \(-1\) at the zero-energy face, at least \(b\) at the zero-energy fiber-boundary face, and nonnegative order at the normal faces. The zero-energy \(-1\) coefficient is the kernel projection and vanishes in the zero-kernel terminal application. After inverse Fourier transformation in \(s\) suspension variables, the corresponding side orders are at least \(\nu+s\) and \(b+s+1+\nu\). Every added inner index is infinite. Since the terminal kernel is zero, choose any \(\epsilon_1>1+\epsilon\), so \(\nu=\epsilon>0\).

Thus the terminal base case of the KR low-energy induction is supplied with the same outer weights as its compact-fiber counterpart. This statement is limited to the primitive-gapped internal fiber and the verified terminal indicial conditions; it is not an extension to arbitrary noncompact fibers with continuous spectrum at zero.

## Role in the higher-gcd induction

Assume the full conditional weighted induction and the lower-charge harmonic vanishing. In a noncoprime selected character, the only vertical harmonic bundle that can survive is at the maximal resonant primitive-cluster face. All coarser resonant fibers contain a lower-charge noncoprime factor and have zero \(L^2\) kernel. Primitive harmonic projections are rapid by (2)–(3).

Consequently, Assumption 9.3 is checked directly, rather than through the overly strong sufficient link condition in Theorem 17.5. The remaining nontrivial normal inverses at coarser faces are generated by the KR low-energy and suspended induction. The terminal two-primitive stage is supplied above. At three or more primitive groups, the active spherical base has dimension \(3d-4\ge5\), so the cohomological endpoint roots leave the larger strip needed by that induction. The usual wedge essential-self-adjointness and edge inverse conditions must be checked with the actual coefficient systems, as in the existing weighted/decay argument; they are not replaced by a change of geometric poset.

This removes the particular compact-versus-noncompact primitive-fiber obstacle. The original monopole claim still retains the separate global geometric comparison, and the combined conditional induction should be independently reviewed before it is reported as a completed theorem.

## Source and ownership

The explicit phase-normal proof and family rapidity argument were developed with the `alf_scaling` subagent. The stabilization (4), inner-first residual construction (7), and terminal outer-index argument are the present batch's additions. Source inputs are the unchanged FKS author source, the two KR papers linked above, and their stated calculus theorems. No repository input was changed and no commit was made.
