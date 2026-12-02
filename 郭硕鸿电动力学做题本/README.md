# 《电动力学（第四版）》做题本

基于 **郭硕鸿 原著，黄遒本 等修订《电动力学（第四版）》**（高等教育出版社）整理编写的 LaTeX 做题本，采用 **一页一题** 版式，仅收录题目与题干插图（不含解答与答案），留足演算空白，所有行内公式强制 `\displaystyle`，题干插图全部使用纯 TikZ 重绘。

## 收录统计

| 章节 | 标题 | 正文例题 | 课后习题 | 合计题数 | TikZ 题图 |
| :---: | --- | :---: | :---: | :---: | :---: |
| 第 1 章 | 电磁现象的普遍规律 | 4 | 14 | 18 | 2 |
| 第 2 章 | 静电场 | 13 | 19 | 32 | 3 |
| 第 3 章 | 静磁场 | 11 | 18 | 29 | 0 |
| 第 4 章 | 电磁波的传播 | 3 | 16 | 19 | 0 |
| 第 5 章 | 电磁波的辐射 | 7 | 13 | 20 | 1 |
| 第 6 章 | 狭义相对论 | 7 | 28 | 35 | 1 |
| 第 7 章 | 带电粒子和电磁场的相互作用 | 0 | 9 | 9 | 0 |
| **合计** | **全 7 章** | **45** | **117** | **162** | **7** |

## 目录结构

```text
郭硕鸿电动力学做题本/
├── main.tex          # 主文档（封面、目录、分章 \include）
├── preamble.tex      # 导言区（宏包、\everymath{\displaystyle}、TikZ 样式、problem 环境）
├── main.pdf          # 编译生成的最终 PDF（可直接打印或平板做题）
├── README.md         # 本说明文件
├── chapters/         # 分章 .tex 文件（chapter1.tex ~ chapter7.tex）
├── figures/          # 按章存放的纯 TikZ 题图（figures/chapterN/fig_*.tex）
└── ocr/              # Xiaomi-OCR-0 识别结果与断点缓存
```

## 编译方式

```bash
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```
