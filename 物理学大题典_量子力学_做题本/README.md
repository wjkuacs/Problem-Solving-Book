# 物理学大题典：量子力学做题本

按 `md/` 中四份原始 Markdown 整理，仅保留题干、题目提示及题干明确引用的附图，不含解答。一页一题，所有行内公式使用 `\displaystyle`，保留原书题号，页内余下区域用于作答。

| 章节文件 | 内容 | 题数 |
| --- | --- | ---: |
| `chapters/chapter1.tex` | 量子力学的物理基础 | 83 |
| `chapters/chapter2.tex` | 一维定态问题 | 92 |
| `chapters/chapter3.tex` | 中心力场束缚态问题 | 64 |
| `chapters/chapter4.tex` | 轨道及自旋角动量问题 | 95 |
| `chapters/chapter5.tex` | 带电粒子在电磁场中运动问题 | 26 |
| `chapters/chapter6.tex` | 定态近似问题 | 87 |
| `chapters/chapter7.tex` | 散射问题 | 47 |
| `chapters/chapter8.tex` | 含时近似方法与跃迁 | 47 |
| `chapters/chapter9.tex` | 少体问题 | 47 |
| `chapters/chapter10.tex` | 量子信息物理学 | 57 |
| `chapters/chapter11.tex` | 其他 | 50 |
| 合计 | | 695 |

## 文件结构

- `main.tex`：主文件，包含封面、目录、页眉页脚、一页一题排版和章节引用。
- `chapters/`：十一章题干（`chapter1.tex` 至 `chapter11.tex`）。
- `md/`：原始 Markdown，保持原样。
- `figures/chapter2/` 至 `figures/chapter11/`：71 个题图 TikZ 源文件（第 1、10 章题干无引用附图）。
- `main.pdf`：编译预览，共 697 页（封面 + 目录 + 695 题）。
- `build.ps1`：Windows 编译脚本。

## 编译

使用 TeX Live / MiKTeX 中的 XeLaTeX，在本目录执行两遍：

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可运行 `./build.ps1`。采用 TeX 发行版自带 Fandol 中文字体，不依赖系统中文字体或外部图片网址。

## 整理说明

题干中的原有数学式转为 LaTeX 数学环境，行内公式统一添加 `\displaystyle`；移除 Markdown 图片网址、图注残片及解答。对原 Markdown 中漏标或 OCR 错位的题号（如 3.18、10.21、10.28 等）及少数题解混排段落已作核对与清洗。

题图仅保留题干明确引用的图及子图；未引用的解答图、示意草图及结果曲线不收入做题本。全部 71 幅题图均使用 TikZ（`.tex`）重绘，未嵌入原扫描图片。附图限宽 11 cm、限高 5.2 cm，保留较多作答空间；长题使用整块内容限高，避免题干跨页。

## 2026-11-30 题图复核修正

修正 2.36 的势垒宽度标注和 2.91 的无限高势壁；3.19 改为按实际贝塞尔函数数值生成等值线；补齐 8.17、11.13、11.32、11.47 的实验路径、方向与标注，并使 11.12 的能级间距与势阱曲率一致。依据原始 Markdown 恢复 3.10 的完整题干。

所有修正后的题图仍使用本地 TikZ 源码，保持一页一题及原有附图尺寸上限。
