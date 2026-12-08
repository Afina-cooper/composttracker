# === Stage 16: Быстрые фильтры ===
# Project: CompostTracker
from datetime import datetime, timedelta


def _now():
    return datetime.now()


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    return value


def is_today(record, reference=None):
    record = _parse_date(record.get("дата закладки"))
    reference = reference or _now()
    return record.date() == reference.date()


def is_this_week(record, reference=None):
    record = _parse_date(record.get("дата закладки"))
    reference = reference or _now()
    return 0 <= (reference.date() - record.date()).days <= 6


def is_overdue(record, reference=None):
    record = _parse_date(record.get("дата закладки"))
    reference = reference or _now()
    return (reference.date() - record.date()).days > 7


def filter_by_date(records, filter_name, reference=None):
    if filter_name == "сегодня":
        return [r for r in records if is_today(r, reference)]
    if filter_name == "на этой неделе":
        return [r for r in records if is_this_week(r, reference)]
    if filter_name == "просроченные":
        return [r for r in records if is_overdue(r, reference)]
    return list(records)
