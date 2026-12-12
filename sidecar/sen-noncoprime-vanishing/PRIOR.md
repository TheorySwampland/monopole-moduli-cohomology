# Prior work and version record · 文献边界与版本

Checked on 12 December 2026 UTC. The test for overlap is simultaneous agreement on the **Euclidean framed moduli problem, quotient and cover, metric, character and quantifiers**. A result on an individual monopole, ordinary cohomology, an index, a different charge vector or a different metric does not give the asserted harmonic vanishing. No proof of the same quantified statement was identified in the sources below. The search has limits and gives no priority claim.

查重单位是[原命题][atlas]的完整量词。既要包括 $p=0$，也要包括一切满足 $0<p<k$ 且 $\gcd(k,p)>1$ 的特征。下文把已有结论、文献中的假设、本文发现的公式差异及其条件推论分开记录。检索未涵盖未公开材料。本文所提证明仍待独立审阅。

## The question and the geometry · 原题与几何

* The [problem statement][atlas] is fixed at commit `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`, file blob `1cff0c27c122dc3d1a1a51f07b23cf5f2482e1fc`. Its mathematical conditions are restated in Theorem 1.1. The reference convention is [Fritzsch–Kottke–Singer, v2][fks], §§1 and 4.1, in particular (1.1) and Conjecture 1.1 (S.2). The character is defined by pullback.
* [Sen][sen] gives the physical prediction and the primitive two-monopole form. [Hitchin][hit] treats concentration and charge two. [Segal–Selby][ss] determines the ordinary groups and the image from compact supports. The paper uses these distinctions in §§1–2. For $d>1$ the ordinary degree $2k-2d$ is below the middle. This fact alone gives no growth bound for a primitive.
* [Kottke–Singer][ks] gives a partial compactification. [Bielawski][biel], in particular Theorem 12.1, compares metrics on specific cluster regions. We do not extrapolate their estimates to every possible separation ratio or to unrestricted internal data. [Fadel, v4][fadel] supplies decay for fixed fields. The uniform estimates used for comparing maps with different decompositions are argued separately in §§8–12.
* [Fritzsch–Kottke–Singer, Part I][fks] describes the compactification. The proofs announced in Theorems 1.4 and 4.6 are deferred. Their §6 uses that input for the coprime sector. The [bibliographic record][inspire] and [publication list][list] were checked for a sequel. No Part II establishing that input was located. The paper seeks only Definition 3.1. It proves no asymptotic expansion of the actual metric at an ideal face.
* A particular estimate needs care in the proof of Proposition 5.6 of [Part I][fks] near (5.14). Three centres at $0,L,R$ with fixed $L>0$ and $R\to\infty$ have a sum of inverse pair distances bounded below by $1/L$ and unbounded diameter. Recentring does not change this. This tests the inference from that lower bound alone. Lemma 11.2 of the paper groups the bounded pair first.
* [Rochon, v2][roc], Corollaries 1.9 and 5.5, concerns a toric setting and monopoles of type $(1,\ldots,1)$. The [ICTS programme][icts] distinguishes those results and asymptotic quasimonopole geometry. The [2026 hyperbolic charge-two calculation][hyper] changes both the charge range and the underlying geometry.

## Weight convention and possible correction · 权约定及公式核对

For [Kottke–Rochon][kr] we retain the geometry hypothesis of Theorem A and Theorem 6.5. The formula references below refer specifically to [arXiv v3, §6][kr6]. The comparison after (7.4) explains why a uniform multiweight on that compactification has the same effect as the single weight used here when both describe the actual metric. The reciprocal of either total defining function is comparable to one plus the unscaled distance. A separate correction resolving these points was not found in the [version record][krabs], [linked journal record][kr] or [Crossref metadata][crossref]. The observations below are checks made in this paper. They are not an erratum issued by the authors or publisher.

