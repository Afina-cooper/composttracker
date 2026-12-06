# === Stage 15: Постраничный вывод ===
# Project: CompostTracker
page = 1
page_size = 20


def paginify(items, page=1, page_size=20):
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = 1
    total = len(items)
    last = (total + page_size - 1) // page_size
    if page > last:
        page = last
    start = (page - 1) * page_size
    return items[start:start + page_size], total, last


def page_range(total, page_size=20):
    if page_size < 1:
        page_size = 1
    return (total + page_size - 1) // page_size


def render_table(rows, page, page_size, total, last):
    header = f"{'#':>3} | {'Название':<20} | {'Объём':>6} | {'Влажность':>8} | {'Заложена':>12}"
    sep = "-" * len(header)
    body = []
    for i, row in enumerate(rows, start=1):
        body.append(f"{i:>3} | {row['название']:<20} | {row['объём']:>6} | {row['влажность']:>8} | {row['дата']:>12}")
    current = max(1, min(page, last))
    lines = [header, sep]
    lines.extend(body[current - 1:current * page_size])
    lines.append(sep)
    lines.append(f"Страница {current} из {last} ({total} записей, по {page_size} в каждой)")
    return "\n".join(lines)


def render_summary(total, last, page, page_size):
    current = max(1, min(page, last))
    return (f"Всего куч: {total} | Страниц: {last} | "
            f"Текущая: {current}/{last} | Размер страницы: {page_size}")
