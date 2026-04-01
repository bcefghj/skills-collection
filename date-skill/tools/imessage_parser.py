#!/usr/bin/env python3
"""iMessage 解析器 - 从 macOS chat.db 或导出文件中提取对话"""

import argparse
import sqlite3
import sys
from pathlib import Path
from datetime import datetime, timezone, timedelta


APPLE_EPOCH = datetime(2001, 1, 1, tzinfo=timezone.utc)


def parse_from_chatdb(target: str, limit: int = 1000) -> list[dict]:
    """直接从 macOS chat.db 读取 iMessage"""
    db_path = Path.home() / "Library/Messages/chat.db"
    if not db_path.exists():
        print("Error: chat.db not found. Need Full Disk Access permission.", file=sys.stderr)
        sys.exit(1)

    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()

    query = """
        SELECT
            m.date / 1000000000 as timestamp_sec,
            m.is_from_me,
            m.text,
            h.id as handle_id
        FROM message m
        LEFT JOIN handle h ON m.handle_id = h.ROWID
        WHERE (h.id LIKE ? OR m.text IS NOT NULL)
        ORDER BY m.date DESC
        LIMIT ?
    """

    cursor.execute(query, (f"%{target}%", limit))
    rows = cursor.fetchall()
    conn.close()

    messages = []
    for ts_sec, is_from_me, text, handle_id in reversed(rows):
        if not text:
            continue
        dt = APPLE_EPOCH + timedelta(seconds=ts_sec)
        messages.append({
            "timestamp": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "sender": "我" if is_from_me else target,
            "content": text.strip(),
        })

    return messages


def parse_from_file(file_path: Path, target: str) -> list[dict]:
    """从导出文件中解析 iMessage"""
    import re

    content = file_path.read_text(encoding="utf-8")
    messages = []

    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+"
        r"(From|To|发送|接收):\s*(.*?)\n(.*?)(?=\n\d{4}-|\Z)",
        re.DOTALL,
    )

    for m in pattern.finditer(content):
        ts, direction, contact, text = m.groups()
        sender = target if direction in ("From", "接收") else "我"
        messages.append({
            "timestamp": ts.strip(),
            "sender": sender,
            "content": text.strip(),
        })

    if not messages:
        for line in content.split("\n"):
            line = line.strip()
            if not line:
                continue
            ts_match = re.match(r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.*?):\s+(.*)", line)
            if ts_match:
                ts, sender, text = ts_match.groups()
                messages.append({
                    "timestamp": ts.strip(),
                    "sender": sender.strip(),
                    "content": text.strip(),
                })

    return messages


def format_output(messages: list[dict], target: str) -> str:
    """格式化输出"""
    target_msgs = [m for m in messages if m["sender"] == target]
    my_msgs = [m for m in messages if m["sender"] != target]

    lines = [
        f"# iMessage 聊天记录分析 - {target}",
        "",
        "## 统计概览",
        f"- 总消息数：{len(messages)}",
        f"- {target} 发送：{len(target_msgs)} 条",
        f"- 你发送：{len(my_msgs)} 条",
        "",
        "## 聊天记录",
        "",
    ]
    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="iMessage 解析器")
    parser.add_argument("--file", help="导出文件路径")
    parser.add_argument("--direct", action="store_true", help="直接读取 chat.db")
    parser.add_argument("--target", required=True, help="约会对象的名字/手机号")
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--limit", type=int, default=1000, help="最大消息数")
    args = parser.parse_args()

    if args.direct:
        messages = parse_from_chatdb(args.target, args.limit)
    elif args.file:
        messages = parse_from_file(Path(args.file), args.target)
    else:
        print("Error: Must specify --file or --direct", file=sys.stderr)
        sys.exit(1)

    if not messages:
        print("Warning: No messages found.", file=sys.stderr)
        sys.exit(1)

    output = format_output(messages, args.target)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(f"Parsed {len(messages)} messages, saved to {args.output}")


if __name__ == "__main__":
    main()
