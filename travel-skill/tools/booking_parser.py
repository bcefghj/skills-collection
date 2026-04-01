#!/usr/bin/env python3
"""
预订信息解析器

支持格式：
- 航班确认邮件（EML / TXT）
- 酒店预订确认（TXT / HTML）
- 门票预订信息（TXT / HTML）
- 通用文本（从中提取预订关键信息）
"""

import argparse
import re
import sys
from pathlib import Path


def extract_flight_info(text: str) -> list[dict]:
    """从文本中提取航班信息"""
    flights = []

    patterns = {
        "flight_number": [
            r'(?:航班[号]?|Flight)[：:\s]*([A-Z]{2}\d{3,4})',
            r'([A-Z]{2}\d{3,4})',
        ],
        "date": [
            r'(?:日期|Date)[：:\s]*(\d{4}[-/]\d{1,2}[-/]\d{1,2})',
            r'(\d{4}[-/]\d{1,2}[-/]\d{1,2})',
        ],
        "departure": [
            r'(?:出发|Departure|From)[：:\s]*(.+?)(?:\n|$|→|->|至|To)',
        ],
        "arrival": [
            r'(?:到达|Arrival|To)[：:\s]*(.+?)(?:\n|$)',
            r'(?:→|->|至)\s*(.+?)(?:\n|$)',
        ],
        "time": [
            r'(\d{1,2}:\d{2})\s*[-~]\s*(\d{1,2}:\d{2})',
        ],
    }

    flight = {}
    for field, field_patterns in patterns.items():
        for pattern in field_patterns:
            match = re.search(pattern, text)
            if match:
                if field == "time":
                    flight["departure_time"] = match.group(1)
                    flight["arrival_time"] = match.group(2)
                else:
                    flight[field] = match.group(1).strip()
                break

    if flight:
        flights.append(flight)

    return flights


def extract_hotel_info(text: str) -> list[dict]:
    """从文本中提取酒店信息"""
    hotels = []

    hotel = {}
    patterns = {
        "name": [
            r'(?:酒店|Hotel|旅馆|民宿|住宿)[名称：:\s]*(.+?)(?:\n|$)',
            r'(?:入住|Check-in)[：:\s]*(.+?)(?:\n|$)',
        ],
        "check_in": [
            r'(?:入住日期|Check-in|入住)[：:\s]*(\d{4}[-/]\d{1,2}[-/]\d{1,2})',
        ],
        "check_out": [
            r'(?:退房日期|Check-out|退房)[：:\s]*(\d{4}[-/]\d{1,2}[-/]\d{1,2})',
        ],
        "address": [
            r'(?:地址|Address)[：:\s]*(.+?)(?:\n|$)',
        ],
        "price": [
            r'(?:价格|Price|费用|总价)[：:\s]*[¥￥$]?\s*(\d[\d,.]*)',
        ],
        "confirmation": [
            r'(?:确认号|Confirmation|订单号|预订号)[：:\s]*([A-Z0-9]+)',
        ],
    }

    for field, field_patterns in patterns.items():
        for pattern in field_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                hotel[field] = match.group(1).strip()
                break

    if hotel:
        hotels.append(hotel)

    return hotels


def extract_ticket_info(text: str) -> list[dict]:
    """从文本中提取门票信息"""
    tickets = []

    ticket = {}
    patterns = {
        "name": [
            r'(?:景点|门票|Ticket|活动|Activity)[：:\s]*(.+?)(?:\n|$)',
        ],
        "date": [
            r'(?:日期|Date|时间|Time)[：:\s]*(\d{4}[-/]\d{1,2}[-/]\d{1,2})',
        ],
        "time": [
            r'(?:时间|Time|场次)[：:\s]*(\d{1,2}:\d{2})',
        ],
        "quantity": [
            r'(?:数量|Qty|张数)[：:\s]*(\d+)',
        ],
        "price": [
            r'(?:价格|Price|费用)[：:\s]*[¥￥$]?\s*(\d[\d,.]*)',
        ],
    }

    for field, field_patterns in patterns.items():
        for pattern in field_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                ticket[field] = match.group(1).strip()
                break

    if ticket:
        tickets.append(ticket)

    return tickets


def parse_file(file_path: str, booking_type: str) -> dict:
    """解析预订文件"""
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    if '<html' in content.lower() or '<body' in content.lower():
        content = re.sub(r'<[^>]+>', ' ', content)
        content = re.sub(r'\s+', ' ', content)

    result = {
        "source_file": file_path,
        "type": booking_type,
        "flights": [],
        "hotels": [],
        "tickets": [],
        "raw_text": content[:3000],
    }

    if booking_type in ("flight", "auto"):
        result["flights"] = extract_flight_info(content)
    if booking_type in ("hotel", "auto"):
        result["hotels"] = extract_hotel_info(content)
    if booking_type in ("ticket", "auto"):
        result["tickets"] = extract_ticket_info(content)

    return result


def format_output(result: dict) -> str:
    """格式化输出"""
    lines = [
        f"# 预订信息解析结果",
        f"来源：{result['source_file']}",
        "",
    ]

    if result["flights"]:
        lines.append("## 航班信息")
        for flight in result["flights"]:
            for k, v in flight.items():
                label = {
                    "flight_number": "航班号",
                    "date": "日期",
                    "departure": "出发",
                    "arrival": "到达",
                    "departure_time": "起飞",
                    "arrival_time": "降落",
                }.get(k, k)
                lines.append(f"- {label}：{v}")
        lines.append("")

    if result["hotels"]:
        lines.append("## 酒店信息")
        for hotel in result["hotels"]:
            for k, v in hotel.items():
                label = {
                    "name": "酒店",
                    "check_in": "入住",
                    "check_out": "退房",
                    "address": "地址",
                    "price": "价格",
                    "confirmation": "确认号",
                }.get(k, k)
                lines.append(f"- {label}：{v}")
        lines.append("")

    if result["tickets"]:
        lines.append("## 门票信息")
        for ticket in result["tickets"]:
            for k, v in ticket.items():
                label = {
                    "name": "项目",
                    "date": "日期",
                    "time": "时间",
                    "quantity": "数量",
                    "price": "价格",
                }.get(k, k)
                lines.append(f"- {label}：{v}")
        lines.append("")

    if not any([result["flights"], result["hotels"], result["tickets"]]):
        lines.append("## 未能自动提取结构化信息")
        lines.append("以下为原文内容，请人工识别：")
        lines.append("")
        lines.append(result["raw_text"])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="预订信息解析器")
    parser.add_argument("--file", required=True, help="输入文件路径")
    parser.add_argument("--type", default="auto",
                        choices=["auto", "flight", "hotel", "ticket"],
                        help="预订类型（默认自动检测）")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"错误：文件 {args.file} 不存在", file=sys.stderr)
        sys.exit(1)

    result = parse_file(args.file, args.type)
    output = format_output(result)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output)

    total = len(result["flights"]) + len(result["hotels"]) + len(result["tickets"])
    print(f"解析完成，提取 {total} 条预订信息，输出至 {args.output}")


if __name__ == "__main__":
    main()
