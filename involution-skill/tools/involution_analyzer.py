#!/usr/bin/env python3
"""内卷指数计算器

综合加班数据、聊天记录分析、用户描述等多维度信息，
计算内卷指数（0-100）并生成分析报告。

Usage:
    python3 involution_analyzer.py --overtime /tmp/overtime_out.txt --chat /tmp/chat_out.txt --output /tmp/analysis.txt
    python3 involution_analyzer.py --manual --hours 55 --weekend-ratio 0.6 --output /tmp/analysis.txt
"""

import argparse
import json
import os
import sys
from dataclasses import dataclass, field


@dataclass
class InvolutionMetrics:
    """内卷指标数据"""
    weekly_hours: float = 40.0
    overtime_days_ratio: float = 0.0
    late_night_ratio: float = 0.0
    weekend_work_ratio: float = 0.0
    competition_ratio: float = 0.0
    marginal_return: float = 1.0
    anxiety_level: float = 0.0
    exit_cost: float = 0.0
    performative_ratio: float = 0.0


@dataclass
class InvolutionScore:
    """内卷评分结果"""
    time_occupation: float = 0.0
    competition_intensity: float = 0.0
    marginal_benefit: float = 0.0
    anxiety_conduction: float = 0.0
    lock_in_effect: float = 0.0
    total: float = 0.0
    severity: str = ""
    details: dict = field(default_factory=dict)


def calculate_score(metrics: InvolutionMetrics) -> InvolutionScore:
    """计算内卷指数"""
    score = InvolutionScore()

    # 时间占用（25分）：基于周工作时长
    if metrics.weekly_hours <= 40:
        score.time_occupation = 0
    elif metrics.weekly_hours <= 50:
        score.time_occupation = (metrics.weekly_hours - 40) / 10 * 10
    elif metrics.weekly_hours <= 60:
        score.time_occupation = 10 + (metrics.weekly_hours - 50) / 10 * 8
    elif metrics.weekly_hours <= 80:
        score.time_occupation = 18 + (metrics.weekly_hours - 60) / 20 * 7
    else:
        score.time_occupation = 25

    # 深夜和周末加成
    score.time_occupation = min(25, score.time_occupation
                                + metrics.late_night_ratio * 5
                                + metrics.weekend_work_ratio * 5)

    # 竞争烈度（25分）
    score.competition_intensity = min(25, metrics.competition_ratio * 25)

    # 边际效益（20分）：边际回报越低越卷
    if metrics.marginal_return >= 0.8:
        score.marginal_benefit = 0
    elif metrics.marginal_return >= 0.5:
        score.marginal_benefit = (0.8 - metrics.marginal_return) / 0.3 * 10
    elif metrics.marginal_return >= 0.2:
        score.marginal_benefit = 10 + (0.5 - metrics.marginal_return) / 0.3 * 7
    else:
        score.marginal_benefit = 17 + (0.2 - metrics.marginal_return) / 0.2 * 3
    score.marginal_benefit = min(20, score.marginal_benefit + metrics.performative_ratio * 5)

    # 焦虑传导（15分）
    score.anxiety_conduction = min(15, metrics.anxiety_level * 15)

    # 不可退出性（15分）
    score.lock_in_effect = min(15, metrics.exit_cost * 15)

    # 总分
    score.total = round(
        score.time_occupation
        + score.competition_intensity
        + score.marginal_benefit
        + score.anxiety_conduction
        + score.lock_in_effect
    )

    # 严重程度
    if score.total <= 20:
        score.severity = "正常竞争"
    elif score.total <= 40:
        score.severity = "轻度内卷"
    elif score.total <= 60:
        score.severity = "中度内卷"
    elif score.total <= 80:
        score.severity = "重度内卷"
    else:
        score.severity = "地狱级内卷"

    score.details = {
        "time_occupation": f"{score.time_occupation:.1f}/25",
        "competition_intensity": f"{score.competition_intensity:.1f}/25",
        "marginal_benefit": f"{score.marginal_benefit:.1f}/20",
        "anxiety_conduction": f"{score.anxiety_conduction:.1f}/15",
        "lock_in_effect": f"{score.lock_in_effect:.1f}/15",
    }

    return score


