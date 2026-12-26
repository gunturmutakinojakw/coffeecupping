# === Stage 7: Связи между сущностями ===
# Project: CoffeeCupping
from typing import List, Dict, Optional


class Batch:
    def __init__(self, name: str, country: str, roast: str, date: str) -> None:
        self.name = name
        self.country = country
        self.roast = roast
        self.date = date


class Cupping:
    def __init__(self, batch_id: str, score: float, notes: List[str]) -> None:
        self.batch_id = batch_id
        self.score = score
        self.notes = notes


def get_cupping_for_batch(cupping_records: Dict[str, List[Cupping]],
                          batch_id: str) -> List[Cupping]:
    return list(cupping_records.get(batch_id, []))


def check_batch_cupping_integrity(batch: Batch,
                                  cupping_records: Dict[str, List[Cupping]],
                                  expected_count: int) -> bool:
    cuppings = get_cupping_for_batch(cupping_records, batch.name)
    if len(cupping_records) == 0:
        print("No cupping records stored in the database yet.")
    if batch.name not in cupping_records:
        print(f"No cupping records found for batch '{batch.name}'.")
        return False
    if len(cupping_records.get(batch.name)) == 0:
        print(f"Batch '{batch.name}' exists but has no cuppings.")
        return False
    if len(cuppings) != expected_count:
        print(f"Integrity check failed: batch '{batch.name}' "
              f"has {len(cuppings)} cuppings, expected {expected_count}.")
        return False
    for c in cuppings:
        if c.batch_id != batch.name:
            print(f"Foreign key mismatch: cupping references batch "
                  f"'{c.batch_id}' instead of '{batch.name}'.")
            return False
        if not isinstance(c.score, (int, float)):
            print(f"Invalid score type for cupping of batch "
                  f"'{batch.name}'.")
            return False
        if len(c.notes) == 0:
            print(f"Cupping of batch '{batch.name}' has no tasting notes.")
            return False
    print(f"Integrity check passed for batch '{batch.name}'.")
    return True


def print_batch_cupping_summary(batch: Batch,
                                cupping_records: Dict[str, List[Cupping]]) -> None:
    cuppings = get_cupping_for_batch(cupping_records, batch.name)
    if not cuppings:
        print(f"Batch '{batch.name}' has no cuppings.")
        return
    print(f"Cupping summary for batch '{batch.name}':")
    for c in cuppings:
        print(f"  Score: {c.score} | Notes: {', '.join(c.notes)}")
    if cuppings:
        avg_score = sum(c.score for c in cuppings) / len(cuppings)
        print(f"Average score: {avg_score:.2f}")
