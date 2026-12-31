# === Stage 19: Месячный отчёт ===
# Project: CoffeeCupping
from datetime import datetime

MONTH_REPORT = "MONTH_REPORT"


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    return datetime.strptime(value, "%Y-%m-%d")


def get_month(data, year, month):
    if not data:
        return MONTH_REPORT, 0.0, 0.0, [], []
    current = [
        record
        for record in data
        if _parse_date(record.get("roast_date")).month == month
        and _parse_date(record.get("roast_date")).year == year
    ]
    previous = [
        record
        for record in data
        if _parse_date(record.get("roast_date")).month == month - 1
        and _parse_date(record.get("roast_date")).year == year
    ]
    current_score = sum(record.get("taster_score", 0) for record in current)
    previous_score = sum(record.get("taster_score", 0) for record in previous)
    return (
        MONTH_REPORT,
        current_score / len(current) if current else 0.0,
        previous_score / len(previous) if previous else 0.0,
        current,
        previous,
    )
