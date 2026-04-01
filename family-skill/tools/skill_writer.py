#!/usr/bin/env python3
"""
Skill 文件管理工具

支持：
- 列出所有已创建的亲人纪念 Skill
- 查看单个 Skill 的详细信息
"""

import argparse
import json
import os
import sys
from datetime import datetime


def list_skills(base_dir: str) -> None:
    if not os.path.isdir(base_dir):
        print("尚未创建任何亲人纪念。")
        return

    skills = []
    for slug in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, slug, "meta.json")
        if os.path.isfile(meta_path):
            try:
                with open(meta_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                skills.append(meta)
            except (json.JSONDecodeError, IOError):
                skills.append({"slug": slug, "name": slug, "relation": "未知"})

    if not skills:
        print("尚未创建任何亲人纪念。")
        return

    print(f"共 {len(skills)} 位亲人纪念：\n")
    for s in skills:
        name = s.get("name", s.get("slug", "未知"))
        relation = s.get("relation", "")
        slug = s.get("slug", "")
        version = s.get("version", "v1")
        created = s.get("created_at", "")[:10]
        updated = s.get("updated_at", "")[:10]
        corrections = s.get("corrections_count", 0)

        relation_str = f"（{relation}）" if relation else ""
        print(f"  {name}{relation_str}")
        print(f"    slug: {slug} | 版本: {version} | 创建: {created} | 更新: {updated}")
        if corrections > 0:
            print(f"    修正记录: {corrections} 次")
        print()


def show_skill(base_dir: str, slug: str) -> None:
    meta_path = os.path.join(base_dir, slug, "meta.json")
    if not os.path.isfile(meta_path):
        print(f"未找到 Skill：{slug}", file=sys.stderr)
        sys.exit(1)

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    print(json.dumps(meta, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理工具")
    parser.add_argument(
        "--action",
        required=True,
        choices=["list", "show"],
        help="操作类型",
    )
    parser.add_argument("--base-dir", default="./family", help="基础目录")
    parser.add_argument("--slug", help="Skill slug（show 操作需要）")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)
    elif args.action == "show":
        if not args.slug:
            print("show 操作需要提供 --slug 参数", file=sys.stderr)
            sys.exit(1)
        show_skill(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
