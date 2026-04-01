#!/usr/bin/env python3
"""社交媒体解析器 - 从微博/小红书/抖音/Instagram 导出数据中提取信息"""

import argparse
import json
import re
import sys
from pathlib import Path
from datetime import datetime


def parse_weibo(content: str, target: str) -> list[dict]:
    """解析微博 JSON 导出"""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return parse_text_format(content, target)

    posts = data if isinstance(data, list) else data.get("statuses", [])
    results = []

    for post in posts:
        text = post.get("text") or post.get("content") or ""
        text = re.sub(r"<[^>]+>", "", text)
        created = post.get("created_at") or post.get("time") or ""

        results.append({
            "platform": "微博",
            "date": created,
            "content": text.strip(),
            "type": "post",
            "interactions": {
                "likes": post.get("attitudes_count", 0),
                "comments": post.get("comments_count", 0),
                "reposts": post.get("reposts_count", 0),
            },
        })

    return results


def parse_xiaohongshu(content: str, target: str) -> list[dict]:
    """解析小红书 JSON 导出"""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return parse_text_format(content, target)

    posts = data if isinstance(data, list) else data.get("notes", [])
    results = []

    for post in posts:
        title = post.get("title") or ""
        desc = post.get("desc") or post.get("description") or ""
        created = post.get("time") or post.get("created_at") or ""

        results.append({
            "platform": "小红书",
            "date": created,
            "content": f"{title}\n{desc}".strip(),
            "type": post.get("type", "note"),
            "tags": post.get("tags", []),
        })

    return results


def parse_douyin(content: str, target: str) -> list[dict]:
    """解析抖音 JSON 导出"""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return parse_text_format(content, target)

    posts = data if isinstance(data, list) else data.get("videos", [])
    results = []

    for post in posts:
        desc = post.get("desc") or post.get("description") or ""
        created = post.get("create_time") or post.get("time") or ""

        if isinstance(created, (int, float)):
            created = datetime.fromtimestamp(created).strftime("%Y-%m-%d %H:%M:%S")

        results.append({
            "platform": "抖音",
            "date": created,
            "content": desc.strip(),
            "type": "video",
            "tags": post.get("tags", []),
        })

    return results


def parse_instagram(content: str, target: str) -> list[dict]:
    """解析 Instagram JSON 导出"""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return parse_text_format(content, target)

    results = []

    posts = data if isinstance(data, list) else data.get("posts", data.get("media", []))
    for post in posts:
        caption = ""
        if isinstance(post, dict):
            media = post.get("media", [{}])
            if isinstance(media, list) and media:
                caption = media[0].get("title", "")
            elif isinstance(media, dict):
                caption = media.get("title", "")
            caption = caption or post.get("caption", "")
            created = post.get("creation_timestamp") or post.get("taken_at") or ""

            if isinstance(created, (int, float)):
                created = datetime.fromtimestamp(created).strftime("%Y-%m-%d %H:%M:%S")

            results.append({
                "platform": "Instagram",
                "date": str(created),
                "content": caption.strip(),
                "type": "post",
            })

    return results


def parse_douban(content: str, target: str) -> list[dict]:
    """解析豆瓣导出"""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return parse_text_format(content, target)

    results = []
    items = data if isinstance(data, list) else data.get("items", [])

    for item in items:
        results.append({
            "platform": "豆瓣",
            "date": item.get("time", ""),
            "content": item.get("content") or item.get("text") or "",
            "type": item.get("type", "status"),
        })

    return results


def parse_text_format(content: str, target: str) -> list[dict]:
    """解析纯文本格式"""
    results = []
    for line in content.split("\n"):
        line = line.strip()
        if line:
            results.append({
                "platform": "text",
                "date": "",
                "content": line,
                "type": "text",
            })
    return results


PLATFORM_PARSERS = {
    "weibo": parse_weibo,
    "xiaohongshu": parse_xiaohongshu,
    "douyin": parse_douyin,
    "instagram": parse_instagram,
    "douban": parse_douban,
    "text": parse_text_format,
}


def format_output(posts: list[dict], target: str) -> str:
    """格式化输出"""
    lines = [
        f"# 社交媒体分析 - {target}",
        "",
        f"共收集 {len(posts)} 条内容",
        "",
    ]

    for i, post in enumerate(posts, 1):
        lines.append(f"## #{i} [{post['platform']}] {post['date']}")
        lines.append("")
        lines.append(post["content"])
        if post.get("tags"):
            lines.append(f"标签：{', '.join(post['tags'])}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="社交媒体解析器")
    parser.add_argument("--file", required=True, help="导出文件路径")
    parser.add_argument("--platform", required=True, choices=PLATFORM_PARSERS.keys())
    parser.add_argument("--target", required=True, help="约会对象的名字/昵称")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    content = file_path.read_text(encoding="utf-8")
    parser_fn = PLATFORM_PARSERS[args.platform]
    posts = parser_fn(content, args.target)

    if not posts:
        print("Warning: No posts found.", file=sys.stderr)
        sys.exit(1)

    output = format_output(posts, args.target)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(f"Parsed {len(posts)} posts, saved to {args.output}")


if __name__ == "__main__":
    main()
