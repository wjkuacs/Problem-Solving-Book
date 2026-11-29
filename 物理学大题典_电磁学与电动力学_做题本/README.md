# 物理学大题典：电磁学与电动力学做题本

按 `md/` 中三份原始 Markdown 整理，仅保留题干、题目提示及题干明确引用的附图，不含解答。一页一题，保留原书题号，页内余下区域用于作答。

| 章节文件 | 内容 | 题数 |
| --- | --- | ---: |
| `chapters/chapter1.tex` | 静电学 | 132 |
| `chapters/chapter2.tex` | 静磁场和似稳电磁场 | 140 |
| `chapters/chapter3.tex` | 电路分析 | 84 |
| `chapters/chapter4.tex` | 电磁波的传播 | 40 |
| `chapters/chapter5.tex` | 电磁波的辐射 | 29 |
| `chapters/chapter6.tex` | 相对论电动力学 | 34 |
| `chapters/chapter7.tex` | 电磁场与介质相互作用 | 21 |
| 合计 | | 480 |

## 文件结构

- `main.tex`：主文件，包含封面、目录、页眉页脚、一页一题排版和章节引用。
- `chapters/`：七章题干。
- `md/`：原始 Markdown，保持原样。
- `figures/chapter1/` 至 `figures/chapter7/`：186 个题图 TikZ 源文件。
- `main.pdf`：编译预览，共 482 页，其中正文 480 页。
- `build.ps1`：Windows 编译脚本。

## 编译

使用 TeX Live / MiKTeX 中的 XeLaTeX，在本目录执行两遍：

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可运行 `./build.ps1`。采用 TeX 发行版自带 Fandol 中文字体，不依赖系统中文字体或外部图片网址。

## 整理说明

题干中的原有数学式转为 LaTeX 数学环境；移除 Markdown 图片网址、图注残片及解答。第 2.74 题在 Markdown 中缺失题号与首句，已对照本目录原书扫描页补齐。

题图仅保留题干所需的子图；未引用的解答图、等效电路图和结果曲线不收入做题本。简单示意图采用几何 TikZ 命令重绘；复杂图按原图轮廓转成 TikZ 填充矢量路径，图中文字也包含在轮廓中。所有题图都由 `.tex` 文件绘制，未嵌入原扫描图片。复杂图若需调整单个元件或标注，应编辑相应轮廓或进一步改写为几何命令。

附图限宽 9 cm、限高 4.1 cm，保留较多作答空间。长题使用整块内容限高，避免题干跨页。
