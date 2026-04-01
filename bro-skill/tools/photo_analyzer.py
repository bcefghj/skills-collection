#!/usr/bin/env python3
"""照片 EXIF 元数据分析工具

从照片目录中提取时间线信息（日期、位置等）。
"""

import argparse
import os
import struct
import sys
from datetime import datetime
from pathlib import Path


def get_exif_date(file_path: str) -> str | None:
    """从 JPEG 文件提取 EXIF 拍摄日期（不依赖 Pillow）。"""
    try:
        with open(file_path, "rb") as f:
            data = f.read(65536)

        if data[:2] != b"\xff\xd8":
            return None

        offset = 2
        while offset < len(data) - 4:
            if data[offset] != 0xFF:
                break
            marker = data[offset + 1]
            if marker == 0xE1:
                length = struct.unpack(">H", data[offset + 2 : offset + 4])[0]
                exif_data = data[offset + 4 : offset + 2 + length]
                if exif_data[:4] == b"Exif":
                    date_tag = b"\x90\x03"
                    idx = exif_data.find(date_tag)
                    if idx > 0:
                        str_start = idx + 20
                        date_str = exif_data[str_start : str_start + 19]
                        try:
                            return date_str.decode("ascii").strip("\x00")
                        except (UnicodeDecodeError, ValueError):
                            pass
                break
            elif marker in (0xD8, 0xD9, 0xDA):
                break
            else:
                length = struct.unpack(">H", data[offset + 2 : offset + 4])[0]
                offset += 2 + length
                continue

        return None
    except Exception:
        return None


def get_file_date(file_path: str) -> str:
    """从文件修改时间获取日期。"""
    mtime = os.path.getmtime(file_path)
    return datetime.fromtimestamp(mtime).strftime("%Y:%m:%d %H:%M:%S")


def analyze_directory(dir_path: str) -> list[dict]:
    """分析目录中所有照片的时间线。"""
    supported_extensions = {
        ".jpg",
        ".jpeg",
        ".png",
        ".heic",
        ".heif",
        ".tiff",
        ".tif",
        ".bmp",
        ".gif",
    }

    photos = []
    for root, _, files in os.walk(dir_path):
        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            if ext in supported_extensions:
                file_path = os.path.join(root, filename)
                exif_date = get_exif_date(file_path)
                file_date = get_file_date(file_path)

                photos.append(
                    {
                        "file": file_path,
                        "filename": filename,
                        "exif_date": exif_date,
                        "file_date": file_date,
                        "date": exif_date or file_date,
                    }
                )

    photos.sort(key=lambda x: x["date"])
    return photos


def format_output(photos: list[dict]) -> str:
    lines = [f"照片时间线分析（共 {len(photos)} 张照片）", "=" * 50, ""]

    current_month = ""
    for photo in photos:
        date = photo["date"]
        month = date[:7].replace(":", "-") if date else "未知"
        if month != current_month:
            current_month = month
            lines.append(f"\n## {current_month}")
            lines.append("-" * 30)

        source = "EXIF" if photo["exif_date"] else "文件时间"
        lines.append(f"  {date}  {photo['filename']}  ({source})")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片 EXIF 元数据分析")
    parser.add_argument("--dir", required=True, help="照片目录路径")
    parser.add_argument(
        "--output", default="/tmp/photo_timeline.txt", help="输出文件路径"
    )
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"错误：目录不存在 {args.dir}", file=sys.stderr)
        sys.exit(1)

    photos = analyze_directory(args.dir)
    output = format_output(photos)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"分析完成：{len(photos)} 张照片 → {args.output}")


if __name__ == "__main__":
    main()
