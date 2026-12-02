# 做题本构建工作流（Agent 执行手册）

本文件是 AI Agent 在本仓库执行"题目提取 → TikZ 重绘题图 → 构建 LaTeX 做题本 → 编译验证 → 更新索引并推送 GitHub"任务的操作手册。所有源码与文档必须使用 UTF-8 编码。

## 0. 环境、工具与 Skills

- **Python 3.12+**：主力脚本语言（提取、清洗、校验、批量生成；配合 `PyMuPDF` / `fitz` 进行 PDF 页面文本核对与渲染抽检）
- **Node.js（v22+）**：可选辅助脚本语言
- **xelatex**（TeX Live 2026）：双遍编译验证并生成最终 `main.pdf`
- **git**：远程 `git@github.com:wjkuacs/Problem-Solving-Book.git`，分支 `main`
- **临时工作区**：所有中间提取脚本、JSON 报告、抽检 PNG 统一放在 `_work/<task>/` 或下划线前缀目录（`.gitignore` 已忽略 `_*`），避免污染做题本目录

### 过程使用的 Skills

执行对应环节前，按需读取相应 `SKILL.md`：

| Skill | 适用环节 | 用途说明 |
| --- | --- | --- |
| `xiaomi-ocr` | 方式 B（PDF / 截图提取） | 调用本地 `Xiaomi-OCR-0` MCP 服务（`ocr_pdf` / `ocr_image` 等）将 PDF 或页面截图解析为结构化 Markdown、LaTeX 公式与表格（替代原 `pdf2tex`） |
| `tikz-diagrams` | 步骤四（TikZ 重绘题图） | 编写、批量生成与渲染预览 TikZ/PGF 题图，进行局部 PNG 抽检与文字重叠/越界排查 |
| `latex-document-skill` | 步骤二、步骤五（LaTeX 构建与编译） | 构建规范的 LaTeX 文档结构、执行 XeLaTeX 编译、页面预览与 PDF 质量检查 |
| `latex-rescue` | 步骤五（编译排错） | 排查并修复 XeLaTeX 编译错误（未定义控制序列、数学模式冲突、括号/环境不匹配等） |

## 1. 核心参数（执行前向用户确认）

| 参数 | 说明 |
|---|---|
| `PROJECT_NAME` | 做题本目录名（惯例 `<书名>做题本` 或 `<书名>_做题本`，如 `贾起民电磁学_做题本`） |
| `INPUT_MODE` | 源数据读取方式：**方式 A（`md/` 文件夹 Markdown）** 或 **方式 B（图片 / PDF 截图直读）** |
| `SOURCE_DIRS` | 源数据位置（`md/` 目录、MinerU 解析目录、原书 PDF 或题目截图目录） |
| `PROBLEMS_PER_PAGE` | 每页题数（**当前默认 `1`，即一页一题**；除非用户另有要求） |
| `SCOPE` | 收录范围（如仅课后习题，或例题 + 课后习题 + 随堂练习等） |

附带确认：源数据若缺失章节或存在模糊扫图，是否补充源目录或按现有章节收录。

## 2. 源数据认知与读取方式

本工作流支持两种题源读取方式，按项目实际情况选用（也可结合使用，如以 `md/` 为主、PDF 截图兜底补漏）：

### 方式 A：读取 `md/` 文件夹中的 Markdown 文件
适用于已有 MinerU 解析结果或分章 `.md` 文件的场景（典型目录含 `md/` 及可选 `images/` 扫描图）：

- **题号与题型**：常见格式包括 `x.y.z`、`x.y`、`题 x.y`、`【例 x.y-z】`、`习题 x-y` 等；题目文字可跨多行，可能混排 HTML 表格或行内公式。
- **题目区边界**：从题号行开始，至首个解答/答案边界标记为止（`【解】`、`【证】`、`【解答】`、`【论证】`、独立成行的 `解` / `证明`、`思考题`、`答案` 等），解答区内容**必须剔除**。
- **解题标记变体**（MinerU OCR 差异）：
  - 行首 `【解】`、`## 【解】`、空格/括号误识别（`【解   }`）
  - 被解析进公式环境：`\text{【解】}`、`{\mathrm{【解】}}`、`$$` 块内混入 `【解】`
  - 若源数据缺失标记，需结合解答特征词或公式块截断并人工/脚本复核
