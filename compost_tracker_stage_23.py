# === Stage 23: Просмотр истории ===
# Project: CompostTracker
import datetime
from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class CompostPile:
    name: str
    volume: float
    humidity: float
    created: datetime.date


@dataclass
class TemperatureReading:
    date: datetime.date
    temperature: float
    notes: str = ""


@dataclass
class Layer:
    material: str
    thickness: float
    added: datetime.date


@dataclass
class CompostEntry:
    pile: CompostPile
    readings: List[TemperatureReading] = field(default_factory=list)
    layers: List[Layer] = field(default_factory=list)


def format_pile_history(entry: CompostPile) -> str:
    lines = []
    lines.append(f"Куча: {entry.name}")
    lines.append(f"Объём: {entry.volume:.1f} л")
    lines.append(f"Влажность: {entry.humidity:.0f}%")
    lines.append(f"Заложена: {entry.created.isoformat()}")
    return "\n".join(lines)


def format_readings_history(entry: CompostPile) -> str:
    if not entry.readings:
        return "Замеров не зафиксировано."
    lines = []
    for reading in entry.readings:
        lines.append(
            f"{reading.date.isoformat()}: {reading.temperature:.1f}°C"
        )
        if reading.notes:
            lines.append(f"    {reading.notes}")
    return "\n".join(lines)


def format_layers_history(entry: CompostPile) -> str:
    if not entry.layers:
        return "Слоёв ещё не добавлено."
    lines = []
    for layer in entry.layers:
        lines.append(
            f"{layer.added.isoformat()}: {layer.material} "
            f"({layer.thickness:.1f} см)"
        )
    return "\n".join(lines)


def format_pile_history_compact(entry: CompostPile) -> str:
    readings = entry.readings
    if readings:
        peak = max(readings, key=lambda r: r.temperature)
        last = readings[-1]
        status = f"пик {peak.temperature:.0f}°C, сейчас {last.temperature:.0f}°C"
    else:
        status = "без замеров"

    lines = []
    lines.append(f"Куча: {entry.name}")
    lines.append(f"Объём: {entry.volume:.0f} л")
    lines.append(f"Влажность: {entry.humidity:.0f}%")
    lines.append(f"Заложена: {entry.created.isoformat()}")
    lines.append(f"Слоёв: {len(entry.layers)}")
    lines.append(f"Замеров: {len(readings)} ({status})")
    return "\n".join(lines)
