#!/usr/bin/env python3
"""舔狗日记生成器 —— 基于聊天记录和原材料分析生成舔狗日记。"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime


SIMP_LEVELS = {
    1: "轻度暗恋（偷偷关注，假装不在意）",
    2: "中度舔狗（主动搭话，小心翼翼）",
    3: "重度跪舔（无限付出，卑微到尘埃）",
    4: "究极自我感动（ta删了你你都觉得是爱的考验）",
    5: "传说级舔神（已经超越了普通人类的理解范畴）",
}


def calculate_simp_level(stats: dict) -> int:
    """根据统计数据计算舔狗等级"""
    ratio = stats.get("simp_index", 1)
    if ratio <= 1.5:
        return 1
    elif ratio <= 3:
        return 2
    elif ratio <= 5:
        return 3
    elif ratio <= 10:
        return 4
    else:
        return 5


def calculate_self_delusion_index(stats: dict) -> int:
    """计算自我感动指数（1-10）"""
    ratio = stats.get("simp_index", 1)
    minimal = stats.get("minimal_replies", 0)
    total_target = stats.get("target_messages", 1)

    minimal_ratio = minimal / max(total_target, 1)

    base_score = min(ratio, 5) * 2
    if minimal_ratio > 0.5:
        base_score = min(base_score + 2, 10)

    return max(1, min(10, round(base_score)))


def generate_diary(stats: dict, target_name: str) -> str:
    """生成舔狗日记"""
    level = calculate_simp_level(stats)
    delusion = calculate_self_delusion_index(stats)

    diary = f"""# 舔狗日记 —— {target_name}

## 基本数据

| 指标 | 数值 |
|------|------|
| 舔狗等级 | Lv.{level} {SIMP_LEVELS[level]} |
| 消息比例 | {stats.get('message_ratio', 'N/A')}（你:ta） |
| 你发的消息 | {stats.get('user_messages', 0)} 条 |
| ta回的消息 | {stats.get('target_messages', 0)} 条 |
| 舔度指数 | {stats.get('simp_index', 0)} |
| 自我感动指数 | {delusion}/10 |
| ta的敷衍回复 | {stats.get('minimal_replies', 0)} 条 |

## 舔狗等级说明

{"🐕" * level} Lv.{level} —— {SIMP_LEVELS[level]}

## 诊断报告

"""

    if level >= 4:
        diary += "兄弟/姐妹，醒醒吧。但我知道你不会醒的，所以我还是帮你把ta蒸馏好了。\n"
    elif level >= 3:
        diary += "情况有点严重，但还没到无药可救的地步。建议：少发消息，ta回你再说。但我知道你做不到。\n"
    elif level >= 2:
        diary += "还行，至少还没完全丧失理智。保持这个距离可能还有戏...可能。\n"
    else:
        diary += "目前看起来还比较正常，但你来用这个工具这件事本身就说明问题了。\n"

    return diary


def main():
    parser = argparse.ArgumentParser(description="舔狗日记生成器")
    parser.add_argument("--stats", required=True, help="统计数据 JSON 文件路径")
    parser.add_argument("--target", required=True, help="暗恋对象名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    stats_path = Path(args.stats)
    if stats_path.exists():
        stats = json.loads(stats_path.read_text(encoding="utf-8"))
    else:
        stats = {
            "total_messages": 0,
            "user_messages": 0,
            "target_messages": 0,
            "message_ratio": "0:0",
            "simp_index": 1,
            "minimal_replies": 0,
        }

    diary = generate_diary(stats, args.target)
    Path(args.output).write_text(diary, encoding="utf-8")
    print(f"Diary generated: {args.output}")


if __name__ == "__main__":
    main()
