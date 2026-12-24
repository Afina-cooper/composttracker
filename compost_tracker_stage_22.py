# === Stage 22: История изменений ===
# Project: CompostTracker
from datetime import datetime


class CompostPileChange:
    def __init__(self, field, old_value, new_value, note=""):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.note = note
        self.timestamp = datetime.now().isoformat()

    def as_dict(self):
        return {
            "timestamp": self.timestamp,
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "note": self.note,
        }

    def __str__(self):
        if self.old_value is None:
            arrow = "set to"
        else:
            arrow = f"{self.old_value} -> {self.new_value}"
        message = f"{self.timestamp}: {self.field} {arrow}"
        if self.note:
            message += f" ({self.note})"
        return message


class CompostPileHistory:
    def __init__(self, changes=None):
        self.changes = changes if changes is not None else []

    def record(self, field, old_value, new_value, note=""):
        self.changes.append(
            CompostPileChange(field, old_value, new_value, note)
        )

    def add(self, change):
        self.changes.append(change)

    def get_changes(self, limit=None):
        if limit is None:
            return list(self.changes)
        return list(self.changes[-limit:])

    def __len__(self):
        return len(self.changes)

    def __str__(self):
        if not self.changes:
            return "no changes recorded yet"
        return "\n".join(str(change) for change in self.changes)


def create_history():
    return CompostPileHistory()


def apply_change(history, change):
    history.add(change)
    return history
