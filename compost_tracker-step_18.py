# === Stage 18: Слияние записей ===
# Project: CompostTracker
"""
Модуль CompostTracker: объединение двух записей «куча»
с выбором победителя для каждого поля.

Работает со словарями, представляющими кучи:
    {
        "name": str,
        "volume": float,
        "moisture": float,
        "date": str,
        "temperature": float,
    }

Функция merge_composts выбирает победителя для каждого поля
по заданному правилу сравнения.
"""

# Правила сравнения для каждого поля кучи.
# Ключ — имя поля, значение — функция, принимающая два значения
# и возвращающая True, если первое должно победить второе.
COMPOST_FIELD_RULES = {
    "name": lambda a, b: a.lower() < b.lower(),
    "volume": lambda a, b: a > b,
    "moisture": lambda a, b: a > b,
    "date": lambda a, b: a > b,
    "temperature": lambda a, b: a > b,
}


def merge_composts(first, second):
    """
    Объединить две кучи, выбрав победителя для каждого поля.

    Параметры:
        first  — словарь-запись первой кучи.
        second — словарь-запись второй кучи.

    Возвращает:
        Словарь объединённой кучи.

    Пример:
        >>> a = {"name": "Куча А", "volume": 10, "moisture": 50,
        ...      "date": "2024-01-01", "temperature": 40}
        >>> b = {"name": "Куча Б", "volume": 20, "moisture": 60,
        ...      "date": "2024-02-01", "temperature": 55}
        >>> merge_composts(a, b)
        {'name': 'Куча Б', 'volume': 20, 'moisture': 60,
         'date': '2024-02-01', 'temperature': 55}
    """
    result = {}
    for field, rule in COMPOST_FIELD_RULES.items():
        value_first = first.get(field)
        value_second = second.get(field)
        if rule(value_first, value_second):
            result[field] = value_first
        else:
            result[field] = value_second
    return result


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
