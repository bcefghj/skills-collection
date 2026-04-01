#!/usr/bin/env python3
"""
砍价数据分析器

分析历史砍价数据，输出统计报告和优化建议。

用法：
  python3 bargain_analyzer.py --data history.json --config config.json
  python3 bargain_analyzer.py --simulation-result simulation.json
"""

from __future__ import annotations

import json
import argparse
import sys
import statistics
from pathlib import Path
from collections import Counter


def analyze_sequence(sequence: list[dict]) -> dict:
    if not sequence:
        return {"error": "空数据"}

    cuts = [s["cut_amount"] for s in sequence]
    total = len(sequence)

    quartiles = [
        sequence[:total // 4],
        sequence[total // 4:total // 2],
        sequence[total // 2:3 * total // 4],
        sequence[3 * total // 4:],
    ]

    quartile_stats = []
    for i, q in enumerate(quartiles):
        q_cuts = [s["cut_amount"] for s in q]
        if q_cuts:
            quartile_stats.append({
                "quartile": i + 1,
                "people": len(q),
                "total_cut": round(sum(q_cuts), 2),
                "avg_cut": round(statistics.mean(q_cuts), 2),
                "max_cut": round(max(q_cuts), 2),
                "min_cut": round(min(q_cuts), 2),
            })

    new_user_cuts = [s["cut_amount"] for s in sequence if s.get("is_new_user")]
    old_user_cuts = [s["cut_amount"] for s in sequence if not s.get("is_new_user")]

    analysis = {
        "total_people": total,
        "total_cut": round(sum(cuts), 2),
        "completed": sequence[-1]["remaining"] <= 0.01,
        "overall_stats": {
            "mean": round(statistics.mean(cuts), 2),
            "median": round(statistics.median(cuts), 2),
            "stdev": round(statistics.stdev(cuts), 2) if len(cuts) > 1 else 0,
            "max": round(max(cuts), 2),
            "min": round(min(cuts), 2),
        },
        "quartile_stats": quartile_stats,
        "user_type_stats": {
            "new_users": {
                "count": len(new_user_cuts),
                "avg_cut": round(statistics.mean(new_user_cuts), 2) if new_user_cuts else 0,
                "total_cut": round(sum(new_user_cuts), 2),
            },
            "old_users": {
                "count": len(old_user_cuts),
                "avg_cut": round(statistics.mean(old_user_cuts), 2) if old_user_cuts else 0,
                "total_cut": round(sum(old_user_cuts), 2),
            },
        },
    }

    return analysis


def generate_recommendations(analysis: dict, config: dict = None) -> list[str]:
    recommendations = []

    overall = analysis.get("overall_stats", {})
    quartiles = analysis.get("quartile_stats", [])
    user_stats = analysis.get("user_type_stats", {})

    if quartiles and len(quartiles) >= 4:
        q1_ratio = quartiles[0]["total_cut"] / analysis["total_cut"] * 100 if analysis["total_cut"] > 0 else 0
        q4_ratio = quartiles[3]["total_cut"] / analysis["total_cut"] * 100 if analysis["total_cut"] > 0 else 0

        if q1_ratio > 70:
            recommendations.append(
                f"⚠️ 前 25% 的人砍掉了 {q1_ratio:.1f}% 的价格，前期比例过高。"
                f"建议降低阶段 1 的 price_ratio 到 45-50%。"
            )

        if q4_ratio < 3:
            recommendations.append(
                f"⚠️ 后 25% 的人只砍掉了 {q4_ratio:.1f}% 的价格，"
                f"最后阶段体验差。建议提高最小砍价金额或减少后期人数比例。"
            )

    if overall.get("stdev", 0) > overall.get("mean", 1) * 2:
        recommendations.append(
            "⚠️ 砍价金额标准差过大，波动不稳定。建议缩小 random_range 范围。"
        )

    new_avg = user_stats.get("new_users", {}).get("avg_cut", 0)
    old_avg = user_stats.get("old_users", {}).get("avg_cut", 1)
    if old_avg > 0 and new_avg / old_avg > 5:
        recommendations.append(
            f"⚠️ 新用户砍价均值是老用户的 {new_avg/old_avg:.1f} 倍，差距过大。"
            f"建议降低 new_user_multiplier 到 2.0-3.0。"
        )

    if not analysis.get("completed", True):
        recommendations.append(
            "❌ 砍价未完成。建议增加总人数或提高单次砍价金额。"
        )

    if not recommendations:
        recommendations.append("✅ 砍价参数表现良好，无需调整。")

    return recommendations


def print_analysis(analysis: dict, recommendations: list[str]) -> None:
    print(f"\n{'='*60}")
    print("📊 砍价数据分析报告")
    print(f"{'='*60}")

    print(f"\n总参与人数：{analysis['total_people']}")
    print(f"总砍价金额：¥{analysis['total_cut']}")
    print(f"是否完成：{'是' if analysis['completed'] else '否'}")

    overall = analysis["overall_stats"]
    print(f"\n{'─'*60}")
    print("整体统计")
    print(f"{'─'*60}")
    print(f"均值：¥{overall['mean']}")
    print(f"中位数：¥{overall['median']}")
    print(f"标准差：¥{overall['stdev']}")
    print(f"最大值：¥{overall['max']}")
    print(f"最小值：¥{overall['min']}")

    print(f"\n{'─'*60}")
    print("分段统计")
    print(f"{'─'*60}")
    for q in analysis["quartile_stats"]:
        pct = q["total_cut"] / analysis["total_cut"] * 100 if analysis["total_cut"] > 0 else 0
        print(f"Q{q['quartile']}（{q['people']}人）："
              f"总砍 ¥{q['total_cut']}（{pct:.1f}%），"
              f"均值 ¥{q['avg_cut']}，"
              f"范围 ¥{q['min_cut']}-¥{q['max_cut']}")

    user_stats = analysis["user_type_stats"]
    print(f"\n{'─'*60}")
    print("用户类型统计")
    print(f"{'─'*60}")
    print(f"新用户：{user_stats['new_users']['count']} 人，"
          f"均砍 ¥{user_stats['new_users']['avg_cut']}，"
          f"共砍 ¥{user_stats['new_users']['total_cut']}")
    print(f"老用户：{user_stats['old_users']['count']} 人，"
          f"均砍 ¥{user_stats['old_users']['avg_cut']}，"
          f"共砍 ¥{user_stats['old_users']['total_cut']}")

    print(f"\n{'─'*60}")
    print("💡 优化建议")
    print(f"{'─'*60}")
    for rec in recommendations:
        print(f"  {rec}")

    print(f"\n{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description="砍价数据分析器")
    parser.add_argument("--data", help="历史砍价数据文件 (JSON)")
    parser.add_argument("--simulation-result", help="模拟结果文件 (JSON)")
    parser.add_argument("--config", help="活动配置文件 (JSON)")
    parser.add_argument("--output", help="分析结果输出文件 (JSON)")

    args = parser.parse_args()

    sequence = None
    config_data = None

    if args.simulation_result:
        data = json.loads(Path(args.simulation_result).read_text(encoding="utf-8"))
        sequence = data.get("best_sequence", [])
        config_data = data.get("config")
    elif args.data:
        data = json.loads(Path(args.data).read_text(encoding="utf-8"))
        if isinstance(data, list):
            sequence = data
        else:
            sequence = data.get("sequence", data.get("best_sequence", []))
    else:
        print("错误：需要 --data 或 --simulation-result 参数", file=sys.stderr)
        sys.exit(1)

    if args.config:
        config_data = json.loads(Path(args.config).read_text(encoding="utf-8"))

    analysis = analyze_sequence(sequence)
    recommendations = generate_recommendations(analysis, config_data)

    print_analysis(analysis, recommendations)

    if args.output:
        result = {
            "analysis": analysis,
            "recommendations": recommendations,
        }
        Path(args.output).write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"详细分析已写入：{args.output}")


if __name__ == "__main__":
    main()
