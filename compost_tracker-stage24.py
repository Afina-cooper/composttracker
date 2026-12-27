# === Stage 24: Общая сводка ===
# Project: CompostTracker
from collections import Counter

class CompostPileSummary:
    def __init__(self, piles):
        self._piles = list(piles)

    def total_count(self):
        return len(self._piles)

    def volume_distribution(self):
        distribution = Counter()
        for pile in self._piles:
            bucket = self._volume_bucket(pile.volume)
            distribution[bucket] += 1
        return dict(sorted(distribution.items()))

    def most_recent(self, limit=5):
        recent = sorted(
            self._piles,
            key=lambda p: p.last_logged_at,
            reverse=True,
        )[:limit]
        return [
            {
                "name": pile.name,
                "volume": pile.volume,
                "last_logged_at": pile.last_logged_at,
            }
            for pile in recent
        ]

    def _volume_bucket(self, volume):
        if volume < 0.5:
            return "маленькая"
        if volume < 1.0:
            return "средняя"
        if volume < 2.0:
            return "большая"
        return "очень большая"


class CompostPile:
    def __init__(self, name, volume, moisture, logged_at):
        self.name = name
        self.volume = volume
        self.moisture = moisture
        self.logged_at = logged_at

    @property
    def last_logged_at(self):
        return self.logged_at


def build_summary(piles):
    return CompostPileSummary(piles)
