#!/usr/bin/env python3
"""微信聊天记录解析工具

支持 WechatExporter 导出的 txt/html 格式。
"""

import argparse
import re
import sys
from pathlib import Path


def parse_txt(file_path: str, target: str) -> list[dict]:
    """解析 WechatExporter 导出的 txt 格式。

    常见格式：
      2024-01-15 20:30:45 张三: 今晚吃什么
      2024-01-15 20:31:02 李四: 随便
    """
    messages = []
    current_msg = None
    pattern = re.compile(
        r"^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(.+?):\s*(.*)$"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            match = pattern.match(line)
            if match:
                if current_msg:
                    messages.append(current_msg)
                current_msg = {
                    "time": match.group(1),
                    "sender": match.group(2).strip(),
                    "content": match.group(3),
                }
            elif current_msg:
                current_msg["content"] += "\n" + line

    if current_msg:
        messages.append(current_msg)

    return messages


def parse_html(file_path: str, target: str) -> list[dict]:
    """解析 WechatExporter 导出的 html 格式（简易提取）。"""
    messages = []
    content = Path(file_path).read_text(encoding="utf-8")

    msg_pattern = re.compile(
        r'<div[^>]*class="message"[^>]*>.*?'
        r'<span[^>]*class="sender"[^>]*>(.*?)</span>.*?'
        r'<span[^>]*class="time"[^>]*>(.*?)</span>.*?'
        r'<div[^>]*class="content"[^>]*>(.*?)</div>',
        re.DOTALL,
    )

    for match in msg_pattern.finditer(content):
        sender = re.sub(r"<[^>]+>", "", match.group(1)).strip()
        time_str = re.sub(r"<[^>]+>", "", match.group(2)).strip()
        text = re.sub(r"<[^>]+>", "", match.group(3)).strip()
        if text and text not in ("[图片]", "[表情]", "[语音]", "[视频]"):
            messages.append({"time": time_str, "sender": sender, "content": text})

    return messages


def filter_target(messages: list[dict], target: str) -> list[dict]:
    """过滤出目标人物的消息及上下文。"""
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
    parser = argparse.ArgumentParser(description="微信聊天记录解析")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", default="", help="目标人物姓名（过滤用）")
    parser.add_argument("--output", default="/tmp/wechat_out.txt", help="输出文件路径")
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
