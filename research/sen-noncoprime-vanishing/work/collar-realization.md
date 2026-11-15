# Realization of the formal boundary collar

Status on 2026-11-15: this note separates three statements that should not be combined into a generic collar theorem. A strict complete diagram of smooth faces can be thickened to a smooth collar. Compatible iterated boundary fibrations can then be preserved by product collars. Preserving additional physical normal formulas requires those formulas to define compatible good boundary functions and still requires the interior parameter comparison in CL. The abstract construction and the explicit obstruction below do not establish that last physical comparison.

The full [entry](../ENTRY.md) and the CL statement in [global-model.md](global-model.md) were read for this task. The remaining physical calibration is being developed separately in that geometric route. The purpose here is to remove an unnecessary abstract realization assumption while identifying exactly which calibrated data are stronger.

## The strict face datum

Fix a finite set of labels \(A\) and a dimension \(n\). For every nonempty relevant subset \(I\subset A\), let \(H_I\) be a compact manifold with corners of dimension \(n-|I|\), possibly with finitely many components. Require the following conditions.

* For \(I\subset J\), there is a specified embedding \(H_J\hookrightarrow H_I\) onto a closed boundary face of codimension \(|J|-|I|\). All compositions agree exactly.
* The boundary hypersurfaces of \(H_I\) are precisely the nonempty \(H_{I\cup\{j\}}\), with components retained where needed. Distinct labels do not identify two local branches of the same face.
* Intersections are the specified ones: inside \(H_I\), the intersection of the images of \(H_J\) and \(H_K\) is exactly the image of \(H_{J\cup K}\). The restrictions use its prescribed smooth structure.
* The quotient of the disjoint union of the \(H_{\{i\}}\) by these face identifications has no extra identifications. In particular, the local incidence pattern is the boundary of an orthant, with each normal direction retaining its label.

These are the completeness and clean-intersection conditions of a formal face diagram. Pairwise identifications without the incidence conditions are insufficient: three interval endpoints identified as one boundary junction would give a three-pronged local boundary, not the boundary of a surface with corners.

The inward normal rays of the faces are trivialized as labeled positive rays. For embedded boundary hypersurfaces of an individual manifold with corners, such positive normal trivializations exist automatically; prescribing a particular scale for them is additional data.

**Abstract realization theorem.** Under these conditions there is a germ of an \(n\)-dimensional smooth manifold with corners along its ideal boundary, whose boundary hypersurfaces and every intersection are the prescribed \(H_I\), with the prescribed identifications. It can be cut off at a compact smooth inner boundary. If the face maps additionally satisfy the usual iterated-boundary-fibration axioms, the resulting collar has that IBF structure and admits a compatible boundary product structure.

The theorem constructs a collar, not a filling by a compact core. [end-assembly.md](end-assembly.md) explains how a controlled one-sheeted end map permits attachment of the actual core later.

## Relative extension on one face

We first give the extension statement used in the realization. Let \(P\) be a compact manifold with corners with labeled embedded hypersurfaces \(P_a\), and let \(\rho_a\) be fixed defining functions. A boundary product structure consists of normal fields \(V_a\) on neighborhoods \(U_a\) such that

\[
V_a\rho_b=\delta_{ab},\qquad
[V_a,V_b]=0
\quad\text{on the relevant intersections.}
\tag{1}
\]

Suppose product structures have already been given on every proper face of \(P\), consistently under restriction. The field \(V_a\) is prescribed on \(P_b\) only when \(a\ne b\); there it is the normal field of the hypersurface \(P_a\cap P_b\) inside \(P_b\). Assume the prescribed normalizations use the restrictions of the fixed \(\rho_a\). Then these structures extend to a product structure on \(P\), after shrinking the neighborhoods. No prescribed data on the proper faces need be changed.

Here is the construction. Order the labels and suppose that \(V_b\) has already been constructed for the earlier labels. To add \(V_a\), first use its prescribed value on each earlier face \(P_b\). Extend it into the \(V_b\)-collar by pushforward under the flow of \(V_b\). Equivalently, solve

