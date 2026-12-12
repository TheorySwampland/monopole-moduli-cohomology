# Noncoprime $L^2$ vanishing for high-charge monopoles

**高磁荷单极子模空间中非互素扇区的 $L^2$ 消失**

Anonymous review copy · 匿名审阅稿 · 2026-12-12 UTC

| Document / 文档 | English | 中文 |
| --- | --- | --- |
| Paper with references / 论文及参考文献 | [PDF](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) | [PDF](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) |
| Significance / 重要性说明 | [PDF](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) | [PDF](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) |

[Result map · 结论对照](RESULT.md) · [Prior work and versions · 文献及版本](PRIOR.md) · [Rights and source notice · 权利与来源](NOTICE.md)

## Reading the proof · 审阅路线

Theorem 1.1 is a **proposed proof** for all $k\ge4$, $0\le p<k$ and $d=\gcd(k,p)>1$, including $p=0$. Start with (1.1) for the precise cover, metric and character. The following two implications can be assessed separately.

1. **The analytic implication.** Given Definition 3.1, Theorems 6.1 and 7.1 give an actual square-integrable primitive for the conformal metric and hence vanishing for the original metric. For the critical case follow the example $(k,p)=(6,3)$ in (7.6) back through (6.7)–(6.8) and Lemma 5.2.
2. **The application to monopoles.** Theorems 13.2 and 14.1 propose to supply that comparison for the real moduli spaces. Lemmas 10.2, 12.2 and 13.1 control the overlap of maps and the number of sheets. The deferred smooth compactification of Fritzsch–Kottke–Singer is not assumed.

定理 1.1 给出原题的候选证明。可先以定义 3.1 为前提，核对定理 6.1 的加权乘积计算和定理 7.1 的消失推论。临界权处不能将微分的像替换为闭包。式 (7.6) 展示局部径向项如何经过碰撞层，最后在角空间上消失。应用于真实模空间还需审查第 8 至 14 节，尤其是不同分解的微分比较及覆盖片数。正文没有假定文献中推迟证明的光滑紧化，也不主张已通过原题的机器核验。

## Reproducing this version · 独立重现

Use a POSIX shell and a full TeX Live installation with XeLaTeX and latexmk. The reference build used TeX Live 2025, XeTeX 0.999997 and latexmk 4.87. The [shared preamble](tex/style.tex) uses STIX Two Text and Math, Libertinus Sans, xeCJK with Fandol, unicode-math, amsthm, tikz-cd and standard layout packages. Install the [font packages](NOTICE.md) separately if a newer distribution omits them. No network access, bibliography processor, project checkout or custom TeX configuration is required during the build.

The supplied PDF hashes identify the review copies. Rebuilding can change PDF bytes, for example through font subsets and document identifiers. With the reference installation the independent build reproduced all four texts, ignoring whitespace in the extracted text, and all numbered anchors.

From the directory containing this file, run the following commands. The last two use Python 3.9 or later with the standard library. The optional `--poppler` flag adds checks of the extracted text, metadata and all external PDF link targets with `pdfinfo` and `pdftotext`.

```sh
sh build.sh
python3 check.py --aux tex/.aux/portable --poppler
python3 example.py
```

* [build.sh](build.sh) builds the four documents in succession under `tex/.aux/portable/`. To build a single paper use `sh build.sh paper-en` or `sh build.sh paper-zh`. It leaves the supplied PDFs untouched and ignores user latexmk configuration. A shared system with BSD `lockf` can set `TEX_BUILD_LOCK` to a lock file for one low-priority invocation per document.
* [check.py](check.py) checks the [four supplied PDF digests](output/pdf/SHA256SUMS), parallel formulae and references. With `--aux` it also checks all four final logs and compares the numbered labels across the papers. To check only the sources and supplied digests, use `python3 check.py`. In the extracted archive, `shasum -a 256 -c SHA256SUMS` checks its full inventory.
* [example.py](example.py) tests the character rule, exterior powers by cycle types and the degree inequalities on finite ranges by exact arithmetic. These checks do not verify the analytic or geometric proofs.

在本文件所在目录运行上述命令，可独立重排四份文档并复查。未安装 Poppler 时可省略 `--poppler`。脚本按顺序编译，将新 PDF 放在 `tex/.aux/portable/`，原稿保留在 `output/pdf/`。可选的 Poppler 检查还会核对 PDF 中的标题、主题与全部外部链接目标。不同字体版本、排版宏包和 PDF 生成器可能改变分页和文件散列。跨环境比对以正文、公式、引文和编号为准。有限算例、排印检查与原题的形式化证明具有不同的核验范围。