| Location in v3 | Test | Scope of the conclusion |
| --- | --- | --- |
| (3.2)–(3.3), (6.1) | The constant on the charge-two cusp has squared norm proportional near zero, up to bounded factors, to $\int_0^\delta x^{-2u}\,dx$. | $u=3/4$ is in the printed positive interval but gives divergence. This uses the known charge-two metric alone. |
| (6.4) | In circle degree $b$ the weight becomes $u+b-1/2$. At $b=1$ and $u>0$ the constant would need weight $u+1/2$. | The degree-one term from that constant cannot persist for positive $u$. See (7.3)–(7.4) of the paper. |
| Lemma 6.6, (6.33) | For $0<\epsilon<1/2$ both shifts $\epsilon\pm1/2$ are strictly between $-1$ and $1$. Under Definition 3.1 the invariant groups of $X_3$ in this range have degrees zero and eight. | Equation (7.5) gives $\mathrm{WH}^5(M_3,\epsilon)=0$ under the comparison, in disagreement with the claimed noninjectivity. This is a conditional consequence of the product calculation. |

**核对限度。** 二荷常数函数的判别可单独复算。三荷源空间为零还需要本文的比较条件与乘积定理。这里没有据此否定三荷调和形式结论，也没有从一项障碍消失直接推出高荷定理。高荷论证还须计算临界径向商的限制映射、角系数上同调及实际几何。

## Public projects · 公开项目

The review used public texts, indexes and source declarations. Similar terminology was checked against the actual spaces and conclusions. No proof assistant was run.

| Source inspected | Boundary of the match |
| --- | --- |
| OpenAI [index][oai], [formalisation list][oaiform], [scope][oaiscope] and [monopole identity][oaimono] | The displayed Weitzenböck identity concerns four-dimensional spinors. The source does not construct the Hodge complex on the strongly centred Euclidean monopole space. |
| Anthropic [formal mathematics repository][ant] | The six listed projects include Hilbert-space analysis. Statements about bounded operators on a sequence space do not supply the moduli space, its metric or the required comparison. |
| Google DeepMind [Formal Papers][dm], [open-source catalogue][cat] and [AlphaProof Nexus results][nexus] | Among 24,807 catalogue entries the FKS and KR arXiv numbers were absent. A monopole or Bogomolny title search returned eleven matches. Examples concern [charged black holes][rn] and [a six-dimensional model][six]. A title search cannot exclude an unindexed subsidiary lemma. |
| Hexagon [2610.00564v2, §3.3][hexpaper] | Theorem 3.4 and Verdict 3.5 discuss the prediction itself. The [archived release 3.3.0][zenodo] and [fixed text][hextex] retain the charge-three metric hypothesis and leave the general statement open. Its [formal scope][hexlean] does not establish the missing assertion. |
| Tau Ceti [weak differential][weak], [Hodge kernel][lap] and [compact-support identity][pyth] | The first two concern general real forms. The displayed orthogonality argument has compact-support restrictions. In (7.2) only the test form is compactly supported. The primitive lies in a distributional graph domain on a noncompact space. |

[Hexagon][hex] was inspected through 34 pages with 3,358 version records. [Palomar][pal] revision 2526 had 2,582 entries from 1,927 projects on 104 pages. One entry on tensor stability and orthogonal optimisation had an abbreviated abstract. The Palomar release identifier was `3542d4164d3b26339cb6ff036db5d25a9ce366bf5fe9529b7272d65f834cd53a`.

The review screened titles and abstracts with additional identifiers, tags, comments and theorem metadata where available. The queries included monopoles, dyons, the Bogomolny equation, Sen's conjecture, strong centring, Segal–Selby, noncoprime sectors, quasi-fibred metrics, the two principal arXiv identifiers and author names. Inspection of the matches retained the Hexagon discussion above. These are public metadata snapshots. Changes in mirrors, omissions in indexes and unpublished work can change the outcome. A report of compilation of an auxiliary library would leave the status in [the result map](RESULT.md) unchanged.

## Snapshot identifiers · 检索快照

The hashes identify the bytes inspected. PDFs may be regenerated by their hosts. For the last two rows the input is the lexicographically sorted list of identifier, lowercase `v` and version number concatenated per record, joined by LF with no final newline. The identifiers are `identifier` for Hexagon and `id` for Palomar.

