#!/usr/bin/env python3
"""微信聊天记录解析器

支持格式：
- WechatExporter 导出的 txt 文件
- WechatExporter 导出的 html 文件
- 其他微信备份工具导出的 txt/csv
"""

import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path


def parse_txt(file_path: str, target_name: str) -> list[dict]:
    """解析 WechatExporter txt 格式"""
    messages = []
    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?):\s+(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            match = pattern.match(line)
            if match:
                timestamp, sender, content = match.groups()
                messages.append(
                    {
                        "timestamp": timestamp,
                        "sender": sender.strip(),
                        "content": content.strip(),
                        "is_target": target_name.lower() in sender.lower(),
                    }
                )

    return messages


def parse_html(file_path: str, target_name: str) -> list[dict]:
    """解析 WechatExporter html 格式"""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("需要安装 beautifulsoup4: pip3 install beautifulsoup4", file=sys.stderr)
        sys.exit(1)

    messages = []
    with open(file_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    for msg_div in soup.find_all("div", class_=re.compile(r"message")):
        sender_elem = msg_div.find(class_=re.compile(r"sender|nickname|name"))
        content_elem = msg_div.find(class_=re.compile(r"content|text|body"))
        time_elem = msg_div.find(class_=re.compile(r"time|date|timestamp"))

        if sender_elem and content_elem:
            sender = sender_elem.get_text(strip=True)
            content = content_elem.get_text(strip=True)
            timestamp = time_elem.get_text(strip=True) if time_elem else ""

            messages.append(
                {
                    "timestamp": timestamp,
                    "sender": sender,
                    "content": content,
                    "is_target": target_name.lower() in sender.lower(),
                }
            )

    return messages


def parse_csv(file_path: str, target_name: str) -> list[dict]:
    """解析 CSV 格式的聊天记录"""
    import csv

    messages = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sender = row.get("sender", row.get("发送人", row.get("name", "")))
            content = row.get("content", row.get("内容", row.get("message", "")))
            timestamp = row.get("time", row.get("时间", row.get("timestamp", "")))

            if sender and content:
                messages.append(
                    {
                        "timestamp": timestamp,
                        "sender": sender.strip(),
                        "content": content.strip(),
                        "is_target": target_name.lower() in sender.lower(),
                    }
                )

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = []
    lines.append(f"# 微信聊天记录 — {target_name}")
    lines.append(f"# 总消息数：{len(messages)}")
    target_msgs = [m for m in messages if m["is_target"]]
    lines.append(f"# {target_name} 的消息数：{len(target_msgs)}")
    lines.append("")

    for msg in messages:
        marker = "→" if msg["is_target"] else " "
        lines.append(f"{marker} [{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="闺蜜的名字/昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = args.file
    if not os.path.exists(file_path):
        print(f"文件不存在：{file_path}", file=sys.stderr)
        sys.exit(1)

    ext = Path(file_path).suffix.lower()
    if ext == ".html" or ext == ".htm":
        messages = parse_html(file_path, args.target)
    elif ext == ".csv":
        messages = parse_csv(file_path, args.target)
    else:
        messages = parse_txt(file_path, args.target)

    if not messages:
        print("未找到任何消息记录", file=sys.stderr)
        sys.exit(1)

    output = format_output(messages, args.target)

    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ 解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
