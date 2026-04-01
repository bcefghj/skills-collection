#!/usr/bin/env python3
"""
礼物搜索工具

基于关键词和条件搜索礼物灵感（本地知识库 + 结构化推荐）。

Usage:
    python3 gift_searcher.py --keywords <keywords> --budget <min>-<max> --relationship <type> --occasion <type>
"""

import argparse
import json
import sys


GIFT_DATABASE = {
    "恋人_女": {
        "生日": {
            "50": ["手写情书+照片墙", "创意夜灯", "定制手机壳", "鲜花一束", "手工发卡"],
            "200": ["香薰蜡烛套装", "精致饰品", "化妆镜带灯", "手账本套装", "品牌唇膏"],
            "500": ["拍立得相机", "品牌口红套装", "香水", "蓝牙耳机", "丝巾"],
            "1000": ["大牌护肤品", "品牌手表", "设计师饰品", "Switch游戏机"],
            "3000": ["轻奢包包", "品牌首饰", "高端护肤套装", "周末度假"],
        },
        "情人节": {
            "50": ["手折玫瑰花", "定制钥匙扣", "巧克力DIY", "手写信"],
            "200": ["永生花礼盒", "情侣对戒", "星空投影灯", "定制拼图"],
            "500": ["鲜花+巧克力大礼包", "品牌香水", "定制项链", "浪漫晚餐"],
            "1000": ["大牌口红+鲜花", "品牌饰品", "双人SPA体验券"],
            "3000": ["轻奢包+鲜花", "品牌首饰", "双人旅行"],
        },
    },
    "恋人_男": {
        "生日": {
            "50": ["创意钥匙扣", "个性袜子套装", "游戏周边", "手写信"],
            "200": ["机械键盘", "运动手环", "钱包", "品牌剃须刀"],
            "500": ["无线耳机", "品牌皮带", "游戏手柄", "运动装备"],
            "1000": ["品牌手表", "降噪耳机", "运动相机", "品牌墨镜"],
            "3000": ["高端耳机", "品牌手表", "游戏主机", "品牌背包"],
        },
    },
    "父母": {
        "生日": {
            "50": ["保温杯", "按摩锤", "养生茶", "手写贺卡"],
            "200": ["足浴包套装", "保健枕", "围巾", "品牌茶叶"],
            "500": ["足浴盆", "按摩仪", "血压计", "品牌保健品"],
            "1000": ["按摩椅垫", "智能手环", "品牌护肤品", "全身体检"],
            "3000": ["体检套餐", "按摩椅", "家庭旅行基金", "高端保健品"],
        },
        "节日": {
            "200": ["坚果礼盒", "茶叶礼盒", "红包"],
            "500": ["品牌保健品", "智能家居", "新衣服"],
            "1000": ["家电升级", "黄金饰品", "大牌保健品"],
        },
    },
    "朋友": {
        "生日": {
            "50": ["创意文具", "零食大礼包", "盲盒", "搞笑礼物"],
            "200": ["桌游", "香薰", "定制马克杯", "蓝牙音箱"],
            "500": ["品牌文具套装", "演出门票", "轻户外装备"],
        },
        "结婚": {
            "500": ["红包+小家电", "餐具套装", "家居香薰套装"],
            "1000": ["红包+品牌家居", "旅行基金", "定制纪念品"],
        },
    },
    "同事": {
        "生日": {
            "50": ["进口零食", "品牌挂耳咖啡", "创意文具"],
            "200": ["品牌茶叶", "香薰套装", "精品文创", "商务笔"],
            "500": ["品牌钢笔", "高端茶礼", "文创礼盒"],
        },
    },
}


def search_gifts(keywords, budget_min, budget_max, relationship, occasion):
    """Search gift database."""
    results = []

    for rel_key, occasions in GIFT_DATABASE.items():
        if relationship and relationship not in rel_key:
            continue

        for occ_key, price_tiers in occasions.items():
            if occasion and occasion not in occ_key:
                continue

            for price_str, gifts in price_tiers.items():
                price = int(price_str)
                if budget_min and price < budget_min:
                    continue
                if budget_max and price > budget_max:
                    continue

                for gift in gifts:
                    if keywords:
                        if any(kw in gift for kw in keywords.split()):
                            results.append({"gift": gift, "price_tier": f"¥{price}以内",
                                          "relationship": rel_key, "occasion": occ_key})
                    else:
                        results.append({"gift": gift, "price_tier": f"¥{price}以内",
                                      "relationship": rel_key, "occasion": occ_key})

    return results


def main():
    parser = argparse.ArgumentParser(description="礼物搜索")
    parser.add_argument("--keywords", default="")
    parser.add_argument("--budget", default="0-99999", help="预算范围，格式：min-max")
    parser.add_argument("--relationship", default="")
    parser.add_argument("--occasion", default="")
    parser.add_argument("--format", default="text", choices=["text", "json"])
    args = parser.parse_args()

    budget_parts = args.budget.split("-")
    budget_min = int(budget_parts[0]) if budget_parts[0] else 0
    budget_max = int(budget_parts[1]) if len(budget_parts) > 1 and budget_parts[1] else 99999

    results = search_gifts(args.keywords, budget_min, budget_max, args.relationship, args.occasion)

    if args.format == "json":
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if results:
            print(f"找到 {len(results)} 个礼物建议：\n")
            for r in results[:20]:
                print(f"  🎁 {r['gift']} — {r['price_tier']}（{r['relationship']} / {r['occasion']}）")
        else:
            print("未找到匹配的礼物建议，请调整搜索条件。")


if __name__ == "__main__":
    main()
