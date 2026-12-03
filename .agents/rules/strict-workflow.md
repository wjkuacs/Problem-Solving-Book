# 做题本构建硬性红线（不可违反）

在执行任何做题本新建、提取、重构或编译任务时，必须严格遵守 [AGENTS.md](../../AGENTS.md) 流程与以下铁律：

1. **先确认参数再动手**：开始前必须向用户确认 `PROJECT_NAME`、`INPUT_MODE`（方式 A / 方式 B）、`SOURCE_DIRS`、`PROBLEMS_PER_PAGE`（默认 `1`）与 `SCOPE`，不得擅自猜测或跳步。
2. **方式 B（Xiaomi-OCR-0）落盘规范**：
   - `Xiaomi-OCR-0` 产出的**全部内容**必须统一存放在 `<PROJECT_NAME>/ocr/` 下，严禁散落至 `_work/` 或其他临时目录。
   - 扫描识别出的文字内容**必须全部以 `.md`（Markdown）文件形式存放**于 `<PROJECT_NAME>/ocr/` 中。
3. **题干纯净与排版规范**：
   - 严格按 `SCOPE` 收录题型，**必须剔除**解答、证明、答案、栏旁注与孤立图注。
   - 严禁保留 `![](...)`、原书扫描图（`\includegraphics`）或 `\tag{...}`；所有题干插图使用纯 TikZ 重绘至 `figures/chapterN/`。
   - 矢量符号统一用 `\vec{...}`；`preamble.tex` 必须设置 `\everymath{\displaystyle}`；数学模式 `$...$` 内严禁出现中文顿号 `、` 或裸露汉字下标。
4. **必须通过双遍编译与脚本门禁**：
   - 完成后必须在 `<PROJECT_NAME>/` 执行两遍 `xelatex -interaction=nonstopmode -halt-on-error main.tex`（0 错误），并用 `fitz` 抽检 PDF 页面。
   - 提交前必须运行 `python scripts/verify_book.py <PROJECT_NAME>`（方式 B 加 `--mode B`）且返回退出码 `0`。
5. **精确提交**：仅暂存本次变更文件（`README.md`、`<PROJECT_NAME>/` 及 `git add -f -- <PROJECT_NAME>/main.pdf`），严禁误提交其他未修改/未跟踪目录或原书大体积 PDF。
