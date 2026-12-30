# === Stage 25: Недельный отчёт ===
# Project: CompostTracker
from datetime import datetime


def _format_date(value):
    if isinstance(value, str):
        return value[:10]
    return value.strftime("%Y-%m-%d")


def _latest_temperature(readings):
    if not readings:
        return None
    return max(readings, key=lambda r: r["timestamp"])["temperature"]


def build_weekly_report(piles, readings, days_ago=7):
    """Собрать недельный отчёт по кучам и замерам в виде таблицы."""
    cutoff = datetime.now() - __import__("datetime").timedelta(days=days_ago)
    lines = ["=== Недельный отчёт по компостным кучам ===", ""]

    for pile in piles:
        name = pile.get("name", "безымянная куча")
        volume = pile.get("volume", 0)
        moisture = pile.get("moisture", 0)
        start = _format_date(pile.get("laid_date"))

        pile_readings = [
            r for r in readings
            if r.get("pile") == name and r["timestamp"] >= cutoff
        ]

        max_temp = _latest_temperature(pile_readings)
        avg_temp = (
            round(sum(r["temperature"] for r in pile_readings) / len(pile_readings), 1)
            if pile_readings else 0.0
        )
        new_readings = len(pile_readings)
        last_temp = pile_readings[-1]["temperature"] if pile_readings else 0.0

        lines.append(f"Куча: {name}")
        lines.append(f"  Название    : {name}")
        lines.append(f"  Объём       : {volume}")
        lines.append(f"  Влажность   : {moisture}%")
        lines.append(f"  Дата закладки: {start}")
        lines.append(f"  Замеров за неделю: {new_readings}")
        lines.append(f"  Макс. темп. : {max_temp}°C")
        lines.append(f"  Ср. темп.   : {avg_temp}°C")
        lines.append(f"  Последняя темп.: {last_temp}°C")
        lines.append("")

    return "\n".join(lines).rstrip()
