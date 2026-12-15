# 做题本构建工作流（Agent 执行手册）

> **PDF / 图片识别优先级**：处理 PDF 或图片时**优先使用本机 Xiaomi-OCR-0（§0.1）**；仅当 Xiaomi-OCR-0 不可用（服务无法访问、依赖缺失、GPU 或上下文预检失败等）时，才切换到 **PyMuPDF 原有文字层提取 + Windows 内置 OCR 备用方案（§0.2）**。

<!-- BEGIN XIAOMI_OCR_GPU_POLICY -->
## 0.1 Xiaomi-OCR-0 强制运行入口（默认首选，每次 Agent 运行必读）

本节是本仓库 Xiaomi-OCR-0 的执行规则；与本文其他位置的旧启动方式、OCR 两并发建议冲突时，以本节为准。每次 Agent 进入仓库都必须读取本节。方式 B 及所有 PDF/图片识别任务**优先使用 Xiaomi-OCR-0** 并执行以下流程；仅在 Xiaomi-OCR-0 不可用时，才按 §0.2 切换到 PyMuPDF 与 Windows OCR 备用方案。已有现成可靠 `md/`（方式 A）的任务直接提取，无需为了使用 GPU 而额外 OCR。

### 固定入口与分工

- **Xiaomi-OCR-0 唯一批处理入口**：仓库内 `scripts/xiaomi_ocr/Run-OCR.ps1`。不得运行旧的 `_work/shuyousheng_scan/start_ollama.py`、各书旧 `ocr_pages.py` / `batch_ocr.py`，不得另写绕过入口的直接模型调用。需要适配区域清单、跨页题或其他项目时，应在统一入口内扩展并验证；不能自行退回旧脚本。
- **CPU**：单个生产线程提前渲染后续 PDF 页面，最多预取两页；版面分析使用 `XIAOMI_OCR_LAYOUT_DEVICE=cpu`。当前实现不预取下一页的版面分析和区域裁剪，不得把它描述为已经实现。
- **GPU**：Xiaomi-OCR-0 推理使用 RTX 3050 4GB。当前电脑已验证的默认后端是 **Ollama Vulkan**，不是 CUDA；CUDA 曾在预热时报 `device kernel image is invalid`。不得擅自切换 CUDA、升级驱动或替换模型来掩盖问题。
- **模型**：复用 `longwayxu/xiaomi-ocr-0:bf16`；原有模型缓存和依赖位于 `_work/shuyousheng_scan/`，不得清理。原始项目位于 `D:\Program Files\Xiaomi-OCR-0`。不重复下载、不擅自换量化版本。
- **并发与内存**：`XIAOMI_OCR_CONCURRENCY=1`、新服务 `OLLAMA_NUM_PARALLEL=1`、上下文 `8192`、每区域默认输出上限 `4096`、模型保留 `30m`。**两页预取不等于两个 OCR 并发请求**；全局只允许一个 Agent/批处理占用推理服务，其他 Agent 等待，不得并行启动多份入口争抢显存。
- 官方已安装传输函数曾固定使用 `32768` 上下文；统一入口在当前 Python 进程内绑定为 `8192`。只设置 `OLLAMA_CONTEXT_LENGTH` 不足以完成配置，禁止省略统一入口。

### 每次识别前的强制检查

1. 检查统一入口、现有 Python、模型缓存和 MCP 源码存在。路径或依赖缺失时停止 Xiaomi-OCR-0 并记录具体原因；可按 §0.2 改用 Windows OCR，不得静默切换 Xiaomi 后端。
2. 用入口启动或复用回环服务；模型预加载后检查 `/api/ps`：对应模型 `context_length=8192`、`size_vram/size >= 0.95`。这是加载位置检查，不代表 GPU 利用率或已验证识别质量。检查失败必须阻止批处理，禁止静默 CPU 回退。
3. 首次使用或环境变更后，先对含公式、插图的少量真实页试跑，核对 Markdown 完整性、截断错误、版面分割与设备信息，再扩大批量。每次 OCR 运行保留参数、源文件指纹与失败记录。
4. 端口已有其他服务时不强停、不覆盖其配置。无法验证 GPU 和上下文时，排查占用或使用空闲端口，例如 `-Port 11435`。GPU 不可用时记录具体错误；不得将 Xiaomi-OCR-0 静默降级到 CPU，可按 §0.2 使用已授权的独立 Windows OCR 备用工具。

