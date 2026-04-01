#!/usr/bin/env python3
"""微信聊天记录解析器 - 从 WechatExporter 等工具导出的文件中提取对话"""

import argparse
import re
import sys
from pathlib import Path
from datetime import datetime
from collections import Counter


def parse_txt_format(content: str, target: str) -> list[dict]:
    """解析 WechatExporter txt 格式：{时间} {发送人}: {内容}"""
    messages = []
    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?):\s+(.*)"
    )
    for line in content.split("\n"):
        m = pattern.match(line.strip())
        if m:
            timestamp_str, sender, text = m.groups()
            messages.append({
                "timestamp": timestamp_str,
                "sender": sender.strip(),
                "content": text.strip(),
            })
    return messages


def parse_html_format(content: str, target: str) -> list[dict]:
    """解析 WechatExporter html 格式"""
    messages = []
    msg_pattern = re.compile(
        r'<div class="message".*?>'
        r'.*?<span class="sender">(.*?)</span>'
        r'.*?<span class="time">(.*?)</span>'
        r'.*?<div class="content">(.*?)</div>',
        re.DOTALL,
    )
    for m in msg_pattern.finditer(content):
        sender, timestamp_str, text = m.groups()
        clean_text = re.sub(r"<[^>]+>", "", text).strip()
        if clean_text:
            messages.append({
                "timestamp": timestamp_str.strip(),
                "sender": sender.strip(),
                "content": clean_text,
            })
    return messages


def parse_csv_format(content: str, target: str) -> list[dict]:
    """解析 CSV 格式的聊天记录"""
    import csv
    from io import StringIO

    messages = []
    reader = csv.DictReader(StringIO(content))
    for row in reader:
        sender = row.get("sender") or row.get("发送人") or row.get("from") or ""
        text = row.get("content") or row.get("内容") or row.get("message") or ""
        ts = row.get("timestamp") or row.get("时间") or row.get("time") or ""
        if sender and text:
            messages.append({
                "timestamp": ts.strip(),
                "sender": sender.strip(),
                "content": text.strip(),
            })
    return messages


def filter_messages(messages: list[dict], target: str) -> list[dict]:
    """过滤掉系统消息，保留与目标人物相关的对话"""
    system_keywords = [
        "撤回了一条消息", "recalled a message",
        "加入了群聊", "joined the group",
        "邀请", "invited",
        "修改了群名", "changed the group name",
    ]
    filtered = []
    for msg in messages:
        if any(kw in msg["content"] for kw in system_keywords):
            continue
        if msg["content"] in ("[图片]", "[表情]", "[语音]", "[视频]", "[位置]"):
            continue
        filtered.append(msg)
    return filtered


def analyze_chat_patterns(messages: list[dict], target: str) -> dict:
    """分析聊天模式"""
    target_msgs = [m for m in messages if target in m["sender"]]
    other_msgs = [m for m in messages if target not in m["sender"]]

    analysis = {
        "total_messages": len(messages),
        "target_messages": len(target_msgs),
        "other_messages": len(other_msgs),
        "initiative_ratio": (
            f"{len(target_msgs)}/{len(other_msgs)}"
            if other_msgs
            else "N/A"
        ),
    }

    if target_msgs:
        avg_len = sum(len(m["content"]) for m in target_msgs) / len(target_msgs)
        analysis["avg_message_length"] = round(avg_len, 1)

        emoji_count = sum(
            len(re.findall(r"[\U0001f600-\U0001f9ff]", m["content"]))
            for m in target_msgs
        )
        analysis["emoji_frequency"] = round(emoji_count / len(target_msgs), 2)

    return analysis


def format_output(messages: list[dict], analysis: dict, target: str) -> str:
    """格式化输出"""
    lines = [
        f"# 微信聊天记录分析 - {target}",
        "",
        "## 统计概览",
        f"- 总消息数：{analysis['total_messages']}",
        f"- {target} 发送：{analysis['target_messages']} 条",
        f"- 你发送：{analysis['other_messages']} 条",
        f"- 主动性比例：{analysis['initiative_ratio']}",
    ]
    if "avg_message_length" in analysis:
        lines.append(f"- {target} 平均消息长度：{analysis['avg_message_length']} 字")
        lines.append(f"- Emoji 使用频率：{analysis['emoji_frequency']} 个/条")

    lines.extend(["", "## 聊天记录", ""])
    for msg in messages:
        lines.append(f"[{msg['timestamp']}] {msg['sender']}: {msg['content']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="约会对象的名字/昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    content = file_path.read_text(encoding="utf-8")

    if file_path.suffix == ".html":
        messages = parse_html_format(content, args.target)
    elif file_path.suffix == ".csv":
        messages = parse_csv_format(content, args.target)
    else:
        messages = parse_txt_format(content, args.target)

    if not messages:
        print("Warning: No messages found in file.", file=sys.stderr)
        sys.exit(1)

    messages = filter_messages(messages, args.target)
    analysis = analyze_chat_patterns(messages, args.target)
    output = format_output(messages, analysis, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(f"Parsed {len(messages)} messages, saved to {args.output}")


if __name__ == "__main__":
    main()
