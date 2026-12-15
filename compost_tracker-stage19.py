# === Stage 19: Избранное ===
# Project: CompostTracker
from typing import List, Optional


class Favorite:
    def __init__(self, pile_name: str):
        self.pile_name = pile_name
        self.is_favorite = False

    def toggle_favorite(self) -> None:
        self.is_favorite = not self.is_favorite

    def mark_favorite(self) -> None:
        self.is_favorite = True

    def unmark_favorite(self) -> None:
        self.is_favorite = False

    def __str__(self) -> str:
        status = "избранное" if self.is_favorite else "не избранное"
        return f"{self.pile_name} - {status}"


class PileFavorites:
    def __init__(self):
        self._favorites: dict[str, Favorite] = {}

    def add_favorite(self, pile_name: str) -> Favorite:
        favorite = self._favorites.get(pile_name)
        if favorite is None:
            favorite = Favorite(pile_name)
            self._favorites[pile_name] = favorite
        favorite.mark_favorite()
        return favorite

    def remove_favorite(self, pile_name: str) -> bool:
        favorite = self._favorites.pop(pile_name, None)
        return favorite is not None

    def is_favorite(self, pile_name: str) -> bool:
        return pile_name in self._favorites

    def get_favorite(self, pile_name: str) -> Optional[Favorite]:
        return self._favorites.get(pile_name)

    def favorite_piles(self) -> List[Favorite]:
        return list(self._favorites.values())

    def toggle_favorite(self, pile_name: str) -> bool:
        favorite = self._favorites.get(pile_name)
        if favorite is None:
            return False
        favorite.toggle_favorite()
        return favorite.is_favorite

    def __str__(self) -> str:
        if not self._favorites:
            return "Избранных куч нет"
        items = "\n".join(str(f) for f in self.favorite_piles())
        return f"Избранные кучи:\n{items}"
