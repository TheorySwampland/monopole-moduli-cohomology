# Finite collision complex for three and four primitive clusters

The varying QFC cutoff can be implemented in an explicit finite **ordinary-stalk model** for three and four primitive clusters. That model has no cohomology in the target degree. Adding compact-support connecting classes reveals why this is insufficient: a candidate mixed compact class at the four-cluster $(2,2)$ face has shift four, although the all-compact shift at that face is eight. Its exchange-sign component contributes in degree six in the marked-pair model below. Applying only the numerical cutoff removes the adjacent three-cluster branch that cancels it in the untruncated model. Actual inclusion of this mixed class in weighted fiber cohomology requires a separate calculation; a simple product representative fails the norm test given below.

This note constructs the relevant incidence matrices, gives the exact degree-four-to-five curvature differential in the triple-cluster model, and separates chain-compatible truncation from deletion of individual cohomology groups. The constructions concern explicit finite sphere-quotient and torus-Koszul models. Their identification with the actual QFC graph domain remains an analytic question.

The full entry and current status were reread for this batch. The starting calculations are [the angular extension](angular-extension.md), [the configuration representation](configuration.md), and [the critical radial mode](critical.md). No new geometry of the actual monopole metric is assumed here.

## Grading and admissibility

Write

\[
k=qd,\qquad p=rd,\qquad \gcd(q,r)=1,\qquad
I=2(k-d),\qquad h=I+2d-2.
\]

At a partition into $n$ blocks of sizes $m_1,\ldots,m_n$, the ordinary internal class has degree $I$, and the residual phase space is $T\cong\mathbb C^{n-1}$. Its torus degree $a$ gives total fiber degree $I+a$. The strict zero-weight inequality is

\[
a<C_n,\qquad C_n=2d-\frac{3n+1}{2}.
\tag{1}
\]

All degrees below are written relative to $I$. An angular or stratum cohomology degree $b$ and a torus degree $a$ therefore contribute degree $a+b$. The target is $2d-2$.

If **every** nontrivial merged block uses compact-support cohomology, the internal shift is $4(d-n)$. More generally, a subset $J$ of the merged blocks may use compact-support classes while the others use ordinary classes. The resulting shift is

\[
s_J=4\sum_{j\in J}(m_j-1).
\tag{2}
\]

Its residual torus degree $a'$ is admissible by the same numerical rule only if $s_J+a'<C_n$. Formula (2) is required already at $(2,2)$: choosing exactly one compact factor gives shift four; choosing both gives shift eight. The top normal-link calculation in the angular-extension note describes the latter, all-compact term. It does not enumerate the mixed terms.

## A finite chain-compatibility lemma

Suppose a finite cochain complex $(C^\bullet,D)$ has a graded subspace $A^\bullet$ selected by inequalities on its generators. The largest subcomplex of $C^\bullet$ lying in $A^\bullet$ is

\[
K^j=A^j\cap D^{-1}(A^{j+1}).
\tag{3}
\]

Indeed, $D(K^j)\subset A^{j+1}$ and $D^2=0$, so $D(K^j)\subset K^{j+1}$. Every subcomplex contained in $A$ is contained in (3).

For an elementary exact pair $u\xrightarrow{D}v$, there are four cases:

| Selected generator | Largest selected subcomplex | Result |
| --- | --- | --- |
| Both $u,v$ | $u\to v$ | Acyclic |
| Neither | Zero | Acyclic |
| Only $u$ | Zero | The condition $Du=v$ excludes $u$ |
| Only $v$ | $\mathbb Cv$ | A new cohomology class |

This distinction is directly relevant here. A residue whose connecting compact class is excluded cannot simply be retained as a closed generator: it must satisfy a residue-zero condition. Conversely, retaining a derivative while excluding its primitive produces a weighted-to-ordinary kernel. Formula (3) is finite-dimensional algebra; identifying its selected subspaces with a Hilbert graph domain requires estimates and cannot be inferred at a critical nonclosed-range weight.

## The finite ordinary-stalk construction

Let

\[
Y_d=S(\mathbb R^3\otimes V_d)/S_d,\qquad
\mathscr E_a=(\pi_*\mathbb C\otimes\Lambda^aV_d)^{S_d}.
\]

