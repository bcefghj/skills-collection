#!/usr/bin/env python3
"""版本管理工具

支持兄弟 Skill 的版本存档和回滚。
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path


def backup(slug: str, base_dir: str) -> None:
    """存档当前版本。"""
    skill_dir = Path(base_dir) / slug
    versions_dir = skill_dir / "versions"

    if not skill_dir.exists():
        print(f"错误：找不到 {skill_dir}", file=sys.stderr)
        sys.exit(1)

    meta_path = skill_dir / "meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        current_version = meta.get("version", "v1")
    else:
        current_version = "v1"

    version_dir = versions_dir / current_version
    version_dir.mkdir(parents=True, exist_ok=True)

    files_to_backup = ["memories.md", "persona.md", "meta.json", "SKILL.md"]
    backed_up = []
    for filename in files_to_backup:
        src = skill_dir / filename
        if src.exists():
            shutil.copy2(src, version_dir / filename)
            backed_up.append(filename)

    print(f"已存档 {current_version}：{', '.join(backed_up)} → {version_dir}")


def rollback(slug: str, version: str, base_dir: str) -> None:
    """回滚到指定版本。"""
    skill_dir = Path(base_dir) / slug
    version_dir = skill_dir / "versions" / version

    if not version_dir.exists():
        print(f"错误：找不到版本 {version}，路径：{version_dir}", file=sys.stderr)
        available = list_versions(slug, base_dir, silent=True)
        if available:
            print(f"可用版本：{', '.join(available)}", file=sys.stderr)
        sys.exit(1)

    backup(slug, base_dir)

    files_to_restore = ["memories.md", "persona.md", "meta.json", "SKILL.md"]
    restored = []
    for filename in files_to_restore:
        src = version_dir / filename
        if src.exists():
            shutil.copy2(src, skill_dir / filename)
            restored.append(filename)

    print(f"已回滚到 {version}：恢复了 {', '.join(restored)}")


def list_versions(slug: str, base_dir: str, silent: bool = False) -> list[str]:
    """列出所有版本。"""
    versions_dir = Path(base_dir) / slug / "versions"

    if not versions_dir.exists():
        if not silent:
            print("还没有历史版本。")
        return []

    versions = sorted(
        [d.name for d in versions_dir.iterdir() if d.is_dir()],
        key=lambda v: int(v.replace("v", "")) if v.startswith("v") and v[1:].isdigit() else 0,
    )

    if not silent:
        if versions:
            print(f"历史版本（{len(versions)} 个）：")
            for v in versions:
                v_dir = versions_dir / v
                files = [f.name for f in v_dir.iterdir() if f.is_file()]
                mtime = datetime.fromtimestamp(v_dir.stat().st_mtime).strftime(
                    "%Y-%m-%d %H:%M"
                )
                print(f"  {v}  ({mtime})  文件：{', '.join(files)}")
        else:
            print("还没有历史版本。")

    return versions


def main():
    parser = argparse.ArgumentParser(description="版本管理")
    parser.add_argument(
        "--action",
        choices=["backup", "rollback", "list"],
        required=True,
        help="操作类型",
    )
    parser.add_argument("--slug", required=True, help="兄弟代号")
    parser.add_argument("--version", default="", help="版本号（rollback 时必填）")
    parser.add_argument("--base-dir", default="./bros", help="基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("错误：rollback 需要 --version 参数", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
