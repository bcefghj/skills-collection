#!/usr/bin/env python3
"""
旅行预算计算器

根据目的地、天数、旅行风格生成预算估算。
支持从行程文件中提取费用信息并汇总。
"""

import argparse
import json
import re
import sys
from pathlib import Path


BUDGET_TEMPLATES = {
    "japan": {
        "currency": "JPY",
        "rate": 0.048,
        "levels": {
            "budget": {"accommodation": 5000, "food": 3000, "transport": 2000, "attractions": 1000, "misc": 1000},
            "economy": {"accommodation": 10000, "food": 5000, "transport": 3000, "attractions": 2000, "misc": 2000},
            "moderate": {"accommodation": 20000, "food": 8000, "transport": 4000, "attractions": 3000, "misc": 3000},
            "high": {"accommodation": 40000, "food": 15000, "transport": 5000, "attractions": 5000, "misc": 5000},
            "luxury": {"accommodation": 80000, "food": 30000, "transport": 10000, "attractions": 8000, "misc": 10000},
        },
    },
    "thailand": {
        "currency": "THB",
        "rate": 0.20,
        "levels": {
            "budget": {"accommodation": 500, "food": 400, "transport": 200, "attractions": 200, "misc": 200},
            "economy": {"accommodation": 1200, "food": 800, "transport": 400, "attractions": 400, "misc": 400},
            "moderate": {"accommodation": 2500, "food": 1500, "transport": 600, "attractions": 600, "misc": 600},
            "high": {"accommodation": 5000, "food": 3000, "transport": 1000, "attractions": 1000, "misc": 1000},
            "luxury": {"accommodation": 15000, "food": 6000, "transport": 2000, "attractions": 2000, "misc": 3000},
        },
    },
    "europe": {
        "currency": "EUR",
        "rate": 7.8,
        "levels": {
            "budget": {"accommodation": 40, "food": 25, "transport": 15, "attractions": 10, "misc": 10},
            "economy": {"accommodation": 80, "food": 40, "transport": 20, "attractions": 15, "misc": 15},
            "moderate": {"accommodation": 150, "food": 60, "transport": 30, "attractions": 25, "misc": 20},
            "high": {"accommodation": 300, "food": 100, "transport": 50, "attractions": 40, "misc": 30},
            "luxury": {"accommodation": 600, "food": 200, "transport": 100, "attractions": 60, "misc": 50},
        },
    },
    "china": {
        "currency": "CNY",
        "rate": 1.0,
        "levels": {
            "budget": {"accommodation": 100, "food": 80, "transport": 50, "attractions": 30, "misc": 40},
            "economy": {"accommodation": 250, "food": 150, "transport": 80, "attractions": 60, "misc": 60},
            "moderate": {"accommodation": 500, "food": 250, "transport": 120, "attractions": 100, "misc": 80},
            "high": {"accommodation": 1000, "food": 400, "transport": 200, "attractions": 150, "misc": 100},
            "luxury": {"accommodation": 2500, "food": 800, "transport": 400, "attractions": 300, "misc": 200},
        },
    },
    "default": {
        "currency": "USD",
        "rate": 7.2,
        "levels": {
            "budget": {"accommodation": 30, "food": 20, "transport": 10, "attractions": 8, "misc": 10},
            "economy": {"accommodation": 60, "food": 35, "transport": 15, "attractions": 12, "misc": 15},
            "moderate": {"accommodation": 120, "food": 50, "transport": 25, "attractions": 20, "misc": 20},
            "high": {"accommodation": 250, "food": 80, "transport": 40, "attractions": 35, "misc": 30},
            "luxury": {"accommodation": 500, "food": 150, "transport": 80, "attractions": 60, "misc": 50},
        },
    },
}

CATEGORY_LABELS = {
    "accommodation": "住宿",
    "food": "餐饮",
    "transport": "交通",
    "attractions": "景点/体验",
    "misc": "其他/机动",
}


def detect_region(destination: str) -> str:
    """根据目的地推断区域"""
    japan_keywords = ["日本", "东京", "京都", "大阪", "北海道", "冲绳", "japan", "tokyo", "kyoto", "osaka"]
    thailand_keywords = ["泰国", "曼谷", "清迈", "普吉", "thailand", "bangkok", "chiang mai", "phuket"]
    europe_keywords = ["欧洲", "法国", "意大利", "西班牙", "英国", "德国", "巴黎", "罗马", "伦敦",
                       "europe", "france", "italy", "spain", "uk", "germany", "paris", "rome", "london"]
    china_keywords = ["中国", "北京", "上海", "广州", "深圳", "成都", "重庆", "西安", "杭州",
                      "云南", "大理", "丽江", "三亚", "海南", "厦门", "桂林"]

    dest_lower = destination.lower()
    for kw in japan_keywords:
        if kw in dest_lower:
            return "japan"
    for kw in thailand_keywords:
        if kw in dest_lower:
            return "thailand"
    for kw in europe_keywords:
        if kw in dest_lower:
            return "europe"
    for kw in china_keywords:
        if kw in dest_lower:
            return "china"
    return "default"


