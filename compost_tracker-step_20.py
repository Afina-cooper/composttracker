# === Stage 20: Статусы записей ===
# Project: CompostTracker
"""Статусы жизненного цикла кучи и допустимые переходы между ними."""


class CompostStatus:
    """Статусы, которые может иметь куча на протяжении её жизни."""

    RAW = "raw"
    ACTIVE = "active"
    MATURING = "maturing"
    READY = "ready"
    DECOMPOSED = "decomposed"


TRANSITIONS = {
    CompostStatus.RAW: {CompostStatus.ACTIVE},
    CompostStatus.ACTIVE: {CompostStatus.MATURE, CompostStatus.ACTIVE},
    CompostStatus.MATURE: {CompostStatus.READY, CompostStatus.ACTIVE},
    CompostStatus.READY: {CompostStatus.READY},
    CompostStatus.DECOMPOSED: set(),
}
