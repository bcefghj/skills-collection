#!/usr/bin/env python3
"""
版本存档与回滚工具
每次更新 Skill 前自动备份，支持回滚到任意历史版本
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime


def backup(slug: str, base_dir: str) -> str:
    """备份当前版本"""
    skill_dir = os.path.join(base_dir, slug)
    if not os.path.isdir(skill_dir):
        return f"错误：Skill 目录不存在 {skill_dir}"

    meta_path = os.path.join(skill_dir, "meta.json")
    if not os.path.isfile(meta_path):
        return f"错误：meta.json 不存在"

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    version = meta.get("version", "v0")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{version}_{timestamp}"
    backup_dir = os.path.join(skill_dir, "versions", backup_name)

    os.makedirs(backup_dir, exist_ok=True)

    for filename in ["teaching.md", "persona.md", "meta.json", "SKILL.md"]:
        src = os.path.join(skill_dir, filename)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(backup_dir, filename))

    return f"✅ 已备份 {slug} {version} → versions/{backup_name}/"


def rollback(slug: str, version: str, base_dir: str) -> str:
    """回滚到指定版本"""
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")

    if not os.path.isdir(versions_dir):
        return f"错误：没有找到任何历史版本"

    target_dir = None
    for dirname in sorted(os.listdir(versions_dir), reverse=True):
        if dirname.startswith(version):
            target_dir = os.path.join(versions_dir, dirname)
            break

    if not target_dir:
        available = sorted(os.listdir(versions_dir))
        return f"错误：未找到版本 {version}\n可用版本：{', '.join(available)}"

    backup(slug, base_dir)

    for filename in ["teaching.md", "persona.md", "meta.json", "SKILL.md"]:
        src = os.path.join(target_dir, filename)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(skill_dir, filename))

    return f"✅ 已回滚 {slug} 到 {version}（当前版本已备份）"


def list_versions(slug: str, base_dir: str) -> str:
    """列出所有历史版本"""
    versions_dir = os.path.join(base_dir, slug, "versions")

    if not os.path.isdir(versions_dir):
        return "暂无历史版本。"

    versions = sorted(os.listdir(versions_dir))
    if not versions:
        return "暂无历史版本。"

    lines = [f"{slug} 的历史版本（共 {len(versions)} 个）：\n"]
    for v in versions:
        v_dir = os.path.join(versions_dir, v)
        files = os.listdir(v_dir) if os.path.isdir(v_dir) else []
        lines.append(f"  📦 {v}  ({len(files)} 个文件)")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="版本管理工具")
    parser.add_argument("--action", required=True, choices=["backup", "rollback", "list"], help="操作类型")
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", default="", help="目标版本（rollback 需要）")
    parser.add_argument("--base-dir", default="./tutors", help="Skill 基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        print(backup(args.slug, args.base_dir))
    elif args.action == "rollback":
        if not args.version:
            print("错误：rollback 需要 --version 参数", file=sys.stderr)
            sys.exit(1)
        print(rollback(args.slug, args.version, args.base_dir))
    elif args.action == "list":
        print(list_versions(args.slug, args.base_dir))


if __name__ == "__main__":
    main()
