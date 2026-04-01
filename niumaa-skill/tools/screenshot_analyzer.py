#!/usr/bin/env python3
"""
牛马截图分析器
扫描截图目录，提取 EXIF 时间信息，生成加班时间线
"""

import argparse
import os
import json
from datetime import datetime
from pathlib import Path


def get_image_timestamp(filepath):
    """尝试从文件元数据获取时间戳"""
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS

        img = Image.open(filepath)
        exif_data = img._getexif()
        if exif_data:
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                if tag == "DateTimeOriginal":
                    return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
    except Exception:
        pass

    stat = os.stat(filepath)
    return datetime.fromtimestamp(stat.st_mtime)


def analyze_screenshots(directory):
    """分析截图目录"""
    image_extensions = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
    screenshots = []

    dir_path = Path(directory)
    if not dir_path.exists():
        print(f"目录不存在: {directory}")
        return []

    for f in sorted(dir_path.rglob("*")):
        if f.suffix.lower() in image_extensions:
            ts = get_image_timestamp(str(f))
            screenshots.append({
                "file": str(f),
                "filename": f.name,
                "timestamp": ts.isoformat() if ts else None,
                "hour": ts.hour if ts else None,
                "weekday": ts.strftime("%A") if ts else None,
                "is_overtime": ts.hour >= 19 if ts else False,
                "is_late_night": (ts.hour >= 21 or ts.hour < 7) if ts else False,
                "is_weekend": ts.weekday() >= 5 if ts else False,
            })

    return screenshots


def format_timeline(screenshots):
    """格式化截图时间线"""
    lines = []
    lines.append("=" * 60)
    lines.append("🐮🐴 牛马截图时间线")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"总截图数：{len(screenshots)}")

    overtime_count = sum(1 for s in screenshots if s["is_overtime"])
    late_night_count = sum(1 for s in screenshots if s["is_late_night"])
    weekend_count = sum(1 for s in screenshots if s["is_weekend"])

    lines.append(f"加班时段截图（19:00后）：{overtime_count}")
    lines.append(f"深夜截图（21:00-07:00）：{late_night_count}")
    lines.append(f"周末截图：{weekend_count}")
    lines.append("")

    if overtime_count > 0:
        ratio = overtime_count / len(screenshots) * 100
        lines.append(f"加班截图占比：{ratio:.1f}%")
        if ratio > 50:
            lines.append("  → 牛马指数：⭐⭐⭐⭐⭐ 重度牛马")
        elif ratio > 30:
            lines.append("  → 牛马指数：⭐⭐⭐⭐ 中度牛马")
        elif ratio > 10:
            lines.append("  → 牛马指数：⭐⭐⭐ 轻度牛马")
        else:
            lines.append("  → 牛马指数：⭐⭐ 疑似摸鱼选手")
    lines.append("")

    lines.append("--- 时间线 ---")
    for s in screenshots:
        overtime_tag = " [加班]" if s["is_overtime"] else ""
        late_tag = " [深夜]" if s["is_late_night"] else ""
        weekend_tag = " [周末]" if s["is_weekend"] else ""
        lines.append(f"  {s['timestamp']} - {s['filename']}{overtime_tag}{late_tag}{weekend_tag}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="牛马截图分析器")
    parser.add_argument("--dir", required=True, help="截图目录路径")
    parser.add_argument("--output", default="/tmp/screenshot_timeline.txt", help="输出文件路径")

    args = parser.parse_args()
    screenshots = analyze_screenshots(args.dir)

    if not screenshots:
        print("未找到截图文件")
        return

    output = format_timeline(screenshots)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成，结果已写入 {args.output}")
    print(f"共分析 {len(screenshots)} 张截图")


if __name__ == "__main__":
    main()
