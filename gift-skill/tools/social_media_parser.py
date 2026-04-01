#!/usr/bin/env python3
"""
社交媒体解析器 — 礼物偏好分析

从微博/小红书/豆瓣/Instagram 导出数据中提取收礼人的喜好信息。

Usage:
    python3 social_media_parser.py --file <path> --platform <weibo|xiaohongshu|douban|instagram|text> --mode gift_analysis --output <path>
"""

import argparse
import json
import os
import re
import sys
from collections import Counter


PRODUCT_PATTERNS = [
    r"(?:种草|安利|推荐|分享|入手|回购|好用|好物)\s*[：:]\s*(.+)",
    r"(?:最近买了|刚买的|新入的|终于买了)\s*(.+)",
    r"(?:想要|想买|心动|加购)\s*(.+)",
]

STYLE_KEYWORDS = {
    "简约": ["简约", "极简", "基础款", "百搭", "经典"],
    "文艺": ["文艺", "复古", "vintage", "森系", "棉麻"],
    "潮流": ["潮流", "潮牌", "街头", "oversize", "联名"],
    "可爱": ["可爱", "少女", "甜美", "粉色", "毛绒"],
    "轻奢": ["轻奢", "品质", "小众", "设计师", "质感"],
}


def parse_json_export(filepath):
    """Parse JSON exported data."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    posts = []
    if isinstance(data, list):
        for item in data:
            text = item.get("text", "") or item.get("content", "") or item.get("caption", "")
            timestamp = item.get("created_at", "") or item.get("time", "") or item.get("timestamp", "")
            likes = item.get("likes", 0) or item.get("attitudes_count", 0)
            posts.append({"text": text, "time": timestamp, "likes": likes})
    elif isinstance(data, dict):
        for key in ["statuses", "posts", "items", "data", "media"]:
            if key in data and isinstance(data[key], list):
                for item in data[key]:
                    text = item.get("text", "") or item.get("content", "") or item.get("caption", "")
                    timestamp = item.get("created_at", "") or item.get("time", "")
                    posts.append({"text": text, "time": timestamp})
                break

    return posts


def parse_text_file(filepath):
    """Parse plain text (one post per paragraph)."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    posts = []
    for block in content.split("\n\n"):
        block = block.strip()
        if block:
            posts.append({"text": block, "time": "", "likes": 0})

    return posts


def analyze_social_preferences(posts):
    """Analyze social media posts for gift preferences."""
    all_text = " ".join(p["text"] for p in posts)

    product_mentions = []
    for post in posts:
        for pattern in PRODUCT_PATTERNS:
            matches = re.findall(pattern, post["text"])
            for m in matches:
                product_mentions.append({"product": m.strip()[:100], "time": post.get("time", "")})

    style_scores = Counter()
    for style, keywords in STYLE_KEYWORDS.items():
        for kw in keywords:
            count = all_text.lower().count(kw.lower())
            style_scores[style] += count

    brand_pattern = r"(?:#|@)?([A-Z][a-zA-Z]{2,}(?:\s[A-Z][a-zA-Z]+)*)"
    brand_mentions = Counter(re.findall(brand_pattern, all_text))

    return {
        "total_posts": len(posts),
        "product_mentions": product_mentions[:30],
        "style_ranking": style_scores.most_common(5),
        "brand_mentions": brand_mentions.most_common(15),
    }


def format_output(analysis):
    """Format analysis as readable text."""
    lines = []
    lines.append("# 社交媒体喜好分析报告")
    lines.append(f"\n共分析 {analysis['total_posts']} 条动态\n")

    lines.append("## 种草/提及的商品")
    if analysis["product_mentions"]:
        for item in analysis["product_mentions"]:
            time_str = f"[{item['time']}] " if item["time"] else ""
            lines.append(f"  - {time_str}{item['product']}")
    else:
        lines.append("  未发现明确的商品提及")

    lines.append("\n## 审美风格倾向")
    if analysis["style_ranking"]:
        for style, score in analysis["style_ranking"]:
            if score > 0:
                lines.append(f"  - {style}（得分 {score}）")
    else:
        lines.append("  信息不足")

    lines.append("\n## 品牌提及")
    if analysis["brand_mentions"]:
        for brand, count in analysis["brand_mentions"]:
            if count >= 2:
                lines.append(f"  - {brand}（{count} 次）")
    else:
        lines.append("  未发现明显品牌偏好")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="社交媒体解析 — 礼物偏好分析")
    parser.add_argument("--file", required=True, help="导出数据文件路径")
    parser.add_argument("--platform", default="text",
                        choices=["weibo", "xiaohongshu", "douban", "instagram", "text"])
    parser.add_argument("--mode", default="gift_analysis")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.file)[1].lower()
    if ext == ".json":
        posts = parse_json_export(args.file)
    else:
        posts = parse_text_file(args.file)

    analysis = analyze_social_preferences(posts)
    output = format_output(analysis)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Analysis complete. Output written to {args.output}")


if __name__ == "__main__":
    main()
