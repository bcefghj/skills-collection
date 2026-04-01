#!/usr/bin/env python3
"""iMessage / 短信解析器

支持 macOS chat.db 直接读取和导出文件解析。

用法：
    python3 imessage_parser.py --file export.txt --target "小美" --output /tmp/imessage_out.txt
    python3 imessage_parser.py --direct --target "+8613800000000" --output /tmp/imessage_out.txt
"""

import argparse
import re
import sqlite3
import sys
from pathlib import Path
from datetime import datetime


def parse_chat_db(target: str, output_path: str) -> list[dict]:
    """直接读取 macOS chat.db"""
    db_path = Path.home() / "Library/Messages/chat.db"
    if not db_path.exists():
        print(f"chat.db 不存在：{db_path}", file=sys.stderr)
        print("需要 Full Disk Access 权限", file=sys.stderr)
        sys.exit(1)

    messages = []
    try:
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()

        query = """
        SELECT
            m.date / 1000000000 + 978307200 as timestamp,
            m.is_from_me,
            m.text,
            h.id as handle_id
        FROM message m
        LEFT JOIN handle h ON m.handle_id = h.ROWID
        WHERE h.id LIKE ? OR h.id LIKE ?
        ORDER BY m.date ASC
        """

        cursor.execute(query, (f"%{target}%", f"%{target}%"))

        for row in cursor.fetchall():
            ts, is_from_me, text, handle_id = row
            if not text:
                continue

            dt = datetime.fromtimestamp(ts)
            messages.append({
                "timestamp": dt.strftime("%Y-%m-%d %H:%M:%S"),
                "sender": "我" if is_from_me else handle_id,
                "content": text,
                "is_from_me": bool(is_from_me),
            })

        conn.close()
    except Exception as e:
        print(f"读取 chat.db 失败：{e}", file=sys.stderr)
        sys.exit(1)

    return messages


def parse_export_file(file_path: str, target: str) -> list[dict]:
    """解析导出的文本文件"""
    messages = []

    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        current_msg = None
        for line in f:
            line = line.strip()
            if not line:
                if current_msg:
                    messages.append(current_msg)
                    current_msg = None
                continue

            match = pattern.match(line)
            if match:
                if current_msg:
                    messages.append(current_msg)
                timestamp, sender, content = match.groups()
                current_msg = {
                    "timestamp": timestamp,
                    "sender": sender.strip(),
                    "content": content.strip(),
                }
            elif current_msg:
                current_msg["content"] += "\n" + line

        if current_msg:
            messages.append(current_msg)

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [
        f"# iMessage/短信 聊天记录解析结果",
        f"# 目标：{target_name}",
        f"# 总消息数：{len(messages)}",
        f"# 解析时间：{datetime.now().isoformat()}",
        "",
    ]

    for msg in messages:
        is_target = (
            target_name.lower() in msg["sender"].lower()
            or msg.get("is_from_me") is False
        )
        prefix = "【她】" if is_target else "【你】"
        lines.append(f"[{msg['timestamp']}] {prefix} {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="iMessage/短信解析器")
    parser.add_argument("--file", help="导出文件路径")
    parser.add_argument("--direct", action="store_true", help="直接读取本机 chat.db")
    parser.add_argument("--target", required=True, help="目标人姓名/号码")
    parser.add_argument("--output", required=True, help="输出文件路径")

    args = parser.parse_args()

    if args.direct:
        messages = parse_chat_db(args.target, args.output)
    elif args.file:
        if not Path(args.file).exists():
            print(f"文件不存在：{args.file}", file=sys.stderr)
            sys.exit(1)
        messages = parse_export_file(args.file, args.target)
    else:
        print("请指定 --file 或 --direct", file=sys.stderr)
        sys.exit(1)

    output = format_output(messages, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")

    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
