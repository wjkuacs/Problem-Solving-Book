# 林璇英、张之翔《电动力学题解（第三版）》做题本

依据林璇英、张之翔编著《电动力学题解（第三版）》整理的纯题干做题本，剔除全部解答、证明与答案，保留完整题干与题干引用的插图（全部使用纯 TikZ 重绘），采用**一页一题**、行内公式 `\displaystyle` 排版，预留充足演算空间。

## 章节与题图统计

| 章节 | 标题 | 题数 | TikZ 题图数 | 源文件 |
| --- | --- | ---: | ---: | --- |
| 第 1 章 | 电磁现象的普遍规律 | 70 | 14 | [chapter1.tex](chapters/chapter1.tex) |
| 第 2 章 | 静电场和静磁场 | 82 | 29 | [chapter2.tex](chapters/chapter2.tex) |
| 第 3 章 | 电磁波的传播 | 53 | 11 | [chapter3.tex](chapters/chapter3.tex) |
| 第 4 章 | 电磁波的辐射 | 40 | 18 | [chapter4.tex](chapters/chapter4.tex) |
| 第 5 章 | 狭义相对论 | 72 | 11 | [chapter5.tex](chapters/chapter5.tex) |
| 第 6 章 | 带电粒子与电磁场的相互作用 | 27 | 6 | [chapter6.tex](chapters/chapter6.tex) |
| **合计** | **全书 6 章** | **344** | **89** | [main.tex](main.tex) |

## 构建方式

```bash
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

产物为 [main.pdf](main.pdf)。
