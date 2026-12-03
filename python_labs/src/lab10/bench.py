"""Бенчмарки ЛР10 на timeit.

1) очередь: n раз list.pop(0)      против n раз deque.popleft()
2) начало:  n раз list.insert(0, x) против n раз head = ll_prepend(head, x)

Запуск из корня репозитория:  python -m src.lab10.bench
Результат — таблица в консоль и data/lab10/bench.csv.
"""


import sys
import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_length, ll_prepend

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SIZES = (10_000, 100_000)
OUT = Path("data/lab10/bench.csv")


def bench_queue(n: int) -> tuple[float, float]:
    """Время (сек) опустошения очереди из n элементов: list.pop(0) и deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    assert not lst and not dq
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Время (сек) n вставок в начало: list.insert(0, x) и ll_prepend."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    head = None

    def prepend_once():
        nonlocal head
        head = ll_prepend(head, 1)

    t_ll = timeit.timeit(prepend_once, number=n)
    assert len(lst) == n and ll_length(head) == n
    return t_list, t_ll


def main() -> None:
    rows = []
    for n in SIZES:
        t_list, t_dq = bench_queue(n)
        rows.append(("queue: pop(0) vs popleft", n, t_list, t_dq))
        t_list, t_ll = bench_prepend(n)
        rows.append(("prepend: insert(0) vs ll_prepend", n, t_list, t_ll))

    header = ("operation", "n", "list_ms", "deque_or_ll_ms", "ratio")
    table = [
        (op, n, round(a * 1000, 2), round(b * 1000, 2), round(a / b, 1))
        for op, n, a, b in rows
    ]

    print(f"{'операция':<34}{'n':>8}{'list, мс':>12}{'deque/ll, мс':>15}{'раз':>8}")
    for op, n, a, b, r in table:
        print(f"{op:<34}{n:>8}{a:>12.2f}{b:>15.2f}{r:>8.1f}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    write_csv(table, OUT, header=header)
    print(f"\nсохранено: {OUT}")


if __name__ == "__main__":
    main()