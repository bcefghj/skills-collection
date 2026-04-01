#!/usr/bin/env python3
"""
砍价活动 Skill 文件写入器

负责将生成的 algorithm.md、strategy.md 写入到正确的目录结构，
并生成 config.json 和完整的 SKILL.md。

用法：
  python3 skill_writer.py --action create --slug iphone-16 --meta meta.json \
    --algorithm algo.md --strategy strategy.md --base-dir ./bargains

  python3 skill_writer.py --action update --slug iphone-16 \
    --algorithm-patch algo_patch.md --base-dir ./bargains

  python3 skill_writer.py --action list --base-dir ./bargains
"""

from __future__ import annotations

import json
import shutil
import argparse
import sys
from pathlib import Path
from datetime import datetime, timezone
from typing import Optional


SKILL_MD_TEMPLATE = """\
---
name: bargain_{slug}
description: {name} 砍价活动 — 原价 ¥{price} → 目标价 ¥{target}
user-invocable: true
---

# {name} 砍价活动

{product_name}  原价 ¥{price} → 目标价 ¥{target}

---

## PART A：砍价算法

{algorithm_content}

---

## PART B：运营策略

{strategy_content}

---

## 运行规则

处理砍价请求时：

1. **先由 PART A 计算**：根据当前进度、用户类型和阶段配置，计算本次砍价金额
2. **再由 PART B 包装**：用运营话术展示结果，引导分享和裂变
3. **风控检查**：检查是否触发防刷规则，确保活动安全

**砍价金额由算法决定，运营策略只负责包装展示，不改变金额。**
"""


def slugify(name: str) -> str:
    try:
        from pypinyin import lazy_pinyin
        parts = lazy_pinyin(name)
        slug = "-".join(parts)
    except ImportError:
        import unicodedata
        result = []
        for char in name.lower():
            if char.isascii() and (char.isalnum() or char in ("-", "_")):
                result.append(char)
            elif char == " ":
                result.append("-")
        slug = "".join(result)

    import re
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug if slug else "bargain"


