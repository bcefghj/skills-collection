#!/usr/bin/env python3
"""短信解析器"""

import argparse
import os
import re
import sys


def parse_sms(file_path: str, target: str) -> list[tuple]:
    """解析短信导出文件"""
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
                messages.append((timestamp, sender.strip(), content.strip()))

    return messages


def main():
    parser = argparse.ArgumentParser(description="短信解析器")
    parser.add_argument("--file", required=True, help="短信导出文件路径")
    parser.add_argument("--target", required=True, help="闺蜜的手机号或名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"文件不存在：{args.file}", file=sys.stderr)
        sys.exit(1)

    messages = parse_sms(args.file, args.target)

    lines = [
        f"# 短信记录 — {args.target}",
        f"# 总消息数：{len(messages)}",
        "",
    ]
    for timestamp, sender, content in messages:
        is_target = args.target.lower() in sender.lower()
        marker = "→" if is_target else " "
        lines.append(f"{marker} [{timestamp}] {sender}: {content}")

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ 解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