### 调用示例（PowerShell，仓库根目录）

```powershell
& .\scripts\xiaomi_ocr\Run-OCR.ps1 `
  -Pdf 'D:\Work\临时区\力学-舒幼生.pdf' `
  -Pages '11-13,20' `
  -Output 'D:\Work\Problem-Solving-Book\舒幼生力学_做题本\ocr\gpu_pipeline'
```

`-Pages` 使用从 1 开始的 PDF 文件页码。默认 `-Mode region`；手写、不规则排版等确有需要时显式指定 `-Mode page`。region 失败不得静默伪装为 region 成功；保留 MCP 返回的真实 mode/回退原因并复核。

识别得到的 `.md`、`.json`、渲染 `.png`、错误记录全部放在对应做题本 `<PROJECT_NAME>/ocr/<源文件或批次>/` 中。按源文件 SHA256 和识别参数复用缓存；配置不匹配时改用新子目录，禁止覆盖已经校对的结果。截断、空响应和失败项不得标为成功；重跑只跳过指纹与参数匹配的成功页。

运行入口的日志位于 `scripts/xiaomi_ocr/runtime/`；这是服务日志，不是教材识别产出，不提交。每次会话收尾记录实际后端、GPU 检查结果、成功/失败/缓存数量，不得把历史测试速度当作当前测速。

运行规则写入 AGENTS.md 后约束遵守本文件的 Agent；它不能替代运行时检查，也不能保证不读取本文件的外部工具会自动使用此流程。
<!-- END XIAOMI_OCR_GPU_POLICY -->

## 0.2 Xiaomi-OCR-0 不可用时：PyMuPDF 与 Windows 内置 OCR 备用方案

用户已授权：仅当 Xiaomi-OCR-0 因服务无法访问、依赖缺失、GPU 或上下文预检失败等原因**不可用**时，记录故障并切换到本节备用方案继续，不必再询问。此备用方案先尝试用 PyMuPDF 提取 PDF 已有文字层，再对扫描页或文字层错漏页使用独立的 Windows 系统识别器；不依赖 Ollama，实际处理器类型未测定，并非将 Xiaomi-OCR-0 降级到 CPU；不得把它标成 Xiaomi-OCR-0 或声称通过 GPU 检查。也不得通过规避环境权限限制来访问回环服务。

### 备用一：PyMuPDF 提取 PDF 原有文字层

若 PDF 含有原有文字层，可先用 `pymupdf.open` 读取书签与页数，提取原有文字层并渲染原页核对：

```powershell
python scripts/pymupdf_extract/extract_text.py `
  --pdf 'D:\Work\Problem-Solving-Book\书名做题本\原书.pdf' `
  --pages '104-111,130' `
  --output 'D:\Work\Problem-Solving-Book\书名做题本\md\pymupdf_text_layer_batch1'
```

页码从 1 开始，提取结果按页保存为未校对的 Markdown，并记录 PDF SHA-256、页码、PyMuPDF 版本、提取参数和空页情况；同参数成功产物可复用，参数冲突或缺失元数据时不要覆盖已有内容。`get_text` 仅提取 PDF **已有文字层**，不是图片 OCR：PDF 是扫描件或文字层错漏时，使用下方 Windows OCR；即便文字层非空，也必须对照 PyMuPDF 渲染的原图核对题号、公式、段落、跨页及引用图。不得将无法核实的公式当作正确结果。各页扫描图可按原流程保存在做题本的 `ocr/`，临时视觉核对图可放 `_work/`。

### 备用二：Windows 内置 OCR 识别扫描页

