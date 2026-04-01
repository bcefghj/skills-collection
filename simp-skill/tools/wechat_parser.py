#!/usr/bin/env python3
"""微信聊天记录解析工具 —— 从导出文件中提取对话内容，分析舔狗指标。"""

import argparse
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_txt_format(content: str, target: str) -> list[dict]:
    """解析 WechatExporter txt 格式：{时间} {发送人}: {内容}"""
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


def parse_html_format(content: str, target: str) -> list[dict]:
    """解析 WechatExporter html 格式"""
    messages = []
    msg_pattern = re.compile(
        r'<div class="message".*?>'
        r'.*?<span class="nickname">(.*?)</span>'
        r'.*?<span class="time">(.*?)</span>'
        r'.*?<div class="content">(.*?)</div>',
        re.DOTALL,
    )
    for match in msg_pattern.finditer(content):
        sender, timestamp, text = match.groups()
        clean_text = re.sub(r"<[^>]+>", "", text).strip()
        if clean_text:
            messages.append({
                "timestamp": timestamp.strip(),
                "sender": sender.strip(),
                "text": clean_text,
                "is_target": target.lower() in sender.lower(),
            })
    return messages


def compute_simp_stats(messages: list[dict]) -> dict:
    """计算舔狗统计数据"""
    target_msgs = [m for m in messages if m["is_target"]]
    user_msgs = [m for m in messages if not m["is_target"]]

    short_replies = [m for m in target_msgs if len(m["text"]) <= 3]
    short_reply_keywords = {"嗯", "哦", "好", "好的", "行", "嗯嗯", "哈哈", "ok", "OK"}
    minimal_replies = [m for m in target_msgs if m["text"] in short_reply_keywords]

    return {
        "total_messages": len(messages),
        "user_messages": len(user_msgs),
        "target_messages": len(target_msgs),
        "message_ratio": (
            f"{len(user_msgs)}:{len(target_msgs)}"
            if target_msgs
            else f"{len(user_msgs)}:0"
        ),
        "short_replies": len(short_replies),
        "minimal_replies": len(minimal_replies),
        "simp_index": (
            round(len(user_msgs) / max(len(target_msgs), 1), 2)
        ),
    }


def format_output(messages: list[dict], stats: dict, target: str) -> str:
    """格式化输出"""
    lines = [
        f"# 微信聊天记录分析 —— {target}",
        "",
        "## 舔狗指标",
        f"- 总消息数：{stats['total_messages']}",
        f"- 你发的：{stats['user_messages']} 条",
        f"- ta回的：{stats['target_messages']} 条",
        f"- 消息比例：{stats['message_ratio']}",
        f"- 舔度指数：{stats['simp_index']}（越高越舔）",
        f"- ta的敷衍回复数：{stats['minimal_replies']} 条",
        "",
        "## 对话内容",
        "",
    ]
    for msg in messages:
        prefix = f"[{msg['timestamp']}] "
        if msg["is_target"]:
            lines.append(f"{prefix}💗 {msg['sender']}: {msg['text']}")
        else:
            lines.append(f"{prefix}🐶 {msg['sender']}: {msg['text']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析 & 舔狗指标分析")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="暗恋对象的名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    filepath = Path(args.file)
    if not filepath.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    content = filepath.read_text(encoding="utf-8")

    if filepath.suffix.lower() in (".html", ".htm"):
        messages = parse_html_format(content, args.target)
    else:
        messages = parse_txt_format(content, args.target)

    if not messages:
        print("Warning: No messages parsed. Check file format.", file=sys.stderr)

    stats = compute_simp_stats(messages)
    output = format_output(messages, stats, args.target)

    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Parsed {len(messages)} messages. Output written to {args.output}")
    print(f"Simp index: {stats['simp_index']}")


if __name__ == "__main__":
    main()
