#!/usr/bin/env python3
"""
砍价引擎

核心砍价金额计算逻辑，支持多种衰减模型和策略。

用法：
  python3 bargain_engine.py --config config.json --user-type new --current-progress 0.3
  python3 bargain_engine.py --price 5999 --target 0 --people 50 --mode classic --output sequence.json
"""

from __future__ import annotations

import json
import math
import argparse
import sys
from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass, field, asdict
from typing import Optional
import random


@dataclass
class Stage:
    name: str
    people_ratio: float
    price_ratio: float
    min_cut: float = 0.01
    max_cut: Optional[float] = None
    random_range: tuple = (0.8, 1.2)


@dataclass
class BargainConfig:
    original_price: float
    target_price: float = 0.0
    total_people: int = 50
    mode: str = "classic"
    new_user_multiplier: float = 2.5
    min_cut: float = 0.01
    stages: list = field(default_factory=list)
    crit_enabled: bool = False
    crit_probability: float = 0.05
    crit_multiplier: float = 3.0
    free_enabled: bool = False
    free_probability: float = 0.001
    guaranteed_min: Optional[float] = None

    def __post_init__(self):
        if not self.stages:
            self.stages = get_default_stages(self.mode)

    @property
    def total_cut(self) -> float:
        return self.original_price - self.target_price

    @classmethod
    def from_dict(cls, data: dict) -> "BargainConfig":
        product = data.get("product", {})
        activity = data.get("activity", {})
        algo = data.get("algorithm", {})

        config = cls(
            original_price=product.get("original_price", 999),
            target_price=product.get("target_price", 0),
            total_people=activity.get("max_participants", 50),
            mode=algo.get("mode", "classic"),
            new_user_multiplier=algo.get("new_user_multiplier", 2.5),
            min_cut=algo.get("min_cut", 0.01),
            crit_enabled=algo.get("crit_enabled", False),
            crit_probability=algo.get("crit_probability", 0.05),
            crit_multiplier=algo.get("crit_multiplier", 3.0),
            free_enabled=algo.get("free_enabled", False),
            free_probability=algo.get("free_probability", 0.001),
            guaranteed_min=algo.get("guaranteed_min"),
        )

        for s in algo.get("stages", []):
            config.stages.append(Stage(
                name=s["name"],
                people_ratio=s["people_ratio"],
                price_ratio=s["price_ratio"],
                min_cut=s.get("min_cut", config.min_cut),
                max_cut=s.get("max_cut"),
                random_range=tuple(s.get("random_range", [0.8, 1.2])),
            ))

        if not config.stages:
            config.stages = get_default_stages(config.mode)

        return config


def get_default_stages(mode: str) -> list[Stage]:
    if mode == "classic":
        return [
            Stage("兴奋期", 0.30, 0.60, random_range=(0.7, 1.3)),
            Stage("推进期", 0.30, 0.30, random_range=(0.8, 1.2)),
            Stage("冲刺期", 0.40, 0.10, min_cut=0.01, random_range=(0.5, 1.5)),
        ]
    elif mode == "tiered":
        return [
            Stage("第一阶", 0.20, 0.40),
            Stage("第二阶", 0.25, 0.30),
            Stage("第三阶", 0.25, 0.20),
            Stage("第四阶", 0.30, 0.10, min_cut=0.01),
        ]
    elif mode == "even":
        return [
            Stage("匀速", 1.0, 1.0, random_range=(0.8, 1.2)),
        ]
    elif mode == "lucky":
        return [
            Stage("兴奋期", 0.25, 0.50, random_range=(0.5, 1.5)),
            Stage("推进期", 0.35, 0.35, random_range=(0.6, 1.4)),
            Stage("冲刺期", 0.40, 0.15, random_range=(0.3, 1.7)),
        ]
    elif mode == "guaranteed":
        return [
            Stage("保底期", 0.50, 0.60, random_range=(0.9, 1.1)),
            Stage("冲刺期", 0.50, 0.40, random_range=(0.9, 1.1)),
        ]
    else:
        return get_default_stages("classic")


