#!/usr/bin/env python3
"""
旅行笔记/攻略解析器

支持格式：
- 小红书导出 JSON/HTML
- 马蜂窝游记 HTML/TXT
- 携程攻略 HTML/PDF（文本提取）
- 通用文本格式
"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_xiaohongshu_json(content: str) -> list[dict]:
    """解析小红书 JSON 导出"""
    try:
        data = json.loads(content)
        notes = []
        items = data if isinstance(data, list) else data.get("notes", [data])
        for item in items:
            notes.append({
                "title": item.get("title", ""),
                "content": item.get("desc", item.get("content", "")),
                "tags": item.get("tags", []),
                "location": item.get("location", ""),
                "likes": item.get("likes", 0),
            })
        return notes
    except json.JSONDecodeError:
        return []


def parse_html(content: str) -> str:
    """从 HTML 中提取纯文本"""
    text = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.DOTALL)
    text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', '\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'&nbsp;', ' ', text)
    text = re.sub(r'&[a-z]+;', '', text)
    return text.strip()


def extract_pois(text: str) -> list[dict]:
    """从文本中提取 POI（景点/餐厅/酒店）信息"""
    pois = []

    poi_patterns = [
        r'(?:景点|地点|去了|推荐|必去|打卡)[：:]\s*(.+)',
        r'(?:餐厅|吃了|美食|推荐吃)[：:]\s*(.+)',
        r'(?:酒店|住了|住宿|推荐住)[：:]\s*(.+)',
    ]

    for pattern in poi_patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            names = re.split(r'[，,、/]', match)
            for name in names:
                name = name.strip()
                if name and len(name) < 30:
                    pois.append({"name": name, "source": "text_extraction"})

    return pois


def extract_budget_info(text: str) -> list[dict]:
    """从文本中提取费用信息"""
    budget_items = []

    patterns = [
        r'(?:花了|花费|费用|价格|门票|人均)[约大概：:]*\s*[¥￥]?\s*(\d+)',
        r'[¥￥]\s*(\d+)',
        r'(\d+)\s*[元块]',
    ]

    for pattern in patterns:
        matches = re.finditer(pattern, text)
        for match in matches:
            context_start = max(0, match.start() - 20)
            context = text[context_start:match.end() + 10]
            budget_items.append({
                "amount": int(match.group(1)),
                "context": context.strip(),
            })

    return budget_items


def parse_file(file_path: str) -> dict:
    """根据文件类型选择解析方式"""
    path = Path(file_path)
    suffix = path.suffix.lower()

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    result = {
        "source_file": file_path,
        "format": suffix,
        "raw_text": "",
        "pois": [],
        "budget_items": [],
        "notes": [],
    }

    if suffix == '.json':
        notes = parse_xiaohongshu_json(content)
        if notes:
            result["notes"] = notes
            text_parts = [f"{n['title']}\n{n['content']}" for n in notes]
            result["raw_text"] = "\n\n---\n\n".join(text_parts)
        else:
            result["raw_text"] = content
    elif suffix in ('.html', '.htm'):
        result["raw_text"] = parse_html(content)
    else:
        result["raw_text"] = content

    result["pois"] = extract_pois(result["raw_text"])
    result["budget_items"] = extract_budget_info(result["raw_text"])

    return result


def format_output(result: dict) -> str:
    """格式化输出"""
    lines = []
    lines.append(f"# 旅行笔记解析结果")
    lines.append(f"来源：{result['source_file']}")
    lines.append(f"格式：{result['format']}")
    lines.append("")

    if result["pois"]:
        lines.append("## 提取的地点")
        for poi in result["pois"]:
            lines.append(f"- {poi['name']}")
        lines.append("")

    if result["budget_items"]:
        lines.append("## 提取的费用信息")
        for item in result["budget_items"]:
            lines.append(f"- ¥{item['amount']} — {item['context']}")
        lines.append("")

    if result["notes"]:
        lines.append("## 笔记内容")
        for note in result["notes"]:
            lines.append(f"### {note['title']}")
            lines.append(note["content"])
            if note.get("tags"):
                lines.append(f"标签：{', '.join(note['tags'])}")
            if note.get("location"):
                lines.append(f"位置：{note['location']}")
            lines.append("")
    else:
        lines.append("## 原文内容")
        lines.append(result["raw_text"][:5000])
        if len(result["raw_text"]) > 5000:
            lines.append(f"\n... 共 {len(result['raw_text'])} 字，已截取前 5000 字")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="旅行笔记/攻略解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"错误：文件 {args.file} 不存在", file=sys.stderr)
        sys.exit(1)

    result = parse_file(args.file)
    output = format_output(result)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"解析完成，输出至 {args.output}")
    print(f"  - 提取 POI：{len(result['pois'])} 个")
    print(f"  - 提取费用：{len(result['budget_items'])} 条")


if __name__ == "__main__":
    main()
