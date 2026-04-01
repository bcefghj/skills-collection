#!/usr/bin/env python3
"""聊天记录内卷信号检测器

解析微信/飞书/钉钉导出的聊天记录，识别内卷信号：
- 深夜消息（22:00+）
- 周末工作消息
- 内卷话术（"辛苦了"、"加油"、"冲"等）
- 消息响应速度排名
- 工作消息时间分布

Usage:
    python3 chat_parser.py --file chat_export.txt --output /tmp/chat_out.txt --mode involution
"""

import argparse
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime


INVOLUTION_KEYWORDS = {
    "加班话术": ["辛苦了", "加油", "冲", "搞起来", "拼一下", "再改改", "优化一下", "抓紧"],
    "PUA话术": ["年轻人要有狼性", "格局", "要有owner意识", "不够拼", "态度问题", "别人都可以"],
    "被卷信号": ["好的收到", "马上", "这就改", "通宵", "又是一个不眠夜", "快了快了"],
    "摸鱼信号": ["差不多得了", "明天再说", "不急", "下周吧", "先这样", "周一再看"],
    "内卷指标": ["周报", "日报", "OKR", "KPI", "复盘", "对齐", "拉齐", "沉淀", "赋能"],
}

LATE_NIGHT_START = 22
LATE_NIGHT_END = 6


def parse_wechat_txt(file_path: str) -> list[dict]:
    """解析 WechatExporter 导出的 txt 格式"""
    messages = []
    pattern = re.compile(r"(\d{4}[/-]\d{1,2}[/-]\d{1,2}\s+\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                match = pattern.match(line)
                if match:
                    time_str, sender, content = match.groups()
                    messages.append({
                        "time": time_str,
                        "sender": sender.strip(),
                        "content": content.strip(),
                    })
    except Exception as e:
        print(f"解析失败: {e}", file=sys.stderr)

    return messages


def parse_generic_txt(file_path: str) -> list[dict]:
    """通用文本解析（尝试多种时间格式）"""
    messages = []
    patterns = [
        re.compile(r"(\d{4}[/-]\d{1,2}[/-]\d{1,2}\s+\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"),
        re.compile(r"\[(\d{4}[/-]\d{1,2}[/-]\d{1,2}\s+\d{1,2}:\d{2}(?::\d{2})?)\]\s*(.+?)[:：]\s*(.*)"),
        re.compile(r"(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?)[:：]\s*(.*)"),
    ]

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                for pattern in patterns:
                    match = pattern.match(line)
                    if match:
                        groups = match.groups()
                        messages.append({
                            "time": groups[0],
                            "sender": groups[1].strip(),
                            "content": groups[2].strip(),
                        })
                        break
    except Exception as e:
        print(f"解析失败: {e}", file=sys.stderr)

    return messages


def extract_hour(time_str: str) -> int | None:
    """从时间字符串中提取小时"""
    time_formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d %H:%M",
        "%H:%M:%S",
        "%H:%M",
    ]
    for fmt in time_formats:
        try:
            dt = datetime.strptime(time_str.strip(), fmt)
            return dt.hour
        except ValueError:
            continue
    return None


def extract_weekday(time_str: str) -> int | None:
    """从时间字符串中提取星期几（0=周一）"""
    time_formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d %H:%M",
    ]
    for fmt in time_formats:
        try:
            dt = datetime.strptime(time_str.strip(), fmt)
            return dt.weekday()
        except ValueError:
            continue
    return None


