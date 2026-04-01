#!/usr/bin/env python3
"""iMessage 解析工具 —— 从 chat.db 或导出文件中提取与暗恋对象的对话。"""

import argparse
import sqlite3
import sys
from pathlib import Path
from datetime import datetime


def parse_chatdb(db_path: str, target: str, limit: int = 1000) -> list[dict]:
    """直接从 macOS chat.db 读取 iMessage"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT
        m.date / 1000000000 + 978307200 as timestamp,
        CASE WHEN m.is_from_me = 1 THEN 'Me' ELSE h.id END as sender,
        m.text,
        m.is_from_me
    FROM message m
    LEFT JOIN handle h ON m.handle_id = h.ROWID
    WHERE h.id LIKE ? OR m.is_from_me = 1
    ORDER BY m.date DESC
    LIMIT ?
    """

    messages = []
    try:
        cursor.execute(query, (f"%{target}%", limit))
        for row in cursor.fetchall():
            ts, sender, text, is_from_me = row
            if text:
                messages.append({
                    "timestamp": datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M"),
                    "sender": sender or "Unknown",
                    "text": text,
                    "is_target": not is_from_me,
                })
    except sqlite3.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
    finally:
        conn.close()

    messages.reverse()
    return messages


def parse_export_file(filepath: str, target: str) -> list[dict]:
    """解析导出的文本文件"""
    import re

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
        f"# iMessage 聊天记录 —— {target}",
        "",
        f"- 总消息数：{len(messages)}",
        f"- 你发的：{user_count} 条",
        f"- ta回的：{target_count} 条",
        f"- 舔度指数：{round(user_count / max(target_count, 1), 2)}",
        "",
        "## 对话内容",
        "",
    ]
    for msg in messages:
        prefix = f"[{msg['timestamp']}] "
        icon = "💗" if msg["is_target"] else "🐶"
        lines.append(f"{prefix}{icon} {msg['sender']}: {msg['text']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="iMessage 解析 & 舔狗分析")
    parser.add_argument("--file", help="导出文件路径")
    parser.add_argument("--direct", action="store_true", help="直接读取本机 chat.db")
    parser.add_argument("--target", required=True, help="暗恋对象的名字或手机号")
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--limit", type=int, default=1000, help="最大消息数")
    args = parser.parse_args()

    if args.direct:
        db_path = Path.home() / "Library/Messages/chat.db"
        if not db_path.exists():
            print("Error: chat.db not found. Need Full Disk Access.", file=sys.stderr)
            sys.exit(1)
        messages = parse_chatdb(str(db_path), args.target, args.limit)
    elif args.file:
        if not Path(args.file).exists():
            print(f"Error: File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        messages = parse_export_file(args.file, args.target)
    else:
        print("Error: Provide --file or --direct", file=sys.stderr)
        sys.exit(1)

    output = format_output(messages, args.target)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Parsed {len(messages)} messages. Output: {args.output}")


if __name__ == "__main__":
    main()