def round_money(value: float) -> float:
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def calculate_single_cut(
    config: BargainConfig,
    person_index: int,
    remaining_price: float,
    is_new_user: bool = True,
) -> float:
    if remaining_price <= 0:
        return 0.0

    total_people = config.total_people
    total_cut = config.total_cut

    current_stage = None
    people_before = 0
    price_before = 0.0

    for stage in config.stages:
        stage_people = int(total_people * stage.people_ratio)
        stage_price = total_cut * stage.price_ratio
        if person_index < people_before + stage_people:
            current_stage = stage
            break
        people_before += stage_people
        price_before += stage_price
    else:
        current_stage = config.stages[-1]
        people_before = total_people - int(total_people * current_stage.people_ratio)

    stage_people = int(total_people * current_stage.people_ratio)
    stage_total = total_cut * current_stage.price_ratio
    person_in_stage = person_index - people_before
    remaining_in_stage = max(1, stage_people - person_in_stage)

    stage_remaining = max(0, stage_total - (stage_total * person_in_stage / max(1, stage_people)))
    base_amount = stage_remaining / remaining_in_stage

    low, high = current_stage.random_range
    random_factor = random.uniform(low, high)
    amount = base_amount * random_factor

    if is_new_user:
        amount *= config.new_user_multiplier

    if config.crit_enabled and random.random() < config.crit_probability:
        amount *= config.crit_multiplier

    if config.free_enabled and random.random() < config.free_probability:
        amount = remaining_price

    if config.guaranteed_min is not None:
        amount = max(amount, config.guaranteed_min)

    amount = max(amount, current_stage.min_cut)

    amount = min(amount, remaining_price)

    if person_index == total_people - 1 and remaining_price > 0:
        amount = remaining_price

    return round_money(amount)


def generate_sequence(
    config: BargainConfig,
    new_user_ratio: float = 0.5,
    seed: Optional[int] = None,
) -> list[dict]:
    if seed is not None:
        random.seed(seed)

    sequence = []
    remaining = config.total_cut

    new_user_indices = set(
        random.sample(
            range(config.total_people),
            int(config.total_people * new_user_ratio),
        )
    )

    for i in range(config.total_people):
        is_new = i in new_user_indices
        cut = calculate_single_cut(config, i, remaining, is_new)
        remaining = round_money(remaining - cut)
        if remaining < 0:
            remaining = 0.0

        sequence.append({
            "index": i + 1,
            "is_new_user": is_new,
            "cut_amount": cut,
            "remaining": remaining,
            "progress": round_money((1 - remaining / config.total_cut) * 100) if config.total_cut > 0 else 100,
        })

        if remaining <= 0:
            break

    return sequence


def summarize_sequence(sequence: list[dict], config: BargainConfig) -> dict:
    cuts = [s["cut_amount"] for s in sequence]
    total_people = len(sequence)

    first_10_pct = sum(c["cut_amount"] for c in sequence[:max(1, total_people // 10)])
    last_10_pct = sum(c["cut_amount"] for c in sequence[-max(1, total_people // 10):])

    return {
        "total_people": total_people,
        "total_cut": round_money(sum(cuts)),
        "avg_cut": round_money(sum(cuts) / total_people) if total_people > 0 else 0,
        "max_cut": round_money(max(cuts)) if cuts else 0,
        "min_cut": round_money(min(cuts)) if cuts else 0,
        "median_cut": round_money(sorted(cuts)[len(cuts) // 2]) if cuts else 0,
        "first_10_pct_total": round_money(first_10_pct),
        "first_10_pct_ratio": round_money(first_10_pct / config.total_cut * 100) if config.total_cut > 0 else 0,
        "last_10_pct_total": round_money(last_10_pct),
        "last_10_pct_ratio": round_money(last_10_pct / config.total_cut * 100) if config.total_cut > 0 else 0,
        "completed": sequence[-1]["remaining"] <= 0.01 if sequence else False,
    }


def main():
    parser = argparse.ArgumentParser(description="砍价引擎")
    parser.add_argument("--config", help="活动配置文件路径 (JSON)")
    parser.add_argument("--price", type=float, help="原价")
    parser.add_argument("--target", type=float, default=0, help="目标价")
    parser.add_argument("--people", type=int, default=50, help="砍价人数")
    parser.add_argument("--mode", default="classic", help="砍价模式")
    parser.add_argument("--new-ratio", type=float, default=0.5, help="新用户比例")
    parser.add_argument("--seed", type=int, help="随机种子（可复现）")
    parser.add_argument("--output", help="输出文件路径")

    args = parser.parse_args()

    if args.config:
        from pathlib import Path
        data = json.loads(Path(args.config).read_text(encoding="utf-8"))
        config = BargainConfig.from_dict(data)
    elif args.price:
        config = BargainConfig(
            original_price=args.price,
            target_price=args.target,
            total_people=args.people,
            mode=args.mode,
        )
    else:
        print("错误：需要 --config 或 --price 参数", file=sys.stderr)
        sys.exit(1)

    sequence = generate_sequence(config, args.new_ratio, args.seed)
    summary = summarize_sequence(sequence, config)

    result = {
        "config": {
            "original_price": config.original_price,
            "target_price": config.target_price,
            "total_cut": config.total_cut,
            "total_people": config.total_people,
            "mode": config.mode,
        },
        "summary": summary,
        "sequence": sequence,
    }

    output = json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        from pathlib import Path
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"结果已写入：{args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
