#!/usr/bin/env python3
"""Skill 文件管理器 - 列出、生成、更新约会 Skill 文件"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime


def list_skills(base_dir: Path) -> str:
    """列出所有约会 Skill"""
    if not base_dir.exists():
        return "还没有创建任何约会 Skill。使用 /create-date 创建第一个。"

    skills = []
    for d in sorted(base_dir.iterdir()):
        if not d.is_dir():
            continue

        meta_path = d / "meta.json"
        if meta_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            skills.append(meta)
        else:
            skills.append({"name": d.name, "slug": d.name, "version": "unknown"})

    if not skills:
        return "还没有创建任何约会 Skill。使用 /create-date 创建第一个。"

    lines = ["# 约会 Skill 列表", ""]
    lines.append("| # | 代号 | 昵称 | 阶段 | 版本 | 更新时间 |")
    lines.append("|---|------|------|------|------|---------|")

    for i, s in enumerate(skills, 1):
        slug = s.get("slug", "?")
        name = s.get("name", "?")
        stage = s.get("profile", {}).get("stage", "?")
        version = s.get("version", "?")
        updated = s.get("updated_at", "?")[:10] if s.get("updated_at") else "?"
        lines.append(f"| {i} | `{slug}` | {name} | {stage} | {version} | {updated} |")

    lines.extend([
        "",
        f"共 {len(skills)} 个约会 Skill",
        "",
        "使用 `/{slug}` 调用对应 Skill",
    ])

    return "\n".join(lines)


def generate_skill_md(slug: str, base_dir: Path) -> str:
    """生成完整的 SKILL.md"""
    skill_dir = base_dir / slug

    meta_path = skill_dir / "meta.json"
    memories_path = skill_dir / "memories.md"
    persona_path = skill_dir / "persona.md"
    strategy_path = skill_dir / "strategy.md"

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    name = meta.get("name", slug)
    profile = meta.get("profile", {})

    identity_parts = []
    if profile.get("gender"):
        identity_parts.append(profile["gender"])
    if profile.get("age"):
        identity_parts.append(f"{profile['age']}岁")
    if profile.get("occupation"):
        identity_parts.append(profile["occupation"])
    identity = " ".join(identity_parts) if identity_parts else ""

    memories = memories_path.read_text(encoding="utf-8") if memories_path.exists() else ""
    persona = persona_path.read_text(encoding="utf-8") if persona_path.exists() else ""
    strategy = strategy_path.read_text(encoding="utf-8") if strategy_path.exists() else ""

    skill_md = f"""---
name: date_{slug}
description: {name}，{identity}
user-invocable: true
---

# {name}

{identity}

---

## PART A：约会记忆

{memories}

---

## PART B：人物性格

{persona}

---

## PART C：约会策略

{strategy}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：ta会不会回这条消息？用什么心情和态度回？
2. **再由 PART A 提供记忆**：你们之间的聊天习惯、共同话题、关键时刻
3. **由 PART C 提供策略**：根据当前关系阶段，给出最优回复策略
4. **输出时保持 PART B 的表达风格**：ta说话的方式、用词习惯、emoji 偏好

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**

### 模式切换

- **模拟模式**（默认）：AI 扮演约会对象，用ta的语气回复
- **教练模式**：输入 `/coach` 切换，AI 作为约会教练给出建议
"""

    return skill_md


def main():
    parser = argparse.ArgumentParser(description="Skill 文件管理器")
    parser.add_argument("--action", required=True, choices=["list", "generate"])
    parser.add_argument("--slug", help="Skill slug")
    parser.add_argument("--base-dir", default="./dates", help="基础目录")
    parser.add_argument("--output", help="输出文件路径")
    args = parser.parse_args()

    base_dir = Path(args.base_dir)

    if args.action == "list":
        result = list_skills(base_dir)
    elif args.action == "generate":
        if not args.slug:
            print("Error: --slug is required for generate", file=sys.stderr)
            sys.exit(1)
        result = generate_skill_md(args.slug, base_dir)
    else:
        print(f"Unknown action: {args.action}", file=sys.stderr)
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(result, encoding="utf-8")
        print(f"Saved to {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()
