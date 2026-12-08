# Quantum Field Theory for the Gifted Amateur 做题本

基于 Tom Lancaster & Stephen J. Blundell《*Quantum Field Theory for the Gifted Amateur*》（Oxford University Press）全书 **Chapters 1–50** 课后习题（Exercises）整理的 LaTeX 做题本。

## 排版与特点

- **一页一题**：每道习题独占一页，顶部使用 `tcolorbox` 题头并自动生成 PDF 书签，页面其余空间留作演算。
- **行内公式全尺寸显示**：启用 `\everymath{\displaystyle}` 与 `\lineskiplimit=5pt`、`\lineskip=5pt`，保证分式、积分与算符清晰不重叠。
- **TikZ 重绘题图**：原书习题引用的 5 组插图（Fig. 19.6、Fig. 22.2、Fig. 32.5、Fig. 39.8、Fig. 43.11）均使用纯 TikZ 重绘并嵌入对应题目（共 8 处引用）。
- **被引用公式附注**：为 54 道引用前文公式的习题在题干下方附上了对应的 **65 条带序号原书公式**（存放于 `references/`），无需翻回原书即可独立演算。
- **OCR 归档**：全书 65 个习题页（含 2 个空白间隔页）及 55 个正文公式页的 `Xiaomi-OCR-0` 识别结果均以 Markdown 形式保存在 `ocr/` 目录。

## 章节统计

- **总章节数**：50 章（Chapters 1–50）
- **总题数**：213 题
- **TikZ 题图文件**：5 个（嵌入 8 题）

| 章节 | 标题 | 题数 | 插图引用 |
| --- | --- | ---: | ---: |
| Chapter 1 | Lagrangians | 6 | 0 |
| Chapter 2 | Simple harmonic oscillators | 4 | 0 |
| Chapter 3 | Occupation number representation | 4 | 0 |
| Chapter 4 | Making second quantization work | 3 | 0 |
| Chapter 5 | Continuous systems | 10 | 0 |
| Chapter 6 | A first stab at relativistic quantum mechanics | 1 | 0 |
| Chapter 7 | Examples of Lagrangians, or how to write down a theory | 4 | 0 |
| Chapter 8 | The passage of time | 4 | 0 |
| Chapter 9 | Quantum mechanical transformations | 4 | 0 |
| Chapter 10 | Symmetry | 4 | 0 |
| Chapter 11 | Canonical quantization of fields | 2 | 0 |
| Chapter 12 | Examples of canonical quantization | 7 | 0 |
| Chapter 13 | Fields with many components and massive electromagnetism | 4 | 0 |
| Chapter 14 | Gauge fields and gauge theory | 2 | 0 |
| Chapter 15 | Discrete transformations | 3 | 0 |
| Chapter 16 | Propagators and Green’s functions | 4 | 0 |
| Chapter 17 | Propagators and fields | 5 | 0 |
| Chapter 18 | The S-matrix | 5 | 0 |
| Chapter 19 | Expanding the S-matrix: Feynman diagrams | 4 | 2 |
| Chapter 20 | Scattering theory | 2 | 0 |
| Chapter 21 | Statistical physics: a crash course | 3 | 0 |
| Chapter 22 | The generating functional for fields | 2 | 2 |
| Chapter 23 | Path integrals: I said to him, ‘You’re crazy’ | 3 | 0 |
| Chapter 24 | Field integrals | 4 | 0 |
| Chapter 25 | Statistical field theory | 6 | 0 |
| Chapter 26 | Broken symmetry | 4 | 0 |
| Chapter 27 | Coherent states | 9 | 1 |
| Chapter 28 | Grassmann numbers: coherent states and the path integral for fermions | 5 | 0 |
| Chapter 29 | Topological objects | 4 | 0 |
| Chapter 30 | Topological field theory | 5 | 0 |
| Chapter 31 | Renormalization, quasiparticles and the Fermi surface | 3 | 0 |
| Chapter 32 | Renormalization: the problem and its solution | 1 | 1 |
| Chapter 33 | Renormalization in action: propagators and Feynman diagrams | 5 | 0 |
| Chapter 34 | The renormalization group | 2 | 0 |
| Chapter 35 | Ferromagnetism: a renormalization group tutorial | 3 | 0 |
| Chapter 36 | The Dirac equation | 8 | 0 |
| Chapter 37 | How to transform a spinor | 3 | 0 |
| Chapter 38 | The quantum Dirac field | 4 | 0 |
| Chapter 39 | A rough guide to quantum electrodynamics | 4 | 1 |
| Chapter 40 | QED scattering: three famous cross-sections | 6 | 0 |
| Chapter 41 | The renormalization of QED and two great results | 6 | 0 |
| Chapter 42 | Superfluids | 3 | 0 |
| Chapter 43 | The many-body problem and the metal | 7 | 1 |
| Chapter 44 | Superconductors | 8 | 0 |
| Chapter 45 | The fractional quantum Hall fluid | 4 | 0 |
| Chapter 46 | Non-abelian gauge theory | 4 | 0 |
| Chapter 47 | The Weinberg–Salam model | 5 | 0 |
| Chapter 48 | Majorana fermions | 5 | 0 |
| Chapter 49 | Magnetic monopoles | 3 | 0 |
| Chapter 50 | Instantons, tunnelling and the end of the world | 2 | 0 |

## 编译方法

```bash
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```
