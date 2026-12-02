# === Stage 14: Группировка ===
# Project: CompostTracker
from collections import Counter


def group_by_volume(piles):
    result = Counter()
    for pile in piles:
        result[pile["volume"]] += 1
    return dict(result)


def group_by_volume_sorted(piles):
    result = Counter()
    for pile in piles:
        result[pile["volume"]] += 1
    return dict(sorted(result.items()))


def group_piles_by_volume(piles):
    grouped = {}
    for pile in piles:
        grouped.setdefault(pile["volume"], []).append(pile)
    return grouped


if __name__ == "__main__":
    sample_piles = [
        {"name": "Куча А", "volume": 50},
        {"name": "Куча Б", "volume": 50},
        {"name": "Куча В", "volume": 100},
        {"name": "Куча Г", "volume": 50},
    ]
    print("Количество куч по объёму:", group_by_volume(sample_piles))
    print("Кучи сгруппированы по объёму:", group_piles_by_volume(sample_piles))
