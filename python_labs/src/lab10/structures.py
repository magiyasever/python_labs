"""Стек и очередь как наборы функций + проверка скобок через стек.

Стек   — обычный list, вершина = последний элемент (st[-1]). Создание: st = []
Очередь — collections.deque, голова = левый край (q[0]). Создание: q = deque()

Функции специально меняют переданную структуру (push / enqueue / pop / dequeue):
в этом их смысл. Как list.sort(), изменяющие функции возвращают None.
"""

from collections import deque
from typing import Any


# ---------------------------------------------------------------- стек (LIFO)

def stack_push(st: list, item: Any) -> None:
    """Кладёт item на вершину стека st. Меняет st, возвращает None. O(1)."""
    st.append(item)


def stack_pop(st: list) -> Any:
    """Снимает верхний элемент стека и возвращает его. O(1).

    Пустой стек -> IndexError("stack_pop: стек пуст").
    """
    if not st:
        raise IndexError("stack_pop: стек пуст")
    return st.pop()          # pop() без аргумента — с конца, O(1)


def stack_peek(st: list) -> Any | None:
    """Возвращает верхний элемент, не снимая его. O(1).

    Пустой стек -> None. Если в стеке может лежать сам None, отличить
    «пусто» от «наверху None» по ответу нельзя — проверяйте stack_is_empty.
    """
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """True, если в стеке нет элементов. O(1)."""
    return not st


# ------------------------------------------------------------- очередь (FIFO)

def queue_enqueue(q: deque, item: Any) -> None:
    """Ставит item в конец очереди (правый край). Меняет q. O(1)."""
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Забирает первый элемент очереди (левый край) и возвращает его. O(1).

    Пустая очередь -> IndexError("queue_dequeue: очередь пуста").
    """
    if not q:
        raise IndexError("queue_dequeue: очередь пуста")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Возвращает первый элемент, не забирая его. Пустая очередь -> None. O(1)."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """True, если очередь пуста. O(1)."""
    return not q


# ------------------------------------------------------------ задача на стек

PAIRS = {")": "(", "]": "[", "}": "{"}   # закрывающая -> её открывающая
OPENING = set(PAIRS.values())            # {"(", "[", "{"}


def is_balanced(s: str) -> bool:
    """Правильная ли скобочная последовательность из (), [], {}.

    Остальные символы игнорируются. Один проход со стеком — O(n).
    False в трёх случаях:
      1) пришла закрывающая, а стек пуст;
      2) на вершине не её пара;
      3) строка кончилась, а в стеке остались открывающие.
    """
    st: list[str] = []
    for ch in s:
        if ch in OPENING:
            stack_push(st, ch)
        elif ch in PAIRS:
            if stack_is_empty(st):               
                return False
            if stack_pop(st) != PAIRS[ch]:  
                return False
        # любой другой символ — пропускаем
    return stack_is_empty(st)                     


# ------------------------------------------------ (★) обратная польская запись

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def rpn(expr: str) -> float:
    """Вычисляет выражение в обратной польской записи: "3 4 + 2 *" -> 14.0.

    Токены разделены пробелами. Число — на стек; операция — снять два числа
    (первым снимается ПРАВЫЙ операнд), посчитать, положить результат.
    В конце в стеке должно остаться ровно одно число.
    Ошибки выражения -> ValueError с понятным текстом.
    Деление на ноль -> ZeroDivisionError (как у обычного /).
    """
    st: list[float] = []
    for token in expr.split():
        if token in OPERATIONS:
            if len(st) < 2:
                raise ValueError(f"rpn: для '{token}' не хватает операндов")
            right = stack_pop(st)
            left = stack_pop(st)
            stack_push(st, OPERATIONS[token](left, right))
        else:
            try:
                stack_push(st, float(token))
            except ValueError:
                raise ValueError(f"rpn: непонятный токен '{token}'") from None
    if len(st) != 1:
        raise ValueError(f"rpn: в конце в стеке {len(st)} чисел, а должно быть 1")
    return stack_pop(st)


if __name__ == "__main__":
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print("стек:", st, "| peek:", stack_peek(st))
    print("pop:", stack_pop(st), stack_pop(st), stack_pop(st))
    print("пустой?", stack_is_empty(st), "| peek пустого:", stack_peek(st))
    try:
        stack_pop(st)
    except IndexError as e:
        print("IndexError:", e)

    q = deque()
    for name in ["Аня", "Боря", "Вика"]:
        queue_enqueue(q, name)
    print("очередь:", list(q), "| peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q), queue_dequeue(q), queue_dequeue(q))
    try:
        queue_dequeue(q)
    except IndexError as e:
        print("IndexError:", e)

    for s in ["([]{})", "([)]", "((", "))", "", "print(a[0])"]:
        print(f"is_balanced({s!r}) -> {is_balanced(s)}")

    for e in ["3 4 + 2 *", "10 2 -", "2 3 4 * +"]:
        print(f"rpn({e!r}) -> {rpn(e)}")