#!/usr/bin/env python3
"""
版本管理器

负责砍价活动 Skill 文件的版本存档和回滚。

用法：
  python3 version_manager.py --action list --slug iphone-16 --base-dir ./bargains
  python3 version_manager.py --action backup --slug iphone-16 --base-dir ./bargains
  python3 version_manager.py --action rollback --slug iphone-16 --version v2 --base-dir ./bargains
"""

from __future__ import annotations

import json
import shutil
import argparse
import sys
from pathlib import Path
from datetime import datetime, timezone

MAX_VERSIONS = 10


def backup_current(skill_dir: Path) -> str:
    config_path = skill_dir / "config.json"
    if not config_path.exists():
        print("错误：找不到 config.json", file=sys.stderr)
        return ""

    config = json.loads(config_path.read_text(encoding="utf-8"))
    current_version = config.get("version", "v1")

    version_dir = skill_dir / "versions" / current_version
    version_dir.mkdir(parents=True, exist_ok=True)

    for fname in ("SKILL.md", "algorithm.md", "strategy.md", "config.json"):
        src = skill_dir / fname
        if src.exists():
            shutil.copy2(src, version_dir / fname)

    print(f"已备份当前版本 {current_version} 到 {version_dir}")
    return current_version


def list_versions(skill_dir: Path) -> list:
    versions_dir = skill_dir / "versions"
    if not versions_dir.exists():
        return []

    versions = []
    for v_dir in sorted(versions_dir.iterdir()):
        if not v_dir.is_dir():
            continue

        mtime = v_dir.stat().st_mtime
        archived_at = datetime.fromtimestamp(mtime, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
        files = [f.name for f in v_dir.iterdir() if f.is_file()]

        versions.append({
            "version": v_dir.name,
            "archived_at": archived_at,
            "files": files,
            "path": str(v_dir),
        })

    return versions


def rollback(skill_dir: Path, target_version: str) -> bool:
    version_dir = skill_dir / "versions" / target_version

    if not version_dir.exists():
        print(f"错误：版本 {target_version} 不存在", file=sys.stderr)
        return False

    backup_current(skill_dir)

    restored_files = []
    for fname in ("SKILL.md", "algorithm.md", "strategy.md", "config.json"):
        src = version_dir / fname
        if src.exists():
            shutil.copy2(src, skill_dir / fname)
            restored_files.append(fname)

    config_path = skill_dir / "config.json"
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
        config["version"] = target_version + "_restored"
        config["updated_at"] = datetime.now(timezone.utc).isoformat()
        config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"已回滚到 {target_version}，恢复文件：{', '.join(restored_files)}")
    return True


def cleanup_old_versions(skill_dir: Path, max_versions: int = MAX_VERSIONS):
    versions_dir = skill_dir / "versions"
    if not versions_dir.exists():
        return

    version_dirs = sorted(
        [d for d in versions_dir.iterdir() if d.is_dir()],
        key=lambda d: d.stat().st_mtime,
    )

    to_delete = version_dirs[:-max_versions] if len(version_dirs) > max_versions else []

    for old_dir in to_delete:
        shutil.rmtree(old_dir)
        print(f"已清理旧版本：{old_dir.name}")


def main():
    parser = argparse.ArgumentParser(description="砍价活动版本管理器")
    parser.add_argument("--action", required=True, choices=["list", "backup", "rollback", "cleanup"])
    parser.add_argument("--slug", required=True, help="活动 slug")
    parser.add_argument("--version", help="目标版本号")
    parser.add_argument("--base-dir", default="./bargains", help="活动根目录")

    args = parser.parse_args()
    base_dir = Path(args.base_dir).expanduser()
    skill_dir = base_dir / args.slug

    if not skill_dir.exists():
        print(f"错误：找不到活动目录 {skill_dir}", file=sys.stderr)
        sys.exit(1)

    if args.action == "list":
        versions = list_versions(skill_dir)
        if not versions:
            print(f"{args.slug} 暂无历史版本")
        else:
            print(f"{args.slug} 的历史版本：\n")
            for v in versions:
                print(f"  {v['version']}  存档: {v['archived_at']}  文件: {', '.join(v['files'])}")

    elif args.action == "backup":
        backup_current(skill_dir)

    elif args.action == "rollback":
        if not args.version:
            print("错误：rollback 需要 --version", file=sys.stderr)
            sys.exit(1)
        rollback(skill_dir, args.version)

    elif args.action == "cleanup":
        cleanup_old_versions(skill_dir)
        print("清理完成")


if __name__ == "__main__":
    main()