At an $n$-block collision, $\mathscr E_a$ has stalk $\Lambda^aT$. Define $Z_a$ to be the closed union of strata on which (1) holds. In the cases below, define the strict ordinary-stalk model by

\[
F_a=i_{a*}i_a^*\mathscr E_a,\qquad i_a:Z_a\hookrightarrow Y_d,
\qquad
\mathscr K_{\mathrm{ord}}=\bigoplus_aF_a[-a].
\tag{4}
\]

The coefficient vanishes automatically when $a>n-1$. Thus (4) has the prescribed varying ordinary stalks. It is a concrete constructible model, not a claim that those stalks determine the QFC complex. In particular, it omits compact-support, trace, and critical range-defect terms.

The finite incidence complexes below come from the localization triangle for successive closed unions of strata. An arrow raises total cohomological degree by one. Compact-support cohomology of each open stratum is used; ordinary cohomology of an open stratum would give a different diagram.

## Three-cluster incidence

For $d=3$, the angular quotient is $Y_3=S^5/S_3$. Write $U$ for the distinct-point stratum and $D$ for the collision stratum. Then

\[
D=S^2,\qquad \text{normal link}=\mathbb {RP}^2.
\]

The stratum itself is not $\mathbb {RP}^2$: upstairs there are three disjoint collision spheres, and the stabilizer of one of them is already its normalizer. This is a statement about the explicit sphere quotient.

The coefficients on $D$ are trivial rank-one systems for $a=0,1$, and zero for $a=2$. The compact-support groups on $U$ are

| $a$ | Nonzero $H_c^b(U;\Lambda^aV_3)$ |
| --- | --- |
| 0 | $\mathbb C$ at $b=3$ |
| 1 | $\mathbb C$ at $b=1,3$ |
| 2 | $\mathbb C$ at $b=5$ |

These follow from the relative sequence for $S^5$ and its three collision spheres, followed by exact $S_3$ averaging. The incidence complex for $a=0$ is a surviving constant in degree zero and the isomorphism

\[
\mathbb C_{D,\ b=2}\xrightarrow{1}\mathbb C_{U,\ b=3}.
\tag{5}
\]

For $a=1$, there are two exact pairs:

\[
\mathbb C_{D,\ b=0}\xrightarrow{1}\mathbb C_{U,\ b=1},
\qquad
\mathbb C_{D,\ b=2}\xrightarrow{1}\mathbb C_{U,\ b=3}.
\tag{6}
\]

Their total degrees, including $a=1$, are $1\to2$ and $3\to4$. For $a=2$, the only term is the sphere-top class in total degree seven.

The strict cutoff permits only $a=0$ on $U$, while it permits $a=0,1$ on $D$:

\[
C_3=1,\qquad C_2=\frac52.
\]

Accordingly, (4) becomes

\[
F_0=\mathscr E_0,\qquad F_1=i_*\mathbb C_D,\qquad F_2=0.
\]

It has cohomology in relative degrees $0,1,3$, and none in target degree four. The two extra classes in degrees one and three record the loss of the outgoing arrows in (6). This is a calculation of the deliberately defined model (4). The critical $a=1$ radial complex on $U$ has not been added.

## Four-cluster incidence

For $d=4$, use the closed filtration

\[
D=D_{31}\sqcup D_{22}\ \subset\
C=D\cup P_{211}\ \subset\
Y_4=C\cup U_{1111}.
\]

Its strata are

\[
D_{31}=S^2,\qquad D_{22}=\mathbb {RP}^2,
\]

\[
P_{211}=
\bigl(S^5\setminus(S^2\sqcup S^2\sqcup S^2)\bigr)/S_2.
\tag{7}
\]

The last $S_2$ interchanges the two singleton blocks. On $P_{211}$, the residual phase representation is $T=\mathbf1\oplus\varepsilon$. The compact-support dimensions are

| Torus degree $a$ | $H_c^1(P_{211};\Lambda^aT)$ | $H_c^3$ | $H_c^5$ |
| --- | --- | --- | --- |
| 0 | 1 | 2 | 0 |
| 1 | 2 | 3 | 1 |
| 2 | 1 | 1 | 1 |

