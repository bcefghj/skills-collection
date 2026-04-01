#!/usr/bin/env python3
"""
Skill 文件管理工具

- 列出所有已生成的旅行 Skill
- 创建目录结构
- 生成 meta.json
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def list_skills(base_dir: str) -> list[dict]:
    """列出所有已生成的旅行 Skill"""
    base = Path(base_dir)
    skills = []

    if not base.exists():
        return skills

    for meta_file in sorted(base.glob("*/meta.json")):
        try:
            with open(meta_file, 'r', encoding='utf-8') as f:
                meta = json.load(f)
            skills.append({
                "slug": meta.get("slug", meta_file.parent.name),
                "name": meta.get("name", ""),
                "destination": meta.get("destination", ""),
                "version": meta.get("version", "v1"),
                "created_at": meta.get("created_at", ""),
                "updated_at": meta.get("updated_at", ""),
            })
        except (json.JSONDecodeError, IOError):
            skills.append({
                "slug": meta_file.parent.name,
                "name": "（读取错误）",
            })

    return skills


def create_structure(slug: str, base_dir: str) -> str:
    """创建旅行 Skill 目录结构"""
    base = Path(base_dir) / slug
    dirs = [
        base / "versions",
        base / "knowledge" / "notes",
        base / "knowledge" / "bookings",
        base / "knowledge" / "maps",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    return str(base)


def create_meta(slug: str, name: str, destination: str, base_dir: str, **kwargs) -> str:
    """创建 meta.json"""
    meta = {
        "name": name,
        "slug": slug,
        "destination": destination,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "version": "v1",
        "profile": {
            "duration_days": kwargs.get("days"),
            "travel_dates": kwargs.get("dates"),
            "travelers": kwargs.get("travelers"),
            "budget_level": kwargs.get("budget_level"),
            "style_tags": kwargs.get("style_tags", []),
        },
        "special_requirements": kwargs.get("requirements", []),
        "knowledge_sources": [],
        "corrections_count": 0,
    }

    meta_path = Path(base_dir) / slug / "meta.json"
    meta_path.parent.mkdir(parents=True, exist_ok=True)
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    return str(meta_path)


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理工具")
    parser.add_argument("--action", required=True,
                        choices=["list", "create", "meta"],
                        help="操作类型")
    parser.add_argument("--base-dir", default="./trips", help="基础目录")
    parser.add_argument("--slug", help="Skill slug")
    parser.add_argument("--name", help="旅行名称")
    parser.add_argument("--destination", help="目的地")
    args = parser.parse_args()

    if args.action == "list":
        skills = list_skills(args.base_dir)
        if not skills:
            print("暂无旅行 Skill。使用 /create-trip 创建第一个！")
        else:
            print(f"共 {len(skills)} 个旅行 Skill：\n")
            for s in skills:
                print(f"  /{s['slug']}")
                print(f"    {s.get('name', '')} — {s.get('destination', '')}")
                print(f"    版本 {s.get('version', '?')} · 创建于 {s.get('created_at', '?')[:10]}")
                print()

    elif args.action == "create":
        if not args.slug:
            print("错误：--slug 必填", file=sys.stderr)
            sys.exit(1)
        path = create_structure(args.slug, args.base_dir)
        print(f"目录结构已创建：{path}")

    elif args.action == "meta":
        if not all([args.slug, args.name, args.destination]):
            print("错误：--slug、--name、--destination 必填", file=sys.stderr)
            sys.exit(1)
        path = create_meta(args.slug, args.name, args.destination, args.base_dir)
        print(f"meta.json 已创建：{path}")


if __name__ == "__main__":
    main()
