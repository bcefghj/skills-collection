#!/usr/bin/env python3
"""
照片元数据分析器

分析照片文件夹中的 EXIF 元数据，提取时间线信息。
仅读取元数据（日期、位置），不上传或处理照片内容。
"""

import argparse
import os
import sys
from datetime import datetime


def get_exif_date(file_path: str) -> str | None:
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS

        img = Image.open(file_path)
        exif_data = img._getexif()
        if exif_data:
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                if tag == "DateTimeOriginal":
                    return str(value)
                elif tag == "DateTime":
                    return str(value)
    except ImportError:
        pass
    except Exception:
        pass

    try:
        stat = os.stat(file_path)
        mtime = datetime.fromtimestamp(stat.st_mtime)
        return mtime.strftime("%Y:%m:%d %H:%M:%S")
    except Exception:
        return None


def get_exif_location(file_path: str) -> str | None:
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS, GPSTAGS

        img = Image.open(file_path)
        exif_data = img._getexif()
        if not exif_data:
            return None

        gps_info = {}
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "GPSInfo":
                for gps_tag_id, gps_value in value.items():
                    gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                    gps_info[gps_tag] = gps_value

        if "GPSLatitude" in gps_info and "GPSLongitude" in gps_info:
            lat = gps_info["GPSLatitude"]
            lon = gps_info["GPSLongitude"]
            lat_val = float(lat[0]) + float(lat[1]) / 60 + float(lat[2]) / 3600
            lon_val = float(lon[0]) + float(lon[1]) / 60 + float(lon[2]) / 3600

            if gps_info.get("GPSLatitudeRef", "N") == "S":
                lat_val = -lat_val
            if gps_info.get("GPSLongitudeRef", "E") == "W":
                lon_val = -lon_val

            return f"{lat_val:.6f}, {lon_val:.6f}"
    except Exception:
        pass

    return None


def analyze_directory(dir_path: str) -> list[dict]:
    photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tiff", ".tif", ".bmp"}
    photos = []

    for root, _dirs, files in os.walk(dir_path):
        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            if ext in photo_extensions:
                file_path = os.path.join(root, filename)
                date = get_exif_date(file_path)
                location = get_exif_location(file_path)

                photos.append(
                    {
                        "filename": filename,
                        "path": file_path,
                        "date": date,
                        "location": location,
                    }
                )

    photos.sort(key=lambda x: x["date"] or "9999")
    return photos


def format_output(photos: list[dict], dir_path: str) -> str:
    lines = []
    lines.append(f"# 照片时间线分析")
    lines.append(f"# 目录：{dir_path}")
    lines.append(f"# 共 {len(photos)} 张照片")
    lines.append(f"# 分析时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    current_year = None
    for photo in photos:
        if photo["date"]:
            year = photo["date"][:4]
            if year != current_year:
                current_year = year
                lines.append(f"\n## {year}年\n")

        date_str = photo["date"] or "日期未知"
        location_str = f" | 位置：{photo['location']}" if photo["location"] else ""
        lines.append(f"- [{date_str}] {photo['filename']}{location_str}")

    if not photos:
        lines.append("未找到照片文件。")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片元数据分析器")
    parser.add_argument("--dir", required=True, help="照片文件夹路径")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"错误：目录不存在 - {args.dir}", file=sys.stderr)
        sys.exit(1)

    photos = analyze_directory(args.dir)
    output = format_output(photos, args.dir)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成：共 {len(photos)} 张照片，已写入 {args.output}")


if __name__ == "__main__":
    main()