For $D_{31}$, both $a=0,1$ have trivial coefficients, with one class in base degrees zero and two. For $D_{22}$, degree zero has the trivial coefficient and contributes $H^0=\mathbb C$; degree one has the exchange-sign coefficient and contributes $H^2=\mathbb C$.

The open-stratum groups are

| $a$ | Nonzero $H_c^b(U_{1111};\Lambda^aV_4)$ |
| --- | --- |
| 0 | $\mathbb C$ at $b=4$ |
| 1 | $\mathbb C$ at $b=2,4,6$ |
| 2 | $\mathbb C$ at $b=2,4,6$ |
| 3 | $\mathbb C$ at $b=8$ |

One derivation uses the six labeled pair-diagonal $S^5$ as a closed cover of the collision set upstairs. Every nonempty intersection is a pair sphere or an $S^2$ of type $(3,1)$ or $(2,2)$. The degree-zero Čech nerve is the complex of disconnected graphs on four labels. It has six vertices, fifteen edges and four triangular faces; each triangular boundary contains edges belonging to no other triangle, so its degree-two cohomology is zero. Combining this finite cover with the degree-two and degree-five sphere cohomology gives the displayed groups and the maps below. Equivalently, the same groups follow by successive relative sequences and averaging.

For $a=0$, the two nontrivial pieces of the incidence complex are

\[
\mathbb C^2_{D,\ b=0}\xrightarrow{(-1,\ 1)}
\mathbb C_{P,\ b=1},
\]

\[
\mathbb C_{D,\ b=2}\xrightarrow{\binom10}
\mathbb C^2_{P,\ b=3}\xrightarrow{(0,\ 1)}
\mathbb C_{U,\ b=4}.
\tag{8}
\]

The first map leaves the global constant; the second sequence is exact.

For $a=1$, there are three exact sequences, with normalized bases in the first and last:

\[
\mathbb C_{D,\ b=0}\xrightarrow{\binom10}
\mathbb C^2_{P,\ b=1}\xrightarrow{(0,\ 1)}
\mathbb C_{U,\ b=2},
\tag{9}
\]

\[
\mathbb C^2_{D,\ b=2}
\xrightarrow{\left(\begin{smallmatrix}1&0\\0&1\\2&0\end{smallmatrix}\right)}
\mathbb C^3_{P,\ b=3}
\xrightarrow{(-2,\ 0,\ 1)}
\mathbb C_{U,\ b=4},
\tag{10}
\]

\[
\mathbb C_{P,\ b=5}\xrightarrow{1}
\mathbb C_{U,\ b=6}.
\tag{11}
\]

The matrix in (10) has a direct geometric normalization. In the chart where labels $1,2$ have collided, put

\[
t=(1,1,-1,-1),\qquad s=(0,0,1,-1).
\]

The two triple-collision restrictions of the residual line are $t+2s$ and $t-2s$, while the double-pair restriction is $t$. Thus $(u,v)$ restricts to

\[
\bigl(u(t+2s),u(t-2s),vt\bigr).
\]

In the invariant boundary basis this is precisely the first matrix in (10), and the second matrix is its one-dimensional cokernel map.

For $a=2$, the collision strata in $D$ have zero stalk. The three pieces are isomorphisms

\[
\mathbb C_{P,\ b=1}\to\mathbb C_{U,\ b=2},\qquad
\mathbb C_{P,\ b=3}\to\mathbb C_{U,\ b=4},\qquad
\mathbb C_{P,\ b=5}\to\mathbb C_{U,\ b=6}.
\tag{12}
\]

These finite diagrams reproduce the spherical coefficient cohomology. There is no possible additional higher incidence differential changing these groups: the intervening parity degrees on the target strata vanish. Curvature maps between different $a$ have not been used.

The varying cutoff is

\[
C_4=\frac32,\qquad C_3=3,\qquad C_2=\frac92.
\]

It retains $a=0,1$ on $U$, $a=0,1,2$ on $P$, and $a=0,1$ on $D$. Therefore

\[
F_0=\mathscr E_0,\quad F_1=\mathscr E_1,\quad
F_2=i_*(\mathscr E_2|_C),\quad F_3=0.
\tag{13}
\]

