# === Stage 8: Фильтрация записей ===
# Project: CoffeeCupping
from datetime import date


def filter_batches_by_country(batches, country):
    return [batch for batch in batches if batch.get("country") == country]


def filter_batches_by_date_range(batches, start_date, end_date):
    return [
        batch for batch in batches
        if start_date <= batch["roast_date"] <= end_date
    ]


def filter_batches(batches, country=None, start_date=None, end_date=None):
    result = batches
    if country is not None:
        result = filter_batches_by_country(result, country)
    if start_date is not None:
        result = filter_batches_by_date_range(result, start_date, end_date)
    return result
