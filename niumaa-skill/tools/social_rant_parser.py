#!/usr/bin/env python3
"""
牛马社交媒体吐槽解析器
支持小红书/微博/脉脉/豆瓣等平台的导出内容解析
提取牛马关键情绪、吐槽模式、经典语录
"""

import argparse
import re
import json
from collections import Counter
from pathlib import Path


NIUMAA_KEYWORDS = {
    "加班": "overtime",
    "996": "996",
    "007": "007",
    "内卷": "involution",
    "摸鱼": "slacking",
    "躺平": "lying_flat",
    "PUA": "pua",
    "甩锅": "blame_shift",
    "画饼": "empty_promises",
    "牛马": "niumaa",
    "打工人": "worker",
    "社畜": "corporate_slave",
    "下班": "off_work",
    "辞职": "resign",
    "跑路": "flee",
    "裁员": "layoff",
    "年终奖": "bonus",
    "绩效": "performance",
    "OKR": "okr",
    "KPI": "kpi",
    "周报": "weekly_report",
    "会议": "meeting",
    "需求": "requirement",
    "上线": "deploy",
    "bug": "bug",
    "领导": "boss",
    "老板": "boss",
    "团建": "team_building",
    "调休": "comp_time",
    "精神状态": "mental_state",
    "崩溃": "breakdown",
    "焦虑": "anxiety",
    "emo": "emo",
}

EMOTION_PATTERNS = {
    "愤怒": ["气死", "服了", "无语", "离谱", "什么玩意", "受不了", "忍不了"],
    "疲惫": ["累", "困", "撑不住", "要死了", "扛不住", "顶不住", "熬"],
    "自嘲": ["牛马", "社畜", "打工人", "韭菜", "工具人", "螺丝钉"],
    "摆烂": ["躺平", "摸鱼", "无所谓", "爱咋咋", "随便吧", "算了"],
    "希望": ["下班", "周末", "放假", "年假", "辞职", "跑路", "自由"],
    "无奈": ["没办法", "能怎样", "还能咋", "认命了", "就这样吧"],
}


def parse_text_content(filepath):
    """解析纯文本内容"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    posts = re.split(r"\n{2,}|---+|\*{3,}", content)
    return [p.strip() for p in posts if p.strip()]


def parse_xiaohongshu(filepath):
    """解析小红书导出内容"""
    return parse_text_content(filepath)


def parse_weibo(filepath):
    """解析微博导出内容"""
    return parse_text_content(filepath)


def parse_maimai(filepath):
    """解析脉脉导出内容"""
    return parse_text_content(filepath)


def analyze_rants(posts):
    """分析吐槽内容"""
    analysis = {
        "total_posts": len(posts),
        "keyword_frequency": Counter(),
        "emotion_distribution": Counter(),
        "niumaa_level": 0,
        "classic_quotes": [],
        "top_themes": [],
    }

    for post in posts:
        for keyword, category in NIUMAA_KEYWORDS.items():
            count = post.count(keyword)
            if count > 0:
                analysis["keyword_frequency"][keyword] += count

        for emotion, patterns in EMOTION_PATTERNS.items():
            for pattern in patterns:
                if pattern in post:
                    analysis["emotion_distribution"][emotion] += 1

        if len(post) > 20 and any(kw in post for kw in ["牛马", "打工", "加班", "摸鱼", "内卷", "躺平"]):
            if len(post) < 200:
                analysis["classic_quotes"].append(post)

    total_kw = sum(analysis["keyword_frequency"].values())
    if total_kw > 100:
        analysis["niumaa_level"] = 5
    elif total_kw > 50:
        analysis["niumaa_level"] = 4
    elif total_kw > 20:
        analysis["niumaa_level"] = 3
    elif total_kw > 5:
        analysis["niumaa_level"] = 2
    else:
        analysis["niumaa_level"] = 1

    return analysis


def format_output(analysis):
    """格式化输出"""
    lines = []
    lines.append("=" * 60)
    lines.append("🐮🐴 牛马吐槽分析报告")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"总帖子数：{analysis['total_posts']}")

    level_stars = "⭐" * analysis["niumaa_level"]
    level_desc = ["", "轻微牛马", "初级牛马", "中级牛马", "高级牛马", "终极牛马"]
    lines.append(f"牛马指数：{level_stars} {level_desc[analysis['niumaa_level']]}")
    lines.append("")

    if analysis["keyword_frequency"]:
        lines.append("--- 高频牛马关键词 ---")
        for kw, count in analysis["keyword_frequency"].most_common(15):
            lines.append(f"  「{kw}」× {count}")
        lines.append("")

    if analysis["emotion_distribution"]:
        lines.append("--- 情绪分布 ---")
        total_emotions = sum(analysis["emotion_distribution"].values())
        for emotion, count in analysis["emotion_distribution"].most_common():
            pct = count / total_emotions * 100
            bar = "█" * int(pct / 5)
            lines.append(f"  {emotion}：{bar} {pct:.1f}%")
        lines.append("")

    if analysis["classic_quotes"]:
        lines.append("--- 经典牛马语录 ---")
        for quote in analysis["classic_quotes"][:10]:
            lines.append(f"  「{quote[:100]}」")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="牛马社交媒体吐槽解析器")
    parser.add_argument("--file", required=True, help="社交媒体导出文件路径")
    parser.add_argument("--platform", choices=["xiaohongshu", "weibo", "maimai", "douban", "text"], default="text")
    parser.add_argument("--output", default="/tmp/rant_out.txt", help="输出文件路径")

    args = parser.parse_args()

    platform_parsers = {
        "xiaohongshu": parse_xiaohongshu,
        "weibo": parse_weibo,
        "maimai": parse_maimai,
        "douban": parse_text_content,
        "text": parse_text_content,
    }

    parse_func = platform_parsers[args.platform]
    posts = parse_func(args.file)
    analysis = analyze_rants(posts)
    output = format_output(analysis)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成，结果已写入 {args.output}")
    print(f"共分析 {len(posts)} 条吐槽")


if __name__ == "__main__":
    main()
