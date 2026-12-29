# === Stage 13: Слияние записей ===
# Project: CoffeeCupping
from typing import Any


def _select_field(field_name: str, record_a: dict, record_b: dict) -> Any:
    value_a = record_a.get(field_name)
    value_b = record_b.get(field_name)

    if value_a is None:
        return value_b
    if value_b is None:
        return value_a

    if isinstance(value_a, (int, float, str)) and isinstance(value_b, (int, float, str)):
        if value_a > value_b:
            return value_a
        if value_b > value_a:
            return value_b
        return value_a

    return value_a


def merge_lot_records(record_a: dict, record_b: dict, field_names: list) -> dict:
    """Merge two lot records, choosing a winner for each field.

    For every field in field_names the record with the higher value wins.
    Missing values (None) are ignored, so a field absent in one record is
    filled from the other. When both values are present but incomparable
    (e.g. a name and a roast level mixed up), the first record wins.
    """
    merged = {}

    for field_name in field_names:
        merged[field_name] = _select_field(field_name, record_a, record_b)

    return merged


def merge_lot_records_all(record_a: dict, record_b: dict) -> dict:
    """Merge two lot records over every key present in either record.

    Each key is treated as a field name, so this is a convenience wrapper
    that does not require the caller to know the lot schema.
    """
    all_keys = list(record_a.keys()) + [k for k in record_b if k not in record_a]

    merged = {}

    for field_name in all_keys:
        merged[field_name] = _select_field(field_name, record_a, record_b)

    return merged


if __name__ == "__main__":
    lot_a = {
        "name": "Ethiopia Yirgacheffe",
        "country": "Ethiopia",
        "roast": "Light",
        "roast_level": 3,
        "date": "2024-05-01",
    }

    lot_b = {
        "name": "Colombia Huila",
        "country": "Colombia",
        "roast": "Medium",
        "roast_level": 4,
        "date": None,
    }

    merged = merge_lot_records_all(lot_a, lot_b)

    print("Winner by name:     ", merged["name"])
    print("Winner by country:  ", merged["country"])
    print("Winner by roast:    ", merged["roast"])
    print("Winner by level:    ", merged["roast_level"])
    print("Winner by date:     ", merged["date"])
