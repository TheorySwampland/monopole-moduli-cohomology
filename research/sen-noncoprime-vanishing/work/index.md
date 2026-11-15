# Relative index route for noncoprime vanishing

Status on 2026-11-15: exploratory reduction. The relative heat identity below isolates a sufficient analytic statement for noncoprime vanishing. The boundary flux has not been computed for the actual monopole metric, and this note does not prove any new vanishing sector. A coprime comparison kernel of dimension one is an explicit additional input; obtaining it from Fritzsch–Kottke–Singer retains their geometric hypothesis.

The next batch computes the [free cluster heat flux](heat-model.md) exactly, including the circle and permutation action. It gives a model value of \(-1\) for every number of identical primitive clusters. Transfer of that value to the actual metric remains the missing statement here. The [relative link calculation](resolvent.md) identifies a possible low energy analytic tool and its remaining applicability conditions.

A third-batch [relative-index route](regulated-index.md) gives a static alternative through nonparabolicity and control of extended zero modes. Its explicit regulator examples show why a zero regulated index and convergence of operators do not by themselves imply vanishing of the unregulated harmonic kernel.

## Scope

Let

\[
M=\widetilde{\mathcal M}_k^0,\qquad n=\dim_{\mathbb R}M=4k-4,
\]

with exactly the complete metric and free deck action specified in [the problem](../input/18-sen-noncoprime-vanishing.md). Write \(U_\zeta=\alpha_\zeta^*\), acting unitarily on complex differential forms, and

\[
P_p=\frac1k\sum_{\zeta\in\mu_k}\zeta^{-p}U_\zeta,
\qquad D=d+d_g^*,\qquad \Delta=D^2,\qquad
\Gamma\big|_{\Lambda^j}=(-1)^j.
\]

Completeness supplies the usual self-adjoint Hodge–de Rham operator. Each \(P_p\) is an orthogonal projection commuting with \(D\), \(\Delta\), and \(\Gamma\). The desired space is denoted \(\mathcal H_{k,p}=\ker D\cap P_p L^2\Omega^{2k-2}(M)\).

## Positivity of the index

Hitchin's Theorem 2 and its monopole application give vanishing of all \(L^2\) harmonic degrees except \(2k-2\). Theorem 4 further gives primitivity and type \((k-1,k-1)\) for every compatible complex structure. See [Hitchin, arXiv:math/9909002v1](https://arxiv.org/pdf/math/9909002v1), Theorem 2 on printed p. 3, Theorem 4 on p. 5, and the strongly centered monopole application on pp. 13–14.

Since \(2k-2\) is even, a finite-dimensional kernel has

\[
I_{k,p}:=\dim\ker(D^+|_{P_p})-\dim\ker(D^-|_{P_p})
=\dim\mathcal H_{k,p}.
\]

This is a kernel index; it does not assert that \(D^+\) is Fredholm on unweighted \(L^2\). The continuous spectrum can meet zero. Nevertheless, a valid kernel-index value of zero would prove actual absence of states, with no cancellation between even and odd harmonic forms. The signature gives the same count up to the sign \((-1)^{k-1}\), by Hitchin's Hodge-star conclusion.

The relative construction below does not initially assume that \(\mathcal H_{k,p}\) is finite-dimensional.

## Physics input and its limitation

