# Source extraction and verification

The supplied PDF has a usable embedded text layer. English problem statements were extracted from that layer, and mathematical notation was reconstructed and checked against the original rendered pages. No Xiaomi-OCR-0 batch was run; there is no OCR backend or GPU-residency measurement for this task.

The Markdown files in this directory preserve the cleaned English statements and LaTeX mathematics used by the workbook. The source PDF is retained locally and is not included in the publication commit. `manifest.json` records original PDF locations and all direct equation references. Equation-reference fragments are kept separately under `references/` with their original equation numbers.
