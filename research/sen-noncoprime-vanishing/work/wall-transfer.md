# Averaged transfer through a pair collision

Research date: 2026-11-15. This note constructs the local wall-to-core reduction for the gcd-three route using volume averages, rather than boundary traces. It treats arbitrary closed forms in the target relative degree four, and also closed relative-degree-three forms defined on a complete collision horn including its core. The construction retains the pair-circle curvature and all outer radial derivatives.

The input geometry is the controlled resolved horn from [cluster-overlap.md](cluster-overlap.md), with the fixed-core actual charts and finite-cover identifications developed in [phase-cover.md](phase-cover.md). These research-derived geometric inputs remain explicit. The output is a local bounded reduction to the low ordinary pair class. Global matching of degree-three primitives on the fine/horn overlaps is a separate Čech assembly; no global gcd-three vanishing theorem is asserted in this note.

## Model and degree

Put \(k=3q\), \(p=3s\), \(\gcd(q,s)=1\), and

\[
J=4q-4,\qquad I=J+(2q-2),\qquad h=I+4.
\]

After contracting nonzero outer phase modes and the compact primitive charge-\(q\) factor, a pair horn has the finite-cover model

\[
X_{2q}\times E_{\mathrm{out}},
\]

restricted to pair radius \(r<2\delta R\). Here \(R\) is the outer separation, \(E_{\mathrm{out}}\) is its circle bundle over the outer position space, and the pair character is \(2s\). The differential is the graded product differential in this model; the outer circle curvature is part of \(d_E\).

On the retained end of \(X_{2q}\), the two primitive charge-\(q\) factors have fixed compact support. Circle averaging and their compact internal contraction reduce that end to a fixed internal generator of degree \(J\), followed by the relative pair metric

\[
dr^2+r^2g_{S^2}+\theta^2,
\qquad d\theta=\kappa\sigma,
\qquad \kappa\ne0.
\tag{1}
\]

The pair exchange acts antipodally on \(S^2\) and sends \(\theta\) to \(-\theta\). Its action on the primitive internal product is even. Thus the remaining pair forms are exchange-even.

The preliminary circle and compact-internal reductions can be applied only beyond a fixed pair radius, with a cutoff. Their error is supported in a fixed compact pair region and is included in the compact remainder treated below. Choose their internal homotopies with zero surviving cohomology moment; a finite-rank adjustment enforces this without changing their chain identity. This makes them compatible with the averaged residue functional used later.

The normal pair relative degree will be written as \(j\), omitting the fixed shift \(J\). The target is \(j=4\). The whole construction uses input on a slightly larger horn and gives output on \(r<\delta R\), with fixed multiplicative buffers at the outer boundary.

## Fixed-volume residue and core functionals

Let \(\eta_J\) be a closed ordinary pair generator in the selected character and let \(a_J\) be its opposite-character dual, chosen to equal compact primitive internal representatives on the retained pair end and zero on the other sufficiently distant ends. Such representatives are obtained by the end restriction argument used in [gcd-three-direct.md](gcd-three-direct.md).

Use the normalized pair forms from that note:

\[
db=c,\qquad b\in L^2,\qquad c\in\Omega_c^{J+4}(X_{2q}),
\qquad \int_{X_{2q}}a_J\wedge c=1.
\tag{2}
\]