[Dorey–Hollowood–Khoze, arXiv:hep-th/0105090v1](https://arxiv.org/pdf/hep-th/0105090v1), §3, pp. 15–16, equations (3.3)–(3.4), predicts

\[
I_{\mathrm{bulk}}^{(p,k)}=1,\qquad
I_{\mathrm{boundary}}^{(p,k)}=
\begin{cases}
0,&\gcd(k,p)=1,\\
-1,&\gcd(k,p)>1.
\end{cases}
\]

Their bulk calculation invokes a duality-derived assumption about a three-dimensional \(\operatorname{Spin}(8)\) fixed point. Their boundary calculation replaces separated clusters by free identical dyons and assumes the lower-charge spectrum inductively. Their convention is electric charge \(q\equiv-p\pmod k\), which preserves the relevant gcd. This is a directly relevant monopole calculation, but its assumptions prevent using it as an unconditional proof.

The free model in equation (2.9), p. 12, uses the center-of-mass-zero permutation representation \(V_d\):

\[
I_{\mathrm{free,bulk}}(d;b,f)
=\frac1{d!}\sum_{\pi\in S_d}
\det\nolimits_{V_d}(1-\pi)^{f/2-b}.
\]

For monopoles \(b=3,f=8\). Only \(d\)-cycles survive; there are \((d-1)!\), each determinant is \(d\), so this expression is \(1\). It predicts a defect \(-1\) for \(d\) identical primitive dyons. The D0 divisor-weight formula is different and does not apply here.

## Localized heat identity

### Cutoff and trace

Choose smooth functions \(\chi_R\in C_c^\infty(M)\) such that

\[
0\leq\chi_R\leq1,\qquad \chi_R\nearrow1,
\qquad \chi_R\circ\alpha_\zeta=\chi_R.
\]

They may be chosen as squares of smooth functions, with \(d\chi_R\) supported in an exhausting annular region. No sharp boundary condition is imposed on \(D\). The heat kernel throughout is the heat kernel on the entire complete manifold.

For \(t>0\), define

\[
F_{R,p}(t)
=\operatorname{Str}\left(
\chi_R^{1/2}P_p e^{-t\Delta}\chi_R^{1/2}
\right).
\tag{1}
\]

This is a localized heat trace. The operator inside the trace is positive before insertion of \(\Gamma\), and is trace class by local heat-kernel regularity and compact support. It is also the integral of the supertrace of the diagonal kernel of \(\chi_RP_pe^{-t\Delta}\). A singly localized operator is not silently assumed to be trace class in subsequent formulas.

Use \(\operatorname{Str}_{\mathrm{loc}}\) for such a diagonal-kernel integral when a factor, or its derivative, has compact support. At positive time, differentiated heat kernels are smooth, so the integrals in the calculation below are defined.

### Derivative

The localized integration-by-parts identity is

\[
2\operatorname{Str}_{\mathrm{loc}}(
\chi_RP_pD^2e^{-t\Delta})
=-\operatorname{Str}_{\mathrm{loc}}(
P_p[D,\chi_R]De^{-t\Delta}).
\tag{2}
\]

To see the sign and factor, expand

\[
D\chi_RP_pDe^{-t\Delta}
=\chi_RP_pD^2e^{-t\Delta}
 +[D,\chi_R]P_pDe^{-t\Delta}.
\]

In the localized supertrace, moving the odd \(D\) past the other odd factor changes the sign. Integration by parts is legitimate because the cutoff and its derivative are compactly supported; equivalently, one derives the local kernel divergence identity and integrates it against \(\chi_R\). The moved expression is \(-\operatorname{Str}_{\mathrm{loc}}(\chi_RP_pD^2e^{-t\Delta})\), since \(D\) commutes with the heat operator and with \(P_p\). This yields (2), without imposing a global trace-class condition on the unlocalized heat operator.

Differentiating (1) now gives

\[
F'_{R,p}(t)
=\frac12\operatorname{Str}_{\mathrm{loc}}
\left(P_p[D,\chi_R]De^{-t\Delta}\right),
\qquad [D,\chi_R]=c(d\chi_R),
\tag{3}
\]

where \(c(\eta)=\eta\wedge-\iota_{\eta^\sharp}\) is de Rham Clifford multiplication.

### Short-time cancellation

Fix a second character \(p_*\). The identity-deck term in \(P_p\) has coefficient \(1/k\), independent of \(p\). Its short-time local supertrace tends to \(k^{-1}\int_M\chi_R e(TM,g)\).

Every nonidentity deck transformation acts freely. At fixed \(R\), compactness therefore gives a positive lower bound for its displacement on \(\operatorname{supp}\chi_R\). Its equivariant heat contribution is off diagonal and tends to zero as \(t\downarrow0\), by the local off-diagonal heat expansion. Thus

\[
\lim_{t\downarrow0}
\bigl(F_{R,p}(t)-F_{R,p_*}(t)\bigr)=0.
\tag{4}
\]

This argument is performed at fixed \(R\). It neither requires a uniform displacement bound at infinity nor asserts that short-time and exhaustion limits commute. It also does not require convergence or evaluation of \(\int_M e(TM,g)\): the local identity contribution cancels before exhaustion.

### Long-time limit

Let \(\Pi=\mathbf 1_{\{0\}}(\Delta)\) be the orthogonal harmonic projection. For fixed \(R\), separately in each parity, the positive operators

\[
\chi_R^{1/2}P_pe^{-t\Delta}\chi_R^{1/2}
\]

decrease in quadratic-form order as \(t\) increases and are dominated in trace by any fixed positive-time value. The spectral theorem and monotone trace convergence give

\[
\lim_{t\to\infty}F_{R,p}(t)
=\operatorname{Str}\left(
\chi_R^{1/2}P_p\Pi\chi_R^{1/2}
\right).
\tag{5}
\]

Hitchin's off-middle-degree vanishing makes this supertrace an ordinary nonnegative trace, denoted \(A_{R,p}\). Each \(A_{R,p}\) is finite. As \(R\to\infty\), monotone convergence gives

\[
A_{R,p}\nearrow\dim\mathcal H_{k,p}\in[0,+\infty].
\tag{6}
\]

This reasoning does not require a spectral gap or global heat trace.

### Relative flux

Integrating (3) between \(\epsilon>0\) and \(T<\infty\), subtracting the reference character, and then using (4)–(5) gives

\[
\begin{split}
A_{R,p}-A_{R,p_*}=\mathcal B_R(p,p_*),\\
\mathcal B_R(p,p_*)
:={}&\frac12\lim_{T\to\infty}\lim_{\epsilon\downarrow0}
\int_\epsilon^T
\operatorname{Str}_{\mathrm{loc}}\left(
(P_p-P_{p_*})[D,\chi_R]De^{-t\Delta}
\right)\,dt.
\end{split}
\tag{7}
\]

The improper integral is defined through these endpoint limits. Absolute integrability is not claimed. Both limits are at fixed \(R\); only afterward is \(R\to\infty\) taken. The identity itself supplies existence of the improper integral at fixed \(R\).

## Sufficient boundary statement

Fix \(p_*\) coprime to \(k\) and assume explicitly that

\[
\dim\mathcal H_{k,p_*}=1.
\tag{8}
\]

For a noncoprime \(p\), the missing boundary statement is

\[
\lim_{R\to\infty}\mathcal B_R(p,p_*)=-1.
\tag{9}
\]

Equations (6)–(9) would imply

\[
\dim\mathcal H_{k,p}-1=-1,
\qquad \mathcal H_{k,p}=0.
\]

In particular, a finite limit in (9), together with (8), proves finiteness of the target kernel as part of the argument. The reduction avoids both the bulk curvature-integral evaluation and the physical duality input. It does not independently supply (8). Taking (8) from [Fritzsch–Kottke–Singer](../input/arxiv-1811.00601v2/source/mcasc.tex), Conjecture 1.1(S.1), Theorem 1.2 and §6, keeps the geometric condition discussed in their introduction and in the problem statement.

## Cluster interpretation

Let \(d=\gcd(k,p)>1\), choose electric charge \(q\equiv-p\pmod k\), and take \(d=\gcd(k,q)\). The proposed threshold channel consists of \(d\) identical primitive dyons of charges

\[
(k_0,q_0)=(k/d,q/d),\qquad\gcd(k_0,q_0)=1.
\]

Under an inductive description of the lower-charge bound spectrum, the free permutation calculation predicts the noncoprime defect \(-1\), whereas a coprime reference has no proper primitive equal-slope threshold decomposition. Establishing this prediction for (7) is the unresolved step.

For \(k=4,p=2\), choose \(q=-2\). The predicted channel is two identical charge-\(2\), electric-charge-\(-1\) dyons, using the odd-character charge-\(2\) harmonic form internally. For \(k=4,p=0\), choose \(q=0\); the predicted channel is four charge-\(1\), electric-charge-\(0\) monopoles. Other apparent decompositions cannot simply be deleted from the actual heat kernel: their absence from the final defect requires the lower-charge kernel description and the corresponding analytic estimates.

Equal slopes imply

\[
k_iq_j-k_jq_i=0.
\]

This elementary cancellation suggests that the leading electromagnetic pairing of the constituents does not obstruct a free relative scattering description. It does not establish triviality of the effective differential-form channel bundle, its Berry connection, or its permutation action.

## Analytic gap

The sought theorem must identify the integrated annular heat flux in (7) with the free primitive-cluster flux. It needs more than fixed-time metric asymptotics:

* Control must remain uniform for heat times comparable to the square of cluster separation and for the larger-time tail.
* Internal harmonic projections and internal continuous spectra must be separated without assuming a spectral gap that the lower-charge geometry does not supply.
* Relative phase directions, the character projection, permutation symmetry, and the effective channel connection must be included.
* Estimates must cover nested clusters and overlap regions, so one channel is neither lost nor counted twice.
* Long-range metric interactions must be shown not to change the integrated relative defect. Pointwise smallness as separation tends to infinity is insufficient by itself.

For a first development, the \(2+2\) channel at \(k=4,p=2\) provides explicit internal harmonic factors and a three-dimensional relative translational problem. The useful general target is an inductive heat-flux theorem organized by primitive equal-slope cluster channels. This route complements the weighted cohomology comparison route; it has not yet bypassed the geometric analysis needed there.

## Resume point

The next concrete calculation is a model for the projected de Rham heat operator in the \(2+2\) end, including the action exchanging the two charge-\(2\) internal harmonic forms. Establish the scaled boundary flux and then locate the precise norm in which the true operator can be compared uniformly for \(t\sim R^2\). If this comparison cannot survive further cluster degeneration, formulate its failure as a specific corner term rather than assuming it vanishes.

No numerical computation or independent proof verification was performed for this route. The source status, exact kernel reduction, free-model value, and unproved transfer to the monopole metric are separated above so subsequent work can resume at the analytic gap.
