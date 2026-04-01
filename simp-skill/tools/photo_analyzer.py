#!/usr/bin/env python3
"""照片元数据分析工具 —— 从照片文件夹提取时间线和元信息。"""

import argparse
import json
import os
import sys
from pathlib import Path
from datetime import datetime


def get_exif_date(filepath: str) -> str | None:
    """尝试从 EXIF 数据中提取拍摄时间"""
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS

        img = Image.open(filepath)
        exif_data = img._getexif()
        if exif_data:
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                if tag == "DateTimeOriginal":
                    return value
    except Exception:
        pass

    try:
        stat = os.stat(filepath)
        return datetime.fromtimestamp(stat.st_mtime).strftime("%Y:%m:%d %H:%M:%S")
    except Exception:
        return None


def scan_photos(directory: str) -> list[dict]:
    """扫描目录中的照片文件"""
    photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".gif"}
    photos = []

    for root, _, files in os.walk(directory):
        for filename in files:
            ext = Path(filename).suffix.lower()
            if ext in photo_extensions:
                filepath = os.path.join(root, filename)
                date = get_exif_date(filepath)
                photos.append({
                    "path": filepath,
                    "filename": filename,
                    "date": date,
                    "size": os.path.getsize(filepath),
                })

    photos.sort(key=lambda x: x["date"] or "")
    return photos


def format_output(photos: list[dict]) -> str:
    """格式化输出时间线"""
    lines = [
        "# 照片时间线",
        "",
        f"共扫描到 {len(photos)} 张照片",
        "",
        "## 时间线",
        "",
    ]

    current_date = None
    for photo in photos:
        date_str = photo["date"][:10] if photo["date"] else "未知日期"
        if date_str != current_date:
            current_date = date_str
            lines.append(f"\n### {current_date}")

        lines.append(f"- {photo['filename']} ({photo['date'] or '时间未知'})")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片元数据分析")
    parser.add_argument("--dir", required=True, help="照片文件夹路径")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.dir).is_dir():
        print(f"Error: Directory not found: {args.dir}", file=sys.stderr)
        sys.exit(1)

    photos = scan_photos(args.dir)
    output = format_output(photos)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Scanned {len(photos)} photos. Output: {args.output}")


if __name__ == "__main__":
    main()
