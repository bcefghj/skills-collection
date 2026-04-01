#!/usr/bin/env python3
"""钉钉消息导出解析器

支持格式：
- 钉钉导出的 TXT 文件
- 钉钉导出的 CSV 文件

用法：
    python3 dingtalk_parser.py --file <path> --target <name> --output <output_path>
"""

import argparse
import csv
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_txt_export(file_path: str, target_name: str) -> list[dict]:
    """解析钉钉 TXT 导出文件"""
    messages = []
    pattern = re.compile(
        r"(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            match = pattern.match(line)
            if match:
                timestamp, sender, content = match.groups()
                if target_name and target_name not in sender:
                    continue
                if content.strip():
                    messages.append({
                        "sender": sender.strip(),
                        "content": content.strip(),
                        "timestamp": timestamp,
                    })

    return messages


def parse_csv_export(file_path: str, target_name: str) -> list[dict]:
    """解析钉钉 CSV 导出文件"""
    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sender = row.get("sender", row.get("发送人", row.get("from", "")))
            content = row.get("content", row.get("消息内容", row.get("message", "")))
            timestamp = row.get("timestamp", row.get("时间", row.get("time", "")))

            if target_name and target_name not in str(sender):
                continue

            if content and str(content).strip():
                messages.append({
                    "sender": str(sender).strip(),
                    "content": str(content).strip(),
                    "timestamp": str(timestamp),
                })

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [
        f"# {target_name} 的钉钉消息记录",
        f"# 共 {len(messages)} 条消息",
        f"# 解析时间：{datetime.now().isoformat()}",
        "",
    ]

    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="钉钉消息导出解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--target", required=True, help="目标人物姓名")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    suffix = file_path.suffix.lower()
    if suffix == ".csv":
        messages = parse_csv_export(str(file_path), args.target)
    else:
        messages = parse_txt_export(str(file_path), args.target)

    output = format_output(messages, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
