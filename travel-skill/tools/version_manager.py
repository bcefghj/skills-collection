#!/usr/bin/env python3
"""
版本管理工具

- 备份当前版本
- 回滚到历史版本
- 列出历史版本
"""

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def backup(slug: str, base_dir: str) -> str:
    """备份当前版本"""
    skill_dir = Path(base_dir) / slug
    if not skill_dir.exists():
        print(f"错误：Skill {slug} 不存在", file=sys.stderr)
        sys.exit(1)

    meta_path = skill_dir / "meta.json"
    if meta_path.exists():
        with open(meta_path, 'r', encoding='utf-8') as f:
            meta = json.load(f)
        version = meta.get("version", "v1")
    else:
        version = "v1"

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = skill_dir / "versions" / f"{version}_{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    for f in skill_dir.iterdir():
        if f.name in ("versions", "knowledge"):
            continue
        if f.is_file():
            shutil.copy2(f, backup_dir / f.name)

    print(f"版本已备份：{backup_dir.name}")
    return str(backup_dir)


def rollback(slug: str, version: str, base_dir: str) -> bool:
    """回滚到指定版本"""
    skill_dir = Path(base_dir) / slug
    versions_dir = skill_dir / "versions"

    if not versions_dir.exists():
        print(f"错误：没有可回滚的历史版本", file=sys.stderr)
        sys.exit(1)

    target = None
    for d in sorted(versions_dir.iterdir(), reverse=True):
        if d.is_dir() and d.name.startswith(version):
            target = d
            break

    if not target:
        print(f"错误：找不到版本 {version}", file=sys.stderr)
        print("可用版本：")
        list_versions(slug, base_dir)
        sys.exit(1)

    backup(slug, base_dir)

    for f in target.iterdir():
        if f.is_file():
            shutil.copy2(f, skill_dir / f.name)

    print(f"已回滚到版本：{target.name}")
    return True


def list_versions(slug: str, base_dir: str) -> list[str]:
    """列出历史版本"""
    versions_dir = Path(base_dir) / slug / "versions"
    if not versions_dir.exists():
        print("暂无历史版本")
        return []

    versions = []
    for d in sorted(versions_dir.iterdir(), reverse=True):
        if d.is_dir():
            versions.append(d.name)
            files = [f.name for f in d.iterdir() if f.is_file()]
            print(f"  {d.name} — 文件：{', '.join(files)}")

    return versions


def main():
    parser = argparse.ArgumentParser(description="版本管理工具")
    parser.add_argument("--action", required=True,
                        choices=["backup", "rollback", "list"],
                        help="操作类型")
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="回滚目标版本")
    parser.add_argument("--base-dir", default="./trips", help="基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("错误：--version 必填", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