- **题图归属原则**：
  - **仅保留题干明确引用的插图**（如"如图 x.y 所示"、"见图……"）；未在题干中引用的解答图、结果图一律不收入。
  - MinerU 常把图片与图注排到题号之前或解答区内，需结合图注编号与上下文正确归属。

### 方式 B：使用 Xiaomi-OCR-0 从图片或 PDF 读取
适用于无现成 Markdown、原书为纯扫描 PDF、OCR 质量差、或用户直接提供题目图片/PDF 截图的场景（**统一使用本地 `xiaomi-ocr` MCP 服务替代原 `pdf2tex`**）：

- **PDF / 图片解析（`xiaomi-ocr` MCP / 本地服务）**：
  - **常规印刷体 PDF / 教材页面**：优先调用 `ocr_pdf` 或 `ocr_image` 并设置 `mode="region"`（由本地 PP-DocLayoutV3 进行版面切分并并发识别，自动恢复阅读顺序，公式输出为 LaTeX、表格输出为 HTML）。若当前会话未挂载 MCP 工具，但本机已配置 `~/.xiaomi-ocr-venv` 与 `mcp_ocr_server.py`（配合本地 Ollama/SGLang/vLLM 端口），可直接通过 Python 调用 `mcp_ocr_server.ocr_image(..., mode="region")` 逐页写入 `_work/<task>/ocr/`，支持断点续跑，并对单页异常（如空白页空响应）做 `try/except` 跳过。
  - **手写、古籍、场景文字或不规则排版**：使用 `mode="page"` 整页识别，避免误切分导致上下文丢失。
  - **大部头教材的“缩略图总览 → 精准 OCR”策略**：主教材常达数百页但仅部分页面含例题/习题。先用 `PyMuPDF`（`fitz`）读取目录（`doc.get_toc()`）锁定各章起止页并渲染 PNG 至 `_work/<task>/pages/`；再用 `Pillow` 将每 12 页（`4×3` 网格）拼成带页码标记的缩略图拼图，快速浏览标出含目标题目的页码后，**仅对目标页运行 `Xiaomi-OCR-0`**，避免对纯正文推导页全量 OCR。
  - **流式并行（边识别边整理，严禁空等）**：`Xiaomi-OCR-0` 单页耗时约 35–60 秒，批量识别数十至上百页时**不可阻塞等待全部页面完成再动手**。应将后台 OCR 脚本按章顺序逐页落盘至 `_work/<task>/ocr/page_NNN.md`（Python 加 `-u` 无缓冲输出），在后台持续识别后续章节的同时，立即同步推进：初始化 `preamble.tex` 与目录结构、对**已落盘完成的章节**先行执行清洗、`\vec` 规范化、TikZ 题图重绘与 `chapters/chapterN.tex` 生成，实现“先扫完一章、先整理一章”的流水线作业。
- **纯净题干清洗与规范**：
  - **纯净题干**：仅保留题号、题干与题目提示，剔除解答、证明、思考题、答案以及教材栏旁注（如二维码旁的 `视频：…`、`动画：…` 等）；注意区分**例题标题行**（如 `例 1.2.3-1`）与**图注行**（如 `例 1.2.3-1 图`），防止误拆。
  - **公式与符号规范**：行内公式用 `$...$`、独立公式用 `$$...$$` 或 `\[...\]`，**矢量符号统一使用 `\vec{...}`**（如 `\vec{r}`、`\vec{v}`、`\vec{F}`、`\vec{i}`，注意将 OCR 识别的 `\boldsymbol`/`\bm`/`\mathbf` 矢量或丢失加粗的单位矢量 `i, j, k` 统一规范为 `\vec{...}`；除非用户明确要求黑斜体 `\bm{...}`）；物理单位使用 `\si{...}` 或 `\mathrm{...}`；严禁在 `$...$` 内保留中文顿号 `、`（应拆为 `$A$、$B$`），数学下标中的汉字应使用 `\mbox{\songti ...}`（避免 `\text{...}` 在 `ctexbook` 数学模式下报 `Missing character`）。
  - **表格转换**：将 `Xiaomi-OCR-0` 输出的 HTML `<table>` 转为 LaTeX `tabular`（配合 `booktabs`）。
- **题图同步识别**：对照原 PDF 页面或 `_work/<task>/pages/` 截图中题干明确引用的插图位置、几何关系与标注（注意去除仅属于解答的辅助受力/分速度标注），直接进入步骤四用 TikZ 重绘。

## 3. 执行步骤