\[
[V_b,V_a]=0
\tag{2}
\]

with that initial value. The previously constructed fields commute, and the initial values agree on every common face. Their flow extensions therefore agree on intersections of the earlier collars.

This extension also retains every remaining prescribed face value. Indeed, an earlier field \(V_b\) is tangent to a remaining face \(P_c\), and its restriction there is the already prescribed field. The prescribed \(V_a|_{P_c}\) commutes with it by the face product structure. Uniqueness of transport in (2) therefore gives the same field on \(P_c\).

The equations \(V_a\rho_b=\delta_{ab}\) are retained by this transport: the earlier fields already preserve all other normal functions, and the identities hold on the initial face. Away from the earlier collars, the equations are a nonempty affine linear system on vector fields. The differentials of the relevant defining functions are independent near a corner, so a smooth right inverse supplies local solutions. Tangency to the other faces is included in these equations. Consistent prescribed restrictions on the remaining faces extend smoothly; in local corner coordinates, the component normal to a face is divisible by that face's defining coordinate, which gives the required extension while retaining tangency.

Use a partition of unity to combine these affine solutions with the transported field, taking the transported field unchanged on a smaller neighborhood of every earlier face. Thus the partition is used only where no commutation condition with an earlier collar remains to be imposed. Shrink the earlier neighborhoods to these smaller ones. This preserves (2), rather than averaging noncommuting fields. The finite induction proves (1).

The same argument is relative to already fixed open product regions when the specified germs agree with the incoming face data: retain a smaller such region, and perform the interpolation outside it. It does not extend arbitrary incompatible collar germs merely because their restrictions to the corner itself agree.

## Construction on the formal diagram

Build the data in increasing order of the dimension of \(H_I\), starting with the deepest nonempty intersections. First choose defining functions consistently. When processing a face \(P=H_I\), the restrictions of the desired function \(\rho_a\), \(a\notin I\), have already been chosen on its proper faces. Their values agree on all common faces. Start with any defining function \(\rho_a^0\) on \(P\). On every other face, the ratio of the prescribed function to \(\rho_a^0\) is smooth and positive, including at their common zero set. These ratios agree on further intersections. Extend them to a positive smooth function on \(P\), and multiply \(\rho_a^0\) by that extension.

For completeness, extension of the compatible scalar data can be checked in a corner chart by successive extensions off coordinate hyperplanes and inclusion-exclusion on their intersections. Smoothness of the original restrictions gives smooth extensions. Apply this to their logarithms to preserve positivity. A partition of unity combines these extensions while retaining their common prescribed boundary values.

Having fixed the functions, apply the relative extension lemma to obtain the product fields on \(H_I\). The data induced on all deeper faces are unchanged. Distinct faces of the same dimension meet only in faces already processed, so their constructions agree where they must. Finiteness and compactness permit one final shrinking of all collar widths.

Integration gives compatible maps

\[
c_{J,I}:H_J\times[0,\varepsilon)^{J\setminus I}
\longrightarrow H_I,
\qquad \varnothing\ne I\subset J,
\tag{3}
\]

which are embeddings near their zero sections. Their coordinates are the labeled defining functions. Flow commutation gives the exact composition identity

\[
c_{K,I}(q,t_{K\setminus I})
=c_{J,I}\bigl(c_{K,J}(q,t_{K\setminus J}),
t_{J\setminus I}\bigr)
\quad(I\subset J\subset K).
\tag{4}
\]

The maps in (3) are collars inside the given faces; no ambient manifold has been assumed in constructing them.

Now add the missing coordinate to each hypersurface: use \(H_{\{i\}}\times[0,\varepsilon)_i\). Near \(H_{\{i,j\}}\), identify the two descriptions through the common box

\[
H_{\{i,j\}}\times[0,\varepsilon)_i
\times[0,\varepsilon)_j.
\]

