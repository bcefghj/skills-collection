#!/usr/bin/env python3
"""社交媒体解析工具 —— 从各平台导出数据中提取暗恋对象的动态。"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_weibo(content: str, target: str) -> list[dict]:
    """解析微博导出数据"""
    posts = []
    try:
        data = json.loads(content)
        for item in data if isinstance(data, list) else data.get("statuses", []):
            text = item.get("text", "")
            clean_text = re.sub(r"<[^>]+>", "", text)
            posts.append({
                "platform": "weibo",
                "date": item.get("created_at", ""),
                "text": clean_text,
                "likes": item.get("attitudes_count", 0),
                "comments": item.get("comments_count", 0),
                "reposts": item.get("reposts_count", 0),
            })
    except json.JSONDecodeError:
        for line in content.split("\n"):
            if line.strip():
                posts.append({
                    "platform": "weibo",
                    "date": "",
                    "text": line.strip(),
                    "likes": 0,
                    "comments": 0,
                    "reposts": 0,
                })
    return posts


def parse_xiaohongshu(content: str, target: str) -> list[dict]:
    """解析小红书导出数据"""
    posts = []
    for line in content.split("\n"):
        if line.strip():
            posts.append({
                "platform": "xiaohongshu",
                "date": "",
                "text": line.strip(),
                "likes": 0,
                "comments": 0,
            })
    return posts


def parse_generic(content: str, target: str) -> list[dict]:
    """通用文本格式解析"""
    posts = []
    for line in content.split("\n"):
        if line.strip():
            posts.append({
                "platform": "text",
                "date": "",
                "text": line.strip(),
            })
    return posts


PARSERS = {
    "weibo": parse_weibo,
    "xiaohongshu": parse_xiaohongshu,
    "douban": parse_generic,
    "instagram": parse_generic,
    "wechat_moments": parse_generic,
    "text": parse_generic,
}


def format_output(posts: list[dict], target: str) -> str:
    """格式化输出"""
    lines = [
        f"# 社交媒体动态 —— {target}",
        "",
        f"共提取 {len(posts)} 条动态",
        "",
    ]
    for i, post in enumerate(posts, 1):
        lines.append(f"## 第 {i} 条 [{post.get('platform', 'unknown')}]")
        if post.get("date"):
            lines.append(f"时间：{post['date']}")
        lines.append(f"内容：{post['text']}")
        if post.get("likes"):
            lines.append(f"点赞：{post['likes']} | 评论：{post.get('comments', 0)}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="社交媒体数据解析")
    parser.add_argument("--file", required=True, help="导出文件路径")
    parser.add_argument(
        "--platform",
        required=True,
        choices=list(PARSERS.keys()),
        help="平台类型",
    )
    parser.add_argument("--target", required=True, help="暗恋对象名字")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    content = Path(args.file).read_text(encoding="utf-8")
    parse_func = PARSERS[args.platform]
    posts = parse_func(content, args.target)
    output = format_output(posts, args.target)

    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Parsed {len(posts)} posts. Output: {args.output}")


if __name__ == "__main__":
    main()
