#!/usr/bin/env python3
"""
版本管理工具

支持：
- 备份当前版本
- 列出历史版本
- 回滚到指定版本
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime


def backup(slug: str, base_dir: str) -> None:
    skill_dir = os.path.join(base_dir, slug)
    if not os.path.isdir(skill_dir):
        print(f"未找到 Skill 目录：{skill_dir}", file=sys.stderr)
        sys.exit(1)

    meta_path = os.path.join(skill_dir, "meta.json")
    version = "v1"
    if os.path.isfile(meta_path):
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        version = meta.get("version", "v1")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{version}_{timestamp}"
    backup_dir = os.path.join(skill_dir, "versions", backup_name)
    os.makedirs(backup_dir, exist_ok=True)

    for filename in ["memorial.md", "portrait.md", "meta.json", "SKILL.md"]:
        src = os.path.join(skill_dir, filename)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(backup_dir, filename))

    print(f"版本已备份：{backup_name}")
    print(f"备份位置：{backup_dir}")


def list_versions(slug: str, base_dir: str) -> None:
    versions_dir = os.path.join(base_dir, slug, "versions")
    if not os.path.isdir(versions_dir):
        print("暂无历史版本。")
        return

    versions = sorted(os.listdir(versions_dir))
    if not versions:
        print("暂无历史版本。")
        return

    print(f"历史版本（共 {len(versions)} 个）：\n")
    for v in versions:
        v_dir = os.path.join(versions_dir, v)
        if os.path.isdir(v_dir):
            files = os.listdir(v_dir)
            print(f"  {v} ({len(files)} 个文件)")


def rollback(slug: str, version: str, base_dir: str) -> None:
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")

    matching = [
        v for v in os.listdir(versions_dir) if v.startswith(version)
    ]

    if not matching:
        print(f"未找到版本：{version}", file=sys.stderr)
        print("可用版本：")
        list_versions(slug, base_dir)
        sys.exit(1)

    target_version = sorted(matching)[-1]
    backup_dir = os.path.join(versions_dir, target_version)

    backup(slug, base_dir)

    for filename in os.listdir(backup_dir):
        src = os.path.join(backup_dir, filename)
        dst = os.path.join(skill_dir, filename)
        shutil.copy2(src, dst)

    print(f"已回滚到版本：{target_version}")


def main():
    parser = argparse.ArgumentParser(description="版本管理工具")
    parser.add_argument(
        "--action",
        required=True,
        choices=["backup", "list", "rollback"],
        help="操作类型",
    )
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--base-dir", default="./family", help="基础目录")
    parser.add_argument("--version", help="版本号（rollback 操作需要）")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("rollback 操作需要提供 --version 参数", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)


if __name__ == "__main__":
    main()
