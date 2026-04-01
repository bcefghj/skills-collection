#!/usr/bin/env python3
"""版本管理工具 —— 备份和回滚 Skill 文件。"""

import argparse
import json
import shutil
import sys
from pathlib import Path
from datetime import datetime


def backup(slug: str, base_dir: str) -> str:
    """备份当前版本"""
    skill_dir = Path(base_dir) / slug
    if not skill_dir.exists():
        print(f"Error: Skill directory not found: {skill_dir}", file=sys.stderr)
        sys.exit(1)

    meta_path = skill_dir / "meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        current_version = meta.get("version", "v0")
    else:
        current_version = "v0"

    version_dir = skill_dir / "versions" / current_version
    version_dir.mkdir(parents=True, exist_ok=True)

    for filename in ["SKILL.md", "persona.md", "diary.md", "meta.json"]:
        src = skill_dir / filename
        if src.exists():
            shutil.copy2(src, version_dir / filename)

    print(f"Backed up {slug} {current_version} to {version_dir}")
    return current_version


def rollback(slug: str, version: str, base_dir: str):
    """回滚到指定版本"""
    skill_dir = Path(base_dir) / slug
    version_dir = skill_dir / "versions" / version

    if not version_dir.exists():
        print(f"Error: Version not found: {version_dir}", file=sys.stderr)
        sys.exit(1)

    for filename in version_dir.iterdir():
        shutil.copy2(filename, skill_dir / filename.name)

    meta_path = skill_dir / "meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["version"] = version
        meta["updated_at"] = datetime.now().isoformat()
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Rolled back {slug} to {version}")


def list_versions(slug: str, base_dir: str):
    """列出所有版本"""
    versions_dir = Path(base_dir) / slug / "versions"
    if not versions_dir.exists():
        print("No versions found.")
        return

    versions = sorted(versions_dir.iterdir())
    for v in versions:
        if v.is_dir():
            files = [f.name for f in v.iterdir()]
            print(f"  {v.name}: {', '.join(files)}")


def main():
    parser = argparse.ArgumentParser(description="Skill 版本管理")
    parser.add_argument(
        "--action",
        required=True,
        choices=["backup", "rollback", "list"],
        help="操作类型",
    )
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="目标版本（rollback 时需要）")
    parser.add_argument("--base-dir", default="./simps", help="基础目录")
    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("Error: --version required for rollback", file=sys.stderr)
            sys.exit(1)
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
