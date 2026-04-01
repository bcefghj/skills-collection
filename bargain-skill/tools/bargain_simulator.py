#!/usr/bin/env python3
"""
砍价模拟器

批量运行砍价模拟，统计关键指标，输出模拟报告。

用法：
  python3 bargain_simulator.py --config config.json --simulations 100
  python3 bargain_simulator.py --price 5999 --people 50 --mode classic --simulations 50
"""

from __future__ import annotations

import json
import argparse
import sys
import statistics
from pathlib import Path

from bargain_engine import BargainConfig, generate_sequence, summarize_sequence, round_money


def run_simulation(
    config: BargainConfig,
    num_simulations: int = 100,
    new_user_ratio: float = 0.5,
) -> dict:
    all_summaries = []
    all_sequences = []

    for i in range(num_simulations):
        seq = generate_sequence(config, new_user_ratio, seed=None)
        summary = summarize_sequence(seq, config)
        all_summaries.append(summary)
        all_sequences.append(seq)

    completed_count = sum(1 for s in all_summaries if s["completed"])
    avg_people = statistics.mean(s["total_people"] for s in all_summaries)
    avg_cut = statistics.mean(s["avg_cut"] for s in all_summaries)
    avg_max_cut = statistics.mean(s["max_cut"] for s in all_summaries)
    avg_min_cut = statistics.mean(s["min_cut"] for s in all_summaries)
    avg_first_10 = statistics.mean(s["first_10_pct_ratio"] for s in all_summaries)
    avg_last_10 = statistics.mean(s["last_10_pct_ratio"] for s in all_summaries)

    best_idx = min(range(len(all_sequences)), key=lambda i: all_sequences[i][-1]["remaining"])
    best_sequence = all_sequences[best_idx]

    curve_points = []
    if best_sequence:
        step = max(1, len(best_sequence) // 20)
        for i in range(0, len(best_sequence), step):
            curve_points.append({
                "person": best_sequence[i]["index"],
                "remaining": best_sequence[i]["remaining"],
                "progress": best_sequence[i]["progress"],
            })
        if best_sequence[-1] not in [curve_points[-1] if curve_points else None]:
            curve_points.append({
                "person": best_sequence[-1]["index"],
                "remaining": best_sequence[-1]["remaining"],
                "progress": best_sequence[-1]["progress"],
            })

    return {
        "config": {
            "original_price": config.original_price,
            "target_price": config.target_price,
            "total_cut": config.total_cut,
            "total_people": config.total_people,
            "mode": config.mode,
        },
        "simulation": {
            "num_simulations": num_simulations,
            "new_user_ratio": new_user_ratio,
        },
        "results": {
            "completion_rate": round_money(completed_count / num_simulations * 100),
            "avg_people_to_complete": round_money(avg_people),
            "avg_cut_per_person": round_money(avg_cut),
            "avg_max_single_cut": round_money(avg_max_cut),
            "avg_min_single_cut": round_money(avg_min_cut),
            "first_10_pct_cut_ratio": round_money(avg_first_10),
            "last_10_pct_cut_ratio": round_money(avg_last_10),
        },
        "curve": curve_points,
        "best_sequence": best_sequence,
    }


def print_report(result: dict) -> None:
    config = result["config"]
    sim = result["simulation"]
    results = result["results"]
    curve = result["curve"]

    print(f"\n{'='*60}")
    print(f"📊 砍价模拟报告（{sim['num_simulations']} 次模拟）")
    print(f"{'='*60}")
    print(f"\n商品原价：¥{config['original_price']}")
    print(f"目标价格：¥{config['target_price']}")
    print(f"砍价总额：¥{config['total_cut']}")
    print(f"计划人数：{config['total_people']} 人")
    print(f"砍价模式：{config['mode']}")
    print(f"新用户比例：{sim['new_user_ratio']*100:.0f}%")

    print(f"\n{'─'*60}")
    print(f"📈 关键指标")
    print(f"{'─'*60}")
    print(f"完成率：{results['completion_rate']}%")
    print(f"平均完成人数：{results['avg_people_to_complete']} 人")
    print(f"单次砍价均值：¥{results['avg_cut_per_person']}")
    print(f"最大单次砍价：¥{results['avg_max_single_cut']}")
    print(f"最小单次砍价：¥{results['avg_min_single_cut']}")
    print(f"前 10% 的人砍掉：{results['first_10_pct_cut_ratio']}%")
    print(f"后 10% 的人砍掉：{results['last_10_pct_cut_ratio']}%")

    print(f"\n{'─'*60}")
    print(f"📉 砍价曲线")
    print(f"{'─'*60}")

    if curve:
        max_bar = 40
        max_price = config["original_price"]
        for point in curve:
            bar_len = int(point["remaining"] / max_price * max_bar) if max_price > 0 else 0
            bar = "█" * bar_len
            print(f"  第{point['person']:3d}人 | {bar:<{max_bar}} ¥{point['remaining']:>8.2f} ({point['progress']:5.1f}%)")

    print(f"\n{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description="砍价模拟器")
    parser.add_argument("--config", help="活动配置文件路径 (JSON)")
    parser.add_argument("--price", type=float, help="原价")
    parser.add_argument("--target", type=float, default=0, help="目标价")
    parser.add_argument("--people", type=int, default=50, help="砍价人数")
    parser.add_argument("--mode", default="classic", help="砍价模式")
    parser.add_argument("--new-ratio", type=float, default=0.5, help="新用户比例")
    parser.add_argument("--simulations", type=int, default=100, help="模拟次数")
    parser.add_argument("--output", help="输出文件路径 (JSON)")

    args = parser.parse_args()

    if args.config:
        data = json.loads(Path(args.config).read_text(encoding="utf-8"))
        config = BargainConfig.from_dict(data)
        new_ratio = data.get("activity", {}).get("new_user_ratio", args.new_ratio)
    elif args.price:
        config = BargainConfig(
            original_price=args.price,
            target_price=args.target,
            total_people=args.people,
            mode=args.mode,
        )
        new_ratio = args.new_ratio
    else:
        print("错误：需要 --config 或 --price 参数", file=sys.stderr)
        sys.exit(1)

    result = run_simulation(config, args.simulations, new_ratio)

    print_report(result)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"详细结果已写入：{args.output}")


if __name__ == "__main__":
    main()
