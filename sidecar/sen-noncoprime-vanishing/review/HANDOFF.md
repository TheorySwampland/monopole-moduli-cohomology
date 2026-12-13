# 审稿交接

2026-12-12 UTC。此页仅供私下恢复，压缩包不含本目录。交付以 [匿名包](../output/sen-vanishing.zip) 为准。先读 [README](../README.md)、[结论对照](../RESULT.md) 和[文献范围](../PRIOR.md)。

## 结论

* 原题覆盖所有 $k\ge4$、$0\le p<k$、$\gcd(k,p)>1$，其中包括 $p=0$。对象为三维欧氏空间上固定正渐近希格斯范数的光滑有限能量 $SU(2)$ 单极子的带标架解空间。先除平移和总标架相位，再取万有覆盖。式 (1.1) 保留实际诱导完备度量和指定的拉回特征。
* 定理 1.1 的性质为完整纸面候选证明。可单独审查的数学结论是从定义 3.1 推出定理 6.1 和 7.1。实际空间的应用还需接受第 8 至 14 节给出的几何构造，不能从已发论文直接借用该输入。此稿没有证明已推迟的光滑渐近展开。
* 本次只作纸面、源文件、排印和有限算例复核。原题无 Lean 编译结论，无 Comparator 验收。没有运行 Lean、重核验或变更控制面，亦未手动推送或发布。

## 原件和快照

* [原研究单元](../../../research/sen-noncoprime-vanishing/output/proof.md)取自 `d6ffd4d11c4bbac21f0e1182c7100bad4d9f99d0`。研究单元树为 `ac0ea5fcc720a73cd0522d8d5f30817279b70fc2`，主稿路径提交后仍相同。原件标记日期为 2026-11-15。与 [Atlas 固定版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/18-sen-noncoprime-vanishing.md) 的题面差异仅涉及相对链接的地址前缀。外部版本、检索时间和可核对的散列见 [PRIOR](../PRIOR.md)。
* [控制面](../../../../../research-task/problem/sen-vanishing-18/status.toml) 在读取时的仓提交为 `04c8d54a0360cb69a1a367f75580c1c4d5343076`。已提交版本指向原稿。另有工作树修订指向本次几何和零权计算，其文件 SHA-256 为 `d29e0c684b9da98d18ad31e3a45dc7e96540509d649e3f75fcca5afc0e389e49`。两者的 `Proof` 解释为本地研究判断。工作树修订由其他工作维护，不在本次提交内。
* [Comparator 原题](../../../../../research-atlas-comparator/problem/0018-sen-noncoprime-vanishing/statement.md) 与[状态](../../../../../research-atlas-comparator/problem/0018-sen-noncoprime-vanishing/status.toml) 在 `e9f369ec3c7d63978e6af2a16a0481c44c794d27` 和 `7ef5dba19eafb45ca622c236980032d7e76ab6a7` 下的原题目录树均为 `9e65a792276f0568310c3f6063bee44d88e4d280`。登记为 `Blocked`。题面描述的复核通过只评价缺失对象的说明。未建立实际解空间、诱导度量和覆叠作用的原题 Lean 表述。
* 已对读[基础筛查](../../../../../research-task/task/research-swarm/lean/screen/foundation.md)及[受阻题复核](../../../../../research-task/task/research-swarm/lean/review/solved-blocked.md)。读取时文件 SHA-256 分别为 `24d0f9db169005645e78a07eec2cde3f7695b3dcfab7c4ed291f39093f1e3bee`、`6e0e6876aab8bc8720cfd7668cdd28becd12d2482756be813d78c1b925162350`。复用建议落实在式 (7.2) 的弱原像检验。新版不再把正权衰减列为前置结论。

## 从原稿到正文

以下均相对[原稿工作目录](../../../research/sen-noncoprime-vanishing/work/)。文件列出的是思路来源。论文没有以这些内部文档为数学前提。

| 来源 | 本次采用与修订 | 位置 |
| --- | --- | --- |
| `strong-centering.md`、`cluster.md`、`phase-cover.md`、`model-transfer.md` | 从实际圆作用、结式绕数和水平总相位导出强中心覆盖。按有效角 $\exp(\theta\Phi/(2m))$ 计算，生成元范数平方为 $\pi k/(2m)$。未缩放规范模态的范数平方不能直接用作有效角的系数。 | §2，§4 |
| `weight-threshold.md`、`weight-recalculation.md`、`product-fiber.md`、`weighted-induction.md` | 保留一个共同共形因子。插入 $b$ 次圆协向量，内层阈值恰为 $L-b$。按距离比较总权与文献等分量权，二荷常数判别与三荷条件推论分列。 | §3，§6，§7 |
| `critical.md`、`angular-extension.md`、`collision-complex.md`、`energy-vanishing.md` | 在极大图域给出全部实权计算。保留 $L^2/\partial H^1$ 的代数商，借紧支撑对偶检验计算换领及跨层限制。对零权直接取得共形原像，最后以对数截断检验。 | §4–7 |
| `minimum-separation.md`、`local-chart.md`、`gluing-differential.md`、`chart-recovery.md`、`phase-chart.md`、`convexity.md` | 在实际带标架空间上作一致切片。每核以本核近邻尺度的平方根除以十六为匹配半径。无需调质量，缺陷为 $O(\ell_i^{-3})$，其 $L^{6/5}$ 代价为 $O(\ell_i^{-1/2})$。 | §8–10，§13 |
| `face-diagram.md`、`tree-basicness.md`、`normal-calibration.md`、`global-comparison.md` | 在正半径重叠上取相容方向。单个子簇的标架线张量幂为对方的磁荷 $a_j$，总相位配对才出现 $a_i a_j$。用方差和严格分组直接定义开图及压缩边界。 | §4，§11，§14 |
| `cluster-overlap.md`、`end-assembly.md`、`coverage.md` | 保留完整平移提升，先在有界组上取极限。式 (10.3) 控制变分逆的能量，式 (10.6) 比较公共外区，不让低荷精度被事后选定的紧集常数放大。经曲率集中与保标架规范极限排除多片，接回真实紧核。 | §10，§12–14 |

