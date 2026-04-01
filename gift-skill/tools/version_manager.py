#!/usr/bin/env python3
"""
版本管理器

管理礼物方案的版本存档与回滚。

Usage:
    python3 version_manager.py --action <backup|rollback|list> --slug <slug> [--version <version>] [--base-dir <path>]
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime


def backup(base_dir, slug):
    """Create a version backup."""
    plan_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(plan_dir, "versions")

    if not os.path.exists(plan_dir):
        print(f"Error: Plan '{slug}' not found.", file=sys.stderr)
        sys.exit(1)

    os.makedirs(versions_dir, exist_ok=True)

    meta_path = os.path.join(plan_dir, "meta.json")
    version = "v1"
    if os.path.exists(meta_path):
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        version = meta.get("version", "v1")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = os.path.join(versions_dir, f"{version}_{timestamp}")
    os.makedirs(backup_dir, exist_ok=True)

    for fname in ["profile.md", "plan.md", "meta.json", "SKILL.md"]:
        src = os.path.join(plan_dir, fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(backup_dir, fname))

    print(f"✅ 已备份 {slug} {version} → {backup_dir}")
    return backup_dir


def rollback(base_dir, slug, version):
    """Rollback to a specific version."""
    plan_dir = os.path.join(base_dir, slug)
    versions_dir = os.path.join(plan_dir, "versions")

    if not os.path.exists(versions_dir):
        print(f"Error: No versions found for '{slug}'.", file=sys.stderr)
        sys.exit(1)

    target_dir = None
    for d in sorted(os.listdir(versions_dir)):
        if d.startswith(version):
            target_dir = os.path.join(versions_dir, d)
            break

    if not target_dir or not os.path.exists(target_dir):
        print(f"Error: Version '{version}' not found.", file=sys.stderr)
        sys.exit(1)

    backup(base_dir, slug)

    for fname in os.listdir(target_dir):
        src = os.path.join(target_dir, fname)
        dst = os.path.join(plan_dir, fname)
        shutil.copy2(src, dst)

    print(f"✅ 已回滚 {slug} → {version}")


def list_versions(base_dir, slug):
    """List all versions."""
    versions_dir = os.path.join(base_dir, slug, "versions")

    if not os.path.exists(versions_dir):
        print(f"暂无版本记录：{slug}")
        return

    versions = sorted(os.listdir(versions_dir))
    if not versions:
        print(f"暂无版本记录：{slug}")
        return

    print(f"📋 {slug} 的版本历史：\n")
    for v in versions:
        v_path = os.path.join(versions_dir, v)
        if os.path.isdir(v_path):
            files = os.listdir(v_path)
            print(f"  📁 {v}（{len(files)} 个文件）")


def main():
    parser = argparse.ArgumentParser(description="版本管理")
    parser.add_argument("--action", required=True, choices=["backup", "rollback", "list"])
    parser.add_argument("--slug", required=True)
    parser.add_argument("--version", default="")
    parser.add_argument("--base-dir", default="./gifts")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.base_dir, args.slug)
    elif args.action == "rollback":
        if not args.version:
            print("Error: --version is required for rollback.", file=sys.stderr)
            sys.exit(1)
        rollback(args.base_dir, args.slug, args.version)
    elif args.action == "list":
        list_versions(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