For a larger intersection use the common \(H_I\times[0,\varepsilon)^I\) chart. Equation (4) makes every triple and higher identification exact. Near a point of \(H_I^\circ\), the quotient therefore has the required local form

\[
H_I^\circ\times[0,\varepsilon)^I.
\tag{5}
\]

One can ensure Hausdorffness by shrinking the collars before gluing. Closed smaller collar neighborhoods intersect only in the corresponding common-face collar; compactness supplies such a shrinking for the finitely many faces. Every identification chain then reduces, by (4), to the single common-box identification for its set of labels. On closed smaller boxes the relation is a finite union of closed graphs of these identifications, hence is closed. Their compact quotient is Hausdorff. Taking its neighborhood of the prescribed boundary and using (5) gives the asserted smooth collar germ.

There is no requirement that the formal boundary bound a preassigned smooth compact manifold. A positive regular level of a total ideal-boundary function cuts this germ off with a compact inner boundary disjoint from the ideal boundary. Any smoothing of that finite inner cut leaves (5) unchanged.

## Preservation of the boundary fibration

An IBF structure specifies smooth fibrations on the hypersurfaces and the compatible projection diagrams on their intersections. Those are precisely maps among the spaces already preserved by the construction. Hence the realized collar carries the given IBF structure immediately; its first auxiliary product structure need not yet be adapted to it.

