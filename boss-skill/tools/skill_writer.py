#!/usr/bin/env python3
"""Skill 文件管理工具

用法：
    python3 skill_writer.py --action list --base-dir ./bosses
    python3 skill_writer.py --action create --slug <slug> --base-dir ./bosses
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime


def list_skills(base_dir: str) -> None:
    """列出所有已生成的老板 Skill"""
    base = Path(base_dir)
    if not base.exists():
        print("还没有创建任何老板 Skill。")
        return

    skills = []
    for d in sorted(base.iterdir()):
        if not d.is_dir():
            continue
        meta_file = d / "meta.json"
        if meta_file.exists():
            with open(meta_file, "r", encoding="utf-8") as f:
                meta = json.load(f)
            skills.append(meta)
        elif (d / "SKILL.md").exists():
            skills.append({"name": d.name, "slug": d.name, "version": "unknown"})

    if not skills:
        print("还没有创建任何老板 Skill。")
        return

    print(f"已创建 {len(skills)} 个老板 Skill：\n")
    for s in skills:
        name = s.get("name", "未知")
        slug = s.get("slug", "未知")
        version = s.get("version", "v?")
        company = s.get("profile", {}).get("company", "")
        role = s.get("profile", {}).get("role", "")
        updated = s.get("updated_at", "未知")
        corrections = s.get("corrections_count", 0)

        info = f"  {name} (/{slug})"
        if company or role:
            info += f" — {company} {role}".strip()
        info += f"  [{version}]"
        if corrections:
            info += f"  (修正 {corrections} 次)"
        info += f"  更新于 {updated}"
        print(info)


def create_structure(slug: str, base_dir: str) -> None:
    """创建老板 Skill 的目录结构"""
    base = Path(base_dir) / slug
    dirs = [
        base / "versions",
        base / "knowledge" / "meetings",
        base / "knowledge" / "messages",
        base / "knowledge" / "emails",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    print(f"目录结构已创建：{base}")


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理工具")
    parser.add_argument(
        "--action",
        required=True,
        choices=["list", "create"],
        help="操作类型",
    )
    parser.add_argument("--slug", help="Skill 标识符")
    parser.add_argument("--base-dir", default="./bosses", help="基础目录")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)
    elif args.action == "create":
        if not args.slug:
            print("错误：create 操作需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        create_structure(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
