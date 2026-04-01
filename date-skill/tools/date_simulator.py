#!/usr/bin/env python3
"""约会场景模拟器 - 生成约会场景描述和对话模板"""

import argparse
import json
import sys
from pathlib import Path


SCENARIOS = {
    "first_chat": {
        "name": "第一次聊天",
        "description": "刚加好友/匹配成功后的第一次对话",
        "goals": ["建立好感", "找到共同话题", "让对方愿意继续聊"],
        "tips": [
            "从对方的资料/朋友圈切入，而不是'在吗'",
            "分享有趣的事，而不是查户口式提问",
            "适度的幽默，但不要用力过猛",
            "不要太快要微信/手机号",
        ],
    },
    "ask_out": {
        "name": "邀约见面",
        "description": "从线上聊天过渡到线下见面",
        "goals": ["自然地提出见面", "让对方感觉安全舒适", "确定时间地点"],
        "tips": [
            "先铺垫共同兴趣，再提出一起去",
            "给出具体的时间和地点，而不是'有空出来玩'",
            "给对方拒绝的空间，不要施压",
            "如果被婉拒，优雅退出不纠缠",
        ],
    },
    "first_date": {
        "name": "第一次约会",
        "description": "第一次线下见面",
        "goals": ["留下好印象", "建立线下舒适感", "为第二次见面铺垫"],
        "tips": [
            "准时到达，最好提前几分钟",
            "穿着得体，干净整洁最重要",
            "多听少说，展现真诚的好奇心",
            "注意肢体语言，保持开放姿态",
            "不要看手机",
            "结束后当天发消息说回到了+今天很开心",
        ],
    },
    "confession": {
        "name": "表白",
        "description": "确认关系的表白对话",
        "goals": ["真诚表达感情", "给对方思考空间", "无论结果都体面"],
        "tips": [
            "选择合适的时机（对方心情好、两人独处）",
            "真诚 > 浪漫，不需要太多套路",
            "说具体喜欢的点，而不是泛泛的'我喜欢你'",
            "给对方时间考虑，不要当场要答案",
            "如果被拒绝，优雅接受",
        ],
    },
    "cold_chat": {
        "name": "冷场救急",
        "description": "聊天陷入尴尬冷场时的应对",
        "goals": ["自然地重启话题", "不让对方感到压力"],
        "tips": [
            "分享一个有趣的事/图片/视频",
            "提到之前聊过的话题的后续",
            "问一个有趣的假设性问题",
            "不要发'在吗''你怎么不说话了'",
        ],
    },
    "read_no_reply": {
        "name": "已读不回",
        "description": "对方已读但没有回复的处理",
        "goals": ["保持淡定", "不失去面子", "保留后续空间"],
        "tips": [
            "不要连续追问'看到了吗''你忙吗'",
            "给对方时间和空间",
            "过一段时间后用新话题自然重启",
            "如果持续不回，识别信号并调整策略",
        ],
    },
    "conflict": {
        "name": "处理分歧",
        "description": "约会中遇到观点不同或小摩擦",
        "goals": ["理解对方立场", "不升级冲突", "找到平衡点"],
        "tips": [
            "先听完对方的想法，不要急着反驳",
            "用'我觉得...'而不是'你应该...'",
            "求同存异，不是所有事都需要达成一致",
            "如果是你的错，真诚道歉",
        ],
    },
}


def list_scenarios() -> str:
    """列出所有场景"""
    lines = ["# 约会场景列表", ""]
    for key, scenario in SCENARIOS.items():
        lines.append(f"## {scenario['name']} (`{key}`)")
        lines.append(f"{scenario['description']}")
        lines.append("")
    return "\n".join(lines)


def get_scenario(name: str) -> str:
    """获取场景详情"""
    scenario = SCENARIOS.get(name)
    if not scenario:
        return f"未知场景: {name}\n可用场景: {', '.join(SCENARIOS.keys())}"

    lines = [
        f"# {scenario['name']}",
        "",
        f"**场景描述**：{scenario['description']}",
        "",
        "**目标**：",
    ]
    for goal in scenario["goals"]:
        lines.append(f"- {goal}")

    lines.extend(["", "**技巧提醒**："])
    for tip in scenario["tips"]:
        lines.append(f"- {tip}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="约会场景模拟器")
    parser.add_argument("--list", action="store_true", help="列出所有场景")
    parser.add_argument("--scenario", help="场景名称")
    parser.add_argument("--output", help="输出文件路径")
    args = parser.parse_args()

    if args.list:
        output = list_scenarios()
    elif args.scenario:
        output = get_scenario(args.scenario)
    else:
        print("Error: Specify --list or --scenario", file=sys.stderr)
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output, encoding="utf-8")
        print(f"Saved to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
