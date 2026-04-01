#!/usr/bin/env python3
"""短信解析器 - 从 Android SMS Backup 或其他导出文件中提取短信对话"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime


def parse_xml_format(content: str, target: str) -> list[dict]:
    """解析 SMS Backup & Restore XML 格式"""
    messages = []
    root = ET.fromstring(content)

    for sms in root.iter("sms"):
        address = sms.get("address", "")
        body = sms.get("body", "")
        date_ms = sms.get("date", "0")
        msg_type = sms.get("type", "1")  # 1=received, 2=sent

        if not body:
            continue

        dt = datetime.fromtimestamp(int(date_ms) / 1000)
        sender = target if msg_type == "1" else "我"

        messages.append({
            "timestamp": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "sender": sender,
            "content": body.strip(),
        })

    return messages


def parse_csv_format(content: str, target: str) -> list[dict]:
    """解析 CSV 格式的短信记录"""
    import csv
    from io import StringIO

    messages = []
    reader = csv.DictReader(StringIO(content))

    for row in reader:
        sender_field = row.get("type") or row.get("类型") or row.get("direction") or ""
        body = row.get("body") or row.get("内容") or row.get("message") or ""
        ts = row.get("date") or row.get("时间") or row.get("timestamp") or ""

        if not body:
            continue

        is_received = sender_field.lower() in ("1", "received", "收到", "incoming")
        sender = target if is_received else "我"

        messages.append({
            "timestamp": ts.strip(),
            "sender": sender,
            "content": body.strip(),
        })

    return messages


def parse_txt_format(content: str, target: str) -> list[dict]:
    """解析纯文本格式"""
    messages = []
    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.*?):\s+(.*)"
    )

    for line in content.split("\n"):
        m = pattern.match(line.strip())
        if m:
            ts, sender, text = m.groups()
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
        f"# 短信记录分析 - {target}",
        "",
        "## 统计概览",
        f"- 总消息数：{len(messages)}",
        f"- {target} 发送：{len(target_msgs)} 条",
        f"- 你发送：{len(my_msgs)} 条",
        "",
        "## 短信记录",
        "",
    ]

    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="短信解析器")
    parser.add_argument("--file", required=True, help="短信文件路径")
    parser.add_argument("--target", required=True, help="约会对象的名字/手机号")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    content = file_path.read_text(encoding="utf-8")

    if file_path.suffix == ".xml":
        messages = parse_xml_format(content, args.target)
    elif file_path.suffix == ".csv":
        messages = parse_csv_format(content, args.target)
    else:
        messages = parse_txt_format(content, args.target)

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
