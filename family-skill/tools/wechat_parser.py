#!/usr/bin/env python3
"""
微信聊天记录解析器

支持格式：
- WechatExporter 导出的 txt 文件（格式：{时间} {发送人}: {内容}）
- WechatExporter 导出的 html 文件
- 其他微信备份工具导出的 txt/csv
"""

import argparse
import re
import sys
import os
from datetime import datetime


def parse_txt(file_path: str, target_name: str) -> list[dict]:
    messages = []
    pattern = re.compile(
        r"(\d{4}[-/]\d{1,2}[-/]\d{1,2}\s+\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?):\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        current_msg = None
        for line in f:
            line = line.rstrip("\n")
            match = pattern.match(line)
            if match:
                if current_msg:
                    messages.append(current_msg)
                timestamp_str, sender, content = match.groups()
                current_msg = {
                    "timestamp": timestamp_str.strip(),
                    "sender": sender.strip(),
                    "content": content.strip(),
                }
            elif current_msg and line.strip():
                current_msg["content"] += "\n" + line.strip()

        if current_msg:
            messages.append(current_msg)

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m for m in messages if target_lower in m["sender"].lower()
        ]

    return messages


def parse_html(file_path: str, target_name: str) -> list[dict]:
    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    msg_pattern = re.compile(
        r'<div class="message"[^>]*>.*?'
        r'<span class="nickname"[^>]*>(.*?)</span>.*?'
        r'<span class="time"[^>]*>(.*?)</span>.*?'
        r'<div class="message-text"[^>]*>(.*?)</div>',
        re.DOTALL,
    )

    for match in msg_pattern.finditer(content):
        sender, timestamp, text = match.groups()
        sender = re.sub(r"<[^>]+>", "", sender).strip()
        timestamp = re.sub(r"<[^>]+>", "", timestamp).strip()
        text = re.sub(r"<[^>]+>", "", text).strip()

        if text and not text.startswith("["):
            messages.append(
                {"timestamp": timestamp, "sender": sender, "content": text}
            )

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m for m in messages if target_lower in m["sender"].lower()
        ]

    return messages


def parse_csv(file_path: str, target_name: str) -> list[dict]:
    import csv

    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sender = row.get("sender", row.get("NickName", row.get("name", "")))
            content = row.get("content", row.get("Message", row.get("message", "")))
            timestamp = row.get(
                "timestamp", row.get("Time", row.get("time", row.get("date", "")))
            )

            if content and not content.startswith("["):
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
            m for m in messages if target_lower in m["sender"].lower()
        ]

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    lines = []
    lines.append(f"# 与{target_name}的聊天记录")
    lines.append(f"# 共 {len(messages)} 条消息")
    lines.append(f"# 解析时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="亲人的姓名或昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"错误：文件不存在 - {args.file}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.file)[1].lower()

    if ext == ".html" or ext == ".htm":
        messages = parse_html(args.file, args.target)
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