- **唯一备用入口**：`python scripts/windows_ocr/ocr_pdf.py --pdf <原书.pdf> --pages <页码> --output <做题本>/ocr/<批次>`。它使用 Windows PowerShell 5.1、Windows.Media.Ocr 和系统已安装的简体中文 OCR 语言包（`zh-Hans-CN`），以 PyMuPDF 渲染页面；不需要本地网络服务或新下载模型。支持 PDF 和单张图片：PDF 使用 `--pdf` 和 `--pages`，页码从 1 开始，可使用 `104-111,130` 的格式；图片使用 `--image <图片路径>` 并省略 `--pages`，按原图分辨率识别。运行前确认依赖和语言包，失败时记录具体错误。
- **产物和缓存**：每页（或单张图片）在做题本 `ocr/` 中保存 PNG、原始识别文本及词框 JSON、中文文本 `.md`；JSON 含原书 SHA-256、页码、语言、缩放比例、执行时间和状态。匹配的成功项才可复用，参数不同时必须使用新目录。失败、空结果、缺失元数据或缺失成功产物均不得标记成功或覆盖已校对文件。PDF 默认缩放倍数为 2；根据页面情况使用 `--scale` 调整，优先对单页试跑。
- **质量限制**：2026-12-15 对 Pathria 原书第 127、186、187 页的离线试跑中，中文段落大体可用，但公式、希腊字母、题号及图表出现明显漏识和错识；识别完成只代表有非空机器结果，不代表题目完整或准确。该工具不能可靠输出 LaTeX 公式或理解图示，不能以其输出直接生成最终题目、不能将草稿称为校对完成。
- **复核与构建**：以原 PDF 清晰页面逐题核对题号、题干、全部公式符号、跨页内容和所引用的原书公式；仅将已核对内容写入 LaTeX。题干引用的图片仍需对照原图用 TikZ 绘制，无法核实的题目标记待处理，不得编造。最终须执行原有编译与验收流程；每次报告备用工具、试跑或批处理的成功/失败/缓存数量及局限。

示例（PowerShell，仓库根目录）：

```powershell
python scripts/windows_ocr/ocr_pdf.py `
  --pdf 'D:\Work\Problem-Solving-Book\书名做题本\原书.pdf' `
  --pages '104-111,130' `
  --output 'D:\Work\Problem-Solving-Book\书名做题本\ocr\windows_ocr_batch1'
```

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
- **题目区边界**：从题号行开始，至首个解答/答案边界标记为止（`【解】`、`【证】`、`【解答】`、`【论证】`、独立成行的 `解` / `证明`、`答案` 等），解答与答案内容**必须剔除**；思考题、随堂练习等题型是否收录严格**按本次 `SCOPE` 执行**。
- **解题标记变体**（MinerU OCR 差异）：
  - 行首 `【解】`、`## 【解】`、空格/括号误识别（`【解   }`）
  - 被解析进公式环境：`\text{【解】}`、`{\mathrm{【解】}}`、`$$` 块内混入 `【解】`
  - 若源数据缺失标记，需结合解答特征词或公式块截断并人工/脚本复核
- **题图归属原则**：
  - **仅保留题干明确引用的插图**（如"如图 x.y 所示"、"见图……"）；未在题干中引用的解答图、结果图一律不收入。
  - MinerU 常把图片与图注排到题号之前或解答区内，需结合图注编号与上下文正确归属。

### 方式 B：使用 OCR 从图片或 PDF 读取
适用于无现成 Markdown、原书为纯扫描 PDF、OCR 质量差、或用户直接提供题目图片/PDF 截图的场景（**优先使用本地 Xiaomi-OCR-0（§0.1）**；仅在 Xiaomi-OCR-0 不可用时，才按 §0.2 切换至 PyMuPDF 原有文字层提取 + Windows OCR 备用方案）：

- **目录定位与预检**：先用 `PyMuPDF`（`fitz`）读取目录（`doc.get_toc()`）与页数；若 Xiaomi-OCR-0 可用，直接通过 §0.1 统一入口识别目录页或题目页；仅在 Xiaomi-OCR-0 不可用时，才按 §0.2 改用 PyMuPDF 提取原有文字层并配合 Windows OCR 兜底。
- **定位清单与区域裁剪（先定位，再 OCR）**：
  - **缩略图筛查 + 局部图核对**：用 `fitz` 读取目录（`doc.get_toc()`）并渲染 PNG 至 `_work/<task>/pages/`，用 `Pillow` 拼成 `4×3` 网格缩略图快速标出候选页；正式题干与题图核对使用清晰局部截图，避免缩略图导致误识别。
  - **题目定位清单**：先建立并核对清单 `题号 → PDF页码 → 题干区域 → 是否跨页 → 引用图号 → 核验状态`，再执行裁剪与 OCR（章末习题通常连续排布，适合批量提取；正文例题零散，适合逐章定位），防止仅靠关键词裁剪漏掉跨页题或模糊标题。
  - **文字与题图分离**：仅裁剪题干区域（边界处保留少量上下文）送入 OCR；题干引用的插图直接裁出清晰局部图供步骤四重绘对照，避免反复识别图中文字。
