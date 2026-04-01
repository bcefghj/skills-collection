#!/usr/bin/env python3
"""社交媒体导出解析器

支持平台：微博、小红书、豆瓣、Instagram、朋友圈
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path


def parse_weibo(file_path: str, target: str) -> list[dict]:
    """解析微博导出"""
    posts = []
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if file_path.endswith(".json"):
        data = json.loads(content)
        items = data if isinstance(data, list) else data.get("statuses", [])
        for item in items:
            posts.append(
                {
                    "time": item.get("created_at", ""),
                    "content": item.get("text", ""),
                    "likes": item.get("attitudes_count", 0),
                    "comments": item.get("comments_count", 0),
                }
            )
    else:
        lines = content.strip().split("\n")
        for line in lines:
            if line.strip():
                posts.append({"time": "", "content": line.strip(), "likes": 0, "comments": 0})

    return posts


def parse_xiaohongshu(file_path: str, target: str) -> list[dict]:
    """解析小红书导出"""
    posts = []
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if file_path.endswith(".json"):
        data = json.loads(content)
        items = data if isinstance(data, list) else data.get("notes", [])
        for item in items:
            posts.append(
                {
                    "time": item.get("time", ""),
                    "content": item.get("desc", item.get("content", "")),
                    "likes": item.get("liked_count", 0),
                    "title": item.get("title", ""),
                }
            )
    else:
        lines = content.strip().split("\n")
        for line in lines:
            if line.strip():
                posts.append({"time": "", "content": line.strip(), "likes": 0, "title": ""})

    return posts


def parse_generic(file_path: str, target: str) -> list[dict]:
    """通用文本解析"""
    posts = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                posts.append({"time": "", "content": line})
    return posts


def format_output(posts: list[dict], platform: str, target: str) -> str:
    """格式化输出"""
    platform_names = {
        "weibo": "微博",
        "xiaohongshu": "小红书",
        "douban": "豆瓣",
        "instagram": "Instagram",
        "wechat_moments": "朋友圈",
        "text": "文本",
    }

    lines = [
        f"# {platform_names.get(platform, platform)} 动态 — {target}",
        f"# 总条数：{len(posts)}",
        "",
    ]

    for i, post in enumerate(posts, 1):
        time_str = f"[{post['time']}] " if post.get("time") else ""
        title = f"《{post['title']}》" if post.get("title") else ""
        lines.append(f"{i}. {time_str}{title}")
        lines.append(f"   {post['content'][:200]}")
        if post.get("likes"):
            lines.append(f"   👍 {post['likes']}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="社交媒体导出解析器")
    parser.add_argument("--file", required=True, help="导出文件路径")
    parser.add_argument(
        "--platform",
        required=True,
        choices=["weibo", "douban", "xiaohongshu", "instagram", "wechat_moments", "text"],
        help="平台",
    )
    parser.add_argument("--target", required=True, help="闺蜜的名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"文件不存在：{args.file}", file=sys.stderr)
        sys.exit(1)

    parsers = {
        "weibo": parse_weibo,
        "xiaohongshu": parse_xiaohongshu,
    }
    parse_func = parsers.get(args.platform, parse_generic)
    posts = parse_func(args.file, args.target)

    if not posts:
        print("未找到任何动态", file=sys.stderr)
        sys.exit(1)

    output = format_output(posts, args.platform, args.target)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ 解析完成：{len(posts)} 条动态 → {args.output}")


if __name__ == "__main__":
    main()