def format_report(score: InvolutionScore, metrics: InvolutionMetrics) -> str:
    """生成分析报告"""
    severity_emoji = {
        "正常竞争": "✅",
        "轻度内卷": "⚠️",
        "中度内卷": "🔶",
        "重度内卷": "🔴",
        "地狱级内卷": "💀",
    }

    lines = []
    lines.append("=" * 60)
    lines.append("内卷指数分析报告")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"内卷指数: {score.total}/100 {severity_emoji.get(score.severity, '🔥')}")
    lines.append(f"严重程度: {score.severity}")
    lines.append("")
    lines.append("--- 维度详情 ---")
    lines.append(f"  ⏰ 时间占用:   {score.details['time_occupation']}")
    lines.append(f"  ⚔️ 竞争烈度:   {score.details['competition_intensity']}")
    lines.append(f"  📉 边际效益:   {score.details['marginal_benefit']}")
    lines.append(f"  😰 焦虑传导:   {score.details['anxiety_conduction']}")
    lines.append(f"  🔒 不可退出性: {score.details['lock_in_effect']}")
    lines.append("")
    lines.append("--- 输入指标 ---")
    lines.append(f"  周均工作时长: {metrics.weekly_hours}h")
    lines.append(f"  加班天数占比: {metrics.overtime_days_ratio:.0%}")
    lines.append(f"  深夜工作占比: {metrics.late_night_ratio:.0%}")
    lines.append(f"  周末工作占比: {metrics.weekend_work_ratio:.0%}")
    lines.append(f"  表演性内卷占比: {metrics.performative_ratio:.0%}")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="内卷指数计算器")
    parser.add_argument("--overtime", help="加班分析结果文件")
    parser.add_argument("--chat", help="聊天分析结果文件")
    parser.add_argument("--manual", action="store_true", help="手动输入模式")
    parser.add_argument("--hours", type=float, default=40, help="周均工作时长")
    parser.add_argument("--overtime-ratio", type=float, default=0, help="加班天数占比 (0-1)")
    parser.add_argument("--late-night-ratio", type=float, default=0, help="深夜工作占比 (0-1)")
    parser.add_argument("--weekend-ratio", type=float, default=0, help="周末工作占比 (0-1)")
    parser.add_argument("--competition", type=float, default=0.5, help="竞争烈度 (0-1)")
    parser.add_argument("--marginal-return", type=float, default=0.5, help="边际回报 (0-1)")
    parser.add_argument("--anxiety", type=float, default=0.5, help="焦虑水平 (0-1)")
    parser.add_argument("--exit-cost", type=float, default=0.5, help="退出成本 (0-1)")
    parser.add_argument("--performative", type=float, default=0, help="表演性内卷占比 (0-1)")
    parser.add_argument("--output", default="/tmp/involution_analysis.txt", help="输出文件路径")
    parser.add_argument("--json", action="store_true", help="同时输出 JSON 格式")
    args = parser.parse_args()

    metrics = InvolutionMetrics(
        weekly_hours=args.hours,
        overtime_days_ratio=args.overtime_ratio,
        late_night_ratio=args.late_night_ratio,
        weekend_work_ratio=args.weekend_ratio,
        competition_ratio=args.competition,
        marginal_return=args.marginal_return,
        anxiety_level=args.anxiety,
        exit_cost=args.exit_cost,
        performative_ratio=args.performative,
    )

    score = calculate_score(metrics)
    report = format_report(score, metrics)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    if args.json:
        json_path = args.output.replace(".txt", ".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump({
                "score": score.total,
                "severity": score.severity,
                "details": score.details,
            }, f, ensure_ascii=False, indent=2)
        print(f"JSON 结果已写入 {json_path}")

    print(f"分析完成，结果已写入 {args.output}")
    print(f"内卷指数: {score.total}/100 ({score.severity})")


if __name__ == "__main__":
    main()
