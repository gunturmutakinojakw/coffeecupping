# === Stage 15: Избранное ===
# Project: CoffeeCupping
from typing import Dict, List, Set

Batch = dict


class Favorite:
    __slots__ = ("batch_id",)

    def __init__(self, batch_id: str) -> None:
        self.batch_id = batch_id

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Favorite) and other.batch_id == self.batch_id

    def __hash__(self) -> int:
        return hash(("favorite", self.batch_id))

    def __repr__(self) -> str:
        return f"Favorite(batch_id={self.batch_id!r})"


class FavoriteStore:
    def __init__(self) -> None:
        self._favorites: Set[Favorite] = set()
        self._ids: Dict[str, str] = {}

    def add_favorite(self, batch_id: str) -> None:
        if not batch_id:
            return
        self._ids.setdefault(batch_id, batch_id)
        self._favorites.add(Favorite(batch_id))

    def remove_favorite(self, batch_id: str) -> bool:
        if not batch_id:
            return False
        if Favorite(batch_id) in self._favorites:
            self._favorites.discard(Favorite(batch_id))
            return True
        return False

    def is_favorite(self, batch_id: str) -> bool:
        return Favorite(batch_id) in self._favorites

    def toggle_favorite(self, batch_id: str) -> bool:
        if Favorite(batch_id) in self._favorites:
            self.remove_favorite(batch_id)
        else:
            self.add_favorite(batch_id)
        return self.is_favorite(batch_id)

    def favorites(self) -> List[str]:
        return sorted(self._ids[f.batch_id] for f in self._favorites)

    def clear(self) -> None:
        self._favorites.clear()
        self._ids.clear()
