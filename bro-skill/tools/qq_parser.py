#!/usr/bin/env python3
"""QQ 聊天记录解析工具

支持 QQ 导出的 txt/html 格式。
"""

import argparse
import re
import sys
from pathlib import Path


def parse_txt(file_path: str, target: str) -> list[dict]:
    """解析 QQ 导出的 txt 格式。

    常见格式 1：
      2024-01-15 20:30:45 张三(12345678)
      今晚吃什么

    常见格式 2：
      张三(12345678) 2024-01-15 20:30:45
      今晚吃什么

    常见格式 3（新版）：
      2024-01-15 20:30:45 张三
      今晚吃什么
    """
    messages = []
    current_msg = None

    patterns = [
        re.compile(
            r"^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(.+?)(?:\((\d+)\))?\s*$"
        ),
        re.compile(
            r"^(.+?)(?:\((\d+)\))?\s+(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s*$"
        ),
    ]

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            matched = False

            for i, pattern in enumerate(patterns):
                match = pattern.match(line)
                if match:
                    if current_msg:
                        messages.append(current_msg)
                    if i == 0:
                        time_str = match.group(1)
                        sender = match.group(2).strip()
                    else:
                        sender = match.group(1).strip()
                        time_str = match.group(3)
                    current_msg = {
                        "time": time_str,
                        "sender": sender,
                        "content": "",
                    }
                    matched = True
                    break

            if not matched and current_msg is not None:
                if line.strip():
                    if current_msg["content"]:
                        current_msg["content"] += "\n" + line.strip()
                    else:
                        current_msg["content"] = line.strip()

    if current_msg and current_msg["content"]:
        messages.append(current_msg)

    return messages


def parse_html(file_path: str, target: str) -> list[dict]:
    """解析 QQ 导出的 html 格式（简易提取）。"""
    messages = []
    content = Path(file_path).read_text(encoding="utf-8")

    msg_pattern = re.compile(
        r"<tr>.*?"
        r"<td[^>]*>(.*?)</td>.*?"
        r"<td[^>]*>(.*?)</td>.*?"
        r"<td[^>]*>(.*?)</td>.*?"
        r"</tr>",
        re.DOTALL,
    )

    for match in msg_pattern.finditer(content):
        sender = re.sub(r"<[^>]+>", "", match.group(1)).strip()
        time_str = re.sub(r"<[^>]+>", "", match.group(2)).strip()
        text = re.sub(r"<[^>]+>", "", match.group(3)).strip()
        if text and sender:
            messages.append({"time": time_str, "sender": sender, "content": text})

    return messages


def filter_target(messages: list[dict], target: str) -> list[dict]:
    if not target:
        return messages

    target_lower = target.lower()
    result = []
    for i, msg in enumerate(messages):
        if target_lower in msg["sender"].lower():
            start = max(0, i - 2)
            end = min(len(messages), i + 3)
            for j in range(start, end):
                if messages[j] not in result:
                    result.append(messages[j])
    return result


def format_output(messages: list[dict]) -> str:
    lines = []
    for msg in messages:
        lines.append(f"[{msg['time']}] {msg['sender']}: {msg['content']}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="QQ 聊天记录解析")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", default="", help="目标人物姓名（过滤用）")
    parser.add_argument("--output", default="/tmp/qq_out.txt", help="输出文件路径")
    args = parser.parse_args()

    file_path = args.file
    if not Path(file_path).exists():
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    if file_path.endswith(".html") or file_path.endswith(".htm"):
        messages = parse_html(file_path, args.target)
    else:
        messages = parse_txt(file_path, args.target)

    if args.target:
        messages = filter_target(messages, args.target)

    output = format_output(messages)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
