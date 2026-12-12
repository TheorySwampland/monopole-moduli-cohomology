# Rights and source notice · 权利与来源

This is an anonymous manuscript for private scholarly review. The source and scripts support reading, typesetting and checking this version. No publication or public redistribution licence for the manuscript is granted here.

这是供审阅的匿名稿。源码和脚本用于阅读、排印及复查本版。本文没有授予稿件的公开发布或再分发许可。

## Mathematical sources · 数学来源

The question is restated in the notation of [Fritzsch–Kottke–Singer, §§1 and 4.1](https://arxiv.org/abs/1811.00601v2). Its [fixed problem record](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/18-sen-noncoprime-vanishing.md) and the [scope of related work](PRIOR.md) are linked for comparison. The [bibliography](tex/reference.tex) is part of each paper. The archive contains no copy of the external papers, problem database, third-party proof libraries or their build products. The diagram and tables are typeset from the manuscript source. Citations identify results used under their respective hypotheses.

论文引用既有结果时保留其前提。两种文本共用参考文献。外部论文、题库、第三方证明库及其编译文件均未打包。图表由正文源码排印。

## Typesetting · 排印

The following notices identify the font software used for the embedded glyph subsets. No stand-alone font files, TeX distribution or external package sources are included. The execution environment supplies the fonts and packages. Their licences apply to their respective components.

| Component / 组件 | Source and licence / 来源与许可 |
| --- | --- |
| STIX Two Text and STIX Two Math | [STIX Fonts Project, STIX Two 2.12](https://ctan.org/pkg/stix2-otf), [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Libertinus Sans | [Libertinus Project, 7.051](https://ctan.org/pkg/libertinus-fonts), [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Fandol Song, Hei and Kai | [Fandol team](https://ctan.org/pkg/fandol), GNU GPL version 3 with the [font exception](https://spdx.org/licenses/Font-exception-2.0.html). The reference build uses the TeX Live 2025 files, whose package README ends at version 0.3. The current catalogue lists an archived version. |

The local notices from the TeX Live distribution can be located with `kpsewhich -var-value=TEXMFDIST`. Relative to the returned directory they are `doc/fonts/stix2-otf/OFL.txt`, `doc/fonts/libertinus-fonts/OFL.txt`, `doc/fonts/fandol/README` and `doc/fonts/fandol/COPYING`. See also the [TeX Live licensing information](https://tug.org/texlive/copying.html).

PDF 仅嵌入排印所需的字形子集。独立编译使用环境中安装的字体及宏包。上表列出第三方组件的来源和许可，未将这些许可延伸为稿件的公开授权。
