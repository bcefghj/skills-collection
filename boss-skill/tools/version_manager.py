#!/usr/bin/env python3
"""版本存档与回滚工具

用法：
    python3 version_manager.py --action backup --slug <slug> --base-dir ./bosses
    python3 version_manager.py --action rollback --slug <slug> --version v1 --base-dir ./bosses
    python3 version_manager.py --action list --slug <slug> --base-dir ./bosses
"""

import argparse
import json
import shutil
import sys
from pathlib import Path
from datetime import datetime


def backup(slug: str, base_dir: str) -> None:
    """备份当前版本"""
    boss_dir = Path(base_dir) / slug
    if not boss_dir.exists():
        print(f"错误：目录不存在 {boss_dir}", file=sys.stderr)
        sys.exit(1)

    meta_file = boss_dir / "meta.json"
    if meta_file.exists():
        with open(meta_file, "r", encoding="utf-8") as f:
            meta = json.load(f)
        current_version = meta.get("version", "v0")
    else:
        current_version = "v0"

    versions_dir = boss_dir / "versions"
    versions_dir.mkdir(parents=True, exist_ok=True)

    backup_dir = versions_dir / current_version
    backup_dir.mkdir(parents=True, exist_ok=True)

    for file_name in ["management.md", "persona.md", "meta.json", "SKILL.md"]:
        src = boss_dir / file_name
        if src.exists():
            shutil.copy2(src, backup_dir / file_name)

    print(f"版本 {current_version} 已备份到 {backup_dir}")


def rollback(slug: str, version: str, base_dir: str) -> None:
    """回滚到指定版本"""
    boss_dir = Path(base_dir) / slug
    backup_dir = boss_dir / "versions" / version

    if not backup_dir.exists():
        print(f"错误：版本 {version} 不存在", file=sys.stderr)
        available = list_versions(slug, base_dir, silent=True)
        if available:
            print(f"可用版本：{', '.join(available)}", file=sys.stderr)
        sys.exit(1)

    for file_name in ["management.md", "persona.md", "meta.json", "SKILL.md"]:
        src = backup_dir / file_name
        if src.exists():
            shutil.copy2(src, boss_dir / file_name)

    meta_file = boss_dir / "meta.json"
    if meta_file.exists():
        with open(meta_file, "r", encoding="utf-8") as f:
            meta = json.load(f)
        meta["version"] = version
        meta["updated_at"] = datetime.now().isoformat()
        meta["rollback_from"] = meta.get("version", "unknown")
        with open(meta_file, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"已回滚到版本 {version}")


def list_versions(slug: str, base_dir: str, silent: bool = False) -> list[str]:
    """列出所有可用版本"""
    versions_dir = Path(base_dir) / slug / "versions"
    if not versions_dir.exists():
        if not silent:
            print("没有历史版本。")
        return []

    versions = sorted(d.name for d in versions_dir.iterdir() if d.is_dir())

    if not silent:
        if versions:
            print(f"{slug} 的历史版本：")
            for v in versions:
                vdir = versions_dir / v
                files = [f.name for f in vdir.iterdir()]
                print(f"  {v} — 包含文件: {', '.join(files)}")
        else:
            print("没有历史版本。")

    return versions


def main():
    parser = argparse.ArgumentParser(description="版本存档与回滚工具")
    parser.add_argument(
        "--action",
        required=True,
        choices=["backup", "rollback", "list"],
        help="操作类型",
    )
    parser.add_argument("--slug", required=True, help="Skill 标识符")
    parser.add_argument("--version", help="回滚目标版本")
    parser.add_argument("--base-dir", default="./bosses", help="基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("错误：rollback 操作需要 --version 参数", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