def analyze_involution(messages: list[dict]) -> dict:
    """分析聊天记录中的内卷信号"""
    analysis = {
        "total_messages": len(messages),
        "late_night_messages": [],
        "weekend_messages": [],
        "keyword_hits": defaultdict(list),
        "hour_distribution": Counter(),
        "sender_stats": defaultdict(lambda: {"total": 0, "late_night": 0, "weekend": 0}),
        "response_speed": [],
    }

    for msg in messages:
        hour = extract_hour(msg["time"])
        weekday = extract_weekday(msg["time"])
        sender = msg["sender"]
        content = msg["content"]

        analysis["sender_stats"][sender]["total"] += 1

        if hour is not None:
            analysis["hour_distribution"][hour] += 1

            if hour >= LATE_NIGHT_START or hour < LATE_NIGHT_END:
                analysis["late_night_messages"].append(msg)
                analysis["sender_stats"][sender]["late_night"] += 1

        if weekday is not None and weekday >= 5:
            analysis["weekend_messages"].append(msg)
            analysis["sender_stats"][sender]["weekend"] += 1

        for category, keywords in INVOLUTION_KEYWORDS.items():
            for kw in keywords:
                if kw in content:
                    analysis["keyword_hits"][category].append({
                        "keyword": kw,
                        "message": msg,
                    })

    return analysis


def format_output(analysis: dict) -> str:
    """格式化输出"""
    lines = []
    lines.append("=" * 60)
    lines.append("聊天记录内卷信号分析报告")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"总消息数: {analysis['total_messages']}")
    lines.append(f"深夜消息数 (22:00-6:00): {len(analysis['late_night_messages'])}")
    lines.append(f"周末消息数: {len(analysis['weekend_messages'])}")
    lines.append("")

    lines.append("--- 消息时间分布 ---")
    for hour in range(24):
        count = analysis["hour_distribution"].get(hour, 0)
        bar = "█" * min(count, 50)
        marker = " 🌙" if (hour >= LATE_NIGHT_START or hour < LATE_NIGHT_END) else ""
        lines.append(f"  {hour:02d}:00  {bar} ({count}){marker}")
    lines.append("")

    lines.append("--- 内卷话术检测 ---")
    for category, hits in analysis["keyword_hits"].items():
        lines.append(f"\n  [{category}] 命中 {len(hits)} 次:")
        for hit in hits[:5]:
            msg = hit["message"]
            lines.append(f"    - [{msg['time']}] {msg['sender']}: ...{hit['keyword']}...")
        if len(hits) > 5:
            lines.append(f"    ... 还有 {len(hits) - 5} 条")
    lines.append("")

    lines.append("--- 人员内卷排名 ---")
    sorted_senders = sorted(
        analysis["sender_stats"].items(),
        key=lambda x: x[1]["late_night"] + x[1]["weekend"],
        reverse=True,
    )
    for i, (sender, stats) in enumerate(sorted_senders[:10], 1):
        lines.append(
            f"  #{i} {sender}: "
            f"总消息 {stats['total']} | "
            f"深夜 {stats['late_night']} | "
            f"周末 {stats['weekend']}"
        )
    lines.append("")

    if analysis["late_night_messages"]:
        lines.append("--- 深夜消息记录（部分）---")
        for msg in analysis["late_night_messages"][:15]:
            lines.append(f"  [{msg['time']}] {msg['sender']}: {msg['content'][:80]}")
        if len(analysis["late_night_messages"]) > 15:
            lines.append(f"  ... 还有 {len(analysis['late_night_messages']) - 15} 条")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="聊天记录内卷信号检测器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--output", default="/tmp/chat_out.txt", help="输出文件路径")
    parser.add_argument("--mode", default="involution", choices=["involution", "all"],
                        help="分析模式：involution(仅内卷信号) / all(全部)")
    parser.add_argument("--format", default="auto", choices=["wechat", "generic", "auto"],
                        help="输入格式")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"文件不存在: {args.file}", file=sys.stderr)
        sys.exit(1)

    if args.format == "wechat":
        messages = parse_wechat_txt(args.file)
    elif args.format == "generic":
        messages = parse_generic_txt(args.file)
    else:
        messages = parse_wechat_txt(args.file)
        if not messages:
            messages = parse_generic_txt(args.file)

    if not messages:
        print("未找到有效消息记录", file=sys.stderr)
        sys.exit(1)

    analysis = analyze_involution(messages)
    output = format_output(analysis)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成，结果已写入 {args.output}")
    print(f"共分析 {len(messages)} 条消息，发现 {len(analysis['late_night_messages'])} 条深夜消息")


if __name__ == "__main__":
    main()
