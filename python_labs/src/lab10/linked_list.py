"""Односвязный список на узлах Node + функции ll_*.

Список задаётся ссылкой на голову: Node или None (пустой список).
Функции, которые могут сменить голову, ВОЗВРАЩАЮТ новую голову,
поэтому вызывать их нужно так: head = ll_prepend(head, x).
"""

from typing import Any, Iterable


class Node:
    """Узел односвязного списка: значение + ссылка на следующий узел.

    Атрибуты:
        value: значение элемента (любого типа).
        next: следующий узел или None, если узел последний.

    Других методов нет: узел — запись из двух полей, всё поведение в функциях ll_*.
    """

    def __init__(self, value: Any, next: "Node | None" = None) -> None:
        """Создаёт узел со значением value и ссылкой next (по умолчанию None)."""
        self.value = value
        self.next = next


# ---------------------------------------------------------------- создание

def ll_from_list(values: Iterable[Any]) -> Node | None:
    """Собирает связный список из обычной последовательности. [] -> None. O(n).

    Идём по values С КОНЦА и каждый раз добавляем в начало — так каждый шаг O(1).
    """
    head = None
    for v in reversed(list(values)):
        head = Node(v, head)
    return head


def ll_to_list(head: Node | None) -> list[Any]:
    """Значения от головы к хвосту в виде list. O(n)."""
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    """Количество узлов — проходом от головы. O(n)."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


# ---------------------------------------------------------------- вставка

def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавляет value в начало. Возвращает НОВУЮ голову. O(1)."""
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавляет value в конец. Возвращает голову. O(n) — идём до хвоста.

    Для пустого списка новый узел и есть голова.
    """
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:      # останавливаемся НА последнем узле
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставляет value так, чтобы он оказался на позиции idx. O(n).

    Допустимо 0 <= idx <= длина (idx == длина — вставка в конец).
    Иначе IndexError. Возвращает голову (при idx == 0 — новую).
    """
    if idx < 0:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")
    if idx == 0:
        return ll_prepend(head, value)

    # Ищем узел, стоящий ПЕРЕД местом вставки (позиция idx - 1).
    prev = head
    for _ in range(idx - 1):
        if prev is None:
            break
        prev = prev.next
    if prev is None:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")

    prev.next = Node(value, prev.next)   # новый узел встаёт между prev и prev.next
    return head


# ---------------------------------------------------------------- удаление

def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удаляет ПЕРВОЕ вхождение value. Возвращает голову (может смениться). O(n).

    Значения нет -> ValueError, как у list.remove.
    """
    if head is None:
        raise ValueError(f"ll_remove: {value!r} нет в списке")
    if head.value == value:              # удаляем голову -> головой станет второй
        return head.next

    prev = head
    while prev.next is not None:
        if prev.next.value == value:
            prev.next = prev.next.next   # «перешагнули» удаляемый узел
            return head
        prev = prev.next
    raise ValueError(f"ll_remove: {value!r} нет в списке")


# ---------------------------------------------------------------- разворот

def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает список на месте тремя ссылками prev / cur / nxt. O(n), O(1) памяти.

    Новые узлы не создаются — у каждого узла переворачивается стрелка next.
    Возвращает новую голову (бывший хвост).
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next       # 1. запомнили, куда идти дальше
        cur.next = prev      # 2. развернули стрелку назад
        prev = cur           # 3. сдвинули prev
        cur = nxt            # 4. сдвинули cur
    return prev


# ---------------------------------------------------------------- печать

def ll_repr(head: Node | None) -> str:
    """Строка вида '[1] -> [2] -> [3] -> None'; пустой список -> 'None'."""
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


# ---------------------------------------------------------------- (★)

def ll_middle(head: Node | None) -> Node | None:
    """Средний узел за один проход: slow шагает на 1, fast на 2.

    Когда fast дошёл до конца, slow — в середине. При чётной длине —
    второй из двух средних. Пустой список -> None.
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def ll_has_cycle(head: Node | None) -> bool:
    """Есть ли цикл (алгоритм Флойда «черепаха и заяц»). O(n), O(1) памяти.

    Если цикла нет, fast упрётся в None. Если есть — fast догонит slow по кругу.
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


class DoublyNode:
    """Узел двусвязного списка: значение + ссылки назад и вперёд.

    Атрибуты:
        value: значение элемента (любого типа).
        prev: предыдущий узел или None, если узел первый.
        next: следующий узел или None, если узел последний.
    """

    def __init__(
        self,
        value: Any,
        prev: "DoublyNode | None" = None,
        next: "DoublyNode | None" = None,
    ) -> None:
        """Создаёт узел со значением value и ссылками prev и next (по умолчанию None)."""
        self.value = value
        self.prev = prev
        self.next = next


def dll_append(head: DoublyNode | None, value: Any) -> DoublyNode:
    """Добавляет value в конец двусвязного списка. Возвращает голову. O(n)."""
    new_node = DoublyNode(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node          # две связи: вперёд...
    new_node.prev = cur          # ...и назад
    return head


def dll_from_list(values: Iterable[Any]) -> DoublyNode | None:
    """Собирает двусвязный список из последовательности. O(n)."""
    head = tail = None
    for v in values:
        node = DoublyNode(v, prev=tail)
        if tail is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def dll_repr(head: DoublyNode | None) -> str:
    """'None <- [A] <-> [B] <-> [C] -> None'; пустой -> 'None'."""
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return "None <- " + " <-> ".join(parts) + " -> None"


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("from_list:     ", ll_repr(head))
    head = ll_prepend(head, 0)
    print("prepend 0:     ", ll_repr(head))
    head = ll_append(head, 4)
    print("append 4:      ", ll_repr(head))
    head = ll_insert(head, 2, 99)
    print("insert(2, 99): ", ll_repr(head))
    head = ll_remove(head, 99)
    print("remove 99:     ", ll_repr(head))
    print("length:        ", ll_length(head), "| to_list:", ll_to_list(head))
    print("до reverse:    ", ll_repr(head))
    head = ll_reverse(head)
    print("после reverse: ", ll_repr(head))
    print("пустой:        ", ll_repr(ll_from_list([])))
    try:
        ll_insert(head, 100, "x")
    except IndexError as e:
        print("IndexError:", e)

    print("middle:", ll_middle(ll_from_list([1, 2, 3, 4, 5])).value)
    loop = ll_from_list([1, 2, 3])
    loop.next.next.next = loop          # хвост -> голова: цикл
    print("has_cycle:", ll_has_cycle(ll_from_list([1, 2, 3])), ll_has_cycle(loop))
    print("dll:", dll_repr(dll_append(dll_from_list(["A", "B"]), "C")))