#!/usr/bin/env python3
"""加班记录解析器

支持解析飞书/钉钉导出的考勤数据、Git commit 时间分布等，
提取加班时长、深夜工作频率、周末工作天数等内卷指标。

Usage:
    python3 overtime_parser.py --file attendance.csv --output /tmp/overtime_out.txt
    python3 overtime_parser.py --git-dir /path/to/repo --output /tmp/git_overtime.txt
"""

import argparse
import csv
import json
import os
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timedelta


def parse_csv_attendance(file_path: str) -> list[dict]:
    """解析 CSV 格式的考勤数据"""
    records = []
    try:
        with open(file_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                record = {}
                for key, value in row.items():
                    key_lower = key.lower().strip()
                    if any(k in key_lower for k in ["日期", "date", "时间"]):
                        record["date"] = value.strip()
                    elif any(k in key_lower for k in ["上班", "签到", "clock_in", "checkin"]):
                        record["clock_in"] = value.strip()
                    elif any(k in key_lower for k in ["下班", "签退", "clock_out", "checkout"]):
                        record["clock_out"] = value.strip()
                    elif any(k in key_lower for k in ["姓名", "name", "员工"]):
                        record["name"] = value.strip()
                if record.get("date"):
                    records.append(record)
    except Exception as e:
        print(f"解析 CSV 失败: {e}", file=sys.stderr)
    return records


def parse_git_commits(git_dir: str, author: str = None) -> list[dict]:
    """解析 Git commit 时间分布"""
    records = []
    cmd = ["git", "-C", git_dir, "log", "--format=%H|%ai|%an", "--all"]
    if author:
        cmd.extend(["--author", author])

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        for line in result.stdout.strip().split("\n"):
            if not line:
                continue
            parts = line.split("|")
            if len(parts) >= 3:
                records.append({
                    "hash": parts[0],
                    "datetime": parts[1],
                    "author": parts[2],
                })
    except Exception as e:
        print(f"解析 Git 记录失败: {e}", file=sys.stderr)
    return records


def analyze_overtime(records: list[dict], source_type: str) -> dict:
    """分析加班指标"""
    analysis = {
        "total_records": len(records),
        "overtime_days": 0,
        "late_night_count": 0,
        "weekend_count": 0,
        "avg_daily_hours": 0,
        "max_overtime_hours": 0,
        "overtime_distribution": defaultdict(int),
        "weekly_stats": defaultdict(list),
        "late_night_messages": [],
    }

    total_hours = 0
    work_days = 0

    for record in records:
        if source_type == "git":
            try:
                dt = datetime.fromisoformat(record["datetime"].strip())
                hour = dt.hour
                weekday = dt.weekday()

                if weekday >= 5:
                    analysis["weekend_count"] += 1
                if hour >= 22 or hour < 6:
                    analysis["late_night_count"] += 1
                    analysis["late_night_messages"].append(
                        f"{dt.strftime('%Y-%m-%d %H:%M')} - commit by {record.get('author', 'unknown')}"
                    )

                analysis["overtime_distribution"][f"{hour:02d}:00"] += 1
            except (ValueError, KeyError):
                continue
        else:
            clock_in = record.get("clock_in", "")
            clock_out = record.get("clock_out", "")
            if clock_in and clock_out:
                try:
                    fmt = "%H:%M"
                    t_in = datetime.strptime(clock_in[:5], fmt)
                    t_out = datetime.strptime(clock_out[:5], fmt)
                    if t_out < t_in:
                        t_out += timedelta(days=1)
                    hours = (t_out - t_in).seconds / 3600
                    total_hours += hours
                    work_days += 1

                    if hours > 8:
                        analysis["overtime_days"] += 1
                        overtime = hours - 8
                        analysis["max_overtime_hours"] = max(
                            analysis["max_overtime_hours"], overtime
                        )

                    out_hour = int(clock_out[:2])
                    if out_hour >= 22 or out_hour < 6:
                        analysis["late_night_count"] += 1
                except (ValueError, IndexError):
                    continue

    if work_days > 0:
        analysis["avg_daily_hours"] = round(total_hours / work_days, 1)

    analysis["overtime_distribution"] = dict(
        sorted(analysis["overtime_distribution"].items())
    )

    return analysis


def format_output(analysis: dict, source_type: str) -> str:
    """格式化输出"""
    lines = []
    lines.append("=" * 60)
    lines.append("加班记录分析报告")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"数据来源: {'Git Commit 记录' if source_type == 'git' else '考勤打卡数据'}")
    lines.append(f"总记录数: {analysis['total_records']}")
    lines.append("")
    lines.append("--- 关键指标 ---")

    if source_type != "git":
        lines.append(f"日均工作时长: {analysis['avg_daily_hours']} 小时")
        lines.append(f"加班天数（>8h）: {analysis['overtime_days']} 天")
        lines.append(f"最长单日加班: {analysis['max_overtime_hours']:.1f} 小时")

    lines.append(f"深夜工作次数（22:00-6:00）: {analysis['late_night_count']}")
    lines.append(f"周末工作次数: {analysis['weekend_count']}")
    lines.append("")

    if analysis["overtime_distribution"]:
        lines.append("--- 时间分布 ---")
        for hour, count in analysis["overtime_distribution"].items():
            bar = "█" * min(count, 50)
            lines.append(f"  {hour}: {bar} ({count})")
        lines.append("")

    if analysis["late_night_messages"]:
        lines.append("--- 深夜工作记录（部分）---")
        for msg in analysis["late_night_messages"][:20]:
            lines.append(f"  {msg}")
        if len(analysis["late_night_messages"]) > 20:
            lines.append(f"  ... 还有 {len(analysis['late_night_messages']) - 20} 条")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="加班记录解析器")
    parser.add_argument("--file", help="考勤数据文件路径 (CSV)")
    parser.add_argument("--git-dir", help="Git 仓库路径")
    parser.add_argument("--author", help="Git 作者过滤")
    parser.add_argument("--output", help="输出文件路径", default="/tmp/overtime_out.txt")
    args = parser.parse_args()

    if not args.file and not args.git_dir:
        parser.print_help()
        sys.exit(1)

    if args.git_dir:
        records = parse_git_commits(args.git_dir, args.author)
        source_type = "git"
    else:
        records = parse_csv_attendance(args.file)
        source_type = "csv"

    if not records:
        print("未找到有效记录", file=sys.stderr)
        sys.exit(1)

    analysis = analyze_overtime(records, source_type)
    output = format_output(analysis, source_type)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"分析完成，结果已写入 {args.output}")
    print(f"共分析 {analysis['total_records']} 条记录")


if __name__ == "__main__":
    main()
