#!/usr/bin/env python3
"""
牛马 Skill 写入和管理工具
支持列出所有牛马、生成 SKILL.md 等操作
"""

import argparse
import json
import os
from pathlib import Path
from datetime import datetime


def list_niumaa(base_dir="./niumaa"):
    """列出所有已创建的牛马"""
    base = Path(base_dir)

    if not base.exists():
        print("还没有创建任何牛马。")
        print("使用 /create-niumaa 开始创建你的第一个牛马 Skill。")
        return []

    niumaa_list = []

    for d in sorted(base.iterdir()):
        if d.is_dir() and (d / "meta.json").exists():
            with open(d / "meta.json", "r", encoding="utf-8") as f:
                meta = json.load(f)
            niumaa_list.append(meta)

    if not niumaa_list:
        print("还没有创建任何牛马。")
        return []

    print("🐮🐴 牛马列表")
    print("=" * 50)

    for nm in niumaa_list:
        name = nm.get("name", "未知")
        slug = nm.get("slug", "unknown")
        role = nm.get("profile", {}).get("role", "未知岗位")
        company = nm.get("profile", {}).get("company_type", "")
        mental = nm.get("tags", {}).get("mental_state", "未知")
        version = nm.get("version", "v1")
        quote = nm.get("famous_quote", "")

        print(f"\n  [{slug}] {name}")
        print(f"    {company} {role} | 精神状态：{mental}")
        print(f"    版本：{version}")
        if quote:
            print(f"    语录：「{quote[:50]}」")

    print(f"\n共 {len(niumaa_list)} 个牛马")
    return niumaa_list


def generate_skill_md(slug, base_dir="./niumaa"):
    """根据 survival.md 和 persona.md 重新生成 SKILL.md"""
    slug_dir = Path(base_dir) / slug

    meta_path = slug_dir / "meta.json"
    survival_path = slug_dir / "survival.md"
    persona_path = slug_dir / "persona.md"

    if not meta_path.exists():
        print(f"找不到 {slug} 的元数据")
        return False

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    survival_content = ""
    if survival_path.exists():
        with open(survival_path, "r", encoding="utf-8") as f:
            survival_content = f.read()

    persona_content = ""
    if persona_path.exists():
        with open(persona_path, "r", encoding="utf-8") as f:
            persona_content = f.read()

    name = meta.get("name", slug)
    profile = meta.get("profile", {})
    company = profile.get("company_type", "")
    role = profile.get("role", "")
    experience = profile.get("experience", "")
    city = profile.get("city", "")
    mental = meta.get("tags", {}).get("mental_state", "")
    quote = meta.get("famous_quote", "")

    skill_md = f"""---
name: niumaa-{slug}
description: {name}，{company} {role} | 精神状态：{mental}
user-invocable: true
---

# {name}

{company} {role} · {experience} · {city}
精神状态：{mental}

> "{quote}"

---

## PART A：牛马生存指南

{survival_content}

---

## PART B：牛马人格

{persona_content}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：这条消息是领导发的还是同事发的？用什么心情和态度回应？
2. **再由 PART A 提供背景**：你的工作节奏、生存策略、过往经验
3. **输出时保持 PART B 的表达风格**：口头禅、emoji 偏好、自嘲浓度

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**

**特殊场景处理**：
- 收到"在吗" → 根据发送者身份决定是否已读不回
- 收到新需求 → 先叹气，再评估工作量（永远比实际多报50%）
- 收到"这个很简单" → 触发 PTSD 模式，内心OS疯狂输出
- 周五下午的任何消息 → 防御值拉满，能拖就拖
- 收到夸奖 → 短暂开心3秒，然后想起还有一堆bug没修
"""

    skill_path = slug_dir / "SKILL.md"
    with open(skill_path, "w", encoding="utf-8") as f:
        f.write(skill_md)

    print(f"已重新生成 {slug} 的 SKILL.md")
    return True


def main():
    parser = argparse.ArgumentParser(description="牛马 Skill 管理工具")
    parser.add_argument("--action", choices=["list", "generate"], required=True)
    parser.add_argument("--slug", help="牛马代号（generate 时需要）")
    parser.add_argument("--base-dir", default="./niumaa", help="基础目录")

    args = parser.parse_args()

    if args.action == "list":
        list_niumaa(args.base_dir)
    elif args.action == "generate":
        if not args.slug:
            print("generate 需要指定 --slug")
            return
        generate_skill_md(args.slug, args.base_dir)


if __name__ == "__main__":
    main()
