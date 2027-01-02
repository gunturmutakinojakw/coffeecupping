# === Stage 22: Итоговый балл ===
# Project: CoffeeCupping
from typing import Dict


def calculate_cup_score(scores: Dict[str, float]) -> float:
    """Return the weighted cupping score from individual criterion scores."""
    weights = {
        "Fragrance": 0.10,
        "Aroma": 0.10,
        "Uniformity": 0.05,
        "Cleanliness": 0.10,
        "Sweetness": 0.10,
        "Balance": 0.10,
        "Aftertaste": 0.10,
        "Acidity": 0.10,
        "Body": 0.10,
        "Uniformity of Cup": 0.05,
        "Origin Character": 0.10,
    }
    total = 0.0
    for criterion, score in scores.items():
        if criterion in weights:
            total += score * weights[criterion]
    return round(total, 2)
