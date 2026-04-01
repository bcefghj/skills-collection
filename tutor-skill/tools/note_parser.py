#!/usr/bin/env python3
"""
课堂笔记批量解析工具
扫描指定目录下的图片文件，提取文件名和元数据信息，
生成结构化的笔记列表供 Claude 进一步分析。
"""

import argparse
import os
import sys
import json
from pathlib import Path
from datetime import datetime

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".tiff", ".bmp"}


def get_image_info(file_path: str) -> dict:
    """提取图片基本信息（不依赖 Pillow）"""
    stat = os.stat(file_path)
    return {
        "file": os.path.basename(file_path),
        "path": file_path,
        "size_kb": round(stat.st_size / 1024, 1),
        "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M"),
        "created": datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M"),
    }


def get_image_info_with_exif(file_path: str) -> dict:
    """提取图片信息（包含 EXIF 元数据，需要 Pillow）"""
    info = get_image_info(file_path)

    try:
        from PIL import Image
        from PIL.ExifTags import TAGS

        img = Image.open(file_path)
        info["dimensions"] = f"{img.width}x{img.height}"

        exif_data = img._getexif()
        if exif_data:
            for tag_id, value in exif_data.items():
                tag_name = TAGS.get(tag_id, str(tag_id))
                if tag_name == "DateTimeOriginal":
                    info["taken_at"] = str(value)
                elif tag_name == "ImageDescription":
                    info["description"] = str(value)
    except ImportError:
        pass
    except Exception:
        pass

    return info


def scan_directory(directory: str) -> list[dict]:
    """扫描目录下的所有图片文件"""
    images = []

    for root, _, files in os.walk(directory):
        for filename in sorted(files):
            ext = Path(filename).suffix.lower()
            if ext in IMAGE_EXTENSIONS:
                file_path = os.path.join(root, filename)
                try:
                    info = get_image_info_with_exif(file_path)
                    images.append(info)
                except Exception as e:
                    images.append({
                        "file": filename,
                        "path": file_path,
                        "error": str(e),
                    })

    images.sort(key=lambda x: x.get("modified", ""))
    return images


def format_output(images: list[dict], directory: str) -> str:
    """格式化输出为可读文本"""
    lines = [
        f"# 课堂笔记扫描结果",
        f"目录：{directory}",
        f"共发现 {len(images)} 张图片\n",
        "---\n",
    ]

    for i, img in enumerate(images, 1):
        lines.append(f"## 笔记 {i}: {img['file']}")
        lines.append(f"- 路径：{img['path']}")
        if "dimensions" in img:
            lines.append(f"- 尺寸：{img['dimensions']}")
        lines.append(f"- 大小：{img.get('size_kb', '?')} KB")
        lines.append(f"- 修改时间：{img.get('modified', '未知')}")
        if "taken_at" in img:
            lines.append(f"- 拍摄时间：{img['taken_at']}")
        if "description" in img:
            lines.append(f"- 描述：{img['description']}")
        if "error" in img:
            lines.append(f"- ⚠️ 解析错误：{img['error']}")
        lines.append("")

    lines.append("---")
    lines.append("请使用 Read 工具逐一读取上述图片，提取课堂笔记内容。")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="批量扫描课堂笔记图片")
    parser.add_argument("--dir", required=True, help="图片目录路径")
    parser.add_argument("--output", default="/tmp/notes_out.txt", help="输出文件路径")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"错误：目录不存在 {args.dir}", file=sys.stderr)
        sys.exit(1)

    images = scan_directory(args.dir)

    if args.json:
        output = json.dumps(images, ensure_ascii=False, indent=2)
    else:
        output = format_output(images, args.dir)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"扫描完成：{len(images)} 张图片 → {args.output}")


if __name__ == "__main__":
    main()
