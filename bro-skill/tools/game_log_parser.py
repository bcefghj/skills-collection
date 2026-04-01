#!/usr/bin/env python3
"""游戏数据解析工具

支持 LOL、王者荣耀、CS、Steam 等游戏的战绩数据和截图。
"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_lol(file_path: str, target: str) -> list[dict]:
    """解析英雄联盟战绩数据。

    支持格式：
    - opgg/wegame 导出的 JSON
    - 手动粘贴的文本战绩
    """
    records = []
    content = Path(file_path).read_text(encoding="utf-8")

    try:
        data = json.loads(content)
        if isinstance(data, list):
            for game in data:
                records.append(
                    {
                        "game": "英雄联盟",
                        "date": game.get("date", ""),
                        "champion": game.get("champion", game.get("hero", "")),
                        "result": game.get("result", game.get("win", "")),
                        "kda": game.get("kda", ""),
                        "mode": game.get("mode", game.get("queue", "")),
                        "detail": game.get("detail", ""),
                    }
                )
        return records
    except json.JSONDecodeError:
        pass

    lines = content.strip().split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        records.append(
            {"game": "英雄联盟", "date": "", "raw": line, "detail": line}
        )

    return records


def parse_honor_of_kings(file_path: str, target: str) -> list[dict]:
    """解析王者荣耀战绩数据。"""
    records = []
    content = Path(file_path).read_text(encoding="utf-8")

    try:
        data = json.loads(content)
        if isinstance(data, list):
            for game in data:
                records.append(
                    {
                        "game": "王者荣耀",
                        "date": game.get("date", ""),
                        "hero": game.get("hero", ""),
                        "result": game.get("result", ""),
                        "kda": game.get("kda", ""),
                        "detail": game.get("detail", ""),
                    }
                )
        return records
    except json.JSONDecodeError:
        pass

    lines = content.strip().split("\n")
    for line in lines:
        if line.strip():
            records.append(
                {"game": "王者荣耀", "date": "", "raw": line.strip(), "detail": line.strip()}
            )

    return records


def parse_csgo(file_path: str, target: str) -> list[dict]:
    """解析 CS 战绩数据。"""
    records = []
    content = Path(file_path).read_text(encoding="utf-8")

    try:
        data = json.loads(content)
        if isinstance(data, list):
            for game in data:
                records.append(
                    {
                        "game": "CS",
                        "date": game.get("date", ""),
                        "map": game.get("map", ""),
                        "result": game.get("result", ""),
                        "kd": game.get("kd", game.get("kda", "")),
                        "detail": game.get("detail", ""),
                    }
                )
        return records
    except json.JSONDecodeError:
        pass

    lines = content.strip().split("\n")
    for line in lines:
        if line.strip():
            records.append({"game": "CS", "date": "", "raw": line.strip(), "detail": line.strip()})

    return records


def parse_steam(file_path: str, target: str) -> list[dict]:
    """解析 Steam 数据。"""
    records = []
    content = Path(file_path).read_text(encoding="utf-8")

    try:
        data = json.loads(content)
        if isinstance(data, dict):
            games = data.get("games", data.get("recent", []))
            for game in games:
                records.append(
                    {
                        "game": game.get("name", ""),
                        "playtime": game.get("playtime", game.get("hours", "")),
                        "detail": game.get("detail", ""),
                    }
                )
        return records
    except json.JSONDecodeError:
        pass

    lines = content.strip().split("\n")
    for line in lines:
        if line.strip():
            records.append(
                {"game": "Steam", "raw": line.strip(), "detail": line.strip()}
            )

    return records


def parse_text(file_path: str, target: str) -> list[dict]:
    """通用文本解析。"""
    content = Path(file_path).read_text(encoding="utf-8")
    return [{"game": "未知", "raw": content, "detail": content}]


PARSERS = {
    "lol": parse_lol,
    "honor_of_kings": parse_honor_of_kings,
    "csgo": parse_csgo,
    "steam": parse_steam,
    "text": parse_text,
}


def format_output(records: list[dict]) -> str:
    lines = [f"游戏数据分析（共 {len(records)} 条记录）", "=" * 50, ""]

    for i, record in enumerate(records, 1):
        game = record.get("game", "未知")
        lines.append(f"[{i}] 游戏：{game}")
        for key, value in record.items():
            if key not in ("game", "raw") and value:
                lines.append(f"    {key}：{value}")
        if "raw" in record:
            lines.append(f"    原始数据：{record['raw'][:200]}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="游戏数据解析")
    parser.add_argument("--file", required=True, help="游戏数据文件路径")
    parser.add_argument(
        "--platform",
        choices=["lol", "honor_of_kings", "csgo", "steam", "text"],
        default="text",
        help="游戏平台",
    )
    parser.add_argument("--target", default="", help="目标玩家名")
    parser.add_argument("--output", default="/tmp/game_out.txt", help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"错误：文件不存在 {args.file}", file=sys.stderr)
        sys.exit(1)

    parse_func = PARSERS.get(args.platform, parse_text)
    records = parse_func(args.file, args.target)

    output = format_output(records)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"解析完成：{len(records)} 条记录 → {args.output}")


if __name__ == "__main__":
    main()
