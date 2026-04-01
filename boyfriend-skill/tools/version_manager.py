#!/usr/bin/env python3
"""版本存档与回滚工具

用法：
    python3 version_manager.py --action backup --slug xiaomei --base-dir ./girlfriends
    python3 version_manager.py --action rollback --slug xiaomei --version v1 --base-dir ./girlfriends
    python3 version_manager.py --action list --slug xiaomei --base-dir ./girlfriends
"""

import argparse
import json
import shutil
import sys
from pathlib import Path
from datetime import datetime


def backup(slug: str, base_dir: str):
    """存档当前版本"""
    skill_dir = Path(base_dir) / slug
    if not skill_dir.exists():
        print(f"档案不存在：{skill_dir}", file=sys.stderr)
        sys.exit(1)

    meta_file = skill_dir / "meta.json"
    if meta_file.exists():
        with open(meta_file, "r", encoding="utf-8") as f:
            meta = json.load(f)
        version = meta.get("version", "v1")
    else:
        version = "v1"

    versions_dir = skill_dir / "versions"
    versions_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = versions_dir / f"{version}_{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    for f in ["communication.md", "persona.md", "meta.json", "SKILL.md"]:
        src = skill_dir / f
        if src.exists():
            shutil.copy2(str(src), str(backup_dir / f))

    print(f"已存档：{backup_dir}")


def rollback(slug: str, version: str, base_dir: str):
    """回滚到指定版本"""
    skill_dir = Path(base_dir) / slug
    versions_dir = skill_dir / "versions"

    if not versions_dir.exists():
        print("没有可回滚的版本", file=sys.stderr)
        sys.exit(1)

    target_dir = None
    for d in sorted(versions_dir.iterdir(), reverse=True):
        if d.is_dir() and d.name.startswith(version):
            target_dir = d
            break

    if not target_dir:
        print(f"找不到版本：{version}", file=sys.stderr)
        print(f"可用版本：{[d.name for d in versions_dir.iterdir() if d.is_dir()]}")
        sys.exit(1)

    backup(slug, base_dir)

    for f in target_dir.iterdir():
        if f.is_file():
            shutil.copy2(str(f), str(skill_dir / f.name))

    print(f"已回滚到：{target_dir.name}")


def list_versions(slug: str, base_dir: str):
    """列出所有版本"""
    versions_dir = Path(base_dir) / slug / "versions"

    if not versions_dir.exists():
        print("没有历史版本")
        return

    versions = sorted(
        [d for d in versions_dir.iterdir() if d.is_dir()],
        key=lambda d: d.name,
        reverse=True,
    )

    if not versions:
        print("没有历史版本")
        return

    print(f"{slug} 的历史版本：\n")
    for v in versions:
        files = [f.name for f in v.iterdir() if f.is_file()]
        print(f"  {v.name}")
        print(f"    文件：{', '.join(files)}")
        print()


def main():
    parser = argparse.ArgumentParser(description="版本存档与回滚")
    parser.add_argument("--action", required=True, choices=["backup", "rollback", "list"])
    parser.add_argument("--slug", required=True)
    parser.add_argument("--version", help="回滚目标版本")
    parser.add_argument("--base-dir", default="./girlfriends")

    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("回滚需要指定 --version", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
