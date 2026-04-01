#!/usr/bin/env python3
"""反卷生存指南生成器

根据内卷场景分析结果，生成定制化的反卷策略和话术。

Usage:
    python3 survival_guide_generator.py --scene "字节后端加班" --type overtime --severity 8 --output /tmp/guide.txt
"""

import argparse
import json
import os
import sys
from datetime import datetime


EXCUSE_TEMPLATES = {
    "overtime": {
        "polite": [
            "收到，我先把手头的高优先级处理完，评估一下今晚能 cover 多少。",
            "好的，我今天有个提前约好的事情，核心部分我远程处理一下。",
            "明白，我把文档同步好，确保进度不受影响，明早一早来搞。",
        ],
        "professional": [
            "这个需求的 ROI 我评估了一下，建议拆分优先级，P0 今晚搞定，P1 明天上午。",
            "建议建立 on-call 轮值制度，单人长期 on-call 不可持续，也影响响应质量。",
            "长期加班会导致代码质量下降，建议我们 review 一下排期的合理性。",
        ],
        "slacker": [
            "好的！（打开电脑，开始刷知乎）",
            "收到！（在工位坐了 2 小时，实际写了 3 行代码）",
            "马上！（打开 VS Code，实际在看 B 站）",
        ],
        "brave": [
            "这个 deadline 不太合理，建议调整排期，团队长期高强度加班不可持续。",
            "周末加班应该有对应的调休或补贴，这个咱们对齐一下？",
            "我理解业务紧急，但连续加班影响效率，建议讨论一下更可持续的方案。",
        ],
    },
    "peer_pressure": {
        "calm": [
            "每个人节奏不一样，我习惯集中精力高效完成。",
            "我的产出你可以看看，效率比时长重要。",
            "我下班早是因为上班没摸鱼，你要试试吗？",
        ],
        "philosophical": [
            "内卷是一个囚徒困境，最优策略是不参与。",
            "如果加班时长和产出成正比，那印度程序员早就统治世界了。",
            "你卷你的，我的 KPI 完成了就行。",
        ],
    },
    "leader_pressure": {
        "data": [
            "我这个季度的 OKR 完成率是 XX%，可以具体聊聊哪里需要提升？",
            "我整理了一下我的产出清单，方便的话我们对一下？",
            "我理解您的期望，我们能否具体聊聊 gap 在哪里？",
        ],
        "redirect": [
            "我最近在研究 XX 技术方案，想讨论一下落地可行性。",
            "我有个提效的想法，可以帮团队节省 XX 小时/周，要不要听听？",
            "我注意到团队在 XX 方面有改进空间，我可以牵头优化。",
        ],
    },
}

ANTI_INVOLUTION_QUOTES = [
    "你以为你在卷，其实你在帮公司省空调费。",
    "加班不会让你升职，只会让你的椅子先升天。",
    "996 的反义词不是 955，是「把活干完就走」。",
    "如果加班能解决问题，那问题早就解决了。",
    "你的身体是自己的，你的工位是公司的。",
    "真正的努力是让自己不可替代，而不是让自己不可休息。",
    "内卷的本质是用战术上的勤奋掩盖战略上的懒惰。",
    "当所有人都站起来看电影，没有人看得更清楚。",
    "你不是在加班，你是在延长自己被剥削的时间。",
    "最好的反卷是提高单位时间价值，而不是增加总时间。",
    "领导说「大家辛苦了」的时候，他已经在回家的路上了。",
    "你的周报写了 5000 字，你的代码只有 500 行。",
    "表演型加班的唯一观众是你自己。",
    "内卷是一场没有终点的马拉松，最先倒下的是你的发际线。",
    "与其卷同事，不如卷简历。",
    "摸鱼不可耻，无效加班才可耻。",
    "你不是不够努力，你是方向不对。",
    "别人卷是别人的事，你的健康是你自己的事。",
    "公司倒了换一家，身体垮了只有一个。",
    "最高效的工作方式是：上班干活，下班走人。",
]


