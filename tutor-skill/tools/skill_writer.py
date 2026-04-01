#!/usr/bin/env python3
"""
Skill 文件管理工具
支持列出、查看已生成的家教 Skill
"""

import argparse
import json
import os
import sys


def list_skills(base_dir: str) -> str:
    """列出所有已生成的家教 Skill"""
    if not os.path.isdir(base_dir):
        return "暂无任何家教 Skill。"

    skills = []
    for slug in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, slug, "meta.json")
        if os.path.isfile(meta_path):
            try:
                with open(meta_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                skills.append(meta)
            except (json.JSONDecodeError, KeyError):
                skills.append({"slug": slug, "name": slug, "error": "meta.json 解析失败"})

    if not skills:
        return "暂无任何家教 Skill。"

    lines = [f"共 {len(skills)} 个家教 Skill：\n"]
    for s in skills:
        name = s.get("name", s.get("slug", "?"))
        slug = s.get("slug", "?")
        version = s.get("version", "?")
        subject = s.get("profile", {}).get("subject", "")
        grade = s.get("profile", {}).get("grade_level", "")
        updated = s.get("updated_at", "")

        info = f"  📚 {name} (/{slug})"
        if subject:
            info += f" — {subject}"
        if grade:
            info += f" · {grade}"
        info += f"  [v{version}]"
        if updated:
            info += f"  更新于 {updated[:10]}"
        if s.get("error"):
            info += f"  ⚠️ {s['error']}"

        lines.append(info)

    return "\n".join(lines)


def show_skill(base_dir: str, slug: str) -> str:
    """查看某个 Skill 的详细信息"""
    meta_path = os.path.join(base_dir, slug, "meta.json")
    if not os.path.isfile(meta_path):
        return f"未找到 Skill: {slug}"

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    return json.dumps(meta, ensure_ascii=False, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理")
    parser.add_argument("--action", required=True, choices=["list", "show"], help="操作类型")
    parser.add_argument("--base-dir", default="./tutors", help="Skill 基础目录")
    parser.add_argument("--slug", default="", help="Skill slug（show 操作需要）")
    args = parser.parse_args()

    if args.action == "list":
        print(list_skills(args.base_dir))
    elif args.action == "show":
        if not args.slug:
            print("错误：show 操作需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        print(show_skill(args.base_dir, args.slug))


if __name__ == "__main__":
    main()
