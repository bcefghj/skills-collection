#!/usr/bin/env python3
"""Skill 文件管理工具

用法：
    python3 skill_writer.py --action list --base-dir ./girlfriends
"""

import argparse
import json
import sys
from pathlib import Path


def list_skills(base_dir: str):
    """列出所有已生成的女友档案"""
    base = Path(base_dir)
    if not base.exists():
        print("还没有创建任何档案")
        return

    skills = []
    for meta_file in base.glob("*/meta.json"):
        try:
            with open(meta_file, "r", encoding="utf-8") as f:
                meta = json.load(f)
            skills.append(meta)
        except (json.JSONDecodeError, IOError):
            continue

    if not skills:
        print("还没有创建任何档案")
        return

    print(f"共 {len(skills)} 个女友档案：\n")
    for s in skills:
        name = s.get("name", "未知")
        slug = s.get("slug", "未知")
        version = s.get("version", "v1")
        created = s.get("created_at", "未知")[:10]
        updated = s.get("updated_at", "未知")[:10]
        corrections = s.get("corrections_count", 0)

        profile = s.get("profile", {})
        duration = profile.get("duration", "")
        mbti = profile.get("mbti", "")

        print(f"  [{slug}] {name}")
        print(f"    版本：{version} | 创建：{created} | 更新：{updated}")
        if duration:
            print(f"    在一起：{duration}")
        if mbti:
            print(f"    MBTI：{mbti}")
        if corrections > 0:
            print(f"    纠正次数：{corrections}")
        print()


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理")
    parser.add_argument("--action", required=True, choices=["list"])
    parser.add_argument("--base-dir", default="./girlfriends")

    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)


if __name__ == "__main__":
    main()
