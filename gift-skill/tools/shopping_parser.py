#!/usr/bin/env python3
"""
购物记录解析器

从购物车截图/订单文本中提取消费偏好。

Usage:
    python3 shopping_parser.py --file <path> --output <path>
"""

import argparse
import os
import re
import sys
from collections import Counter


PRICE_PATTERN = r"[¥￥$]\s*(\d+(?:\.\d{1,2})?)"
BRAND_INDICATORS = ["旗舰店", "官方", "专卖", "自营"]

CATEGORY_KEYWORDS = {
    "服饰": ["连衣裙", "T恤", "牛仔裤", "外套", "卫衣", "羽绒服", "衬衫", "半裙"],
    "鞋包": ["运动鞋", "高跟鞋", "凉鞋", "双肩包", "手提包", "钱包", "斜挎包"],
    "美妆": ["口红", "粉底液", "眼影盘", "面膜", "精华液", "洗面奶", "防晒"],
    "数码": ["手机壳", "耳机", "充电宝", "数据线", "键盘", "鼠标", "平板"],
    "食品": ["零食", "坚果", "巧克力", "饼干", "咖啡", "茶叶", "奶茶"],
    "家居": ["香薰", "抱枕", "收纳盒", "台灯", "杯子", "毛巾", "摆件"],
    "运动": ["瑜伽垫", "跳绳", "运动水壶", "护膝", "运动服", "泡沫轴"],
    "书籍": ["小说", "散文", "心理学", "经管", "绘本", "漫画", "手账"],
}


def parse_text_orders(filepath):
    """Parse text-based order/cart data."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    items = []
    prices = [float(p) for p in re.findall(PRICE_PATTERN, content)]

    for line in content.split("\n"):
        line = line.strip()
        if not line or len(line) < 3:
            continue
        price_match = re.search(PRICE_PATTERN, line)
        price = float(price_match.group(1)) if price_match else None
        items.append({"text": line, "price": price})

    return items, prices


def analyze_shopping(items, prices):
    """Analyze shopping data for preferences."""
    all_text = " ".join(i["text"] for i in items)

    category_counts = Counter()
    for cat, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in all_text:
                category_counts[cat] += all_text.count(kw)

    valid_prices = [p for p in prices if 0 < p < 100000]
    price_stats = {}
    if valid_prices:
        price_stats = {
            "avg": round(sum(valid_prices) / len(valid_prices), 2),
            "min": min(valid_prices),
            "max": max(valid_prices),
            "median": sorted(valid_prices)[len(valid_prices) // 2],
        }

    return {
        "total_items": len(items),
        "category_ranking": category_counts.most_common(8),
        "price_stats": price_stats,
    }


def format_output(analysis):
    """Format analysis."""
    lines = ["# 购物偏好分析报告", f"\n共分析 {analysis['total_items']} 条记录\n"]

    lines.append("## 品类偏好")
    for cat, count in analysis["category_ranking"]:
        lines.append(f"  - {cat}（{count} 次提及）")

    if analysis["price_stats"]:
        stats = analysis["price_stats"]
        lines.append(f"\n## 价格区间")
        lines.append(f"  - 平均：¥{stats['avg']}")
        lines.append(f"  - 中位数：¥{stats['median']}")
        lines.append(f"  - 范围：¥{stats['min']} — ¥{stats['max']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="购物记录解析 — 偏好分析")
    parser.add_argument("--file", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    items, prices = parse_text_orders(args.file)
    analysis = analyze_shopping(items, prices)
    output = format_output(analysis)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Analysis complete. Output written to {args.output}")


if __name__ == "__main__":
    main()
