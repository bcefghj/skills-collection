#!/usr/bin/env python3
"""
学习资料解析工具
支持 Word (.docx)、PowerPoint (.pptx)、纯文本等格式
PDF 和图片由 Claude Read 工具原生支持，不在此工具处理范围
"""

import argparse
import os
import sys
from pathlib import Path


def parse_docx(file_path: str) -> str:
    """解析 Word 文档"""
    try:
        from docx import Document
    except ImportError:
        return f"⚠️ 需要安装 python-docx：pip3 install python-docx\n请改用 PDF 格式上传，或直接用 Read 工具读取。"

    doc = Document(file_path)
    lines = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            if para.style.name.startswith("Heading"):
                level = para.style.name[-1] if para.style.name[-1].isdigit() else "1"
                lines.append(f"{'#' * int(level)} {text}")
            else:
                lines.append(text)

    for table in doc.tables:
        lines.append("\n| " + " | ".join(cell.text.strip() for cell in table.rows[0].cells) + " |")
        lines.append("| " + " | ".join("---" for _ in table.rows[0].cells) + " |")
        for row in table.rows[1:]:
            lines.append("| " + " | ".join(cell.text.strip() for cell in row.cells) + " |")
        lines.append("")

    return "\n".join(lines)


def parse_pptx(file_path: str) -> str:
    """解析 PowerPoint 文档"""
    try:
        from pptx import Presentation
    except ImportError:
        return f"⚠️ 需要安装 python-pptx：pip3 install python-pptx\n请改用 PDF 格式上传，或直接用 Read 工具读取。"

    prs = Presentation(file_path)
    lines = []

    for i, slide in enumerate(prs.slides, 1):
        lines.append(f"\n## 第 {i} 页\n")
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    text = para.text.strip()
                    if text:
                        lines.append(text)

    return "\n".join(lines)


def parse_txt(file_path: str) -> str:
    """解析纯文本文件"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def parse_csv(file_path: str) -> str:
    """解析 CSV 文件为 Markdown 表格"""
    import csv

    lines = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if not rows:
        return "（空文件）"

    lines.append("| " + " | ".join(rows[0]) + " |")
    lines.append("| " + " | ".join("---" for _ in rows[0]) + " |")
    for row in rows[1:]:
        lines.append("| " + " | ".join(row) + " |")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="解析学习资料")
    parser.add_argument("--file", required=True, help="文件路径")
    parser.add_argument("--output", default="/tmp/material_out.txt", help="输出文件路径")
    args = parser.parse_args()

    file_path = args.file
    if not os.path.exists(file_path):
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    ext = Path(file_path).suffix.lower()

    parsers = {
        ".docx": parse_docx,
        ".pptx": parse_pptx,
        ".txt": parse_txt,
        ".md": parse_txt,
        ".csv": parse_csv,
    }

    parse_fn = parsers.get(ext)
    if not parse_fn:
        print(f"不支持的格式：{ext}。请使用 Read 工具直接读取（支持 PDF/图片）。", file=sys.stderr)
        sys.exit(1)

    output = f"# 学习资料：{os.path.basename(file_path)}\n\n"
    output += parse_fn(file_path)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成 → {args.output}")


if __name__ == "__main__":
    main()