For large pair radius, \(b\) is the internal generator times \(\theta\wedge\sigma\). Choose a compact cutoff \(\xi\), equal to one on the support of \(c\), whose derivative on the support of \(a_J\) lies in the fixed retained annulus \(B<r<2B\). On that annulus take \(-\xi'(r)\) to be a normalized nonnegative averaging density. Outside the retained tube, \(a_J\) is zero where the cutoff changes.

For forms depending also on outer variables, define fiber-integral operators

\[
P_c\omega=\int_{X_{2q}}\xi\,a_J\wedge\omega,
\qquad
P_z\omega=-\int_{X_{2q}}d\xi\wedge a_J\wedge\omega.
\tag{3}
\]

Only fixed compact supports are integrated. Therefore these are bounded \(L^2\) operators on each outer fiber, with constants independent of \(R\). They also make sense distributionally on the maximal graph domain. No evaluation at a boundary is used.

Because \(J\) and the pair dimension are even, Stokes gives the exact identities

\[
P_c d=d_E P_c+P_z,
\qquad P_z d=-d_E P_z.
\tag{4}
\]

Thus

\[
p\omega=zP_z\omega+cP_c\omega
\]

is a chain map to the two-term coefficient complex \(Dz=c\), with \(\deg z=J+3\), \(\deg c=J+4\). The tensor-product signs are included in (4).

## An exact bounded residue-block projection

Let \(b_R=\tau(r/(\delta R))b\), with the cutoff and buffers of the direct gcd-three note. Define

\[
i_Rz=b_R,\qquad
i_Rc=db_R=c+e_R,
\tag{5}
\]

where \(e_R\) includes its outer \(dR\) component. This is a chain map for the **full** differential, not merely for the vertical pair differential.

The test supports in (3) are disjoint from the moving cutoff shell. Consequently

\[
p i_R=1.
\tag{6}
\]

Let \(h_c(c)=z\), \(h_c(z)=0\), and set

\[
H_{\mathrm{res}}=i_Rh_cp,
\qquad
Q=1-i_Rp.
\tag{7}
\]

Then

\[
dH_{\mathrm{res}}+H_{\mathrm{res}}d=i_Rp,
\qquad dQ=Qd,
\qquad P_cQ=P_zQ=0.
\tag{8}
\]

All these operators are uniformly bounded in physical \(L^2\). The inclusion has this bound because \(\|b_R\|_2\le C\) and \(\|e_R\|_2\le CR^{-3/2}\). The relations extend to graph domains by the compact-test Stokes identities and closure.

For a closed target form, \(Q\omega=\omega-dH_{\mathrm{res}}\omega\). Thus both its averaged collision residue and its compact pair moment have been removed exactly. A small transgression has not been discarded: it is part of the inclusion (5).

For a closed form of relative degree three on a complete horn, \(P_c\omega=0\) for degree reasons, and (4) already forces \(P_z\omega=0\). This is the core extension condition. It does not hold for an arbitrary closed form defined only on a punctured fine/horn overlap.

## Exchange-even link contraction

Work first with pair-circle-invariant forms on the link. Write them as \(\alpha+\theta\wedge\beta\), with horizontal forms on \(S^2\). The link differential is

\[
D_Y=d_{S^2}+\delta,
\qquad
\delta=\kappa\sigma\wedge\iota_V.
\]

Let \(h_S\) and \(P_S\) be the usual sphere Hodge homotopy and harmonic projection, extended to these forms. The exchange-even harmonic subspace consists only of

\[
1\quad\text{in degree zero},\qquad
\theta\wedge\sigma\quad\text{in degree three}.
\tag{9}
\]

The harmonic modes \(\theta\) and \(\sigma\) are exchange-odd. Their exclusion matters quantitatively: in the unrestricted complex the inverse of \(d\theta=\kappa\sigma\) would have norm of order \(r^2\).

On the even subcomplex, \(\delta P_S=0\) and \(P_S\delta h_S=0\). Since \(\delta\) removes one circle factor, its repeated perturbation terms vanish. Hence

\[
H_Y=h_S-h_S\delta h_S,
\qquad
D_YH_Y+H_YD_Y=1-P_S.
\tag{10}
\]

This is an exact finite curvature correction. The first term has norm \(Cr\), while the second has norm \(C\): its two sphere homotopies contribute \(r^2\) and its curvature contributes \(r^{-2}\). Thus

\[
\|r^{-1}H_Y\|\le C\qquad(r\ge B_0>0).
\tag{11}
\]

Choose the usual side condition \(P_SH_Y=0\). In particular the degree-three residue moment of \(H_Y\) is zero. The coefficients of (10) in unscaled angular forms are independent of \(r\), so the homotopy anticommutes with the radial and outer differentials in the graded sense. The outer circle curvature remains in \(d_E\) and is not omitted.

Nonzero pair-circle modes are removed beforehand by their bounded Cartan Fourier homotopy. Its support error at the fixed inner cutoff is a compact pair error. It contributes no degree-three residue moment because contraction removes the pair-circle covector.

## Two averaged radial homotopies

After (10), the radial measures of the two retained normal modes are

\[
r^2dr\quad\text{for }1,
\qquad
r^{-2}dr\quad\text{for }\theta\wedge\sigma.
\tag{12}
\]

Decompose a form as \(u_{\mathrm{tan}}+dr\wedge u_{\mathrm{rad}}\), with outer differential forms as coefficients.

For the degree-zero link mode, choose a smooth normalized density \(\psi(s)\) in \(\delta/2<s<3\delta/4\), and set

\[
H_0u=\int\psi(s)\left(\int_{sR}^{r}u_{\mathrm{rad}}(t,R)\,dt\right)ds.
\tag{13}
\]

Its projection is the averaged pullback by \(F_s(R,r)=(R,sR)\):

\[
E_0u=\int\psi(s)
\left[u_{\mathrm{tan}}(sR,R)
+s\,dR\wedge u_{\mathrm{rad}}(sR,R)\right]ds.
\tag{14}
\]

The \(s\,dR\) term is indispensable. Averaging over the interval makes (14) an \(L^2\)-bounded volume operator, rather than a trace on one moving hypersurface. The homotopy formula gives

\[
dH_0+H_0d=1-E_0.
\]

In the measure \(r^2dr\),

\[
\|E_0\|\le C,
\qquad \|H_0\|\le CR,
\qquad \|r^{-1}H_0u\|\le C\|u\|.
\tag{15}
\]

For example, integration from an upper anchor satisfies

\[
\left|\int_r^{sR}f(t)dt\right|^2
\le r^{-1}\int_r^{sR}t^2|f(t)|^2dt.
\]

Integration in \(r\) proves the \(CR\) bound. The weighted Hardy inequality for integration from infinity, followed by the bounded correction for the averaged upper anchor, gives the last bound. On every fixed inner collar the same estimate improves to \(\|H_0u\|\le C_B\|u\|\), independently of \(R\).

For the degree-three link mode, use the fixed density \(\psi_B(s)=-\xi'(s)\) on \(B<s<2B\), and define

\[
H_3u=\int\psi_B(s)\left(\int_s^r u_{\mathrm{rad}}(t,R)dt\right)ds,
\]

\[
E_3u=\int\psi_B(s)u_{\mathrm{tan}}(s,R)ds.
\tag{16}
\]

This anchor is fixed in the outer variable. Therefore it contributes no moving-wall \(dR\) term. In the measure \(r^{-2}dr\),

\[
\|E_3\|\le C_B,
\qquad \|H_3\|\le CR,
\qquad \|r^{-1}H_3u\|\le C\|u\|.
\tag{17}
\]

The \(CR\) bound follows directly from Cauchy–Schwarz with reciprocal weight \(t^2\). The weighted Hardy inequality for a lower anchored primitive gives the last bound; averaging the anchor preserves it. A fixed inner-collar bound \(C_B\) also holds.

The choice of averaging density gives a useful side condition:

\[
E_3H_3=0.
\tag{18}
\]

Indeed, its coefficient is a double average of \(\int_s^r f\), which changes sign when \(r\) and \(s\) are interchanged. This is the exact moment condition needed to join the end homotopy to the compact core.

Equations (13)–(18) hold for the full product differential, including radial derivatives of coefficient functions and the outer connection differential. They hold on annular graph domains by averaging the smooth homotopy identities and then by closure.

## Exact wall-to-core reduction in degrees three and four

Start with a closed prepared form \(u\) of relative degree four on a complete horn and put \(u_0=Qu\). For relative degree three, take \(u_0=u\); its two moments vanish as already observed. The preparatory fine-core and Fourier reductions can be included in the primitive and leave only fixed-core errors, so this step applies to arbitrary selected closed input forms, not only forms already equal to the two retained link modes.

Combine (10), (13), and (16) on the pair end. Since \(P_zu_0=0\), the lower projection \(E_3\) vanishes. The resulting identity is

\[
u_0=d\eta_{\mathrm{end}}+\gamma_J\wedge a,
\qquad d_Ea=0,
\tag{19}
\]

where \(\gamma_J\) is the primitive internal representative on that end. The coefficient \(a\) has outer degree four or three, respectively. The estimates give

\[
\|R^{-1}\eta_{\mathrm{end}}\|\le C\|u_0\|,
\qquad
\|r^{-1}\eta_{\mathrm{end}}\|\le C\|u_0\|.
\tag{20}
\]

On the fixed collar where the primitive will be cut off, its norm is bounded by \(C_B\|u_0\|\), with no factor \(R\). The upper projection (14) also makes the low extension \(\eta_J\wedge a\) bounded in the full horn norm: its constant radial mode has volume of order \(R^3\), while the outer average has operator norm of order \(R^{-3/2}\).

The side conditions in (10) and (18) ensure

\[
P_z\eta_{\mathrm{end}}=0.
\tag{21}
\]

Choose a fixed cutoff \(\chi_B\), zero on the core and one before the test annulus \(B<r<2B\). In particular it equals one on the support of \(d\xi\). Put

\[
w=u_0-d(\chi_B\eta_{\mathrm{end}})-\eta_J\wedge a.
\tag{22}
\]

This is closed and has fixed compact support in the pair variable. Choose the cutoff radii so that \(\xi=1\) on that support. Its norm is bounded by \(C_B\|u\|\), using the fixed-collar estimate rather than the global \(CR\) bound.

In relative degree four its sole possible compact-support cohomology coefficient is

\[
\ell(w)=\int a_J\wedge w=P_cw.
\]

But (4), (21), and the degree of \(\eta_J\) give

\[
P_cw=0-P_z(\chi_B\eta_{\mathrm{end}})-0=0.
\tag{23}
\]

Here \(P_c(\chi_B\eta_{\mathrm{end}})=0\) for degree reasons and \(\chi_B=1\) on the residue test support. In relative degree three there is no compact-support class in the first place.

Fixed-support relative Hodge contraction, enlarged over finitely many compact primitives as in the gcd-two argument, therefore gives a compactly supported \(\eta_{\mathrm{core}}\) with

\[
d\eta_{\mathrm{core}}=w,
\qquad \|\eta_{\mathrm{core}}\|\le C_B\|w\|.
\tag{24}
\]

Its compact-support projection can be chosen to use the exact moment \(\ell\). A finite-rank adjustment of a relative Hodge homotopy makes its chain projection equal to \(c\ell\); (23) then removes that term. The construction commutes with outer differentials in the finite-cover product description.

Combining the primitives gives the exact local reduction

\[
\boxed{\quad u=d\eta_{\mathrm{wall}}+\eta_J\wedge a,
\qquad d_Ea=0,
\qquad \|R^{-1}\eta_{\mathrm{wall}}\|\le C\|u\|.\quad}
\tag{25}
\]

With a proper pair radius set to a positive constant on the compact core, the localized \(r^{-1}\) version also holds. This controls products \(d\chi\wedge\eta_{\mathrm{wall}}\) for cutoffs with \(|d\chi|\le C/r\), even when the upper averaging anchor is at a much larger radius.

## What survives and what still has to be glued

The retained normal coefficient in (25) is the low ordinary pair line. The normal relative phase direction has disappeared; only the outer phase line remains. Thus on the coefficient exterior powers the collision stalk is \(\Lambda^a\mathbb C\): it has ranks one for \(a=0,1\) and zero for \(a=2\). This is the actual local operator mechanism behind the finite-sphere coefficient extension, rather than a conclusion from stalk dimensions alone.

The local identity is exact on a complete horn containing its core. On a punctured overlap, a closed relative-degree-three form can still have the normal residue \(z\); the Stokes identity forcing its vanishing uses the core test functional. Therefore global assembly must retain the two degree-three data: the normal residue and the low-line outer orientation class. They are linked by the finite Čech/curvature complex in [gcd-three-direct.md](gcd-three-direct.md), including its forced correction \(Db=a-u\).

No boundary trace regularity remains in the residue/core block. The remaining global step is to match the local primitives on the fine region and the three disjoint horns with bounded Čech correction, using the low-line extension in (25) and the explicit residue map. The common-conformal and moving-wall norm bookkeeping is developed in [finite-cover-weighted.md](finite-cover-weighted.md).

All curvature terms in this local construction are accounted for: the pair curvature is in the finite correction (10), the outer curvature is in \(d_E\), and the moving cutoff or retraction contributes its full \(dR\) component in (5) and (14). If one uses a horn parametrization whose internal and outer bundles do not admit the stated finite-cover product form, a compatible connection correction is still required before applying these identities. The controlled resolved product model is therefore a substantive geometric input, not dispensable notation.
