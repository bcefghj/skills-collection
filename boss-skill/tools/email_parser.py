#!/usr/bin/env python3
"""邮件解析器

支持格式：
- .eml 文件
- .mbox 文件

用法：
    python3 email_parser.py --file <path> --target <name> --output <output_path>
"""

import argparse
import email
import email.policy
import mailbox
import sys
from pathlib import Path
from datetime import datetime


def parse_eml(file_path: str, target_name: str) -> list[dict]:
    """解析单个 .eml 文件"""
    messages = []

    with open(file_path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=email.policy.default)

    sender = msg.get("From", "")
    subject = msg.get("Subject", "")
    date = msg.get("Date", "")

    if target_name and target_name not in sender:
        return messages

    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                try:
                    body = part.get_content()
                except Exception:
                    body = str(part.get_payload(decode=True), "utf-8", errors="replace")
                break
    else:
        try:
            body = msg.get_content()
        except Exception:
            body = str(msg.get_payload(decode=True), "utf-8", errors="replace")

    if body.strip():
        messages.append({
            "sender": sender,
            "subject": subject,
            "content": body.strip(),
            "timestamp": date,
        })

    return messages


def parse_mbox(file_path: str, target_name: str) -> list[dict]:
    """解析 .mbox 文件"""
    messages = []
    mbox = mailbox.mbox(file_path)

    for msg in mbox:
        sender = msg.get("From", "")
        subject = msg.get("Subject", "")
        date = msg.get("Date", "")

        if target_name and target_name not in str(sender):
            continue

        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    payload = part.get_payload(decode=True)
                    if payload:
                        body = payload.decode("utf-8", errors="replace")
                    break
        else:
            payload = msg.get_payload(decode=True)
            if payload:
                body = payload.decode("utf-8", errors="replace")

        if body.strip():
            messages.append({
                "sender": str(sender),
                "subject": str(subject),
                "content": body.strip(),
                "timestamp": str(date),
            })

    return messages


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = [
        f"# {target_name} 的邮件记录",
        f"# 共 {len(messages)} 封邮件",
        f"# 解析时间：{datetime.now().isoformat()}",
        "",
    ]

    for msg in messages:
        lines.append(f"--- 邮件 ---")
        lines.append(f"发件人: {msg['sender']}")
        lines.append(f"主题: {msg['subject']}")
        lines.append(f"时间: {msg['timestamp']}")
        lines.append(f"正文:")
        lines.append(msg["content"])
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="邮件解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--target", required=True, help="目标人物姓名")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"错误：文件不存在 {file_path}", file=sys.stderr)
        sys.exit(1)

    suffix = file_path.suffix.lower()
    if suffix == ".mbox":
        messages = parse_mbox(str(file_path), args.target)
    else:
        messages = parse_eml(str(file_path), args.target)

    output = format_output(messages, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"解析完成：{len(messages)} 封邮件 → {args.output}")


if __name__ == "__main__":
    main()
