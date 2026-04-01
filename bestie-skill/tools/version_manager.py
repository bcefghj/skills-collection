#!/usr/bin/env python3
"""版本管理器

功能：备份当前版本、回滚到历史版本、列出版本历史
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime


def backup(base_dir: str, slug: str):
    """备份当前版本"""
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")
    meta_path = os.path.join(skill_dir, "meta.json")

    if not os.path.isdir(skill_dir):
        print(f"Skill 目录不存在：{skill_dir}", file=sys.stderr)
        sys.exit(1)

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    current_version = meta.get("version", "v1")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{current_version}_{timestamp}"
    backup_dir = os.path.join(versions_dir, backup_name)

    os.makedirs(backup_dir, exist_ok=True)

    for filename in ["SKILL.md", "memories.md", "persona.md", "meta.json"]:
        src = os.path.join(skill_dir, filename)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(backup_dir, filename))

    print(f"✅ 已备份 {slug} 版本 {current_version} → versions/{backup_name}")


def rollback(base_dir: str, slug: str, version: str):
    """回滚到指定版本"""
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")

    if not os.path.isdir(versions_dir):
        print(f"没有历史版本", file=sys.stderr)
        sys.exit(1)

    target_dir = None
    for item in sorted(os.listdir(versions_dir), reverse=True):
        if item.startswith(version):
            target_dir = os.path.join(versions_dir, item)
            break

    if not target_dir:
        print(f"未找到版本 {version}", file=sys.stderr)
        print("可用版本：")
        for item in sorted(os.listdir(versions_dir)):
            print(f"  - {item}")
        sys.exit(1)

    backup(base_dir, slug)

    for filename in ["SKILL.md", "memories.md", "persona.md", "meta.json"]:
        src = os.path.join(target_dir, filename)
        dst = os.path.join(skill_dir, filename)
        if os.path.exists(src):
            shutil.copy2(src, dst)

    print(f"✅ 已回滚 {slug} 到版本 {version}")


def list_versions(base_dir: str, slug: str):
    """列出版本历史"""
    versions_dir = os.path.join(base_dir, slug, "versions")

    if not os.path.isdir(versions_dir):
        print("没有历史版本")
        return

    versions = sorted(os.listdir(versions_dir))
    if not versions:
        print("没有历史版本")
        return

    print(f"📋 {slug} 的版本历史：\n")
    for v in versions:
        meta_path = os.path.join(versions_dir, v, "meta.json")
        if os.path.exists(meta_path):
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
            print(f"  - {v} (版本 {meta.get('version', '?')})")
        else:
            print(f"  - {v}")


def main():
    parser = argparse.ArgumentParser(description="版本管理器")
    parser.add_argument(
        "--action",
        required=True,
        choices=["backup", "rollback", "list"],
        help="操作",
    )
    parser.add_argument("--base-dir", default="./besties", help="Skill 基础目录")
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="目标版本（rollback 时需要）")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.base_dir, args.slug)
    elif args.action == "rollback":
        if not args.version:
            print("rollback 需要 --version 参数", file=sys.stderr)
            sys.exit(1)
        rollback(args.base_dir, args.slug, args.version)
    elif args.action == "list":
        list_versions(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
