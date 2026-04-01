#!/usr/bin/env python3
"""
礼物方案管理器

管理已生成的礼物方案文件。

Usage:
    python3 gift_manager.py --action <list|show|delete> [--slug <slug>] [--base-dir <path>]
"""

import argparse
import json
import os
import sys
from datetime import datetime


def list_gifts(base_dir):
    """List all gift plans."""
    if not os.path.exists(base_dir):
        print("暂无礼物方案。")
        return

    plans = []
    for name in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, name, "meta.json")
        if os.path.exists(meta_path):
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
            plans.append(meta)

    if not plans:
        print("暂无礼物方案。")
        return

    print(f"📋 共 {len(plans)} 个礼物方案：\n")
    for p in plans:
        recipient = p.get("recipient", {})
        budget = p.get("budget", {})
        selected = "✅ 已选定" if p.get("selected_gift") else "🔄 待选择"
        budget_str = f"¥{budget.get('min', '?')}-{budget.get('max', '?')}" if budget else "未设预算"

        print(f"  {selected} /{p['slug']}")
        print(f"     收礼人：{recipient.get('nickname', p.get('name', '未知'))}")
        print(f"     关系：{recipient.get('relationship', '未知')} | 场合：{recipient.get('occasion', '未知')}")
        print(f"     预算：{budget_str}")
        print(f"     创建：{p.get('created_at', '未知')[:10]}")
        print()


def show_gift(base_dir, slug):
    """Show a specific gift plan."""
    plan_dir = os.path.join(base_dir, slug)
    plan_path = os.path.join(plan_dir, "plan.md")

    if not os.path.exists(plan_path):
        print(f"Error: Gift plan '{slug}' not found.", file=sys.stderr)
        sys.exit(1)

    with open(plan_path, "r", encoding="utf-8") as f:
        print(f.read())


def delete_gift(base_dir, slug):
    """Delete a gift plan (with confirmation)."""
    import shutil
    plan_dir = os.path.join(base_dir, slug)

    if not os.path.exists(plan_dir):
        print(f"Error: Gift plan '{slug}' not found.", file=sys.stderr)
        sys.exit(1)

    shutil.rmtree(plan_dir)
    print(f"✅ 已删除礼物方案：{slug}")


def main():
    parser = argparse.ArgumentParser(description="礼物方案管理")
    parser.add_argument("--action", required=True, choices=["list", "show", "delete"])
    parser.add_argument("--slug", default="")
    parser.add_argument("--base-dir", default="./gifts")
    args = parser.parse_args()

    if args.action == "list":
        list_gifts(args.base_dir)
    elif args.action == "show":
        if not args.slug:
            print("Error: --slug is required for show action.", file=sys.stderr)
            sys.exit(1)
        show_gift(args.base_dir, args.slug)
    elif args.action == "delete":
        if not args.slug:
            print("Error: --slug is required for delete action.", file=sys.stderr)
            sys.exit(1)
        delete_gift(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
