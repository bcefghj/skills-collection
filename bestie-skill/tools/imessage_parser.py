#!/usr/bin/env python3
"""iMessage 解析器

支持：
- 直接读取 macOS chat.db（需要 Full Disk Access）
- 解析导出的文本文件
"""

import argparse
import os
import re
import sys
from pathlib import Path


def parse_direct(target: str, output: str):
    """直接读取 macOS iMessage 数据库"""
    import sqlite3

    db_path = os.path.expanduser("~/Library/Messages/chat.db")
    if not os.path.exists(db_path):
        print(f"chat.db 不存在：{db_path}", file=sys.stderr)
        print("请确保有 Full Disk Access 权限", file=sys.stderr)
        sys.exit(1)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT
        datetime(m.date/1000000000 + 978307200, 'unixepoch', 'localtime') as timestamp,
        CASE WHEN m.is_from_me = 1 THEN '我' ELSE COALESCE(h.id, '未知') END as sender,
        m.text as content
    FROM message m
    LEFT JOIN handle h ON m.handle_id = h.ROWID
    WHERE m.text IS NOT NULL
        AND (h.id LIKE ? OR h.id LIKE ?)
    ORDER BY m.date
    """

    cursor.execute(query, (f"%{target}%", f"%{target}%"))
    rows = cursor.fetchall()
    conn.close()

    lines = [f"# iMessage 聊天记录 — {target}", f"# 总消息数：{len(rows)}", ""]
    for timestamp, sender, content in rows:
        if content:
            marker = "→" if sender != "我" else " "
            lines.append(f"{marker} [{timestamp}] {sender}: {content}")

    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ 解析完成：{len(rows)} 条消息 → {output}")


def parse_file(file_path: str, target: str, output: str):
    """解析导出的 iMessage 文本文件"""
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

    lines = [f"# iMessage 聊天记录 — {target}", f"# 总消息数：{len(messages)}", ""]
    for timestamp, sender, content in messages:
        is_target = target.lower() in sender.lower()
        marker = "→" if is_target else " "
        lines.append(f"{marker} [{timestamp}] {sender}: {content}")

    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ 解析完成：{len(messages)} 条消息 → {output}")


def main():
    parser = argparse.ArgumentParser(description="iMessage 解析器")
    parser.add_argument("--file", help="导出的聊天记录文件路径")
    parser.add_argument("--direct", action="store_true", help="直接读取本机 chat.db")
    parser.add_argument("--target", required=True, help="闺蜜的手机号或名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if args.direct:
        parse_direct(args.target, args.output)
    elif args.file:
        if not os.path.exists(args.file):
            print(f"文件不存在：{args.file}", file=sys.stderr)
            sys.exit(1)
        parse_file(args.file, args.target, args.output)
    else:
        print("请指定 --file 或 --direct", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
