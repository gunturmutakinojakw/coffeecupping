# === Stage 3: Хранилище в памяти ===
# Project: CoffeeCupping
from typing import Dict, List, Optional


class CoffeeBatch:
    def __init__(self, batch_id: str, name: str, country: str,
                 roast: str, roast_date: str):
        self.batch_id = batch_id
        self.name = name
        self.country = country
        self.roast = roast
        self.roast_date = roast_date

    def to_dict(self) -> Dict:
        return {
            "batch_id": self.batch_id,
            "name": self.name,
            "country": self.country,
            "roast": self.roast,
            "roast_date": self.roast_date,
        }


class BatchStore:
    def __init__(self):
        self._batches: Dict[str, CoffeeBatch] = {}

    def add(self, batch: CoffeeBatch) -> bool:
        if not batch.batch_id:
            return False
        self._batches[batch.batch_id] = batch
        return True

    def get(self, batch_id: str) -> Optional[CoffeeBatch]:
        return self._batches.get(batch_id)

    def list_all(self) -> List[CoffeeBatch]:
        return list(self._batches.values())

    def remove(self, batch_id: str) -> bool:
        return self._batches.pop(batch_id, None) is not None

    def __len__(self) -> int:
        return len(self._batches)