原稿 `actual-decay.md`、`channel-hardy.md`、`operator-comparison.md` 所涉的额外正权增益及高荷调和核归纳没有进入本文依赖链。`mixed-parametrix.md` 和若干仅限特定公因子的路径也没有被当作通用输入。有限算例只检验离散次数与特征。

## 重点复查

1. 先读引理 4.3 的限制非零论证、引理 5.1 的临界同伦和引理 5.2 的对偶检验。用式 (6.8) 核对碰撞层到最细层是否确为同一个径向商系数。式 (7.6) 是首次出现该问题的非平凡电荷例子之一。
2. 检查引理 8.2–8.3 中弱解与原带标架切片的衔接，再复核引理 9.1 的参数联络和导数误差。定理 13.2 不以实际度量光滑延伸为前提。
3. 最值得独立审阅的是引理 10.1–10.2 与 12.2。涉及紧集的常数仅用于取极限或选择阈值，最后的误差系数只依赖磁荷。还须验证式 (13.3) 保留单位荷标架及式 (14.2) 在二层旗标上的导数界。
4. 关于 Kottke–Rochon 的评述特指 arXiv:2103.16655v3。式 (7.3) 的常数测试可直接检验。式 (7.5) 还要应用乘积定理。文中未据此推翻该文的三荷调和形式结论。

## 恢复与重现

* 原始路径提交 `551a6a3a24c663a2a409b1875fcdded507e5e861` 与 `dc33a511ad0fb8279bde089218736a2b6b95d9b8` 分别保存分析和几何论证。完整的 41 份 TeX 源文件在 `e482805db080b94bb8af0910875980faf302a66e`。四份 PDF 的散列在 [SHA256SUMS](../output/pdf/SHA256SUMS)。
* 在本目录的上级即稿件根使用 `uv run --no-project python -B check.py --poppler`、`uv run --no-project python -B example.py`。本机既有编译日志可用 `--aux tex/.aux` 选项检查。独立包按[重现入口](../README.md)处理。打包脚本为 [package.py](package.py)，运行 `uv run --no-project python -B review/package.py` 可从明确的文件清单重建匿名包。脚本只从样式前言选取标准 `amsthm` 分支，正文、公式、排版源文件和 PDF 不经再加工。工作日志、临时材料、本页和打包脚本均不进包。
* 本机四份文档分别使用同一把共享锁。下面在稿件根执行，单次只编译一份，绝不把整批再包进锁。全局配置读 TeX 文件首行并切换到 `tex/`，产物位于 `tex/.aux/`。

```sh
root="$(cd ../../../.. && pwd)"
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
for doc in paper-en paper-zh significance-en significance-zh
do
    /usr/bin/lockf -k "$root/research-task/.state/lock/tex.lock" /usr/bin/nice -n 12 latexmk -interaction=nonstopmode -halt-on-error -file-line-error "tex/$doc.tex" || exit 1
done
```

* 若在本机独立复现，先从稿件根算出上式 `root`，再为解包目录的 `sh build.sh` 设置 `TEX_BUILD_LOCK="$root/research-task/.state/lock/tex.lock"`。不要另加外层锁。脚本逐次调用同一前缀，禁用用户配置及本地定理样式。
* 实测两套构建的英文论文 49 页、中文论文 43 页，两份说明各 2 页。四份终轮日志均无溢出、缺字、未定义引用或排版警告。正式稿与独立版的 `pdftotext -raw` 输出去除空白后逐字符相同。PDF 二进制散列可能不同，发行散列只标识包中原件。未逐页目检。
* 比对每种语言的 16 个分章文件，逐行匹配 1,666 个行内数学片段与引用，逐式匹配 148 个展示公式，核对 136 个编号及 16 个引文键。两篇论文各有 24 个外部目标，两份说明各有 4 个。有限检查含 2,568 个相位情形、542 组置换特征多项式和 20,046 个权移与次数条件。

## 交付快照

* 排印与匿名包的路径提交为 `b83ecf3dd5547eab65796747927f9d26e4db0b15`。匿名包 SHA-256 为 `3957282a21f2470b8823dc121365936ad4d1d7bc98df35fc5f07c71412fc96cb`。包内 53 个文件及一份全清单。解包检查的直接输入与独立构建时逐字节相同，最后只更新了检索记录和重现说明。
* 末次查重固定在 2026-12-12 UTC。Hexagon 34 页共 3,358 条，Palomar 修订 2526 共 104 页 2,582 条。中途失效的 2525 分页没有混入统计。公开目录的漏收和未公开结果均不在未命中结论内。
* 继续工作时先对读原题、[定义 3.1](../tex/zh/framework.tex)、[定理 7.1](../tex/zh/consequence.tex) 与[实际空间的收束](../tex/zh/boundary.tex)，按涉及的数学依赖追溯上述章节。[匿名包](../output/sen-vanishing.zip) 供 Owner 审阅，不在审稿前对外发布。
