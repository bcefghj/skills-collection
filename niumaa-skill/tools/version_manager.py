#!/usr/bin/env python3
"""
牛马版本管理器
支持牛马 Skill 的版本备份、回滚和历史管理
"""

import argparse
import json
import shutil
import os
from datetime import datetime
from pathlib import Path


def backup(slug, base_dir="./niumaa"):
    """备份当前版本"""
    slug_dir = Path(base_dir) / slug
    versions_dir = slug_dir / "versions"
    versions_dir.mkdir(parents=True, exist_ok=True)

    meta_path = slug_dir / "meta.json"
    if meta_path.exists():
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        current_version = meta.get("version", "v1")
    else:
        current_version = "v1"

    version_dir = versions_dir / current_version
    version_dir.mkdir(parents=True, exist_ok=True)

    files_to_backup = ["survival.md", "persona.md", "meta.json", "SKILL.md"]
    backed_up = []

    for filename in files_to_backup:
        src = slug_dir / filename
        if src.exists():
            dst = version_dir / filename
            shutil.copy2(str(src), str(dst))
            backed_up.append(filename)

    manifest = {
        "version": current_version,
        "backed_up_at": datetime.now().isoformat(),
        "files": backed_up,
    }

    with open(version_dir / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"已备份 {slug} 版本 {current_version}")
    print(f"备份文件：{', '.join(backed_up)}")
    return current_version


def rollback(slug, version, base_dir="./niumaa"):
    """回滚到指定版本"""
    slug_dir = Path(base_dir) / slug
    version_dir = slug_dir / "versions" / version

    if not version_dir.exists():
        print(f"版本 {version} 不存在")
        return False

    files_to_restore = ["survival.md", "persona.md", "meta.json", "SKILL.md"]
    restored = []

    for filename in files_to_restore:
        src = version_dir / filename
        if src.exists():
            dst = slug_dir / filename
            shutil.copy2(str(src), str(dst))
            restored.append(filename)

    meta_path = slug_dir / "meta.json"
    if meta_path.exists():
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        meta["version"] = version
        meta["updated_at"] = datetime.now().isoformat()
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"已回滚 {slug} 到版本 {version}")
    print(f"恢复文件：{', '.join(restored)}")
    return True


def list_versions(slug, base_dir="./niumaa"):
    """列出所有版本"""
    versions_dir = Path(base_dir) / slug / "versions"

    if not versions_dir.exists():
        print(f"{slug} 暂无历史版本")
        return []

    versions = []
    for d in sorted(versions_dir.iterdir()):
        if d.is_dir():
            manifest_path = d / "manifest.json"
            if manifest_path.exists():
                with open(manifest_path, "r", encoding="utf-8") as f:
                    manifest = json.load(f)
                versions.append(manifest)
            else:
                versions.append({"version": d.name, "backed_up_at": "unknown"})

    if versions:
        print(f"{slug} 的版本历史：")
        for v in versions:
            print(f"  {v['version']} - 备份于 {v.get('backed_up_at', 'unknown')}")
    else:
        print(f"{slug} 暂无历史版本")

    return versions


def main():
    parser = argparse.ArgumentParser(description="牛马版本管理器")
    parser.add_argument("--action", choices=["backup", "rollback", "list"], required=True)
    parser.add_argument("--slug", required=True, help="牛马代号")
    parser.add_argument("--version", help="版本号（rollback 时需要）")
    parser.add_argument("--base-dir", default="./niumaa", help="基础目录")

    args = parser.parse_args()

    if args.action == "backup":
        backup(args.slug, args.base_dir)
    elif args.action == "rollback":
        if not args.version:
            print("rollback 需要指定 --version")
            return
        rollback(args.slug, args.version, args.base_dir)
    elif args.action == "list":
        list_versions(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
