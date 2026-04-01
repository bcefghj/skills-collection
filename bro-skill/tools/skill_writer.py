#!/usr/bin/env python3
"""Skill 文件管理工具

负责生成、列出和管理兄弟 Skill 文件。
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def list_skills(base_dir: str) -> None:
    """列出所有已生成的兄弟 Skill。"""
    base = Path(base_dir)
    if not base.exists():
        print("还没有创建过任何兄弟 Skill。")
        return

    skills = []
    for d in sorted(base.iterdir()):
        if d.is_dir() and (d / "meta.json").exists():
            try:
                meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
                skills.append(meta)
            except (json.JSONDecodeError, OSError):
                skills.append({"slug": d.name, "name": d.name, "version": "?"})

    if not skills:
        print("还没有创建过任何兄弟 Skill。")
        return

    print(f"已创建 {len(skills)} 个兄弟 Skill：\n")
    print(f"{'外号':<12} {'代号':<16} {'版本':<8} {'创建时间':<20} {'来源数':<6}")
    print("-" * 70)

    for s in skills:
        name = s.get("name", "?")
        slug = s.get("slug", "?")
        version = s.get("version", "?")
        created = s.get("created_at", "?")[:19]
        sources = len(s.get("knowledge_sources", []))
        print(f"{name:<12} {slug:<16} {version:<8} {created:<20} {sources:<6}")


def generate_skill_md(slug: str, base_dir: str) -> None:
    """根据 memories.md + persona.md + meta.json 重新生成 SKILL.md。"""
    skill_dir = Path(base_dir) / slug

    if not skill_dir.exists():
        print(f"错误：找不到 {skill_dir}", file=sys.stderr)
        sys.exit(1)

    meta_path = skill_dir / "meta.json"
    memories_path = skill_dir / "memories.md"
    persona_path = skill_dir / "persona.md"

    meta = {}
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))

    name = meta.get("name", slug)
    profile = meta.get("profile", {})
    how_met = profile.get("how_met", "")
    duration = profile.get("duration", "")
    occupation = profile.get("occupation", "")

    identity_parts = [name]
    if how_met:
        identity_parts.append(how_met)
    if duration:
        identity_parts.append(f"认识{duration}")
    if occupation:
        identity_parts.append(occupation)
    identity = "，".join(identity_parts)

    memories_content = ""
    if memories_path.exists():
        memories_content = memories_path.read_text(encoding="utf-8")

    persona_content = ""
    if persona_path.exists():
        persona_content = persona_path.read_text(encoding="utf-8")

    skill_md = f"""---
name: bro_{slug}
description: {name}，{identity}
user-invocable: true
---

# {name}

{identity}

---

## PART A：共同回忆

{memories_content}

---

## PART B：人物性格

{persona_content}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：他会不会回这条消息？用什么语气和态度回？
2. **再由 PART A 提供回忆**：相关的共同经历、梗、名场面
3. **输出时保持 PART B 的表达风格**：他说话的方式、口头禅、emoji/表情包偏好

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**
"""

    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")
    print(f"SKILL.md 已更新：{skill_dir / 'SKILL.md'}")


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理")
    parser.add_argument(
        "--action",
        choices=["list", "generate"],
        required=True,
        help="操作类型",
    )
    parser.add_argument("--slug", default="", help="兄弟代号（generate 时必填）")
    parser.add_argument("--base-dir", default="./bros", help="基础目录")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)
    elif args.action == "generate":
        if not args.slug:
            print("错误：generate 需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        generate_skill_md(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
