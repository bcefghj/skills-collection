#!/usr/bin/env python3
"""Skill 文件管理工具 —— 列出和管理已创建的 Skill。"""

import argparse
import json
import sys
from pathlib import Path


def list_skills(base_dir: str):
    """列出所有已创建的 Skill"""
    base = Path(base_dir)
    if not base.exists():
        print("还没有创建任何舔狗 Skill。快去舔一个！")
        return

    skills = []
    for skill_dir in sorted(base.iterdir()):
        if not skill_dir.is_dir():
            continue
        meta_path = skill_dir / "meta.json"
        if meta_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            skills.append(meta)
        else:
            skills.append({"slug": skill_dir.name, "name": skill_dir.name})

    if not skills:
        print("还没有创建任何舔狗 Skill。快去舔一个！")
        return

    print(f"🐶 舔狗列表（共 {len(skills)} 个）\n")
    for s in skills:
        name = s.get("name", "Unknown")
        slug = s.get("slug", "unknown")
        version = s.get("version", "v1")
        simp_stats = s.get("simp_stats", {})
        level = simp_stats.get("simp_level", "未知")

        print(f"  💗 {name} (/{slug})")
        print(f"     版本：{version} | 舔狗等级：{level}")
        if simp_stats.get("message_ratio"):
            print(f"     消息比例：{simp_stats['message_ratio']}")
        print()


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理")
    parser.add_argument(
        "--action",
        required=True,
        choices=["list"],
        help="操作类型",
    )
    parser.add_argument("--base-dir", default="./simps", help="基础目录")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)


if __name__ == "__main__":
    main()