| Object | SHA-256 |
| --- | --- |
| [Problem text][atlas] | `62f03575b262b22f5676261f346ce850e77eab28c71325cbee30a13b684b69ba` |
| [FKS v2 PDF][fks] | `cb84297ab1e3c1d0b812cfaeab5bea022b4948649ab4a0ee7a14dcf799de3a2e` |
| [KR v3 PDF](https://arxiv.org/pdf/2103.16655v3) | `d9a722dade0a1fe193b36fb0320356135ae16516a9d8bf6d45f13f4b86c9264c` |
| [KS v1 PDF](https://arxiv.org/pdf/1512.02979v1) | `9f5bf3f8775b91e33184429547115875404e0933d4af0ba1e01ac07c31f8ef65` |
| [DeepMind catalogue][cat] | `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec` |
| [Hexagon][hex], 05:28:39–05:29:37 UTC | `53acb3f3584a2fc75e55980ec4668ac5bd00f30977e23b9dee91895f25c81610` |
| [Palomar][pal], 05:33:02–05:34:03 UTC | `62d21132a3f235440ca39c9f834674304ab092b2d332a252f0aa63a1c8040ae4` |

[atlas]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/18-sen-noncoprime-vanishing.md
[fks]: https://arxiv.org/pdf/1811.00601v2
[sen]: https://arxiv.org/abs/hep-th/9402032v3
[hit]: https://arxiv.org/abs/math/9909002v1
[ss]: https://doi.org/10.1007/BF02099547
[ks]: https://doi.org/10.1090/memo/1383
[biel]: https://arxiv.org/abs/hep-th/0702190v2
[fadel]: https://arxiv.org/abs/2112.00063v4
[inspire]: https://inspirehep.net/literature/1702971
[list]: https://ckottke.github.io/research.html
[roc]: https://arxiv.org/html/2507.09451v2#S5
[icts]: https://www.icts.res.in/program/mnpl2026/talks
[hyper]: https://arxiv.org/abs/2608.03761v1
[kr]: https://doi.org/10.1007/s00222-024-01253-5
[kr6]: https://arxiv.org/html/2103.16655v3#S6
[krabs]: https://arxiv.org/abs/2103.16655v3
[crossref]: https://api.crossref.org/works/10.1007/s00222-024-01253-5
[oai]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md
[oaiform]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml
[oaiscope]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md#L12-L21
[oaimono]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Yamabe/Dirac/MonopoleWeitzenbock.lean#L80-L108
[ant]: https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md
[dm]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md
[cat]: https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json
[nexus]: https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md
[rn]: https://github.com/google-deepmind/formal-papers-2020/blob/fd59c33d2d81bbcb52241791c1cda550048191c8/arxiv/2012.12452/README.md#L49-L53
[six]: https://github.com/google-deepmind/formal-papers-2010/blob/d8b2ba32c2cf65ed057414222d0583532ec26d05/arxiv/1003.1441/README.md
[hexpaper]: https://hexagonmath.org/pdf/2610.00564v2#page=9
[zenodo]: https://doi.org/10.5281/zenodo.23882067
[hextex]: https://github.com/creelie/Paper_11/blob/5629cc2b992130f27cdeda8d12d46a56c60e6f49/tex/sections/sec03_sduality.tex#L40-L50
[hexlean]: https://github.com/creelie/Paper_11/blob/2fa2022b1211ffcc0628be935fa4f327d58f1438/lean/README.md#L13
[weak]: https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Geometry/Manifold/Riemannian/L2Form/Weak.lean#L315-L343
[lap]: https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Geometry/Manifold/Riemannian/L2Form/Laplacian/Basic.lean#L122-L156
[pyth]: https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Geometry/Manifold/DeRham/Harmonic.lean#L298-L313
[hex]: https://hexagonmath.org/api/v1/works
[pal]: https://data.palomar-registry.org/api/v1/results
