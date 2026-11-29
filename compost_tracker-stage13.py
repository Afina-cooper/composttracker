# === Stage 13: Теги ===
# Project: CompostTracker
from datetime import date


class Tag:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __str__(self):
        return self.name


class PileTags:
    def __init__(self, pile):
        self._pile = pile
        self._tags = set()

    def add(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом класса Tag")
        self._tags.add(tag)

    def remove(self, tag):
        self._tags.discard(tag)

    def has(self, tag):
        return tag in self._tags

    def search(self, tag):
        return [pile for pile in self._pile._piles if tag in pile.tags._tags]

    def names(self):
        return sorted(self._tags, key=lambda t: t.name)


class Pile:
    def __init__(self, name, volume, moisture, date):
        self.name = name
        self.volume = volume
        self.moisture = moisture
        self.date = date
        self.tags = PileTags(self)

    def __repr__(self):
        return "Pile(name={}, volume={}, moisture={}, date={})".format(
            self.name, self.volume, self.moisture, self.date)


class Tracker:
    def __init__(self):
        self._piles = []

    def add_pile(self, pile):
        self._piles.append(pile)

    def get_piles(self):
        return self._piles

    def search_by_tag(self, tag):
        return [p for p in self._piles if tag in p.tags._tags]


if __name__ == "__main__":
    tracker = Tracker()
    t1 = Tag("навоз")
    t2 = Tag("хвойные")
    t3 = Tag("навоз")

    pile1 = Pile("Куча огорода", 200, 55, date(2024, 1, 10))
    pile1.tags.add(t1)
    pile1.tags.add(t2)

    pile2 = Pile("Куча сада", 150, 60, date(2024, 2, 5))
    pile2.tags.add(t3)

    tracker.add_pile(pile1)
    tracker.add_pile(pile2)

    print("Теги кучи 1:", pile1.tags.names())
    print("Добавить 'навоз':", pile1.tags.has(t1))
    print("Удалить 'хвойные':", not pile1.tags.has(t2))
    print("Имя тега:", str(t1))
    print("Поиск по тегу 'навоз':")
    for p in tracker.search_by_tag(t1):
        print(" ", p.name)
