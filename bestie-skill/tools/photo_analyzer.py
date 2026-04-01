#!/usr/bin/env python3
"""照片时间线提取器

从照片的 EXIF 元数据中提取时间和位置信息，生成时间线。
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path


def get_exif_data(image_path: str) -> dict:
    """提取照片的 EXIF 数据"""
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS, GPSTAGS
    except ImportError:
        print("需要安装 Pillow: pip3 install Pillow", file=sys.stderr)
        sys.exit(1)

    result = {"path": image_path, "datetime": None, "gps": None}

    try:
        img = Image.open(image_path)
        exif_data = img._getexif()
        if not exif_data:
            return result

        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "DateTimeOriginal" or tag == "DateTime":
                result["datetime"] = value
            elif tag == "GPSInfo":
                gps_info = {}
                for gps_tag_id, gps_value in value.items():
                    gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                    gps_info[gps_tag] = gps_value
                result["gps"] = gps_info
    except Exception:
        pass

    return result


def scan_photos(directory: str) -> list[dict]:
    """扫描目录中的照片"""
    supported_ext = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tiff", ".tif"}
    photos = []

    for root, _, files in os.walk(directory):
        for file in files:
            if Path(file).suffix.lower() in supported_ext:
                full_path = os.path.join(root, file)
                exif = get_exif_data(full_path)
                photos.append(exif)

    photos.sort(key=lambda x: x["datetime"] or "9999")
    return photos


def format_output(photos: list[dict]) -> str:
    """格式化输出"""
    lines = [
        f"# 照片时间线",
        f"# 总照片数：{len(photos)}",
        f"# 有时间信息的：{sum(1 for p in photos if p['datetime'])}",
        "",
    ]

    for photo in photos:
        dt = photo["datetime"] or "未知时间"
        name = os.path.basename(photo["path"])
        gps_str = ""
        if photo.get("gps"):
            gps_str = " [有GPS信息]"
        lines.append(f"- [{dt}] {name}{gps_str}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片时间线提取器")
    parser.add_argument("--dir", required=True, help="照片目录路径")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"目录不存在：{args.dir}", file=sys.stderr)
        sys.exit(1)

    photos = scan_photos(args.dir)
    if not photos:
        print("未找到任何照片", file=sys.stderr)
        sys.exit(1)

    output = format_output(photos)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ 扫描完成：{len(photos)} 张照片 → {args.output}")


if __name__ == "__main__":
    main()