- **PDF / 图片解析与落盘规范**：
  - **常规印刷体**：Xiaomi-OCR-0 可用时必须通过 §0.1 统一入口使用 region 模式，由官方 MCP 负责版面切分与识别，OCR 推理并发固定为 1；不可用时执行 §0.2 备用方案。不得调用旧脚本绕过设备预检。
  - **手写、古籍、场景文字或不规则排版**：使用 `mode="page"` 整页识别，避免误切分丢失上下文。
  - **全部产出存放于当前做题本目录**：`Xiaomi-OCR-0` 产出的**所有内容**（识别文本、版面切分/区域产物、参数及源文件指纹缓存等）必须统一存放在当前做题本目录 `<PROJECT_NAME>/ocr/` 下（如按页/按章归档），严禁散落至 `_work/` 或其他临时目录。
  - **扫描文字全部以 Markdown 形式存放**：所有经 `Xiaomi-OCR-0` 扫描识别出的文字内容**必须全部以 `.md`（Markdown）文件形式存放**在 `<PROJECT_NAME>/ocr/` 中（保留 LaTeX 公式与表格结构），作为后续切题、清洗和归档的标准文本源；断点缓存索引/指纹等元数据可伴随存放在 `<PROJECT_NAME>/ocr/`，重跑时仅处理新增或失败项；单页异常（如空白页空响应）做 `try/except` 跳过并记录。
- **有限并发与流式流水线**：
  - **有限并发**：严格执行 §0.1：单个 OCR 推理请求，CPU 最多预取两页；不得启动两份批处理竞争显存。
  - **边识别边整理**：后台按章顺序逐项落盘（Python 加 `-u` 无缓冲输出），前台对已落盘完成的章节同步推进脚本切题、格式规范化、TikZ 重绘与 `chapters/chapterN.tex` 生成，严禁空等全书识别完再动手。
- **脚本批处理与最小化上下文**：
  - 脚本负责切题、格式转换、章节生成与数量统计，**只将边界不明、公式异常等疑难条目及对应清晰局部截图交给模型复核**。
  - 工具与脚本日志**只返回摘要**（完成数量、异常题号、文件路径），不打印整章 Markdown、JSON 或完整编译日志，直接减少对话 token。
- **纯净题干清洗与规范**：
  - **纯净题干**：**按本次 `SCOPE` 保留题型，仅剔除解答、证明、答案**以及教材栏旁注（如二维码旁的 `视频：…`、`动画：…` 等）；注意区分**例题标题行**（如 `例 1.2.3-1`）与**图注行**（如 `例 1.2.3-1 图`），防止误拆。
  - **公式与符号规范**：行内公式用 `$...$`、独立公式用 `$$...$$` 或 `\[...\]`，**矢量符号统一使用 `\vec{...}`**（如 `\vec{r}`、`\vec{v}`、`\vec{F}`、`\vec{i}`，注意将 OCR 识别的 `\boldsymbol`/`\bm`/`\mathbf` 矢量或丢失加粗的单位矢量 `i, j, k` 统一规范为 `\vec{...}`；除非用户明确要求黑斜体 `\bm{...}`）；物理单位使用 `\si{...}` 或 `\mathrm{...}`；严禁在 `$...$` 内保留中文顿号 `、`（应拆为 `$A$、$B$`），数学下标中的汉字应使用 `\mbox{\songti ...}`（避免 `\text{...}` 在 `ctexbook` 数学模式下报 `Missing character`）。
  - **表格转换**：将 `Xiaomi-OCR-0` 输出的 HTML `<table>` 转为 LaTeX `tabular`（配合 `booktabs`）。
