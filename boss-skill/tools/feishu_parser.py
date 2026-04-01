#!/usr/bin/env python3
"""飞书消息导出解析器

支持格式：
- 飞书导出的 JSON 文件
- 飞书导出的 TXT 文件（格式：时间 发送人: 内容）
- 飞书导出的 HTML 文件

用法：
    python3 feishu_parser.py --file <path> --target <name> --output <output_path>
"""

import argparse
import json
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_json_export(file_path: str, target_name: str) -> list[dict]:
    """解析飞书 JSON 导出文件"""
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = []

    if isinstance(data, list):
        items = data
    elif isinstance(data, dict):
        items = data.get("messages", data.get("data", []))
    else:
        return messages

    for item in items:
        sender = item.get("sender", item.get("from", item.get("name", "")))
        content = item.get("content", item.get("text", item.get("message", "")))
        timestamp = item.get("timestamp", item.get("time", item.get("create_time", "")))

        if isinstance(content, dict):
            content = content.get("text", str(content))

        if target_name and target_name not in str(sender):
            continue

        if content and str(content).strip():
            messages.append({
                "sender": str(sender),
                "content": str(content).strip(),
                "timestamp": str(timestamp),
            })

    return messages


def parse_txt_export(file_path: str, target_name: str) -> list[dict]:
    """解析飞书 TXT 导出文件（格式：时间 发送人: 内容）"""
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


def parse_html_export(file_path: str, target_name: str) -> list[dict]:
    """解析飞书 HTML 导出文件"""
    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    text = re.sub(r"<[^>]+>", "\n", content)
    text = re.sub(r"\n{3,}", "\n\n", text)

    pattern = re.compile(
        r"(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"
    )

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        match = pattern.match(line)
        if match:
            timestamp, sender, msg = match.groups()
            if target_name and target_name not in sender:
                continue
            if msg.strip():
                messages.append({
                    "sender": sender.strip(),
                    "content": msg.strip(),
                    "timestamp": timestamp,
                })

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [
        f"# {target_name} 的飞书消息记录",
        f"# 共 {len(messages)} 条消息",
        f"# 解析时间：{datetime.now().isoformat()}",
        "",
    ]

    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="飞书消息导出解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--target", required=True, help="目标人物姓名")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    suffix = file_path.suffix.lower()
    if suffix == ".json":
        messages = parse_json_export(str(file_path), args.target)
    elif suffix in (".txt", ".text"):
        messages = parse_txt_export(str(file_path), args.target)
    elif suffix in (".html", ".htm"):
        messages = parse_html_export(str(file_path), args.target)
    else:
        print(f"尝试以 TXT 格式解析：{suffix}", file=sys.stderr)
        messages = parse_txt_export(str(file_path), args.target)

    output = format_output(messages, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
