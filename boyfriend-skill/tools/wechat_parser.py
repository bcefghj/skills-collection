#!/usr/bin/env python3
"""微信聊天记录解析器

支持 WechatExporter 等工具导出的 txt/html 文件。
从聊天记录中提取对话，过滤系统消息。

用法：
    python3 wechat_parser.py --file chat.txt --target "小美" --output /tmp/wechat_out.txt
"""

import argparse
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_txt(file_path: str, target_name: str) -> list[dict]:
    """解析 WechatExporter 导出的 txt 格式"""
    messages = []
    current_msg = None

    # 常见格式：2024-01-15 14:30:22 张三: 消息内容
    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8") as f:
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
                if is_system_message(content):
                    current_msg = None
                    continue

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


def parse_html(file_path: str, target_name: str) -> list[dict]:
    """解析 WechatExporter 导出的 html 格式"""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("需要安装 beautifulsoup4: pip3 install beautifulsoup4", file=sys.stderr)
        sys.exit(1)

    messages = []
    with open(file_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    for msg_div in soup.find_all("div", class_="message"):
        sender_el = msg_div.find(class_="nickname") or msg_div.find(class_="sender")
        content_el = msg_div.find(class_="content") or msg_div.find(class_="text")
        time_el = msg_div.find(class_="time") or msg_div.find(class_="timestamp")

        if not content_el:
            continue

        sender = sender_el.get_text(strip=True) if sender_el else "Unknown"
        content = content_el.get_text(strip=True)
        timestamp = time_el.get_text(strip=True) if time_el else ""

        if is_system_message(content):
            continue

        messages.append({
            "timestamp": timestamp,
            "sender": sender,
            "content": content,
        })

    return messages


SYSTEM_PATTERNS = [
    r"撤回了一条消息",
    r"加入了群聊",
    r"退出了群聊",
    r"修改了群名",
    r"你已添加了",
    r"以上是打招呼的内容",
    r"\[系统消息\]",
    r"\[红包\]",
    r"\[转账\]",
    r"<msg>",
]


def is_system_message(content: str) -> bool:
    """判断是否为系统消息"""
    for pattern in SYSTEM_PATTERNS:
        if re.search(pattern, content):
            return True
    return False


def format_output(messages: list[dict], target_name: str) -> str:
    """格式化输出"""
    lines = []
    lines.append(f"# 微信聊天记录解析结果")
    lines.append(f"# 目标：{target_name}")
    lines.append(f"# 总消息数：{len(messages)}")
    lines.append(f"# 解析时间：{datetime.now().isoformat()}")
    lines.append("")

    target_count = 0
    other_count = 0

    for msg in messages:
        is_target = target_name.lower() in msg["sender"].lower()
        if is_target:
            target_count += 1
        else:
            other_count += 1

        prefix = "【她】" if is_target else "【你】"
        lines.append(f"[{msg['timestamp']}] {prefix} {msg['sender']}: {msg['content']}")

    lines.insert(4, f"# {target_name}的消息：{target_count} 条")
    lines.insert(5, f"# 对方的消息：{other_count} 条")
    lines.insert(6, "")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="目标人姓名/昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.exists():
        print(f"文件不存在：{file_path}", file=sys.stderr)
        sys.exit(1)

    suffix = file_path.suffix.lower()
    if suffix in (".html", ".htm"):
        messages = parse_html(str(file_path), args.target)
    else:
        messages = parse_txt(str(file_path), args.target)

    output = format_output(messages, args.target)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")

    print(f"解析完成：{len(messages)} 条消息 → {args.output}")


if __name__ == "__main__":
    main()