### 步骤一：确认参数与盘点源数据
确认 §1 参数后：
- **双源/多源合编核查**：若同时提供主教材与习题解答，需分别核查两本 PDF 的收录内容（习题解答通常不含教材正文例题），明确各自章节页码范围；若在已有旧版做题本目录上升级重构，先用脚本排查旧版题号跳号、缺失题图（题干提及 `图` 但未插图）与旧版残留扫描图（`figures/*.jpg`、`tikzfigs/`）。
- **方式 A**：将源 Markdown 整理至 `<PROJECT_NAME>/md/`，并用 Python 脚本在 `_work/` 下统计各章题号连续性、缺失解答标记的异常题以及题干引用的插图清单。
- **方式 B**：若源材料为 PDF，先用 `fitz` 读取目录与页数并渲染正文/习题页面 PNG 至 `_work/<task>/pages/`；对页数较多的主教材采用“缩略图拼图总览 → 锁定目标页”策略盘点题号范围与需重绘的题图清单。

### 步骤二：初始化项目结构
在仓库根目录下创建 `<PROJECT_NAME>/`，标准结构如下：

```text
<PROJECT_NAME>/
├── main.tex          # 主文档（封面、目录、章节 \include）
├── preamble.tex      # 导言区（宏包、\everymath{\displaystyle}、TikZ 样式、problem 环境、书签）
├── main.pdf          # 编译产出的最终 PDF（需提交至仓库）
├── README.md         # 本书做题本说明与章节/题数/图数统计表
├── chapters/         # 分章 .tex 文件（chapter1.tex ...，含 appendix.tex 如适用）
├── figures/          # 按章存放的 TikZ 题图（figures/chapterN/fig_*.tex）
└── md/               # 原始 Markdown 源数据（方式 A 保留；方式 B 可省略）
```

核心排版约定（参考 `贾起民电磁学_做题本`、`梁灿彬电磁学_做题本`、`物理学大题典_*_做题本`）：
- **文档类**：`\documentclass[11pt, a4paper, oneside, openany]{ctexbook}`
- **行内公式**：`preamble.tex` 中设置 `\everymath{\displaystyle}`，保证分式、积分、求和等清晰易读
- **一页一题环境**：使用 `tcolorbox` 标题栏 + `\clearpage ... \vfill ... \clearpage` 的 `problem` 环境（含 `\pdfbookmark[2]` 导航书签），留足演算空白
- **TikZ 与单位宏包**：加载 `tikz`、`pgfplots`（`compat=1.18`）、`circuitikz`、`siunitx`、`esint`、`bm`、`booktabs` 等，并定义常用物理/电路箭头与填充样式

### 步骤三：提取与清洗题干

#### 方式 A（Python 脚本提取与清洗）
编写提取脚本（存入 `_work/`），输出结构化题干数据与异常报告：

1. **精准截断解答**：识别所有 `【解】`/`解`/`证明` 变体，处理跨行数学块内的误入标记；剔除解答区、思考题与答案。
2. **修复 OCR 与排版瑕疵**：
   - 修复断行导致的错误题号识别或题号与上题解答同行混排问题；
   - 将 HTML `<table>` 转为 LaTeX `tabular`（配合 `booktabs`）；
   - 统一数学环境（避免文本模式误转义 `\frac` 等命令，正确转义文本中的 `% & # _ { } ~ ^`）；
   - 移除题目公式中的 `\tag{...}`，避免编译报错或冗余编号；
   - 移除 Markdown 图片链接 `![](...)` 与孤立图注残片。
3. **缺漏校验**：检查每章题号是否连贯，输出缺题/无解标记清单并对照原书 PDF 核实。

#### 方式 B（Xiaomi-OCR-0 提取与清洗）
通过 `xiaomi-ocr` MCP 对源 PDF 或图片执行批量 OCR 后清洗（**采用“后台逐页落盘 + 前台分章同步整理”的流水线模式**）：

