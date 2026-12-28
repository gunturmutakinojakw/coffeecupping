# === Stage 11: Быстрые фильтры ===
# Project: CoffeeCupping
from datetime import date, timedelta


def _parse_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    return None


def is_today(roast_date):
    parsed = _parse_date(roast_date)
    return parsed is not None and parsed == date.today()


def is_this_week(roast_date):
    parsed = _parse_date(roast_date)
    if parsed is None:
        return False
    today = date.today()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    return start_of_week <= parsed <= end_of_week


def is_expired(roast_date, shelf_days=180):
    parsed = _parse_date(roast_date)
    if parsed is None:
        return False
    expiry = parsed + timedelta(days=shelf_days)
    return date.today() > expiry


def filter_batches(batches, *, today=False, this_week=False, expired=False):
    results = []
    for batch in batches:
        roast_date = getattr(batch, "roast_date", None)
        if today and is_today(roast_date):
            results.append(batch)
            continue
        if this_week and is_this_week(roast_date):
            results.append(batch)
            continue
        if expired and is_expired(roast_date):
            results.append(batch)
            continue
    return results


def filter_batches_by_flags(batches, flags):
    return filter_batches(batches, **flags)
