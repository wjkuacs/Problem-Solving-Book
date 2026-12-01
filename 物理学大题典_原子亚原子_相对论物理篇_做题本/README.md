# 物理学大题典：原子、亚原子与相对论物理学做题本

按 `md/` 中四份原始 Markdown 整理，仅保留题干、题目提示及题干明确引用的附图，不含解答。一页一题，所有行内公式使用 `\displaystyle`，保留原书题号，页内余下区域用于作答。

| 章节文件 | 内容 | 题数 |
| --- | --- | ---: |
| `chapters/chapter1.tex` | 原子模型和单电子原子 | 81 |
| `chapters/chapter2.tex` | 电子自旋和原子的磁矩 | 73 |
| `chapters/chapter3.tex` | 多电子原子 | 84 |
| `chapters/chapter4.tex` | 分子物理 | 39 |
| `chapters/chapter5.tex` | 原子核的基本性质 | 31 |
| `chapters/chapter6.tex` | 原子核的结合能、裂变和聚变 | 35 |
| `chapters/chapter7.tex` | 氘核 | 13 |
| `chapters/chapter8.tex` | 原子核模型 | 22 |
| `chapters/chapter9.tex` | 原子核的衰变 | 60 |
| `chapters/chapter10.tex` | 核散射和原子核反应 | 44 |
| `chapters/chapter11.tex` | 粒子的基本性质和守恒律 | 59 |
| `chapters/chapter12.tex` | 相互作用理论及应用 | 55 |
| `chapters/chapter13.tex` | 强子结构和夸克模型 | 27 |
| `chapters/chapter14.tex` | 高速粒子运动学 | 60 |
| `chapters/chapter15.tex` | 射线和物质的相互作用 | 25 |
| `chapters/chapter16.tex` | 探测技术和实验方法 | 20 |
| `chapters/chapter17.tex` | 误差和统计 | 13 |
| `chapters/chapter18.tex` | 粒子束和加速器 | 12 |
| `chapters/chapter19.tex` | 狭义相对论 | 6 |
| `chapters/chapter20.tex` | 广义相对论 | 16 |
| `chapters/chapter21.tex` | 相对论宇宙学 | 5 |
| 合计 | | 780 |

## 文件结构

- `main.tex`：主文件，包含封面、目录、页眉页脚、一页一题排版和章节引用。
- `chapters/`：二十一章题干（`chapter1.tex` 至 `chapter21.tex`）。
- `md/`：原始 Markdown，保持原样。
- `figures/chapter1/` 至 `figures/chapter20/`：82 个题图 TikZ 源文件（第 5、7、17、18、21 章题干无引用附图）。
- `main.pdf`：编译预览，共 783 页（封面 + 目录 2 页 + 780 题）。

## 编译

使用 TeX Live / MiKTeX 中的 XeLaTeX，在本目录执行两遍：

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

采用 TeX 发行版自带 Fandol 中文字体，不依赖系统中文字体或外部图片网址。

## 整理说明

- 题干中的原有数学式转为 LaTeX 数学环境，行内公式统一添加 `\displaystyle`；HTML 表格转为 LaTeX `tabular`；移除 Markdown 图片网址、图注残片及全部解答。
- 对原 Markdown 中与前题解答同行混排或空格错位的题号（如 5.18、9.26、13.16、16.10 等）以及特殊解答边界（如 6.4、9.7、14.17）已作核对与清洗。
- 题图仅保留题干明确引用的图及子图，共 82 个 TikZ 源文件（含第 6.7 题复用 `fig_6_4.tex`，合计 83 处题图插入）；未引用的解答图与结果图不收入做题本。全部题图均使用 TikZ（`.tex`）重绘，未嵌入原扫描图片。
