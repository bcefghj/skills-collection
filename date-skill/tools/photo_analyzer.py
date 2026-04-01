#!/usr/bin/env python3
"""照片分析器 - 从照片的 EXIF 元数据中提取约会时间线"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime

try:
    from PIL import Image
    from PIL.ExifTags import TAGS, GPSTAGS
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tiff", ".tif"}


def get_exif_data(image_path: Path) -> dict:
    """提取图片的 EXIF 数据"""
    if not HAS_PIL:
        return {}

    try:
        img = Image.open(image_path)
        exif_raw = img._getexif()
        if not exif_raw:
            return {}

        exif = {}
        for tag_id, value in exif_raw.items():
            tag_name = TAGS.get(tag_id, tag_id)
            exif[tag_name] = value
        return exif
    except Exception:
        return {}


def get_gps_coordinates(exif: dict) -> tuple[float, float] | None:
    """从 EXIF 中提取 GPS 坐标"""
    gps_info = exif.get("GPSInfo")
    if not gps_info:
        return None

    gps_data = {}
    for key, val in gps_info.items():
        tag_name = GPSTAGS.get(key, key)
        gps_data[tag_name] = val

    def to_degrees(values):
        d, m, s = values
        return float(d) + float(m) / 60 + float(s) / 3600

    try:
        lat = to_degrees(gps_data["GPSLatitude"])
        lng = to_degrees(gps_data["GPSLongitude"])
        if gps_data.get("GPSLatitudeRef") == "S":
            lat = -lat
        if gps_data.get("GPSLongitudeRef") == "W":
            lng = -lng
        return (lat, lng)
    except (KeyError, TypeError, ValueError):
        return None


def get_date_taken(exif: dict, file_path: Path) -> str | None:
    """获取拍摄日期"""
    for key in ("DateTimeOriginal", "DateTime", "DateTimeDigitized"):
        if key in exif:
            try:
                dt = datetime.strptime(str(exif[key]), "%Y:%m:%d %H:%M:%S")
                return dt.strftime("%Y-%m-%d %H:%M:%S")
            except ValueError:
                continue

    stat = file_path.stat()
    dt = datetime.fromtimestamp(stat.st_mtime)
    return dt.strftime("%Y-%m-%d %H:%M:%S") + " (文件修改时间)"


def analyze_directory(dir_path: Path) -> list[dict]:
    """分析目录中的所有照片"""
    photos = []

    for f in sorted(dir_path.rglob("*")):
        if f.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        exif = get_exif_data(f)
        date_taken = get_date_taken(exif, f)
        gps = get_gps_coordinates(exif)

        photos.append({
            "file": str(f.relative_to(dir_path)),
            "date": date_taken,
            "gps": f"{gps[0]:.6f}, {gps[1]:.6f}" if gps else None,
            "camera": exif.get("Model", "Unknown"),
        })

    photos.sort(key=lambda x: x["date"] or "")
    return photos


def format_output(photos: list[dict]) -> str:
    """格式化输出"""
    lines = [
        "# 照片时间线分析",
        "",
        f"共找到 {len(photos)} 张照片",
        "",
        "## 时间线",
        "",
    ]

    current_date = None
    for p in photos:
        date_str = p["date"][:10] if p["date"] else "未知日期"
        if date_str != current_date:
            current_date = date_str
            lines.append(f"\n### {current_date}")
            lines.append("")

        location = f" 📍 {p['gps']}" if p["gps"] else ""
        lines.append(f"- [{p['date']}] {p['file']}{location}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片 EXIF 分析器")
    parser.add_argument("--dir", required=True, help="照片目录路径")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    dir_path = Path(args.dir)
    if not dir_path.is_dir():
        print(f"Error: Directory not found: {args.dir}", file=sys.stderr)
        sys.exit(1)

    if not HAS_PIL:
        print("Warning: Pillow not installed. Install with: pip3 install Pillow", file=sys.stderr)
        print("Falling back to file metadata only.", file=sys.stderr)

    photos = analyze_directory(dir_path)

    if not photos:
        print("Warning: No supported image files found.", file=sys.stderr)
        sys.exit(1)

    output = format_output(photos)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(f"Analyzed {len(photos)} photos, saved to {args.output}")


if __name__ == "__main__":
    main()