def generate_guide(scene: str, inv_type: str, severity: int) -> str:
    """生成反卷指南"""
    lines = []
    lines.append("=" * 60)
    lines.append(f"反卷生存指南：{scene}")
    lines.append("=" * 60)
    lines.append("")

    # 话术库
    lines.append("--- 话术库 ---")
    lines.append("")

    if inv_type in ("overtime", "all"):
        lines.append("【场景：被要求加班】")
        for style, scripts in EXCUSE_TEMPLATES["overtime"].items():
            style_names = {"polite": "委婉版", "professional": "专业版",
                           "slacker": "摸鱼版", "brave": "勇者版"}
            lines.append(f"  [{style_names[style]}]")
            for s in scripts:
                lines.append(f"    - {s}")
        lines.append("")

    lines.append("【场景：同事在卷你不卷】")
    for style, scripts in EXCUSE_TEMPLATES["peer_pressure"].items():
        style_names = {"calm": "淡定版", "philosophical": "哲学版"}
        lines.append(f"  [{style_names[style]}]")
        for s in scripts:
            lines.append(f"    - {s}")
    lines.append("")

    lines.append("【场景：leader 暗示你不够「拼」】")
    for style, scripts in EXCUSE_TEMPLATES["leader_pressure"].items():
        style_names = {"data": "数据版", "redirect": "转移版"}
        lines.append(f"  [{style_names[style]}]")
        for s in scripts:
            lines.append(f"    - {s}")
    lines.append("")

    # 反卷金句
    lines.append("--- 反卷金句 TOP 10 ---")
    for i, quote in enumerate(ANTI_INVOLUTION_QUOTES[:10], 1):
        lines.append(f"  {i}. {quote}")
    lines.append("")

    # 策略建议（根据严重程度定制）
    lines.append("--- 策略建议 ---")
    lines.append("")

    if severity <= 3:
        lines.append("内卷程度：轻度")
        lines.append("策略：保持现状，设好边界即可")
        lines.append("  - 准点下班，不主动加戏")
        lines.append("  - 周报写清楚重点，不追求字数")
        lines.append("  - 拒绝无效会议")
    elif severity <= 6:
        lines.append("内卷程度：中度")
        lines.append("策略：主动管理预期，建立个人品牌")
        lines.append("  - 用产出说话，不用时间说话")
        lines.append("  - 找到你的不可替代性")
        lines.append("  - 开始准备 Plan B（更新简历、维护人脉）")
        lines.append("  - 学会说「不」的艺术")
    elif severity <= 8:
        lines.append("内卷程度：重度")
        lines.append("策略：积极准备退出，同时做好自我保护")
        lines.append("  - 立即开始面试，建立场外选项")
        lines.append("  - 严格控制加班时长，拒绝表演型加班")
        lines.append("  - 记录加班时长，必要时保留证据")
        lines.append("  - 关注身体和心理健康")
    else:
        lines.append("内卷程度：地狱级")
        lines.append("策略：尽快撤退")
        lines.append("  - 这个环境不值得你的健康")
        lines.append("  - 马上投简历，骑驴找马")
        lines.append("  - 在走之前，做好最低限度的工作即可")
        lines.append("  - 不要有愧疚感，公司不会因为你走就倒闭")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="反卷生存指南生成器")
    parser.add_argument("--scene", required=True, help="内卷场景名称")
    parser.add_argument("--type", default="all",
                        choices=["overtime", "academic", "resume", "interview",
                                 "performance", "parenting", "civil_service", "all"],
                        help="内卷类型")
    parser.add_argument("--severity", type=int, default=5, help="内卷严重程度 (1-10)")
    parser.add_argument("--output", default="/tmp/survival_guide.txt", help="输出文件路径")
    args = parser.parse_args()

    guide = generate_guide(args.scene, args.type, args.severity)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(guide)

    print(f"反卷指南已生成: {args.output}")


if __name__ == "__main__":
    main()