def calculate_budget(destination: str, days: int, level: str, travelers: int = 1) -> dict:
    """计算预算"""
    region = detect_region(destination)
    template = BUDGET_TEMPLATES.get(region, BUDGET_TEMPLATES["default"])
    daily = template["levels"].get(level, template["levels"]["moderate"])
    currency = template["currency"]
    rate = template["rate"]

    result = {
        "destination": destination,
        "region": region,
        "currency": currency,
        "exchange_rate": rate,
        "days": days,
        "travelers": travelers,
        "level": level,
        "daily_per_person": {},
        "total_per_person": {},
        "total_all": {},
    }

    grand_total_local = 0
    for cat, amount in daily.items():
        total = amount * days
        result["daily_per_person"][cat] = amount
        result["total_per_person"][cat] = total
        result["total_all"][cat] = total * travelers
        grand_total_local += total * travelers

    result["grand_total_local"] = grand_total_local
    result["grand_total_cny"] = round(grand_total_local * rate)
    result["daily_per_person_total_local"] = sum(daily.values())
    result["daily_per_person_total_cny"] = round(sum(daily.values()) * rate)

    return result


def format_budget(budget: dict) -> str:
    """格式化预算输出"""
    lines = []
    lines.append(f"# {budget['destination']} 旅行预算")
    lines.append("")
    lines.append(f"- 天数：{budget['days']} 天")
    lines.append(f"- 人数：{budget['travelers']} 人")
    lines.append(f"- 预算档位：{budget['level']}")
    lines.append(f"- 当地货币：{budget['currency']}（汇率 1 {budget['currency']} ≈ ¥{budget['exchange_rate']}）")
    lines.append("")

    lines.append("## 每日人均预算")
    lines.append("")
    lines.append("| 类别 | 当地货币 | 人民币 |")
    lines.append("|------|---------|--------|")
    for cat, amount in budget["daily_per_person"].items():
        cny = round(amount * budget["exchange_rate"])
        lines.append(f"| {CATEGORY_LABELS.get(cat, cat)} | {budget['currency']} {amount:,} | ¥{cny:,} |")
    lines.append(f"| **合计** | **{budget['currency']} {budget['daily_per_person_total_local']:,}** | **¥{budget['daily_per_person_total_cny']:,}** |")
    lines.append("")

    lines.append("## 总预算")
    lines.append("")
    lines.append("| 类别 | 人均总计 | 全部总计 |")
    lines.append("|------|---------|---------|")
    for cat in budget["total_per_person"]:
        per = round(budget["total_per_person"][cat] * budget["exchange_rate"])
        total = round(budget["total_all"][cat] * budget["exchange_rate"])
        lines.append(f"| {CATEGORY_LABELS.get(cat, cat)} | ¥{per:,} | ¥{total:,} |")
    per_total = round(budget["grand_total_cny"] / budget["travelers"]) if budget["travelers"] else 0
    lines.append(f"| **合计** | **¥{per_total:,}** | **¥{budget['grand_total_cny']:,}** |")
    lines.append("")

    lines.append("> 以上预算为估算值，实际花费因季节、汇率、个人消费习惯而异。")
    lines.append("> 未含国际交通（机票）费用，建议另行预算。")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="旅行预算计算器")
    parser.add_argument("--destination", required=True, help="目的地")
    parser.add_argument("--days", type=int, required=True, help="天数")
    parser.add_argument("--level", default="moderate",
                        choices=["budget", "economy", "moderate", "high", "luxury"],
                        help="预算档位")
    parser.add_argument("--travelers", type=int, default=1, help="人数")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    budget = calculate_budget(args.destination, args.days, args.level, args.travelers)
    output = format_budget(budget)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"预算计算完成，输出至 {args.output}")
    print(f"  人均每天：¥{budget['daily_per_person_total_cny']:,}")
    print(f"  总计：¥{budget['grand_total_cny']:,}")


if __name__ == "__main__":
    main()
