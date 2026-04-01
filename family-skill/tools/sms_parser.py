#!/usr/bin/env python3
"""
短信记录解析器

支持格式：
- Android SMS Backup & Restore XML 导出
- CSV 格式导出
- 纯文本格式
"""

import argparse
import re
import sys
import os
import xml.etree.ElementTree as ET
from datetime import datetime


def parse_xml(file_path: str, target_name: str) -> list[dict]:
    messages = []

    tree = ET.parse(file_path)
    root = tree.getroot()

    for sms in root.iter("sms"):
        contact = sms.get("contact_name", sms.get("address", ""))
        body = sms.get("body", "")
        date_str = sms.get("readable_date", sms.get("date", ""))
        msg_type = sms.get("type", "1")

        if body:
            sender = contact if msg_type == "1" else "我"
            messages.append(
                {"timestamp": date_str, "sender": sender, "content": body}
            )

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m
            for m in messages
            if target_lower in m["sender"].lower() or m["sender"] == "我"
        ]

    return messages


def parse_csv(file_path: str, target_name: str) -> list[dict]:
    import csv

    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sender = row.get("sender", row.get("from", row.get("address", "")))
            content = row.get("content", row.get("body", row.get("message", "")))
            timestamp = row.get("timestamp", row.get("date", row.get("time", "")))

            if content:
                messages.append(
                    {
                        "timestamp": str(timestamp),
                        "sender": str(sender),
                        "content": str(content),
                    }
                )

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m
            for m in messages
            if target_lower in m["sender"].lower() or m["sender"] == "我"
        ]

    return messages


def parse_txt(file_path: str, target_name: str) -> list[dict]:
    messages = []
    pattern = re.compile(
        r"(\d{4}[-/]\d{1,2}[-/]\d{1,2}\s+\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?):\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            match = pattern.match(line)
            if match:
                timestamp_str, sender, content = match.groups()
                messages.append(
                    {
                        "timestamp": timestamp_str.strip(),
                        "sender": sender.strip(),
                        "content": content.strip(),
                    }
                )

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m
            for m in messages
            if target_lower in m["sender"].lower() or m["sender"] == "我"
        ]

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    lines = []
    lines.append(f"# 与{target_name}的短信记录")
    lines.append(f"# 共 {len(messages)} 条消息")
    lines.append(f"# 解析时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="短信记录解析器")
    parser.add_argument("--file", required=True, help="短信记录文件路径")
    parser.add_argument("--target", required=True, help="亲人的姓名或昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"错误：文件不存在 - {args.file}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.file)[1].lower()

    if ext == ".xml":
        messages = parse_xml(args.file, args.target)
    elif ext == ".csv":
        messages = parse_csv(args.file, args.target)
    else:
        messages = parse_txt(args.file, args.target)

    output = format_output(messages, args.target)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：共 {len(messages)} 条消息，已写入 {args.output}")


if __name__ == "__main__":
    main()