1. **分批 OCR 提取与流式清洗**：按章顺序对筛选出的目标页后台调用 `ocr_pdf` / `ocr_image`（印刷体优先 `mode="region"`），每识别完一页立即写入 `_work/<task>/ocr/`；无需等待全部页面结束，每当某章（或前 10–15 页）OCR 落盘后即同步提取该章题干，剔除解答/答案/思考题、栏旁注与无关图注，将单页多题拆分为独立题干条目，并支持跨页题干拼接。
2. **LaTeX 规范化与同步重绘**：将 HTML `<table>` 转为 LaTeX `tabular`（`booktabs`），确保文本特殊字符（`% & # _ ~ ^`）已正确转义、数学公式无 `\tag{...}`、矢量符号统一 `\vec{...}`、数学模式内无中文顿号与未包 `\mbox{\songti ...}` 的汉字下标、无残余解答文字；同步对照 `_work/<task>/pages/` 为已提取章节重绘 TikZ 题图并输出 `chapters/chapterN.tex`。
3. **缺漏与一致性校验**：用 Python 脚本检查题号连续性与每道题是否匹配到后续解答边界（若未匹配到解答标记，检查是否跨页并补扫下一页；若出现跳号如 `7.2.4-2` 前缺 `7.2.4-1`，补扫遗漏页），并与目录/总题数核对，必要时对照 `_work/<task>/pages/` PNG 核实易混字符（如 `3t\vec{i}` 误识为 `3ui`、速率 `v_0` 误识为 `\nu_0` 等）。

### 步骤四：TikZ 重绘题图
**不再直接嵌入原书扫描 JPG/PNG**，全部题干插图使用纯 TikZ / PGFPlots / CircuiTikZ 重绘：

1. 按章存放于 `figures/chapterN/fig_<id>.tex`（如 `fig_1_5.tex`、`fig_ex_1_7_3.tex`）。
2. 在对应题目的 `problem` 环境内通过 `\begin{center} \input{figures/chapterN/fig_<id>.tex} ... \end{center}` 插入（需要时附小字号图注）。
3. 复杂或关键插图应局部编译/渲染为 PNG，对照原书扫描图检查几何关系、标注文字、符号正斜体（矢量 `\vec{...}`）及是否存在文字重叠或越界。

### 步骤五：生成章节与编译验证
1. 生成 `chapters/chapterN.tex`、`main.tex`、`preamble.tex` 与项目 `README.md`。
2. 在 `<PROJECT_NAME>/` 目录下执行两遍 XeLaTeX 编译：
   ```bash
   xelatex -interaction=nonstopmode -halt-on-error main.tex
   xelatex -interaction=nonstopmode -halt-on-error main.tex
   ```
3. **编译与视觉验收**：
   - 0 个错误，`Output written on main.pdf` 正常生成；
   - 用 `fitz`（PyMuPDF）核对 PDF 总页数（封面 + 目录 + 总题数）、抽检页面渲染图，确认无空白异常页、无公式溢出、无 TikZ 越界/遮挡；
   - 清理 `.aux`、`.log`、`.out`、`.toc` 等中间构建产物，**保留 `main.pdf`**。

### 步骤六：更新根目录索引并推送 GitHub
1. 在仓库根目录 `README.md` 的对应学科分类表格中添加或更新该做题本条目（书籍名称、覆盖范围与题数/图数、源码目录链接、`main.pdf` 链接）。
2. 提交并推送到 `origin main`（**精确暂存本次变更文件，避免误触仓库内其他未提交目录；`.gitignore` 已忽略 `*.pdf` 与 `_*`，仅需对最终 `main.pdf` 使用 `git add -f`**，切勿误提交动辄数十 MB 的原书 PDF）：
   ```bash
   git add -- README.md <PROJECT_NAME>/
   git add -f -- <PROJECT_NAME>/main.pdf
   git commit -m "<做题本名称>：N 道题目、M 章、K 幅 TikZ 题图（一页一题、displaystyle）"
   git push origin main
   ```
   提交信息需包含做题本名称、题目数、章节数、TikZ 图数及核心排版说明。

## 4. 质量验收清单（提交前逐项核对）

- [ ] 题目总数、各章/各题型分布与源数据核对一致（已知缺漏已在项目 `README.md` 说明）
- [ ] 题干纯净：无解答、无答案、无残留 `![](...)`、无栏旁注或孤立图注；矢量符号统一使用 `\vec{...}`，数学模式无裸露汉字/顿号告警
- [ ] 一页一题生效，所有行内公式为 `\displaystyle`（`\everymath{\displaystyle}`）
- [ ] 仅绘制并插入了题干明确引用的 TikZ 题图，`\input{figures/...}` 路径全部存在且无未引用冗余图
- [ ] `xelatex` 两遍编译 0 错误，`main.pdf` 已生成且抽检排版/TikZ 视觉无异常
- [ ] 项目 `README.md` 与根目录 `README.md` 索引均已同步更新，临时文件未误提交（`_work/` 已被 `.gitignore` 忽略）