The only ordinary-stratum candidate in relative degree six is the left side of (11), shifted by $a=1$. Its outgoing map is an isomorphism, so it does not survive. The supported $F_2$ classes have relative degrees $3,5,7$, again avoiding six. Hence the finite ordinary-stalk model has target-degree vanishing for $d=4$.

## Compact-support residue grading

At a collision of codimension $c=3t$, with $t=d-n$, the upper normal-link term has sphere degree $3t-1$ and coefficient

\[
\Lambda^{a-t}T.
\]

Its connecting map has the grading

\[
\underbrace{I+a+3t-1}_{\text{link residue}}
\ \longrightarrow\
\underbrace{I+a+3t}_{\text{compact-support class}}
=I+4t+(a-t).
\tag{14}
\]

Thus the connecting arrow has degree one and gives the all-compact shift in (2). For a pair collision, the local exact pair has degrees $I+a+2\to I+a+3$. In particular, the angular two-form times the internal relative phase one-form has degree $I+3$ and maps to the merged-pair compact class in degree $I+4$.

For $d=3$, the source torus degree one is critical at the finest face, while the compact degree-four target is above the two-cluster cutoff $5/2$. At $d=4$, source torus degree one is below the finest cutoff, but the compact target is above the three-cluster cutoff $3$. Retaining that residue while deleting its connecting target would not define a subcomplex. The finite rule (3) instead imposes a residue-zero condition. Whether the actual graph domain imposes exactly this condition is the analytic extension problem.

## A mixed compact-pair complex

There is a useful explicit coefficient object for the mixed terms at $d=4$. Upstairs, take the disjoint union of the six pair-diagonal spheres and its finite map onto the collision set:

\[
\nu:\coprod_{i<j}S^5_{ij}\longrightarrow\widetilde C.
\]

Mark the chosen pair as the factor supplying its degree-four compact class. If $\pi_C:\widetilde C\to C$ is the quotient map, form the coefficient sheaf

\[
\mathscr A=(\pi_{C*}\nu_*\mathbb C)^{S_4}.
\tag{15}
\]

Its overall cohomological shift is four. The coefficient is trivial on the internal transposition of the marked pair: the degree-two angular class and the degree-one relative phase class both change sign, and their product, followed by the connecting map, is even.

The sheaf $\mathscr A$ has rank one on $P_{211}$; rank one on $D_{31}$, where the three pair choices are identified by its $S_3$ point stabilizer; and rank two on $D_{22}$, where either pair can be marked. The rank-two local system on $D_{22}$ is the permutation representation of the block interchange:

\[
\mathscr A|_{D_{22}}=\mathbf1\oplus\varepsilon.
\]

Consequently

\[
H^2(D_{31};\mathscr A)\oplus H^2(D_{22};\mathscr A)
\cong\mathbb C^2.
\tag{16}
\]

The full marked-pair space has the quotient presentation $S^5/S_2$, where the remaining $S_2$ interchanges the singleton labels. Its action on top cohomology is orientation-reversing. Finite averaging therefore gives

\[
H^b(C;\mathscr A)=
\begin{cases}\mathbb C,&b=0,\\0,&b>0.\end{cases}
\]

The localization differential is accordingly an isomorphism

\[
\mathbb C^2_{D,\ b=2}
\xrightarrow{\delta}
\mathbb C^2_{P,\ b=3}.
\tag{17}
\]

In the fixed-pair chart, the two triple-collision boundary spheres carry the same coefficient $u$, and the double-pair sphere carries $v$. Thus $(u,v)\mapsto(u,u,v)$, which is the identity matrix in the invariant basis $(1,1,0),(0,0,1)$. After the shift four, (17) has total degrees six to seven and cancels both candidate middle classes.

The numerical cutoff admits the degree-four marked-pair class at $n=2$ but excludes it at $n=3$:

\[
4<\frac92,\qquad 4>3.
\]

Deleting the $P$ term in (17) therefore destroys the cancellation. In the corresponding supported coefficient model, the two classes in (16) survive in degree six. In particular, the $D_{22}$ sign line is a specific potential target-degree class.

