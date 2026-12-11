# === Stage 17: Поиск дубликатов ===
# Project: CompostTracker
from datetime import date


def normalize_volume(volume: float) -> float:
    if volume <= 0:
        return 0.0
    return round(volume, 3)


def normalize_moisture(volumetric_water_content: float) -> float:
    if volumetric_water_content is None:
        return 0.0
    value = float(volumetric_water_content)
    if value < 0:
        return 0.0
    if value > 1:
        return 1.0
    return round(value, 3)


def normalize_name(name: str) -> str:
    if not name:
        return ""
    normalized = name.strip().lower()
    return normalized.replace(" ", "").replace("-", "").replace("_", "")


def normalize_date(lay_date: date) -> date:
    if lay_date is None:
        return date(1, 1, 1)
    return lay_date


def build_signature(pile) -> tuple:
    return (
        normalize_name(getattr(pile, "name", "")),
        normalize_volume(getattr(pile, "volume", 0)),
        normalize_moisture(getattr(pile, "moisture", 0)),
        normalize_date(getattr(pile, "lay_date", None)),
    )


def find_duplicate_piles(piles) -> list:
    signatures = {}
    for pile in piles:
        signature = build_signature(pile)
        if signature in signatures:
            signatures[signature].append(pile)
        else:
            signatures[signature] = [pile]
    duplicates = []
    for signature, group in signatures.items():
        if len(group) > 1:
            duplicates.extend(group[1:])
    return duplicates
