# Goldstein *Classical Mechanics* 做题本

基于 Herbert Goldstein, Charles P. Poole, John L. Safko 所著 *Classical Mechanics*（3rd ed. / Pearson New International Edition）整理的纯英文原题做题本，一页一题，留足演算空白。

## 排版与特性

- **源数据获取**：采用本地 `Xiaomi-OCR-0`（Ollama Vulkan GPU 加速）对全书 13 章共 69 页 `Derivations` 与 `Exercises` 进行识别，扫描文字全部以 Markdown 格式保存于 `ocr/exercises/`，并与原书文本层及页面渲染图逐一交叉核验。
- **排版格式**：`ctexbook`（A4，11pt），行内公式全局 `\everymath{\displaystyle}`，并设置 `\lineskiplimit=5pt`、`\lineskip=5pt` 防止行内高公式与相邻文本行重叠；每题独立成页（`tcolorbox` 标题栏 + `\vfill` 留白）并附 PDF 书签导航。
- **矢量题图**：全书共重绘 **21 幅** TikZ / PGFPlots / CircuiTikZ 矢量题图（含 22 处插图引用）。

## 章节与题数统计

| 章节 | 标题 | Derivations | Exercises | 小计 | TikZ 图数 |
| :---: | :--- | :---: | :---: | :---: | :---: |
| Chapter 1 | Survey of the Elementary Principles | 10 | 14 | 24 | 1 |
| Chapter 2 | Variational Principles and Lagrange's Equations | 4 | 23 | 27 | 3 |
| Chapter 3 | The Central Force Problem | 9 | 27 | 36 | 0 |
| Chapter 4 | The Kinematics of Rigid Body Motion | 20 | 5 | 25 | 2 |
| Chapter 5 | The Rigid Body Equations of Motion | 12 | 18 | 30 | 3 |
| Chapter 6 | Oscillations | 2 | 21 | 23 | 6 (含引用 Fig. 1.4) |
| Chapter 7 | The Classical Mechanics of the Special Theory of Relativity | 12 | 20 | 32 | 0 |
| Chapter 8 | The Hamilton Equations of Motion | 10 | 25 | 35 | 4 (含引用 Fig. 1.4) |
| Chapter 9 | Canonical Transformations | 20 | 21 | 41 | 0 |
| Chapter 10 | Hamilton-Jacobi Theory and Action-Angle Variables | 4 | 24 | 28 | 0 |
| Chapter 11 | Classical Chaos | 4 | 12 | 16 | 2 |
| Chapter 12 | Canonical Perturbation Theory | 0 | 11 | 11 | 2 |
| Chapter 13 | Introduction to the Lagrangian and Hamiltonian Formulations for Continuous Systems and Fields | 0 | 13 | 13 | 0 |
| **合计** | **全 13 章** | **107** | **234** | **341** | **21 幅（22 处引用）** |
