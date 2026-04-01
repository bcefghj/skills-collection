#!/usr/bin/env python3
"""
照片风格分析器

通过 EXIF 元数据和文件信息分析照片集，推断审美风格和生活方式。

Usage:
    python3 photo_analyzer.py --dir <photo_directory> [--mode style_analysis] --output <path>
"""

import argparse
import os
import sys
from collections import Counter
from datetime import datetime


def get_exif_data(filepath):
    """Extract EXIF data from image."""
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS

        img = Image.open(filepath)
        exif_raw = img._getexif()
        if not exif_raw:
            return {}

        exif = {}
        for tag_id, value in exif_raw.items():
            tag = TAGS.get(tag_id, tag_id)
            exif[tag] = value
        return exif
    except Exception:
        return {}


def analyze_photos(photo_dir):
    """Analyze photos in directory."""
    supported = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp"}
    photos = []
    locations = Counter()
    times = Counter()
    cameras = Counter()

    for root, _, files in os.walk(photo_dir):
        for fname in files:
            ext = os.path.splitext(fname)[1].lower()
            if ext not in supported:
                continue

            fpath = os.path.join(root, fname)
            stat = os.stat(fpath)
            photo_info = {
                "path": fpath,
                "name": fname,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime),
            }

            exif = get_exif_data(fpath)
            if exif:
                if "DateTimeOriginal" in exif:
                    try:
                        dt = datetime.strptime(str(exif["DateTimeOriginal"]), "%Y:%m:%d %H:%M:%S")
                        photo_info["taken"] = dt
                        times[dt.strftime("%Y-%m")] += 1
                    except (ValueError, TypeError):
                        pass

                if "GPSInfo" in exif:
                    photo_info["has_gps"] = True

                if "Model" in exif:
                    cameras[str(exif["Model"])] += 1

            photos.append(photo_info)

    photos.sort(key=lambda x: x.get("taken", x["modified"]))

    timeline = []
    for p in photos:
        date = p.get("taken", p["modified"])
        timeline.append(f"  {date.strftime('%Y-%m-%d %H:%M')} — {p['name']}")

    return {
        "total_photos": len(photos),
        "timeline": timeline[:50],
        "monthly_distribution": times.most_common(12),
        "cameras": cameras.most_common(5),
        "date_range": {
            "earliest": photos[0].get("taken", photos[0]["modified"]).isoformat() if photos else None,
            "latest": photos[-1].get("taken", photos[-1]["modified"]).isoformat() if photos else None,
        },
    }


def format_output(analysis):
    """Format analysis."""
    lines = ["# 照片分析报告"]
    lines.append(f"\n共发现 {analysis['total_photos']} 张照片\n")

    if analysis["date_range"]["earliest"]:
        lines.append(f"时间跨度：{analysis['date_range']['earliest'][:10]} — {analysis['date_range']['latest'][:10]}\n")

    if analysis["cameras"]:
        lines.append("## 拍摄设备")
        for cam, count in analysis["cameras"]:
            lines.append(f"  - {cam}（{count} 张）")

    if analysis["monthly_distribution"]:
        lines.append("\n## 月度分布（照片密集时期可能是重要时刻）")
        for month, count in analysis["monthly_distribution"]:
            lines.append(f"  - {month}：{count} 张")

    if analysis["timeline"]:
        lines.append("\n## 时间线（最近50张）")
        lines.extend(analysis["timeline"])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="照片风格分析")
    parser.add_argument("--dir", required=True, help="照片目录")
    parser.add_argument("--mode", default="style_analysis")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"Error: Directory not found: {args.dir}", file=sys.stderr)
        sys.exit(1)

    analysis = analyze_photos(args.dir)
    output = format_output(analysis)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Analysis complete. {analysis['total_photos']} photos analyzed. Output: {args.output}")


if __name__ == "__main__":
    main()