- **题图同步识别**：对照原 PDF 页面或裁出的清晰局部题图，确认几何关系与标注（去除仅属于解答的辅助受力/分速度标注），直接进入步骤四用 TikZ 重绘。

## 3. 执行步骤

### 步骤一：确认参数与盘点源数据
确认 §1 参数后：
- **双源/多源合编核查**：若同时提供主教材与习题解答，需分别核查两本 PDF 的收录内容（习题解答通常不含教材正文例题），明确各自章节页码范围；若在已有旧版做题本目录上升级重构，先用脚本排查旧版题号跳号、缺失题图（题干提及 `图` 但未插图）与旧版残留扫描图（`figures/*.jpg`、`tikzfigs/`）。
- **方式 A**：将源 Markdown 整理至 `<PROJECT_NAME>/md/`，并用 Python 脚本在 `_work/` 下统计各章题号连续性、缺失解答标记的异常题以及题干引用的插图清单。
- **方式 B**：若源材料为 PDF，先用 `fitz` 预检文本层可靠性、读取目录（`doc.get_toc()`）与页数，并检查 `<PROJECT_NAME>/ocr/` 已有缓存；需要 OCR 的章节渲染页面 PNG 至 `_work/<task>/pages/`，用缩略图总览筛查候选页并建立题目定位清单（题号、页码、题干区域、是否跨页、引用图号）。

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
├── md/               # 原始 Markdown 源数据（方式 A 保留；方式 B 可省略）
└── ocr/              # OCR 全部产出统一存放于此，扫描文字内容以 .md（Markdown）形式保存（方式 B 保留）
```

核心排版约定（参考 `格里菲斯电动力学导论做题本`、`贾起民电磁学_做题本`、`梁灿彬电磁学_做题本`、`物理学大题典_*_做题本`）：
- **文档类**：`\documentclass[11pt, a4paper, oneside, openany]{ctexbook}`
- **封面与目录（统一标准，参考 `格里菲斯电动力学导论做题本/main.tex`）**：
  - 封面使用极简居中 `titlepage`：顶部留白 `\vspace*{.23\textheight}`，主标题 `{\Huge\bfseries <作者及书名>\\[.6em]做题本\par}`，副标题（如 `{\Large 例题与习题\par}`），范围与题数（如 `{\large 第 1--N 章\quad 共 M 题（每页一题）\par}`），底部 `\vfill{\large 姓名：\underline{\hspace{4cm}}\quad 日期：\underline{\hspace{3cm}}\par}`；
  - 目录使用 `\frontmatter\setcounter{tocdepth}{1}\tableofcontents\clearpage\mainmatter`；若一本书同时包含例题、课后习题（或随堂练习、思考题等）多种题型，**每一章都应在正文中划分对应的 `\section{正文例题}`、`\section{课后习题}`**（及相应题型 `\section`），确保目录层级清晰列出各章下的题型分布。
- **行内公式与防重叠行距**：`preamble.tex`（或 `main.tex` 导言区）中设置 `\everymath{\displaystyle}`，保证分式、积分、求和等清晰易读；同时必须设置 `\setlength{\lineskiplimit}{5pt}` 与 `\setlength{\lineskip}{5pt}`（保持常规正文 `\linespread` 约为 `1.08`–`1.15`，不额外拉大独立公式环境 `equation`/`align`/`\[...\]`/`array` 的行距），仅在文本行内因高大 `\displaystyle` 公式导致行间净空不足时自动插入 `5pt` 间距，防止公式与相邻文字行重叠。
- **一页一题环境**：使用 `tcolorbox` 标题栏 + `\clearpage ... \vfill ... \clearpage` 的 `problem` 环境（含 `\pdfbookmark[2]` 导航书签），留足演算空白
- **TikZ 与单位宏包**：加载 `tikz`、`pgfplots`（`compat=1.18`）、`circuitikz`、`siunitx`、`esint`、`bm`、`booktabs` 等，并定义常用物理/电路箭头与填充样式

### 步骤三：提取与清洗题干

#### 方式 A（Python 脚本提取与清洗）
编写提取脚本（存入 `_work/`），输出结构化题干数据与异常报告：

1. **精准截断解答**：识别所有 `【解】`/`解`/`证明` 变体，处理跨行数学块内的误入标记；**按本次 `SCOPE` 保留题型，仅剔除解答和答案**。
2. **修复 OCR 与排版瑕疵**：
   - 修复断行导致的错误题号识别或题号与上题解答同行混排问题；
   - 将 HTML `<table>` 转为 LaTeX `tabular`（配合 `booktabs`）；
   - 统一数学环境（避免文本模式误转义 `\frac` 等命令，正确转义文本中的 `% & # _ { } ~ ^`）；
   - 移除题目公式中的 `\tag{...}`，避免编译报错或冗余编号；
   - 移除 Markdown 图片链接 `![](...)` 与孤立图注残片。
