# === Stage 12: Поиск дубликатов ===
# Project: CoffeeCupping
import re
from typing import Iterable, List, Tuple


def normalize_batch_name(value: str) -> str:
    cleaned = value.strip().lower()
    cleaned = re.sub(r"[\s\-_]+", " ", cleaned)
    return cleaned


def normalize_country(value: str) -> str:
    cleaned = value.strip().lower()
    cleaned = re.sub(r"[\s\-_]+", " ", cleaned)
    return cleaned


def normalize_roast(value: str) -> str:
    cleaned = value.strip().lower()
    cleaned = re.sub(r"[\s\-_]+", " ", cleaned)
    return cleaned


def normalize_date(value) -> str:
    if isinstance(value, (int, float)):
        return str(value)
    if value is None:
        return ""
    text = str(value).strip()
    for separator in ("/", "-", "."):
        if separator in text:
            parts = [piece for piece in text.split(separator) if piece]
            if len(parts) == 3:
                return f"{parts[0]} {parts[1]} {parts[2]}"
            return text
    return text


def normalize_batch(batch: dict) -> Tuple[str, str, str, str]:
    return (
        normalize_batch_name(batch.get("name", "")),
        normalize_country(batch.get("country", "")),
        normalize_roast(batch.get("roast", "")),
        normalize_date(batch.get("date", "")),
    )


def find_duplicate_batches(batches: Iterable[dict]) -> List[Tuple[str, str, str, str]]:
    normalized_index: dict = {}
    duplicates: List[Tuple[str, str, str, str]] = []
    for batch in batches:
        signature = normalize_batch(batch)
        if signature in normalized_index:
            duplicates.append(signature)
        else:
            normalized_index[signature] = batch
    return duplicates


def merge_duplicate_batches(batches: List[dict]) -> List[dict]:
    grouped: dict = {}
    for batch in batches:
        signature = normalize_batch(batch)
        grouped.setdefault(signature, []).append(batch)
    merged: List[dict] = []
    for signature, group in grouped.items():
        if len(group) < 2:
            merged.append(group[0])
            continue
        merged_entry: dict = {}
        for field in ("name", "country", "roast", "date"):
            values = [item.get(field, "") for item in group]
            merged_entry[field] = values[0]
        merged_entry["count"] = len(group)
        merged.append(merged_entry)
    return merged
