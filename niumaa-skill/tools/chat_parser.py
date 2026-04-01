#!/usr/bin/env python3
"""
牛马聊天记录解析器
支持微信/飞书/钉钉群聊导出文件的解析
提取加班时间戳、需求变更、领导PUA话术、回复模式等牛马特征
"""

import argparse
import re
import json
import os
from datetime import datetime, time
from collections import Counter, defaultdict
from pathlib import Path


def parse_wechat_txt(filepath, target_name=None):
    """解析微信导出的txt聊天记录"""
    messages = []
    pattern = re.compile(r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)(?:\n|:\s*)(.*)", re.DOTALL)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    for match in pattern.finditer(content):
        timestamp_str, sender, text = match.groups()
        messages.append({
            "timestamp": timestamp_str.strip(),
            "sender": sender.strip(),
            "text": text.strip(),
        })

    return messages


def parse_feishu_json(filepath, target_name=None):
    """解析飞书导出的JSON消息记录"""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = []
    items = data if isinstance(data, list) else data.get("messages", data.get("items", []))

    for item in items:
        messages.append({
            "timestamp": item.get("create_time", item.get("timestamp", "")),
            "sender": item.get("sender", item.get("from", {}).get("name", "unknown")),
            "text": item.get("content", item.get("body", {}).get("content", "")),
        })

    return messages


def parse_dingtalk(filepath, target_name=None):
    """解析钉钉导出的聊天记录"""
    messages = []

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = re.compile(r"\[(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\]\s*(.+?):\s*(.*?)(?=\[\d{4}|$)", re.DOTALL)

    for match in pattern.finditer(content):
        timestamp_str, sender, text = match.groups()
        messages.append({
            "timestamp": timestamp_str.strip(),
            "sender": sender.strip(),
            "text": text.strip(),
        })

    return messages


def analyze_niumaa_patterns(messages, target_name=None):
    """分析牛马特征"""
    analysis = {
        "total_messages": len(messages),
        "overtime_messages": [],
        "weekend_messages": [],
        "late_night_messages": [],
        "pua_keywords": [],
        "reply_patterns": Counter(),
        "message_time_distribution": defaultdict(int),
        "requirement_changes": [],
        "classic_quotes": [],
    }

    pua_keywords = [
        "很简单", "今天能搞定", "尽快", "加个班", "辛苦一下",
        "年轻人要多锻炼", "当作学习机会", "格局", "主人翁意识",
        "抗压能力", "能者多劳", "弹性工作", "使命感",
    ]

    quick_reply_patterns = [
        "好的", "收到", "在看了", "马上", "OK", "ok",
        "嗯嗯", "了解", "明白", "好", "行",
    ]

    requirement_keywords = ["需求变更", "改一下", "再调调", "重新做", "推翻", "方案改了"]

    for msg in messages:
        ts_str = msg.get("timestamp", "")
        text = msg.get("text", "")
        sender = msg.get("sender", "")

        try:
            if len(ts_str) <= 16:
                ts = datetime.strptime(ts_str, "%Y-%m-%d %H:%M")
            else:
                ts = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")

            hour = ts.hour
            weekday = ts.weekday()

            analysis["message_time_distribution"][hour] += 1

            if hour >= 21 or hour < 7:
                analysis["late_night_messages"].append(msg)
            if hour >= 19:
                analysis["overtime_messages"].append(msg)
            if weekday >= 5:
                analysis["weekend_messages"].append(msg)
        except (ValueError, TypeError):
            pass

        for kw in pua_keywords:
            if kw in text:
                analysis["pua_keywords"].append({"keyword": kw, "message": msg})

        if target_name and sender == target_name:
            for rp in quick_reply_patterns:
                if text.strip().startswith(rp):
                    analysis["reply_patterns"][rp] += 1

        for rk in requirement_keywords:
            if rk in text:
                analysis["requirement_changes"].append(msg)

    return analysis


def format_output(analysis, target_name=None):
    """格式化输出牛马分析报告"""
    lines = []
    lines.append("=" * 60)
    lines.append("🐮🐴 牛马聊天记录分析报告")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"总消息数：{analysis['total_messages']}")
    lines.append(f"加班消息数（19:00后）：{len(analysis['overtime_messages'])}")
    lines.append(f"深夜消息数（21:00-07:00）：{len(analysis['late_night_messages'])}")
    lines.append(f"周末消息数：{len(analysis['weekend_messages'])}")
    lines.append(f"需求变更相关消息：{len(analysis['requirement_changes'])}")
    lines.append("")

    if analysis["pua_keywords"]:
        lines.append("--- PUA 关键词出现 ---")
        kw_count = Counter(item["keyword"] for item in analysis["pua_keywords"])
        for kw, count in kw_count.most_common(10):
            lines.append(f"  「{kw}」出现 {count} 次")
        lines.append("")

    if analysis["reply_patterns"]:
        lines.append("--- 牛马回复模式 ---")
        for reply, count in analysis["reply_patterns"].most_common(10):
            lines.append(f"  「{reply}」使用 {count} 次")
        lines.append("")

    lines.append("--- 消息时间分布 ---")
    for hour in range(24):
        count = analysis["message_time_distribution"].get(hour, 0)
        bar = "█" * (count // 5) if count > 0 else ""
        lines.append(f"  {hour:02d}:00  {bar} ({count})")
    lines.append("")

    if analysis["overtime_messages"][:5]:
        lines.append("--- 加班消息样例 ---")
        for msg in analysis["overtime_messages"][:5]:
            lines.append(f"  [{msg['timestamp']}] {msg['sender']}: {msg['text'][:80]}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="牛马聊天记录解析器")
    parser.add_argument("--file", required=True, help="聊天记录文件路径")
    parser.add_argument("--platform", choices=["wechat", "feishu", "dingtalk"], default="wechat")
    parser.add_argument("--target", help="目标用户姓名（用于分析回复模式）")
    parser.add_argument("--output", default="/tmp/chat_out.txt", help="输出文件路径")

    args = parser.parse_args()

    parsers = {
        "wechat": parse_wechat_txt,
        "feishu": parse_feishu_json,
        "dingtalk": parse_dingtalk,
    }

    parse_func = parsers[args.platform]
    messages = parse_func(args.file, args.target)
    analysis = analyze_niumaa_patterns(messages, args.target)
    output = format_output(analysis, args.target)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成，结果已写入 {args.output}")
    print(f"共解析 {len(messages)} 条消息")


if __name__ == "__main__":
    main()
