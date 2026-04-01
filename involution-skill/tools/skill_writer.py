#!/usr/bin/env python3
"""Skill 文件管理工具

管理生成的内卷 Skill 文件，支持列出、创建目录结构等操作。

Usage:
    python3 skill_writer.py --action list --base-dir ./profiles
    python3 skill_writer.py --action init --slug bytedance-backend --base-dir ./profiles
"""

import argparse
import json
import os
import sys
from datetime import datetime


def list_skills(base_dir: str) -> list[dict]:
    """列出所有已生成的内卷 Skill"""
    skills = []

    if not os.path.exists(base_dir):
        return skills

    for slug in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, slug, "meta.json")
        if os.path.exists(meta_path):
            try:
                with open(meta_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                skills.append(meta)
            except (json.JSONDecodeError, IOError):
                skills.append({"slug": slug, "name": slug, "error": "meta.json 解析失败"})

    return skills


def init_skill_dir(slug: str, base_dir: str) -> str:
    """初始化 Skill 目录结构"""
    dirs = [
        os.path.join(base_dir, slug),
        os.path.join(base_dir, slug, "versions"),
        os.path.join(base_dir, slug, "knowledge", "overtime"),
        os.path.join(base_dir, slug, "knowledge", "chats"),
        os.path.join(base_dir, slug, "knowledge", "screenshots"),
    ]

    for d in dirs:
        os.makedirs(d, exist_ok=True)

    return os.path.join(base_dir, slug)


def format_skill_list(skills: list[dict]) -> str:
    """格式化 Skill 列表输出"""
    if not skills:
        return "暂无已生成的内卷 Skill。\n使用 /create-involution 创建你的第一个内卷分析。"

    lines = []
    lines.append(f"已生成的内卷 Skill（共 {len(skills)} 个）:")
    lines.append("")

    for i, skill in enumerate(skills, 1):
        name = skill.get("name", skill.get("slug", "unknown"))
        slug = skill.get("slug", "unknown")
        scene = skill.get("scene", {})
        index = scene.get("involution_index", "?")
        severity = scene.get("severity", "?")
        version = skill.get("version", "v1")
        updated = skill.get("updated_at", "?")

        lines.append(f"  {i}. {name}")
        lines.append(f"     slug: {slug} | 内卷指数: {index}/100 | {severity}")
        lines.append(f"     版本: {version} | 更新时间: {updated}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理工具")
    parser.add_argument("--action", required=True, choices=["list", "init"],
                        help="操作类型")
    parser.add_argument("--slug", help="Skill slug（init 时必填）")
    parser.add_argument("--base-dir", default="./profiles", help="基础目录")
    args = parser.parse_args()

    if args.action == "list":
        skills = list_skills(args.base_dir)
        print(format_skill_list(skills))
    elif args.action == "init":
        if not args.slug:
            print("--slug 参数必填", file=sys.stderr)
            sys.exit(1)
        path = init_skill_dir(args.slug, args.base_dir)
        print(f"目录结构已创建: {path}")


if __name__ == "__main__":
    main()