This is a precise failure of a proposed truncation shortcut, not a computation of actual monopole harmonic forms. The sheaf (15) keeps a marked compact pair before taking the internal cohomology of a merged triple. At $D_{31}$ its apparent line must be combined with the internal triple connecting complex, since ordinary charge-three cohomology has no degree-four class. At $D_{22}$ the two separate pair factors make the mixed class especially direct. Which marked-pair generators and connecting maps survive the actual weighted internal complexes is part of the comparison that must be supplied.

There is a concrete warning against identifying (15) with actual fiber cohomology. Let $\tau$ be a compactly supported degree-four form on the first charge-two factor, and consider $\tau\otimes1$ on the second factor and phase circle. The $(2,2)$ fiber has dimension nine. When only the second charge-two factor escapes with radius $R$, its QFB volume is of order $R^2\,dR$, while the common QFC conformal factor is of order $R^{-2}$. The squared norm scales as

\[
R^{2\cdot4}\,R^{-9}\,R^2\,dR=R\,dR,
\]

which is not integrable. A small defining-function weight does not fix this power. Thus QFC cohomology of the product cannot be replaced by a tensor product of the individual QFC cohomologies. This excludes the simple separated representative, not every possible corrected representative of a weighted kernel class. The analytic route is computing that product fiber and its sideface extension directly.

The corresponding angular product model is also more restrictive than (15). Two independent internal pair-separation vectors have sphere $S^5$ with group $S_2\times S_2$ and orientation character $\chi_1\chi_2$. The phase coefficient in degrees zero and one is generated by $\mathbf1$ and $\mathbf1\oplus\chi_1\oplus\chi_2$; none carries $\chi_1\chi_2$. If the product-fiber weighted complex selects the finite-sphere extension of these coefficients, it has no high angular term that could generate degree four. This is a proposed way to remove the marked-pair candidate before the outer collision calculation, not an established identification of the actual weighted complex.

## The exact triple curvature differential

The finite triple-cluster torus model also exhibits the opposite truncation behavior: an allowed derivative can lose its primitive. Put

\[
A=e_{12},\quad B=e_{13},\quad C=e_{23},\qquad
AC=AB+BC,
\]

\[
\theta_3=-\theta_1-\theta_2,\qquad
D\theta_1=A+B,\qquad D\theta_2=-A+C.
\]

The sign component of $H^2(\operatorname{Conf}_3(\mathbb R^3))$ is spanned by $s=A-B+C$. Therefore

\[
\beta=s\,\theta_1\wedge\theta_2
\]

is the unique invariant of bidegree $(\text{base},\text{torus})=(2,2)$. Direct multiplication gives

\[
D\beta=(AB+2BC)\theta_2-(AB-BC)\theta_1=:\alpha\ne0.
\tag{18}
\]

The target invariant space of bidegree $(4,1)$ is one dimensional, so (18) is an isomorphism between those two invariant lines. Its total degrees are four and five. If a weighted domain retains torus degree one but excludes torus degree two, the finite selected subcomplex contains $\alpha$ while losing $\beta$. The resulting degree-five class is ordinarily exact.

This is distinct from the degree-three curvature class $\Theta=\sum_i c_i\theta_i$, for which $D\Theta=0$. Thus the earlier observation that curvature does not kill $\Theta$ does not prevent curvature from creating a weighted-to-ordinary kernel after its primitive is excluded. Equation (18) supplies an explicit candidate mechanism for the degree-five phenomenon in the KR fiber comparison. The actual weighted representative and its radial extension require the estimates being developed in the analytic route.

## Consequence for the next comparison

The finite ordinary incidence complex already gives target cancellation for $d=3,4$, including the maps rather than only the stalk dimensions. It is not enough to identify the actual coefficient complex with that model: mixed compact classes and the excluded-primitive mechanism produce additional terms.

A useful next comparison must therefore retain decorated partitions, recording which internal factors supply ordinary classes and which supply compact classes, together with their residue maps. It must impose the cutoff on a differential-compatible complex, rather than on its cohomology dimensions independently. The mixed-pair cancellation (17) and the degree-four-to-five map (18) are concrete tests. A proposed domain model must explain whether it restores, excludes, or replaces those arrows. No all-charge vanishing conclusion follows until that analytic identification is made.
