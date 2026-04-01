#!/usr/bin/env python3
"""iMessage / 短信解析工具

支持直接读取 macOS chat.db 或导出文件。
"""

import argparse
import csv
import os
import re
import sqlite3
import sys
from pathlib import Path


def parse_chat_db(target: str, limit: int = 2000) -> list[dict]:
    """直接读取 macOS 的 chat.db（需要 Full Disk Access）。"""
    db_path = os.path.expanduser("~/Library/Messages/chat.db")
    if not os.path.exists(db_path):
        print("错误：找不到 chat.db，请确认 Full Disk Access 权限", file=sys.stderr)
        sys.exit(1)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT
        datetime(m.date/1000000000 + 978307200, 'unixepoch', 'localtime') as time,
        CASE WHEN m.is_from_me = 1 THEN '我' ELSE COALESCE(h.id, '未知') END as sender,
        m.text
    FROM message m
    LEFT JOIN handle h ON m.handle_id = h.ROWID
    WHERE m.text IS NOT NULL AND m.text != ''
    """

    if target:
        query += f" AND (h.id LIKE '%{target}%' OR m.is_from_me = 1)"

    query += f" ORDER BY m.date DESC LIMIT {limit}"

    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    messages = []
    for row in reversed(rows):
        messages.append({"time": row[0], "sender": row[1], "content": row[2]})

    return messages


def parse_export_file(file_path: str, target: str) -> list[dict]:
    """解析导出的聊天记录文件（txt/csv）。"""
    messages = []

    if file_path.endswith(".csv"):
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                time_str = row.get("date", row.get("time", row.get("Date", "")))
                sender = row.get("sender", row.get("from", row.get("Sender", "")))
                content = row.get("text", row.get("message", row.get("Text", "")))
                if content:
                    messages.append(
                        {"time": time_str, "sender": sender, "content": content}
                    )
    else:
        pattern = re.compile(
            r"^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(.+?):\s*(.*)$"
        )
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                match = pattern.match(line.strip())
                if match:
                    messages.append(
                        {
                            "time": match.group(1),
                            "sender": match.group(2),
                            "content": match.group(3),
                        }
                    )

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
    parser = argparse.ArgumentParser(description="iMessage / 短信解析")
    parser.add_argument("--file", default="", help="导出文件路径（与 --direct 二选一）")
    parser.add_argument(
        "--direct", action="store_true", help="直接读取 macOS chat.db"
    )
    parser.add_argument("--target", default="", help="目标人物手机号或姓名")
    parser.add_argument(
        "--output", default="/tmp/imessage_out.txt", help="输出文件路径"
    )
    parser.add_argument("--limit", type=int, default=2000, help="最大消息条数")
    args = parser.parse_args()

    if args.direct:
        messages = parse_chat_db(args.target, args.limit)
    elif args.file:
        if not Path(args.file).exists():
            print(f"错误：文件不存在 {args.file}", file=sys.stderr)
            sys.exit(1)
        messages = parse_export_file(args.file, args.target)
    else:
        print("错误：请指定 --file 或 --direct", file=sys.stderr)
        sys.exit(1)

    if args.target:
        messages = filter_target(messages, args.target)

    output = format_output(messages)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
