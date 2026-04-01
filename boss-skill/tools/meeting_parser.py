#!/usr/bin/env python3
"""会议纪要解析器

支持格式：
- 飞书妙记导出（TXT/MD）
- 腾讯会议纪要导出
- Notion/语雀笔记导出（MD）
- 任意 Markdown/TXT 格式的会议记录

用法：
    python3 meeting_parser.py --file <path> --target <name> --output <output_path>
"""

import argparse
import json
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_meeting_notes(file_path: str, target_name: str) -> list[dict]:
    """解析会议纪要文件，提取目标人物的发言"""
    meetings = []

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    meeting_blocks = re.split(r"(?=^#{1,2}\s+)", content, flags=re.MULTILINE)
    if len(meeting_blocks) <= 1:
        meeting_blocks = re.split(r"(?=^---+$)", content, flags=re.MULTILINE)
    if len(meeting_blocks) <= 1:
        meeting_blocks = [content]

    for block in meeting_blocks:
        block = block.strip()
        if not block:
            continue

        title_match = re.match(r"^#{1,2}\s+(.+)", block)
        title = title_match.group(1) if title_match else "未命名会议"

        date_match = re.search(
            r"(\d{4}[-/]\d{2}[-/]\d{2}(?:\s+\d{2}:\d{2}(?::\d{2})?)?)", block
        )
        date = date_match.group(1) if date_match else ""

        target_quotes = []

        speaker_pattern = re.compile(
            rf"(?:^|\n)\s*(?:【)?{re.escape(target_name)}(?:】)?[:：]\s*(.+?)(?=\n\s*(?:【)?[\u4e00-\u9fff]{{1,10}}(?:】)?[:：]|\n\n|\Z)",
            re.DOTALL,
        )
        for match in speaker_pattern.finditer(block):
            quote = match.group(1).strip()
            if quote:
                target_quotes.append(quote)

        if not target_quotes and target_name in block:
            for line in block.split("\n"):
                if target_name in line:
                    cleaned = re.sub(
                        rf".*{re.escape(target_name)}[:：]?\s*", "", line
                    ).strip()
                    if cleaned:
                        target_quotes.append(cleaned)

        if target_quotes:
            meetings.append({
                "title": title,
                "date": date,
                "quotes": target_quotes,
                "full_context": block[:500],
            })

    return meetings


def format_output(meetings: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [
        f"# {target_name} 的会议发言记录",
        f"# 共 {len(meetings)} 场会议",
        f"# 解析时间：{datetime.now().isoformat()}",
        "",
    ]

    for meeting in meetings:
        lines.append(f"## {meeting['title']}")
        if meeting["date"]:
            lines.append(f"日期：{meeting['date']}")
        lines.append("")
        for quote in meeting["quotes"]:
            lines.append(f"  > {target_name}: {quote}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="会议纪要解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--target", required=True, help="目标人物姓名")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    meetings = parse_meeting_notes(str(file_path), args.target)
    output = format_output(meetings, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：{len(meetings)} 场会议 → {args.output}")


if __name__ == "__main__":
    main()