def create_skill(
    base_dir: Path,
    slug: str,
    config: dict,
    algorithm_content: str,
    strategy_content: str,
) -> Path:
    skill_dir = base_dir / slug
    skill_dir.mkdir(parents=True, exist_ok=True)

    (skill_dir / "versions").mkdir(exist_ok=True)
    (skill_dir / "data" / "simulations").mkdir(parents=True, exist_ok=True)
    (skill_dir / "data" / "history").mkdir(parents=True, exist_ok=True)

    (skill_dir / "algorithm.md").write_text(algorithm_content, encoding="utf-8")
    (skill_dir / "strategy.md").write_text(strategy_content, encoding="utf-8")

    product = config.get("product", {})
    name = config.get("name", slug)
    product_name = product.get("name", name)
    price = product.get("original_price", 999)
    target = product.get("target_price", 0)

    skill_md = SKILL_MD_TEMPLATE.format(
        slug=slug,
        name=name,
        product_name=product_name,
        price=price,
        target=target,
        algorithm_content=algorithm_content,
        strategy_content=strategy_content,
    )
    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    algo_only = (
        f"---\nname: bargain_{slug}_algorithm\n"
        f"description: {name} 砍价算法配置\n"
        f"user-invocable: true\n---\n\n{algorithm_content}\n"
    )
    (skill_dir / "algorithm_skill.md").write_text(algo_only, encoding="utf-8")

    strategy_only = (
        f"---\nname: bargain_{slug}_strategy\n"
        f"description: {name} 运营策略\n"
        f"user-invocable: true\n---\n\n{strategy_content}\n"
    )
    (skill_dir / "strategy_skill.md").write_text(strategy_only, encoding="utf-8")

    now = datetime.now(timezone.utc).isoformat()
    config["slug"] = slug
    config.setdefault("created_at", now)
    config["updated_at"] = now
    config["version"] = "v1"

    (skill_dir / "config.json").write_text(
        json.dumps(config, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return skill_dir


def update_skill(
    skill_dir: Path,
    algorithm_patch: Optional[str] = None,
    strategy_patch: Optional[str] = None,
) -> str:
    config_path = skill_dir / "config.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))

    current_version = config.get("version", "v1")
    try:
        version_num = int(current_version.lstrip("v").split("_")[0]) + 1
    except ValueError:
        version_num = 2
    new_version = f"v{version_num}"

    version_dir = skill_dir / "versions" / current_version
    version_dir.mkdir(parents=True, exist_ok=True)
    for fname in ("SKILL.md", "algorithm.md", "strategy.md", "config.json"):
        src = skill_dir / fname
        if src.exists():
            shutil.copy2(src, version_dir / fname)

    if algorithm_patch:
        current = (skill_dir / "algorithm.md").read_text(encoding="utf-8")
        updated = current + "\n\n" + algorithm_patch
        (skill_dir / "algorithm.md").write_text(updated, encoding="utf-8")

    if strategy_patch:
        current = (skill_dir / "strategy.md").read_text(encoding="utf-8")
        updated = current + "\n\n" + strategy_patch
        (skill_dir / "strategy.md").write_text(updated, encoding="utf-8")

    algorithm_content = (skill_dir / "algorithm.md").read_text(encoding="utf-8")
    strategy_content = (skill_dir / "strategy.md").read_text(encoding="utf-8")

    product = config.get("product", {})
    name = config.get("name", skill_dir.name)
    product_name = product.get("name", name)
    price = product.get("original_price", 999)
    target = product.get("target_price", 0)

    skill_md = SKILL_MD_TEMPLATE.format(
        slug=skill_dir.name,
        name=name,
        product_name=product_name,
        price=price,
        target=target,
        algorithm_content=algorithm_content,
        strategy_content=strategy_content,
    )
    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    config["version"] = new_version
    config["updated_at"] = datetime.now(timezone.utc).isoformat()
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")

    return new_version


def list_bargains(base_dir: Path) -> list:
    bargains = []

    if not base_dir.exists():
        return bargains

    for skill_dir in sorted(base_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        config_path = skill_dir / "config.json"
        if not config_path.exists():
            continue

        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except Exception:
            continue

        product = config.get("product", {})
        bargains.append({
            "slug": config.get("slug", skill_dir.name),
            "name": config.get("name", skill_dir.name),
            "product": product.get("name", "未知"),
            "price": product.get("original_price", 0),
            "target": product.get("target_price", 0),
            "mode": config.get("algorithm", {}).get("mode", "classic"),
            "version": config.get("version", "v1"),
            "updated_at": config.get("updated_at", ""),
        })

    return bargains


def main() -> None:
    parser = argparse.ArgumentParser(description="砍价活动 Skill 写入器")
    parser.add_argument("--action", required=True, choices=["create", "update", "list"])
    parser.add_argument("--slug", help="活动 slug")
    parser.add_argument("--name", help="活动名称")
    parser.add_argument("--meta", help="config.json 文件路径")
    parser.add_argument("--algorithm", help="algorithm.md 内容文件路径")
    parser.add_argument("--strategy", help="strategy.md 内容文件路径")
    parser.add_argument("--algorithm-patch", help="algorithm.md 增量更新文件路径")
    parser.add_argument("--strategy-patch", help="strategy.md 增量更新文件路径")
    parser.add_argument("--base-dir", default="./bargains", help="活动根目录")

    args = parser.parse_args()
    base_dir = Path(args.base_dir).expanduser()

    if args.action == "list":
        bargains = list_bargains(base_dir)
        if not bargains:
            print("暂无已创建的砍价活动")
        else:
            print(f"已创建 {len(bargains)} 个砍价活动：\n")
            for b in bargains:
                updated = b["updated_at"][:10] if b["updated_at"] else "未知"
                print(f"  [{b['slug']}] {b['name']}")
                print(f"    {b['product']} ¥{b['price']} → ¥{b['target']}  模式: {b['mode']}  版本: {b['version']}  更新: {updated}")
                print()

    elif args.action == "create":
        if not args.slug and not args.name:
            print("错误：create 需要 --slug 或 --name", file=sys.stderr)
            sys.exit(1)

        config = {}
        if args.meta:
            config = json.loads(Path(args.meta).read_text(encoding="utf-8"))
        if args.name:
            config["name"] = args.name

        slug = args.slug or slugify(config.get("name", "bargain"))

        algorithm_content = ""
        if args.algorithm:
            algorithm_content = Path(args.algorithm).read_text(encoding="utf-8")

        strategy_content = ""
        if args.strategy:
            strategy_content = Path(args.strategy).read_text(encoding="utf-8")

        skill_dir = create_skill(base_dir, slug, config, algorithm_content, strategy_content)
        print(f"✅ 砍价活动已创建：{skill_dir}")
        print(f"   触发词：/{slug}")

    elif args.action == "update":
        if not args.slug:
            print("错误：update 需要 --slug", file=sys.stderr)
            sys.exit(1)

        skill_dir = base_dir / args.slug
        if not skill_dir.exists():
            print(f"错误：找不到活动目录 {skill_dir}", file=sys.stderr)
            sys.exit(1)

        algo_patch = Path(args.algorithm_patch).read_text(encoding="utf-8") if args.algorithm_patch else None
        strat_patch = Path(args.strategy_patch).read_text(encoding="utf-8") if args.strategy_patch else None

        new_version = update_skill(skill_dir, algo_patch, strat_patch)
        print(f"✅ 活动已更新到 {new_version}：{skill_dir}")


if __name__ == "__main__":
    main()
