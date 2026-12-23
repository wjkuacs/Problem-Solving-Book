# 樱井纯《现代量子力学》做题本

基于原书《现代量子力学（第 2 版）》（J. J. Sakurai & J. Napolitano 著）PDF 扫描件整理制作的 LaTeX 做题本。

## 排版规范

- **一页一题**：每道题目独立占据一页（含 `tcolorbox` 标题栏与 PDF 书签导航），下方留足演算空间。
- **行内公式**：启用 `\everymath{\displaystyle}`，并设置 `\lineskiplimit=5pt`、`\lineskip=5pt` 避免行内高公式与相邻文本重叠。
- **题图重绘**：题干引用的插图全部使用纯 TikZ 重绘（`figures/chapterN/`）。
- **OCR 源数据**：使用本机 Xiaomi-OCR-0（Ollama Vulkan GPU 后端，上下文 `8192`，`region` 模式）对 35 页课后习题进行识别，全部识别结果以 Markdown（`.md`）保存在 `ocr/gpu_pipeline/` 中。

## 章节统计

| 章节 | 标题 | 原书 PDF 页码 | 习题数 | TikZ 题图 |
| --- | --- | --- | --- | --- |
| 第 1 章 | 基本概念 | 57--61 | 33 | 1（`fig_1_9.tex`） |
| 第 2 章 | 量子动力学 | 122--127 | 40 | 1（`fig_2_40.tex`） |
| 第 3 章 | 角动量理论 | 202--206 | 33 | 0 |
| 第 4 章 | 量子力学中的对称性 | 233--235 | 12 | 0 |
| 第 5 章 | 近似方法 | 288--294 | 42 | 0 |
| 第 6 章 | 散射理论 | 334--337 | 13 | 0 |
| 第 7 章 | 全同粒子 | 366--367 | 10 | 0 |
| 第 8 章 | 相对论量子力学 | 391--393 | 17 | 0（含 1 张 `booktabs` 表格） |
| **合计** | **8 章** | **35 页** | **200** | **2** |

## 编译方法

```bash
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```
