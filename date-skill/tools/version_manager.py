#!/usr/bin/env python3
"""版本管理器 - 备份和回滚约会 Skill 的历史版本"""

import argparse
import json
import shutil
import sys
from pathlib import Path
from datetime import datetime


def backup(slug: str, base_dir: Path) -> str:
    """备份当前版本"""
    skill_dir = base_dir / slug
    if not skill_dir.exists():
        return f"Error: Skill '{slug}' not found in {base_dir}"

    meta_path = skill_dir / "meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        version = meta.get("version", "v0")
    else:
        version = "v0"

    versions_dir = skill_dir / "versions"
    versions_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = versions_dir / f"{version}_{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    for f in skill_dir.iterdir():
        if f.name == "versions" or f.name == "knowledge":
            continue
        if f.is_file():
            shutil.copy2(f, backup_dir / f.name)

    return f"Backed up {slug} {version} to {backup_dir}"


def rollback(slug: str, version: str, base_dir: Path) -> str:
    """回滚到指定版本"""
    skill_dir = base_dir / slug
    versions_dir = skill_dir / "versions"

    if not versions_dir.exists():
        return f"Error: No versions found for '{slug}'"

    target_dir = None
    for d in sorted(versions_dir.iterdir(), reverse=True):
        if d.is_dir() and d.name.startswith(version):
            target_dir = d
            break

    if not target_dir:
        available = [d.name for d in versions_dir.iterdir() if d.is_dir()]
        return f"Error: Version '{version}' not found. Available: {', '.join(available)}"

    backup(slug, base_dir)

    for f in target_dir.iterdir():
        if f.is_file():
            shutil.copy2(f, skill_dir / f.name)

    return f"Rolled back {slug} to {version}"


def list_versions(slug: str, base_dir: Path) -> str:
    """列出所有版本"""
    versions_dir = base_dir / slug / "versions"
    if not versions_dir.exists():
        return f"No versions found for '{slug}'"

    versions = sorted(
        [d.name for d in versions_dir.iterdir() if d.is_dir()],
        reverse=True,
    )

    if not versions:
        return f"No versions found for '{slug}'"

    lines = [f"# {slug} 版本历史", ""]
    for v in versions:
        lines.append(f"- {v}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="版本管理器")
    parser.add_argument("--action", required=True, choices=["backup", "rollback", "list"])
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="版本号（rollback 时使用）")
    parser.add_argument("--base-dir", default="./dates", help="基础目录")
    args = parser.parse_args()

    base_dir = Path(args.base_dir)

    if args.action == "backup":
        result = backup(args.slug, base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("Error: --version is required for rollback", file=sys.stderr)
            sys.exit(1)
        result = rollback(args.slug, args.version, base_dir)
    elif args.action == "list":
        result = list_versions(args.slug, base_dir)
    else:
        print(f"Unknown action: {args.action}", file=sys.stderr)
        sys.exit(1)

    print(result)


if __name__ == "__main__":
    main()
