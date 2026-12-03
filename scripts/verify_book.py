#!/usr/bin/env python3
"""Verify problem-solving book structure, LaTeX hygiene, TikZ refs, and OCR outputs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SOLUTION_MARKERS = ("【解】", "【证】", "【解答】", "【论证】")
INPUT_FIG_RE = re.compile(r"\\input\{(figures/[^}]+)\}")
PROBLEM_RE = re.compile(r"\\begin\{problem\}")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", re.DOTALL)
MD_IMG_RE = re.compile(r"!\[[^\]]*\]\([^)]+\)")


def check_book(book_dir: Path, mode: str) -> int:
    """Run all checks on book_dir and return 0 if all pass, 1 otherwise."""
    errors: list[str] = []
    warnings: list[str] = []

    if not book_dir.is_dir():
        print(f"[FAIL] 目录不存在: {book_dir}")
        return 1

    # 1. Core files
    for rel in ("main.tex", "preamble.tex", "README.md", "main.pdf"):
        if not (book_dir / rel).is_file():
            errors.append(f"缺少核心文件: {rel}")

    preamble_path = book_dir / "preamble.tex"
    if preamble_path.is_file():
        preamble_text = preamble_path.read_text(encoding="utf-8", errors="replace")
        if r"\everymath{\displaystyle}" not in preamble_text:
            errors.append("preamble.tex 缺少 \\everymath{\\displaystyle}")
        if "problem" not in preamble_text:
            errors.append("preamble.tex 未定义 problem 环境")

    # 2. Chapters & LaTeX hygiene
    chapters_dir = book_dir / "chapters"
    chapter_files = sorted(chapters_dir.glob("*.tex")) if chapters_dir.is_dir() else []
    if not chapter_files:
        errors.append("chapters/ 目录下未找到 .tex 文件")

    total_problems = 0
    referenced_figs: set[Path] = set()

    for tex_path in chapter_files:
        text = tex_path.read_text(encoding="utf-8", errors="replace")
        rel_name = tex_path.relative_to(book_dir).as_posix()

        total_problems += len(PROBLEM_RE.findall(text))

        for marker in SOLUTION_MARKERS:
            if marker in text:
                errors.append(f"{rel_name} 疑似残留解答标记: {marker}")

        if MD_IMG_RE.search(text):
            errors.append(f"{rel_name} 残留 Markdown 图片链接 ![](...)")

        if r"\includegraphics" in text:
            errors.append(f"{rel_name} 包含 \\includegraphics（应全部改用 TikZ 重绘）")

        if r"\tag{" in text:
            errors.append(f"{rel_name} 残留 \\tag{{...}}")

        for m in INLINE_MATH_RE.finditer(text):
            if "、" in m.group(1):
                errors.append(f"{rel_name} 行内公式 $...$ 内含中文顿号 '、'")
                break

        for fig_rel in INPUT_FIG_RE.findall(text):
            fig_path = (book_dir / fig_rel).resolve()
            if not fig_path.is_file():
                errors.append(f"{rel_name} 引用的 TikZ 文件不存在: {fig_rel}")
            else:
                referenced_figs.add(fig_path)

    if total_problems == 0:
        errors.append("chapters/*.tex 中未统计到任何 \\begin{problem}")

    # 3. Unreferenced TikZ figures
    figures_dir = book_dir / "figures"
    if figures_dir.is_dir():
        all_figs = {p.resolve() for p in figures_dir.rglob("*.tex")}
        unused_figs = sorted(all_figs - referenced_figs)
        if unused_figs:
            warnings.append(
                f"figures/ 中存在 {len(unused_figs)} 个未被 chapters/ 引用的 .tex 文件"
            )

    # 4. Mode B OCR checks
    if mode.upper() == "B":
        ocr_dir = book_dir / "ocr"
        if not ocr_dir.is_dir():
            errors.append("方式 B 缺少 <PROJECT_NAME>/ocr/ 目录")
        else:
            md_files = list(ocr_dir.rglob("*.md"))
            if not md_files:
                errors.append("方式 B 的 ocr/ 目录下未找到任何 .md 文件（扫描文字须以 Markdown 存放）")
            txt_files = list(ocr_dir.rglob("*.txt"))
            if txt_files:
                warnings.append(
                    f"ocr/ 下存在 {len(txt_files)} 个 .txt 文件，请确认扫描文字正文均已以 .md 存放"
                )

    # 5. Optional PDF page count check via PyMuPDF
    pdf_pages: int | None = None
    main_pdf = book_dir / "main.pdf"
    if main_pdf.is_file():
        try:
            try:
                import pymupdf as fitz  # type: ignore
            except ImportError:
                import fitz  # type: ignore

            with fitz.open(main_pdf) as doc:
                pdf_pages = len(doc)
            if total_problems > 0 and pdf_pages < total_problems + 2:
                warnings.append(
                    f"main.pdf 页数 ({pdf_pages}) 少于 封面+目录+题数 ({total_problems + 2})"
                )
        except ImportError:
            pass
        except Exception as exc:
            errors.append(f"读取 main.pdf 失败: {exc}")

    # Summary output
    print(f"=== 做题本验收报告: {book_dir.name} (mode={mode.upper()}) ===")
    print(f"章节文件数: {len(chapter_files)} | 题目总数: {total_problems} | 引用 TikZ 图数: {len(referenced_figs)}")
    if pdf_pages is not None:
        print(f"main.pdf 总页数: {pdf_pages}")

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if errors:
        print(f"验收未通过：共 {len(errors)} 项错误。")
        return 1

    print("验收通过：0 项错误。")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Problem-Solving-Book project quality.")
    parser.add_argument("project_dir", help="做题本目录路径（如 格里菲斯电动力学导论做题本）")
    parser.add_argument("--mode", choices=["A", "B", "a", "b"], default="A", help="源数据读取方式（A 或 B）")
    args = parser.parse_args()
    return check_book(Path(args.project_dir), args.mode)


if __name__ == "__main__":
    sys.exit(main())
