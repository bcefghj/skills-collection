#!/usr/bin/env python3
"""版本存档与回滚工具

每次更新 Skill 前自动存档当前版本，支持回滚到任意历史版本。

Usage:
    python3 version_manager.py --action backup --slug bytedance-backend --base-dir ./profiles
    python3 version_manager.py --action rollback --slug bytedance-backend --version v2 --base-dir ./profiles
    python3 version_manager.py --action list --slug bytedance-backend --base-dir ./profiles
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime


VERSIONED_FILES = ["SKILL.md", "profile.md", "ecosystem.md", "survival.md", "meta.json"]


def get_current_version(slug: str, base_dir: str) -> str:
    """获取当前版本号"""
    meta_path = os.path.join(base_dir, slug, "meta.json")
    if os.path.exists(meta_path):
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
            return meta.get("version", "v1")
        except (json.JSONDecodeError, IOError):
            pass
    return "v1"


def backup(slug: str, base_dir: str) -> str:
    """存档当前版本"""
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")
    os.makedirs(versions_dir, exist_ok=True)

    current_version = get_current_version(slug, base_dir)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = os.path.join(versions_dir, f"{current_version}_{timestamp}")
    os.makedirs(backup_dir, exist_ok=True)

    for filename in VERSIONED_FILES:
        src = os.path.join(skill_dir, filename)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(backup_dir, filename))

    print(f"已存档版本 {current_version} → {backup_dir}")
    return backup_dir


def rollback(slug: str, version: str, base_dir: str) -> bool:
    """回滚到指定版本"""
    skill_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(skill_dir, "versions")

    if not os.path.exists(versions_dir):
        print(f"未找到版本历史: {versions_dir}", file=sys.stderr)
        return False

    target_dir = None
    for dirname in sorted(os.listdir(versions_dir), reverse=True):
        if dirname.startswith(version):
            target_dir = os.path.join(versions_dir, dirname)
            break

    if not target_dir:
        print(f"未找到版本 {version}", file=sys.stderr)
        return False

    # 先备份当前版本
    backup(slug, base_dir)

    # 回滚
    for filename in VERSIONED_FILES:
        src = os.path.join(target_dir, filename)
        dst = os.path.join(skill_dir, filename)
        if os.path.exists(src):
            shutil.copy2(src, dst)

    print(f"已回滚到版本 {version}")
    return True


def list_versions(slug: str, base_dir: str) -> list[str]:
    """列出所有历史版本"""
    versions_dir = os.path.join(base_dir, slug, "versions")
    if not os.path.exists(versions_dir):
        return []

    versions = []
    for dirname in sorted(os.listdir(versions_dir)):
        full_path = os.path.join(versions_dir, dirname)
        if os.path.isdir(full_path):
            files = [f for f in os.listdir(full_path) if f in VERSIONED_FILES]
            versions.append(f"{dirname} ({len(files)} 个文件)")

    return versions


def main():
    parser = argparse.ArgumentParser(description="版本存档与回滚工具")
    parser.add_argument("--action", required=True, choices=["backup", "rollback", "list"],
                        help="操作类型")
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="目标版本（rollback 时必填）")
    parser.add_argument("--base-dir", default="./profiles", help="基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("--version 参数必填", file=sys.stderr)
            sys.exit(1)
        success = rollback(args.slug, args.version, args.base_dir)
        if not success:
            sys.exit(1)
    elif args.action == "list":
        versions = list_versions(args.slug, args.base_dir)
        if versions:
            print(f"版本历史（{args.slug}）:")
            for v in versions:
                print(f"  - {v}")
        else:
            print("暂无版本历史")


if __name__ == "__main__":
    main()
