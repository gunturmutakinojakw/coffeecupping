# === Stage 1: Каркас модуля ===
# Project: CoffeeCupping
from dataclasses import dataclass
from datetime import date


@dataclass
class Lot:
    name: str
    country: str
    roast: str
    roast_date: date


def make_demo_lots() -> list:
    return [
        Lot("Ethiopia Yirgacheffe", "Ethiopia", "City", date(2024, 1, 15)),
        Lot("Colombia Huila", "Colombia", "Full City", date(2024, 2, 3)),
        Lot("Guatemala Antigua", "Guatemala", "Medium", date(2024, 3, 21)),
    ]


def main() -> None:
    lots = make_demo_lots()
    print("Coffee Cupping - Lot Framework")
    print("-" * 30)
    for lot in lots:
        print(f"{lot.name} | {lot.country} | {lot.roast} | {lot.roast_date}")
