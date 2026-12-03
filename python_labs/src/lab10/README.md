# ЛР10 — Структуры данных: стек, очередь, связный список и бенчмарки

## Содержание

1. [Теория](#теория)
2. [Стек и очередь](#стек-и-очередь)
3. [Односвязный список](#односвязный-список)
4. [Бенчмарки](#бенчмарки)
5. [Выводы](#выводы)

## Теория

### Стек

Стек работает по принципу **LIFO** (Last In, First Out): элемент, добавленный последним, извлекается первым. Здесь стек — обычный `list`, а его вершина — последний элемент списка (`st[-1]`). Добавление и снятие с конца списка не сдвигают остальные элементы.

| Операция | Сложность |
|---|---:|
| Положить на вершину (`push`) | O(1) |
| Снять с вершины (`pop`) | O(1) |
| Посмотреть вершину (`peek`) | O(1) |
| Проверить на пустоту | O(1) |

### Очередь

Очередь работает по принципу **FIFO** (First In, First Out): первым извлекается элемент, который добавили раньше остальных. Очередь построена на `collections.deque`:

- новые элементы ставятся в конец (справа) методом `append`;
- элементы забираются из начала (слева) методом `popleft`;
- обе операции стоят O(1).

Обычный `list` для очереди не подходит: `pop(0)` после удаления первого элемента сдвигает все оставшиеся влево, поэтому стоит O(n).

| Операция | Сложность в `deque` |
|---|---:|
| Поставить в конец | O(1) |
| Забрать из начала | O(1) |
| Посмотреть первый элемент | O(1) |
| Проверить на пустоту | O(1) |

### Односвязный список

Односвязный список — цепочка узлов. В каждом узле лежат значение `value` и ссылка `next` на следующий узел, у последнего узла `next = None`. Весь список задаётся одной ссылкой на первый узел — голову. Узлы лежат в памяти не подряд, поэтому до i-го элемента можно дойти только от головы.

| Операция | Сложность |
|---|---:|
| Вставка в начало | O(1) |
| Вставка в конец | O(n) |
| Вставка по индексу | O(n) |
| Поиск и удаление по значению | O(n) |
| Доступ по индексу | O(n) |
| Разворот на месте | O(n) |

Голова списка может смениться: при вставке в начало, удалении первого узла или развороте. Функция не может переприсвоить переменную снаружи, поэтому возвращает новую голову, а вызов записывается с присваиванием:

```python
head = ll_prepend(head, 10)
head = ll_reverse(head)
```

## Стек и очередь

Файл: [`src/lab10/structures.py`](./structures.py)

<details>
<summary>Код src/lab10/structures.py</summary>

```python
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
```

</details>

### Стек

Функции:

- `stack_push(st, item)` — кладёт элемент на вершину;
- `stack_pop(st)` — снимает и возвращает верхний элемент; если стек пуст, выбрасывает `IndexError` с текстом «стек пуст»;
- `stack_peek(st)` — возвращает верхний элемент, не снимая его; для пустого стека возвращает `None`;
- `stack_is_empty(st)` — возвращает `True`, если стек пуст.
  

<img width="1263" height="123" alt="stack" src="https://github.com/user-attachments/assets/ccc78363-50b9-4428-b0f9-efe5c46235b2" />


### Очередь

Функции:

- `queue_enqueue(q, item)` — ставит элемент в конец очереди;
- `queue_dequeue(q)` — забирает и возвращает первый элемент; если очередь пуста, выбрасывает `IndexError` с текстом «очередь пуста»;
- `queue_peek(q)` — возвращает первый элемент, не забирая его; для пустой очереди возвращает `None`;
- `queue_is_empty(q)` — возвращает `True`, если очередь пуста.


<img width="831" height="95" alt="queue" src="https://github.com/user-attachments/assets/cb502765-6728-4034-b571-8f307e358596" />



### Проверка скобок


<img width="1247" height="132" alt="is_balanced" src="https://github.com/user-attachments/assets/461c50e4-6035-4a15-b60f-e58bc44621a6" />


`is_balanced(s)` проходит по строке один раз. Открывающая скобка кладётся на стек. На закрывающей скобке снимается вершина стека и сравнивается с её парой. Остальные символы пропускаются. Функция возвращает `False` в трёх случаях: закрывающая скобка пришла при пустом стеке, на вершине оказалась не её пара, строка закончилась, а в стеке остались открывающие скобки.

### (★) Обратная польская запись


<img width="1245" height="93" alt="rpn" src="https://github.com/user-attachments/assets/cb626651-08b7-4079-a24f-aab7faee59b5" />



`rpn(expr)` считает выражение, в котором знак операции стоит после чисел: `"3 4 + 2 *"` означает `(3 + 4) * 2`. Число кладётся на стек. Операция снимает два числа (первым — правый операнд), вычисляет результат и кладёт его обратно. В конце в стеке должно остаться ровно одно число; если чисел не хватает для операции, токен не распознан или в конце осталось больше одного числа, выбрасывается `ValueError`.

## Односвязный список

Файл: [`src/lab10/linked_list.py`](./linked_list.py)

<details>
<summary>Код src/lab10/linked_list.py</summary>

```python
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
```

</details>

### Примеры использования


<img width="467" height="208" alt="linked_list" src="https://github.com/user-attachments/assets/fc606bf9-259f-4c5e-a06d-c71b3e77dc82" />


На скриншоте видно `ll_repr` до и после `ll_reverse`.

Функции:

- `ll_from_list(values)` — собирает связный список из обычного `list`; для пустого списка возвращает `None`;
- `ll_to_list(head)` — переводит связный список обратно в `list`;
- `ll_length(head)` — считает узлы проходом от головы;
- `ll_prepend(head, value)` — добавляет узел в начало за O(1) и возвращает новую голову;
- `ll_append(head, value)` — доходит до последнего узла и добавляет новый после него, O(n);
- `ll_insert(head, idx, value)` — вставляет значение на позицию `idx`;
- `ll_remove(head, value)` — удаляет первое вхождение значения;
- `ll_reverse(head)` — разворачивает список на месте ссылками `prev / cur / nxt`, O(n) по времени и O(1) по памяти;
- `ll_repr(head)` — возвращает строку вида `[1] -> [2] -> [3] -> None`, для пустого списка — `None`.

`ll_insert` принимает индексы от `0` до длины списка включительно (`idx` равный длине — вставка в конец), иначе выбрасывает `IndexError`. Если значения нет в списке, `ll_remove` выбрасывает `ValueError`, как `list.remove`.

### (★) Дополнительно

- `ll_middle(head)` — находит средний узел за один проход двумя указателями: медленный шагает на один узел, быстрый на два;
- `ll_has_cycle(head)` — проверяет наличие цикла алгоритмом Флойда, без множества посещённых узлов;
- `DoublyNode`, `dll_from_list`, `dll_append`, `dll_repr` — двусвязный список, у узла есть ещё ссылка `prev` на предыдущий узел. Вывод: `None <- [A] <-> [B] <-> [C] -> None`.

## Бенчмарки

Файл: [`src/lab10/bench.py`](./bench.py)

<details>
<summary>Код src/lab10/bench.py</summary>

```python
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
```

</details>

С помощью `timeit` при `n = 10_000` и `n = 100_000` сравниваются:

1. `list.pop(0)` и `deque.popleft()` — снятие всех n элементов из начала;
2. `list.insert(0, x)` и `ll_prepend(head, x)` — n вставок в начало.

Таблица печатается в консоль и сохраняется в [`data/lab10/bench.csv`](../../data/lab10/bench.csv) функцией `write_csv` из ЛР4.


<img width="589" height="491" alt="bench" src="https://github.com/user-attachments/assets/fa94bf3f-a779-4a76-837c-bd7bd1f01554" />


## Выводы

### Почему `pop(0)` медленный

`list` хранит элементы подряд в одном массиве. Когда удаляется элемент с индексом `0`, все оставшиеся элементы сдвигаются на одну позицию влево. Поэтому один `pop(0)` стоит O(n), а опустошение всей очереди — O(n²): при росте `n` в 10 раз время растёт примерно в сто раз. `deque` хранит элементы блоками, и `popleft()` только сдвигает указатель начала, ничего не перемещая, поэтому каждая операция стоит O(1).

### Почему `ll_prepend` не медленнее с ростом `n`

Вставка в начало односвязного списка создаёт один новый узел, ссылка `next` которого указывает на прежнюю голову. Остальные узлы не затрагиваются, поэтому операция стоит O(1) при любом размере списка. `list.insert(0, x)`, наоборот, сдвигает вправо все уже лежащие элементы и стоит O(n), поэтому при многократной вставке в начало обычный список проигрывает тем сильнее, чем больше `n`.
