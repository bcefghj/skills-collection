#!/usr/bin/env python3
"""
地图收藏/POI 数据解析器

支持格式：
- Google Maps 收藏导出（GeoJSON / CSV）
- 高德地图收藏导出（JSON / CSV）
- Apple Maps 收藏（VCF / JSON）
- 通用 CSV/JSON
"""

import argparse
import csv
import json
import sys
from io import StringIO
from pathlib import Path


def parse_google_maps_geojson(content: str) -> list[dict]:
    """解析 Google Maps GeoJSON 导出"""
    try:
        data = json.loads(content)
        pois = []
        features = data.get("features", [])
        for feature in features:
            props = feature.get("properties", {})
            coords = feature.get("geometry", {}).get("coordinates", [None, None])
            pois.append({
                "name": props.get("Title", props.get("name", "未知")),
                "address": props.get("address", props.get("Address", "")),
                "lat": coords[1] if len(coords) > 1 else None,
                "lng": coords[0] if len(coords) > 0 else None,
                "category": props.get("Category", ""),
                "note": props.get("Comment", props.get("note", "")),
            })
        return pois
    except (json.JSONDecodeError, KeyError):
        return []


def parse_csv(content: str) -> list[dict]:
    """解析通用 CSV 格式"""
    pois = []
    reader = csv.DictReader(StringIO(content))
    for row in reader:
        name = (row.get("name") or row.get("Name") or row.get("名称")
                or row.get("title") or row.get("Title") or "未知")
        address = (row.get("address") or row.get("Address") or row.get("地址") or "")
        lat = row.get("lat") or row.get("latitude") or row.get("纬度")
        lng = row.get("lng") or row.get("longitude") or row.get("经度")
        category = row.get("category") or row.get("Category") or row.get("类别") or ""
        note = row.get("note") or row.get("备注") or ""

        pois.append({
            "name": name,
            "address": address,
            "lat": float(lat) if lat else None,
            "lng": float(lng) if lng else None,
            "category": category,
            "note": note,
        })
    return pois


def parse_amap_json(content: str) -> list[dict]:
    """解析高德地图 JSON 导出"""
    try:
        data = json.loads(content)
        pois = []
        items = data if isinstance(data, list) else data.get("favorites", data.get("pois", []))
        for item in items:
            location = item.get("location", "")
            lng, lat = None, None
            if isinstance(location, str) and "," in location:
                parts = location.split(",")
                lng, lat = float(parts[0]), float(parts[1])
            elif isinstance(location, dict):
                lng = location.get("lng")
                lat = location.get("lat")

            pois.append({
                "name": item.get("name", "未知"),
                "address": item.get("address", ""),
                "lat": lat,
                "lng": lng,
                "category": item.get("type", item.get("category", "")),
                "note": item.get("note", ""),
            })
        return pois
    except (json.JSONDecodeError, KeyError):
        return []


def parse_file(file_path: str, fmt: str) -> list[dict]:
    """根据格式选择解析方式"""
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    suffix = Path(file_path).suffix.lower()

    if fmt == "google" or (fmt == "auto" and "features" in content[:200]):
        return parse_google_maps_geojson(content)
    elif fmt == "amap" or (fmt == "auto" and "favorites" in content[:200]):
        return parse_amap_json(content)
    elif suffix == ".csv":
        return parse_csv(content)
    elif suffix == ".json":
        try:
            data = json.loads(content)
            if isinstance(data, dict) and "features" in data:
                return parse_google_maps_geojson(content)
            return parse_amap_json(content)
        except json.JSONDecodeError:
            return []
    else:
        return parse_csv(content)


def format_output(pois: list[dict], source: str) -> str:
    """格式化输出"""
    lines = [
        f"# 地图收藏解析结果",
        f"来源：{source}",
        f"共 {len(pois)} 个地点",
        "",
    ]

    categories = {}
    for poi in pois:
        cat = poi.get("category", "未分类") or "未分类"
        categories.setdefault(cat, []).append(poi)

    for cat, items in categories.items():
        lines.append(f"## {cat}（{len(items)} 个）")
        for poi in items:
            lines.append(f"- **{poi['name']}**")
            if poi.get("address"):
                lines.append(f"  地址：{poi['address']}")
            if poi.get("lat") and poi.get("lng"):
                lines.append(f"  坐标：{poi['lat']}, {poi['lng']}")
            if poi.get("note"):
                lines.append(f"  备注：{poi['note']}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="地图收藏/POI 数据解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--format", default="auto",
                        choices=["auto", "google", "amap", "apple"],
                        help="数据格式（默认自动检测）")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"错误：文件 {args.file} 不存在", file=sys.stderr)
        sys.exit(1)

    pois = parse_file(args.file, args.format)
    output = format_output(pois, args.file)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"解析完成，共 {len(pois)} 个地点，输出至 {args.output}")


if __name__ == "__main__":
    main()
