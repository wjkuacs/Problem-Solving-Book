# 题源与识别记录

原书为 301 页扫描 PDF。根据目录、正文例题标记与章末题位置，选取 113 个 PDF 页面，以 region 模式识别。

- `source_region/`：本次批量识别的原始 Markdown、JSON 及页面图。
- `trial_region/`：正式批量前的真实页面试跑。
- `problem_manifest.json`：284 道题的校订文本、原书页码和题号映射。
- `figure_manifest.json`：题目与 TikZ 文件的对应关系；椭圆规尺图在关联例题中复用。
- `run_record.json`：源文件指纹、运行参数、GPU 预检结果与计数。

OCR 原始结果保留不覆盖；校订体现在 LaTeX 源文件及题目清单中。
