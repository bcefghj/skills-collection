#!/usr/bin/env python3
"""
微信聊天记录解析器 — 礼物偏好分析模式

从 WechatExporter 等工具导出的聊天记录中提取收礼人的喜好信息。

Usage:
    python3 wechat_parser.py --file <path> --target <name> [--mode gift_analysis] --output <path>
"""

import argparse
import re
import os
import sys
from collections import Counter
from datetime import datetime


GIFT_KEYWORDS = [
    "想要", "想买", "种草", "好想", "好喜欢", "爱了", "太好看了",
    "好可爱", "好漂亮", "想拥有", "心动", "加购物车", "收藏了",
    "舍不得买", "太贵了但是", "有点想", "什么时候打折", "求链接",
    "这个不错", "安利", "推荐", "好用", "回购", "必入",
]

DISLIKE_KEYWORDS = [
    "不喜欢", "讨厌", "难看", "丑", "难用", "踩雷", "避雷",
    "不想要", "不需要", "不适合", "太土", "太丑", "不实用",
    "不要送我", "千万别", "受不了",
]

INTEREST_CATEGORIES = {
    "美妆护肤": ["口红", "眼影", "粉底", "面膜", "精华", "防晒", "化妆", "护肤", "美白"],
    "穿搭时尚": ["衣服", "裙子", "鞋子", "包包", "首饰", "项链", "耳环", "手链", "戒指"],
    "数码科技": ["手机", "电脑", "耳机", "相机", "平板", "键盘", "游戏"],
    "美食烹饪": ["好吃", "餐厅", "蛋糕", "甜点", "火锅", "奶茶", "咖啡", "烘焙"],
    "运动健身": ["跑步", "健身", "瑜伽", "游泳", "骑车", "登山", "露营"],
    "文艺阅读": ["书", "电影", "音乐", "画", "展览", "博物馆", "话剧"],
    "家居生活": ["香薰", "蜡烛", "摆件", "绿植", "收纳", "家居"],
    "宠物": ["猫", "狗", "宠物", "猫粮", "狗粮", "铲屎"],
}


def parse_wechat_txt(filepath, target_name):
    """Parse WechatExporter txt format."""
    messages = []
    current_sender = None
    current_time = None

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            time_match = re.match(r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(.+?)[:：]\s*(.*)", line)
            if time_match:
                current_time = time_match.group(1)
                current_sender = time_match.group(2).strip()
                content = time_match.group(3).strip()
                if content:
                    messages.append({
                        "time": current_time,
                        "sender": current_sender,
                        "content": content,
                        "is_target": target_name.lower() in current_sender.lower(),
                    })
            elif current_sender:
                messages.append({
                    "time": current_time,
                    "sender": current_sender,
                    "content": line,
                    "is_target": target_name.lower() in current_sender.lower(),
                })

    return messages


def parse_wechat_html(filepath, target_name):
    """Parse WechatExporter html format."""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("Error: beautifulsoup4 is required for HTML parsing. Run: pip3 install beautifulsoup4", file=sys.stderr)
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "lxml")

    messages = []
    for msg_div in soup.select(".message, .msg"):
        sender_el = msg_div.select_one(".nickname, .sender, .name")
        content_el = msg_div.select_one(".content, .text, .plain")
        time_el = msg_div.select_one(".time, .date")

        if sender_el and content_el:
            sender = sender_el.get_text(strip=True)
            content = content_el.get_text(strip=True)
            time_str = time_el.get_text(strip=True) if time_el else ""

            messages.append({
                "time": time_str,
                "sender": sender,
                "content": content,
                "is_target": target_name.lower() in sender.lower(),
            })

    return messages


def analyze_gift_preferences(messages, target_name):
    """Analyze messages for gift-relevant preferences."""
    target_messages = [m for m in messages if m["is_target"]]
    all_messages = messages

    wants = []
    dislikes = []
    interests = Counter()

    for msg in target_messages:
        content = msg["content"]

        for kw in GIFT_KEYWORDS:
            if kw in content:
                wants.append({"content": content, "time": msg["time"], "keyword": kw})
                break

        for kw in DISLIKE_KEYWORDS:
            if kw in content:
                dislikes.append({"content": content, "time": msg["time"], "keyword": kw})
                break

        for category, keywords in INTEREST_CATEGORIES.items():
            for kw in keywords:
                if kw in content:
                    interests[category] += 1

    result = {
        "target_name": target_name,
        "total_messages": len(all_messages),
        "target_messages": len(target_messages),
        "wants": wants[-30:],
        "dislikes": dislikes[-20:],
        "interest_ranking": interests.most_common(10),
    }

    return result


def format_output(analysis):
    """Format analysis result as readable text."""
    lines = []
    lines.append(f"# {analysis['target_name']} 的喜好分析报告")
    lines.append(f"\n共分析 {analysis['total_messages']} 条消息，其中 TA 发送 {analysis['target_messages']} 条\n")

    lines.append("## 种草/想要的东西")
    if analysis["wants"]:
        for item in analysis["wants"]:
            lines.append(f"  - [{item['time']}] {item['content']}")
    else:
        lines.append("  未发现明确的种草内容")

    lines.append("\n## 不喜欢/避雷的东西")
    if analysis["dislikes"]:
        for item in analysis["dislikes"]:
            lines.append(f"  - [{item['time']}] {item['content']}")
    else:
        lines.append("  未发现明确的排斥内容")

    lines.append("\n## 兴趣领域排名")
    if analysis["interest_ranking"]:
        for i, (cat, count) in enumerate(analysis["interest_ranking"], 1):
            lines.append(f"  {i}. {cat}（提及 {count} 次）")
    else:
        lines.append("  信息不足以分析")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="微信聊天记录解析 — 礼物偏好分析")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--target", required=True, help="收礼人姓名/昵称")
    parser.add_argument("--mode", default="gift_analysis", help="分析模式")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.file)[1].lower()
    if ext in (".html", ".htm"):
        messages = parse_wechat_html(args.file, args.target)
    else:
        messages = parse_wechat_txt(args.file, args.target)

    if not messages:
        print("Warning: No messages parsed. Check file format and target name.", file=sys.stderr)

    analysis = analyze_gift_preferences(messages, args.target)
    output = format_output(analysis)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Analysis complete. Output written to {args.output}")
    print(f"Found {len(analysis['wants'])} want items, {len(analysis['dislikes'])} dislike items")


if __name__ == "__main__":
    main()
