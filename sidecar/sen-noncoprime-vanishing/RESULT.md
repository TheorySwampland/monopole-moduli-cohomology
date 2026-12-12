# Result map · 结论对照

The paper gives a **proposed proof** of [the high-charge noncoprime sector of Sen’s conjecture](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/18-sen-noncoprime-vanishing.md). Fix the positive asymptotic Higgs norm on smooth finite-energy Euclidean $SU(2)$ monopoles. Divide out translations and the total phase before taking the universal cover. For every $k\ge4$ and $0\le p<k$ with $d=\gcd(k,p)>1$, the assertion is vanishing of the smooth, closed, coclosed complex $L^2$ forms of degree $2k-2$ on that cover transforming under pullback by $\zeta^p$. In particular the statement includes $p=0$.

**审阅边界。** 定理 1.1 是上述原题的完整纸面候选证明，尚待独立学术审查。论证针对实际带标架解空间的商、万有覆盖和诱导完备度量。定义 3.1 的几何条件可单独提取。即使暂不采信其几何构造，定理 6.1 和 7.1 仍给出这些条件下的加权乘积计算及消失推论。接受实际空间的结论还需核定第 8 至 14 节。未将已推迟证明的光滑紧化作为已发表定理使用。

## Where to look · 审阅位置

Section and equation numbers match across both versions. A theorem number and a parenthesised equation number can coincide. The rightmost column distinguishes the origin of an input from the paper’s own deductions.

