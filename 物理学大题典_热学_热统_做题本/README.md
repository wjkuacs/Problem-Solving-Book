# 物理学大题典：热学·热力学·统计物理做题本

按 `md/` 中三份原始 Markdown 整理，仅保留题干、题目提示及题干明确引用的附图，不含解答。一页一题，所有行内公式使用 `\displaystyle`，保留原书题号，页内余下区域用于作答。

| 章节文件 | 内容 | 题数 |
| --- | --- | ---: |
| `chapters/chapter1.tex` | 热力学状态与热力学第一定律 | 47 |
| `chapters/chapter2.tex` | 热力学第二定律与熵 | 63 |
| `chapters/chapter3.tex` | 热力学函数与平衡条件 | 52 |
| `chapters/chapter4.tex` | 相变与相平衡 | 61 |
| `chapters/chapter5.tex` | 非平衡态热力学 | 23 |
| `chapters/chapter6.tex` | 可能性、分布函数、统计熵 | 25 |
| `chapters/chapter7.tex` | 系综理论 | 64 |
| `chapters/chapter8.tex` | 麦克斯韦-玻尔兹曼统计 | 86 |
| `chapters/chapter9.tex` | 费米-狄拉克统计 | 62 |
| `chapters/chapter10.tex` | 玻色-爱因斯坦统计 | 47 |
| `chapters/chapter11.tex` | 气体分子动理论 | 61 |
| 合计 | | 591 |

## 文件结构

- `main.tex`：主文件，包含封面、目录、页眉页脚、一页一题排版和章节引用。
- `chapters/`：十一章题干（`chapter1.tex` 至 `chapter11.tex`）。
- `md/`：原始 Markdown，保持原样。
- `figures/chapter1/` 至 `figures/chapter11/`：82 个题图 TikZ 源文件。
- `main.pdf`：编译预览，共 593 页（封面 + 目录 + 591 题）。
- `build.ps1`：Windows 编译脚本。

## 编译

使用 TeX Live / MiKTeX 中的 XeLaTeX，在本目录执行两遍：

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可运行 `./build.ps1`。采用 TeX 发行版自带 Fandol 中文字体，不依赖系统中文字体或外部图片网址。

## 整理说明

题干中的原有数学式转为 LaTeX 数学环境，行内公式统一添加 `\displaystyle`；移除 Markdown 图片网址、图注残片及解答；将题干中的 HTML 表格与 `<eq>` 标签转为标准 LaTeX 排版。对原 Markdown 中漏标或 OCR 错位的题号（如 `4.50`、`8.49`）及少数题解混排段落（如 `1.17`、`4.6`、`7.3`、`8.18`、`8.29`、`11.3`、`11.39`）已作核对与清洗。

题图仅保留题干明确引用的图及子图；未引用的解答图、示意草图及结果曲线不收入做题本。全部 82 幅题图均使用 TikZ（`.tex`）重绘，未嵌入原扫描图片。附图限宽 11 cm、限高 5.2 cm，保留较多作答空间；长题使用整块内容限高，避免题干跨页。

## 2026-11-30 题图复核修正

2.19 的等磁场曲线按原扫描图的坐标刻度重新取点，供近似读图使用，精度受原扫描分辨率限制；4.41 改回题干引用的超导相图；4.48 使用具有严格公共切线的两条曲线；修复 5.10 顶面椭圆与内孔不同心的问题。

所有修正后的题图仍使用本地 TikZ 源码，保持一页一题及原有附图尺寸上限。
