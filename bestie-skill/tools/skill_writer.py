#!/usr/bin/env python3
"""Skill 文件管理器

功能：列出已有 Skill、验证 Skill 完整性
"""

import argparse
import json
import os
import sys
from pathlib import Path


def list_skills(base_dir: str):
    """列出所有已有的闺蜜 Skill"""
    if not os.path.isdir(base_dir):
        print("还没有创建任何闺蜜 Skill")
        return

    skills = []
    for item in os.listdir(base_dir):
        skill_dir = os.path.join(base_dir, item)
        meta_path = os.path.join(skill_dir, "meta.json")

        if os.path.isdir(skill_dir) and os.path.exists(meta_path):
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
            skills.append(meta)

    if not skills:
        print("还没有创建任何闺蜜 Skill")
        return

    print(f"共 {len(skills)} 个闺蜜 Skill：\n")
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

        tags = s.get("tags", {})
        personality = ", ".join(tags.get("personality", [])[:3])

        print(f"  📌 {name} (/{slug})")
        print(f"     版本：{version} | 创建：{created} | 更新：{updated}")
        if duration:
            print(f"     认识：{duration}")
        if mbti or personality:
            info_parts = []
            if mbti:
                info_parts.append(mbti)
            if personality:
                info_parts.append(personality)
            print(f"     标签：{' · '.join(info_parts)}")
        if corrections > 0:
            print(f"     纠正次数：{corrections}")
        print()


def verify_skill(base_dir: str, slug: str):
    """验证 Skill 文件完整性"""
    skill_dir = os.path.join(base_dir, slug)
    required_files = ["SKILL.md", "memories.md", "persona.md", "meta.json"]

    if not os.path.isdir(skill_dir):
        print(f"Skill 目录不存在：{skill_dir}", file=sys.stderr)
        sys.exit(1)

    missing = []
    for f in required_files:
        if not os.path.exists(os.path.join(skill_dir, f)):
            missing.append(f)

    if missing:
        print(f"⚠️ 缺少文件：{', '.join(missing)}")
    else:
        print(f"✅ Skill {slug} 完整")


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理器")
    parser.add_argument(
        "--action",
        required=True,
        choices=["list", "verify"],
        help="操作：list=列出所有, verify=验证完整性",
    )
    parser.add_argument("--base-dir", default="./besties", help="Skill 基础目录")
    parser.add_argument("--slug", help="Skill slug（verify 时需要）")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)
    elif args.action == "verify":
        if not args.slug:
            print("verify 操作需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        verify_skill(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
