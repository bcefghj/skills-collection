#!/usr/bin/env python3
"""短信解析工具 —— 从导出文件中提取短信记录。"""

import argparse
import re
import sys
from pathlib import Path


def parse_sms_file(filepath: str, target: str) -> list[dict]:
    """解析短信导出文件"""
    content = Path(filepath).read_text(encoding="utf-8")
    messages = []

    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?):\s+(.*)"
    )
    for line in content.split("\n"):
        match = pattern.match(line.strip())
        if match:
            timestamp, sender, text = match.groups()
            messages.append({
                "timestamp": timestamp,
                "sender": sender.strip(),
                "text": text.strip(),
                "is_target": target.lower() in sender.lower(),
            })
    return messages


def format_output(messages: list[dict], target: str) -> str:
    """格式化输出"""
    target_count = sum(1 for m in messages if m["is_target"])
    user_count = len(messages) - target_count

    lines = [
        f"# 短信记录 —— {target}",
        "",
        f"- 总消息数：{len(messages)}",
        f"- 你发的：{user_count} 条",
        f"- ta回的：{target_count} 条",
        "",
        "## 内容",
        "",
    ]
    for msg in messages:
        icon = "💗" if msg["is_target"] else "🐶"
        lines.append(f"[{msg['timestamp']}] {icon} {msg['sender']}: {msg['text']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="短信记录解析")
    parser.add_argument("--file", required=True, help="短信导出文件路径")
    parser.add_argument("--target", required=True, help="暗恋对象的名字或手机号")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    messages = parse_sms_file(args.file, args.target)
    output = format_output(messages, args.target)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Parsed {len(messages)} messages. Output: {args.output}")


if __name__ == "__main__":
    main()
