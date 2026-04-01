#!/usr/bin/env python3
"""
微信聊天记录解析工具
支持 WechatExporter 导出的 txt/html 格式
"""

import argparse
import re
import os
import sys
from pathlib import Path


def parse_txt(file_path: str, target_name: str) -> list[dict]:
    """解析 WechatExporter 导出的 txt 格式"""
    messages = []
    pattern = re.compile(r"^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?):\s+(.+)$")

    with open(file_path, "r", encoding="utf-8") as f:
        current_msg = None
        for line in f:
            line = line.rstrip("\n")
            match = pattern.match(line)
            if match:
                if current_msg:
                    messages.append(current_msg)
                current_msg = {
                    "time": match.group(1),
                    "sender": match.group(2).strip(),
                    "content": match.group(3).strip(),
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
    """解析 WechatExporter 导出的 html 格式（简单正则，不依赖 bs4）"""
    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    msg_pattern = re.compile(
        r'class="nickname"[^>]*>([^<]+)</.*?'
        r'class="time"[^>]*>([^<]+)</.*?'
        r'class="content"[^>]*>(.*?)</div>',
        re.DOTALL,
    )

    for match in msg_pattern.finditer(content):
        sender = match.group(1).strip()
        time_str = match.group(2).strip()
        msg_content = re.sub(r"<[^>]+>", "", match.group(3)).strip()

        if msg_content:
            messages.append({
                "time": time_str,
                "sender": sender,
                "content": msg_content,
            })

    if target_name:
        target_lower = target_name.lower()
        messages = [
            m for m in messages if target_lower in m["sender"].lower()
        ]

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [f"# {target_name} 的聊天记录（共 {len(messages)} 条）\n"]

    for msg in messages:
        lines.append(f"[{msg['time']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="解析微信聊天记录")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", default="", help="目标人物姓名（过滤）")
    parser.add_argument("--output", default="/tmp/wechat_out.txt", help="输出文件路径")
    args = parser.parse_args()

    file_path = args.file
    if not os.path.exists(file_path):
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    ext = Path(file_path).suffix.lower()
    if ext == ".html" or ext == ".htm":
        messages = parse_html(file_path, args.target)
    else:
        messages = parse_txt(file_path, args.target)

    output = format_output(messages, args.target or "全部")

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