| Paper / 正文 | English source | 中文源码 | Evidence and dependence / 依据与依赖 |
| --- | --- | --- | --- |
| 1.1, (1.1) | [Statement](tex/en/intro.tex) | [原命题](tex/zh/intro.tex) | [FKS v2](https://arxiv.org/abs/1811.00601v2), Conjecture 1.1 (S.2). Only the specified middle degree is claimed. |
| 2.1–2.2 | [Strong cover](tex/en/cover.tex) | [强中心覆盖](tex/zh/cover.tex) | [Donaldson](https://doi.org/10.1007/BF01214583), FKS §4.1, [Segal–Selby](https://doi.org/10.1007/BF02099547). Includes the effective period, comparison of the resultant and horizontal phase levels, and a derivation of the known degrees. |
| 3.1, (3.3)–(3.7) | [Hypothesis and complex](tex/en/framework.tex) | [比较条件及图复形](tex/zh/framework.tex) | The explicit input for §§4–7. The domain uses the whole lower fibre, $0<v<\delta w$, with one conformal factor. |
| 4.1–4.4 | [Phase and end](tex/en/phase.tex) | [相位与端](tex/zh/phase.tex) | Framing periods and the common ratio $p/k$ determine the child characters. The ordinary end sequence fixes the internal coefficient line on permutations. |
| 5.1–5.2 | [Cone](tex/en/cone.tex) | [截断锥](tex/zh/cone.tex) | [KR v3](https://arxiv.org/abs/2103.16655v3), Theorem 3.9, is the noncritical comparison point. The proof here treats the maximal graph domain directly, retains the algebraic radial quotient (5.4), and tests changes of radius in (5.9). |
| 6.1, (6.3)–(6.10) | [Product induction](tex/en/induction.tex) | [乘积归纳](tex/zh/induction.tex) | New deduction conditional on 3.1. The lower cutoff is $L-b$ for every refinement, the gap controls both exceptional degrees, and the restriction maps determine the critical sheaf. The upper connecting map is fixed by the ordinary comparison. |
| 7.1, (7.1)–(7.6) | [Vanishing](tex/en/consequence.tex) | [消失推论](tex/zh/consequence.tex) | Conditional on 3.1. The logarithmic cutoff in (7.2) uses a genuine primitive. The charge-two norm test (7.3) is independent of the high-charge geometry. The argument after (7.4) compares each radius to the intrinsic distance. The charge-three computation (7.5) uses the comparison. |
| 8.1–8.3 | [Slice](tex/en/slice.tex) | [一致切片](tex/zh/slice.tex) | Uses the standard monopole tangent theory, [Fadel’s decay theorem](https://arxiv.org/abs/2112.00063v4) for individual fields, and [Uhlenbeck gauges](https://doi.org/10.1007/BF01947069). Derives the uniform bounds for the right inverse, slice and metric in the norms used here. |
| 9.1 | [Gluing](tex/en/glue.tex) | [逐核拼接](tex/zh/glue.tex) | The square-root matching radius is chosen separately for each core. The constants can depend on the fixed compact family. |
| 10.1–10.2 | [Block limit](tex/en/block.tex) | [分块极限](tex/zh/block.tex) | The variational energy equality (10.3) rules out loss of norm away from the groups. The exterior bundle comparison (10.6) precedes passage from field differences to intrinsic velocity differences. |
| 11.1–11.2 | [Open charts](tex/en/model.tex) | [开图模型](tex/zh/model.tex) | At positive radii the directions in (11.5) give the tensor identity (11.6). The identification uses one child framing line with exponent equal to the other charge. |
| 12.1–12.2 | [Overlap](tex/en/assembly.tex) | [重叠与拼合](tex/zh/assembly.tex) | Test charts and active charts are compared in the full translation lifts. The lower error is multiplied only by constants of the fixed charges. |
| 13.1–13.2 | [Number of sheets](tex/en/degree.tex) | [覆盖片数](tex/zh/degree.tex) | Properness and one end yield a finite covering. Energy distinguishes unit clusters. The based-gauge estimate (13.3) retains their phases and permits attachment of the actual compact core. |
| 14.1 | [Product boundary](tex/en/boundary.tex) | [乘积边界](tex/zh/boundary.tex) | Supplies 3.1 from 13.2. In particular (14.2) verifies compatibility at two successive scales. This is the geometric step needed to apply 7.1 to the metric in 1.1. |

## Two checks with different scope · 两类不同的检验

* **A numerical threshold.** The charge-two norm of a nonzero constant contains $\int_0^\delta x^{-2u}\,dx$. It diverges at and above $1/2$. This local calculation tests the weight range in [KR v3 §6](https://arxiv.org/html/2103.16655v3#S6). It cannot of itself decide the high-charge question.
* **A critical coefficient.** At $(k,p)=(6,3)$ the radial quotient contributes in degree eight on the $(2,2,2)$ stratum. Along $(4,2)$ it is the invariant line of the transposition inside that quotient. Its global cohomology vanishes by the sphere calculation. The full argument appears after (7.6).
* **数值阈值。** 二荷常数函数的可积性在 $u=1/2$ 处发生变化。把总相位圆的两项分别平移 $-1/2$ 与 $+1/2$，会改变后续的纤维群。只凭这一阈值不能推出高荷消失。
* **临界系数。** 磁荷六、电荷三的例子中，局部径向类没有被当成零。它在三簇分拆上带有二维约化置换表示，在碰撞层上限制为换位不变直线。通过球面商的整体上同调才将该项消去。

## Verification status · 核验状态

| Object / 对象 | Mathematical content / 数学内容 | Lean compilation / Lean 编译 | Comparator |
| --- | --- | --- | --- |
| Theorem 1.1 | Full paper proof proposed. 完整纸面候选证明 | No formalisation of the problem or solution supplied. 无原题的形式化或编译结果 | No acceptance. 无验收 |
| Theorems 6.1, 7.1, 13.2, 14.1 | Paper arguments with the dependencies above. 依赖如上 | Not formalised. 未形式化 | No acceptance. 无验收 |
| [Finite examples](example.py) | Exact integer and rational consistency checks. 有限精确算例 | Python only | Not applicable. 不适用 |

Compilation of a TeX source only checks typesetting. The use of a general library lemma about coverings, weak derivatives or Hodge operators does not construct the particular monopole moduli space. No formal theorem is inferred from a source search or an unrelated library build.

正文与说明均为数学审阅材料。文献中的上游定理、本文给出的推导和随附的有限检验各有不同的证据范围。没有运行 Lean，也没有将任何辅助库的已有编译记录算作本题的验证。