3. **缺漏校验**：检查每章题号是否连贯，输出缺题/无解标记清单并对照原书 PDF 核实。

#### 方式 B（OCR 提取与清洗）
按以下 6 步流水线执行（脚本负责批处理与日志摘要，模型只处理异常）：

1. **预检**：用 `fitz` 抽查正文页判断是否存在可靠文本层（有则直接提取，仅扫描区域走 OCR），读取目录与页数，并检查 `<PROJECT_NAME>/ocr/` 已有的 Markdown 产出与缓存指纹。
2. **定位**：对需 OCR 页用缩略图总览筛查候选页，建立并核对题目定位清单（`题号 → PDF页码 → 题干区域 → 是否跨页 → 引用图号 → 核验状态`）；将题干区域（边界保留少量上下文）与待重绘题图分开裁剪。
3. **试跑**：先选少量含复杂公式、跨页题与插图的典型页面小批量试跑，验证 OCR、Markdown 落盘格式、切题规则与缓存结构后再扩大至全书。
4. **流水线**：Xiaomi-OCR-0 可用时通过 §0.1 统一入口，以单 OCR 请求和 CPU 两页预取执行 OCR；不可用时执行 §0.2。将 `Xiaomi-OCR-0` 的**全部产出统一保存至 `<PROJECT_NAME>/ocr/`，其中所有扫描识别的文字内容均以 `.md`（Markdown）形式存放**；脚本基于 `<PROJECT_NAME>/ocr/*.md` 自动完成切题（按 `SCOPE` 保留题型、仅剔除解答和答案及栏旁注）、跨页拼接、HTML `<table>` 转 `tabular`、`\vec` 与公式规范化（无 `\tag{...}`、无数学模式中文顿号与裸汉字下标），每完成一章便同步生成 `chapters/chapterN.tex` 与重绘 TikZ 题图（脚本仅输出完成数量、异常题号与文件路径摘要）。
5. **异常复核**：模型只读取脚本标记出的边界不明、公式异常或疑似漏题条目及对应清晰局部截图进行复核修正（如 `3t\vec{i}` 误识为 `3ui`、速率 `v_0` 误识为 `\nu_0` 等）。
6. **统一验收**：脚本校验题号连续性、跨页完整性、`\input{figures/...}` 图引用及与目录/总题数的一致性，确认无误后进入步骤五执行双遍编译。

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
   - 运行统一验收脚本 `python scripts/verify_book.py <PROJECT_NAME>`（方式 B 加 `--mode B`），确保退出码为 `0`；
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
- [ ] 一页一题（或按需两题一页）生效，所有行内公式为 `\displaystyle`（`\everymath{\displaystyle}`），且已设置 `\lineskiplimit`/`\lineskip`（`\ge 5pt`）防止行内高公式与相邻文本行重叠
- [ ] 仅绘制并插入了题干明确引用的 TikZ 题图，`\input{figures/...}` 路径全部存在且无未引用冗余图
- [ ] 若采用方式 B，`Xiaomi-OCR-0` 的全部产出均存放在 `<PROJECT_NAME>/ocr/` 内，且扫描识别的文字内容全部以 `.md`（Markdown）形式保存
- [ ] `xelatex` 两遍编译 0 错误，`main.pdf` 已生成且抽检排版/TikZ 视觉无异常
- [ ] 已通过 `python scripts/verify_book.py <PROJECT_NAME>`（方式 B 加 `--mode B`）自动验收（0 项错误）
- [ ] 项目 `README.md` 与根目录 `README.md` 索引均已同步更新，临时文件未误提交（`_work/` 已被 `.gitignore` 忽略）