On an existing compact manifold with corners, Albin–Melrose prove existence of commuting boundary product fields in Proposition 1.2 and of an IBF-compatible product structure in Proposition 3.7. Definition 3.6 states the compatibility: a field is vertical on one adjacent fibration and projectable on the other, with the corresponding defining function pulled back from the base. Their proof uses extension by commuting flow before interpolation. These results apply to the collar just constructed, and do not themselves construct an ambient collar from a formal diagram. [Primary source, pp. 4–5 and 12–13](https://arxiv.org/pdf/1012.5765).

Thus the abstract existence of **some** compatible product structure is no longer a separate CL hypothesis once the strict complete face diagram and its genuine smooth fibrations are available. The smoothness and completeness of that formal diagram still have to be checked in the intended application. A collection of pairwise bundle isomorphisms or Chern-class identities is less data.

The fibration compatibility does not trivialize a bundle globally over its tangential base. It only gives product structure in the normal variables and respects the already prescribed projection maps. Tangential bundle monodromy is retained.

## Prescribed good normal functions

There is a stronger version useful for calibration. Fix defining functions on the realized collar, or consistent defining functions on all formal faces which are to be extended to it. Require that whenever a normal direction of a face comes from a boundary direction of a fibration base, its defining function on that face be an exact pullback:

\[
\rho_a|_{H_i}=\phi_i^*\sigma_{a,i}
\quad\text{near the relevant intersection.}
\tag{6}
\]

Require also that the descended \(\sigma_{a,i}\) agree under every induced base-face identification. These are compatible good defining functions. The qualifier concerns functions on the whole indicated face neighborhood, not only their value zero on the intersection.

**Normalized version.** For such a fixed compatible family, the boundary product structure can be chosen to use those defining functions exactly, while retaining the given IBF maps. If only their formal-face restrictions were prescribed, their extension off the union of faces is free; the conclusion preserves the chosen extension, not an additional unspecified physical formula.

Here are the extra points in the construction. Choose the normal fields on the fibration bases inductively. On a face, a new field must satisfy

\[
d\rho_b(V_a)=\delta_{ab},\qquad
d\phi_i(V_a)=W_{a,i}\circ\phi_i,
\tag{7}
\]

or \(d\phi_i(V_a)=0\) for a fiber-normal direction. At a flag the fibrations form a chain. Local bundle coordinates give nested base coordinate blocks; (6) makes the prescribed horizontal normal functions functions of the appropriate base block. The vertical normal functions have independent vertical differentials. Consequently the equations (7) are a nonempty smooth affine system: first lift the prescribed base field, then use vertical components to correct the vertical normal equations. The independence of the normal differentials supplies a smooth right inverse for that correction.

The same triangular argument applies on each shorter face flag. Its solutions can therefore be chosen with consistent already prescribed face restrictions. Partition-of-unity combinations are legitimate at this linear stage because the projected base fields in (7) have already been fixed. Arbitrarily averaging projectable fields with different projected base fields would not justify that assertion.

Finally extend the new field by the already constructed commuting normal flows and interpolate only outside their smaller collars, exactly as in the relative lemma. A projectable flow preserves the vertical distribution, and a vertical flow preserves the projection itself. These facts retain (7) during extension. Since all fields are normalized against the fixed functions, the transport also retains the first equations in (7). This proves the normalized version without imposing flatness of an independently chosen connection.

Kottke–Rochon distinguish good defining functions and their fiberwise-basic equivalence classes in their product construction. Their relative tube-system result preserves the equivalence class; it should not be cited as automatically preserving an arbitrary exact physical representative. The relevant author-source labels are `D:basic_bdf` and `P:rel_tube`. [Primary source](https://arxiv.org/abs/2206.07262v3).

## A concrete obstruction to arbitrary calibration

Take the product corner

\[
P=[0,\varepsilon)_x\times[0,\varepsilon)_y\times S^1_z,
\qquad H_x=\{x=0\},
\]

with the prescribed face fibration \(\phi_x(y,z)=y\). Let \(a(z)>0\) be nonconstant and prescribe

\[
\rho_y=y\,a(z).
\tag{8}
\]

This is a valid smooth defining function with a trivial positive normal line. A normalized collar field tangent to \(H_x\) must satisfy \(V_y\rho_y=1\). At \(y=0\), this forces

\[
V_y y=a(z)^{-1}.
\tag{9}
\]

If it projected under \(\phi_x\) to a base field \(W(y)\partial_y\), equation (9) would give \(W(0)=a(z)^{-1}\) for every \(z\), a contradiction. A vertical correction cannot help, since \(\partial_z\rho_y=ya'(z)=0\) at \(y=0\).

This is an obstruction in the leading normal multiplier, before any commutator issue. The strict face diagram, all its fibrations, and every normal line in this example are products. Arbitrary prescribed defining functions therefore cannot be included in the unqualified realization theorem.

Checking only the leading multiplier is not in general enough to preserve an exact function. For example, \(\rho_y=y+y^2a(z)\) has constant leading multiplier. If a normalized product collar were projectable under \(\phi_x\), all points of an initial fiber would flow to one common base value \(y(t)\), while their \(\rho_y\)-value would all equal \(t\). The flow is a diffeomorphism between the fibers, forcing \(\rho_y(y(t),z)\) to be independent of \(z\), which it is not. Exact basicness on the face neighborhood is a sufficient and, in this model, necessary condition.

## Normal transport and connection curvature

Curvature of an auxiliary connection is not an obstruction when only the bundle projection is fixed. To see this directly, consider a tower of smooth corner fiber bundles over a normal box \(Q=[0,\varepsilon)^r\), with the horizontal normal functions pulled back from that box. Suppose the affine equations (7) have been solved by fields \(X_1,\ldots,X_r\), tangent to all unlisted faces, and the projected fields on the lower tower level already commute.

Starting on the joint zero face, define a map by one fixed order of flows:

\[
\Theta(e,t)
=\operatorname{Fl}_{X_r}^{t_r}\circ\cdots\circ
\operatorname{Fl}_{X_1}^{t_1}(e).
\tag{10}
\]

The normalization equations give \(\rho_i(\Theta(e,t))=t_i\). Reversing the flows gives its inverse on a smaller neighborhood, and compactness of the zero face gives a uniform box size. Projection of (10) is the lower-level product map. The fields

\[
Y_i=\Theta_*\partial_{t_i}
\tag{11}
\]

therefore commute, are exactly normalized, and project correctly. The original lifts \(X_i\) did not have to commute. The relative flow-extension construction above is what makes such choices consistent between neighboring flag boxes; choosing independent orders and charts without that relative step would not prove a global cocycle.

If a connection itself is fixed and horizontality is additionally required, the conclusion changes. On \([0,\varepsilon)^2\times S^1\), the connection

\[
\alpha=d\theta+x\,dy
\]

has normalized horizontal lifts \(X=\partial_x\) and \(Y=\partial_y-x\partial_\theta\), with \([X,Y]=-\partial_\theta\). No commuting horizontal collar can preserve that connection. The same bundle has an ordinary product collar. Thus a common GM bundle and an exact bundle cocycle do not require flat normal transport in a separately chosen GM connection.

## Face projection versus interior blowdown

The IBF condition prescribes maps on boundary faces. Prescribing their extension through the ambient collar is stronger. For example, take

\[
\rho_x=xe^y,\qquad \rho_y=y,
\qquad \Pi(x,y)=x.
\]

A \(\rho_y\)-normal field preserving both \(\rho_x\) and the fixed ambient map \(\Pi\) would have to satisfy \(Vy=1\), \(Vx=0\), and \(V(xe^y)=0\), which is impossible at \(x>0\). If only the map on \(y=0\) was fixed, it can instead be extended as \(\widetilde\Pi=xe^y\), and \(V=\partial_y-x\partial_x\) works.

Likewise, the CL formula

\[
v=xw
\tag{12}
\]

is compatible with product coordinates \((x,w)\). Varying \(w\) at fixed \(x\) changes \(v\), so that collar cannot simultaneously preserve an ambient projection whose fixed base coordinate is \(v\). There is no conflict if only the appropriate face projection is prescribed. Moreover \((x,w)\mapsto xw\) is a monomial b-map, not an ordinary corner submersion at \((0,0)\); the box-bundle argument (10) cannot be applied to it as an ordinary fibration.

Agreement of calibrated functions on every ideal face also leaves their mixed interior terms undetermined. The change \(x'=x(1+w)\), \(w'=w\) is the identity on both coordinate faces. Nevertheless, for the physical outer scale \(R=(xw)^{-1}\), it changes \(R\) by approximately \(-x^{-1}\). This can diverge. Thus the extension freedom in the normalized theorem does not imply the small physical overlap error required by CL(3).

## Consequence for the monopole construction

The abstract work can now be organized into three precise stages.

1. Verify that the common Hopf bundle construction and ordered lower-model products give a strict complete diagram of genuine smooth compact faces and IBF maps. The realization theorem then gives a smooth IBF collar; compatible product coordinates need not be added as an unexplained extra hypothesis.
2. For the proposed normal ratios, verify the pullback identities (6) on each relevant face neighborhood and their compatibility on every flag. The formula \(x_{\mathrm{parent}}=H_{\mathrm{fiber}}/H_{\mathrm{total}}\) may have this property because compact leaf-height terms disappear on an internal boundary, but the exact restrictions must be computed. A basic leading multiplier alone does not settle the exact-function assertion.
3. Construct the interior physical parameter lifts using the canonical Jacobi blowdown and common phase bundle, and prove CL's uniform metric and overlap estimates for those actual lifts. Neither stage 1 nor stage 2 substitutes for this interior calibration.

The subsequent all-flag calculation in [tree-basicness.md](tree-basicness.md) performs stage 2 for the additive-height and canonical resolved-Jacobi model. It proves literal base-pullback identities on the whole of every face, including its corners, and records their monomial refinement law. Its global total-function normalization still assumes that the calibrated inverse height has been installed smoothly on the collar; it does not replace the physical parameter maps by arbitrary product retractions.

This removes the uncalibrated abstract collar problem conditional on the strict formal diagram, and gives a constructive normalized theorem for compatible good functions. It retains the stronger physical calibration as a concrete remaining task. The local counterexample (8) shows why that distinction is necessary.

The affine obstruction and normal-box construction were developed with the `alf_scaling` subagent and communicated to `geometry_route`. No repository input was changed and no commit was made.
