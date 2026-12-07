---
slug: project-order-counter
title: "Project: the order counter"
topic: recursion-basics
kind: build
summary: "Build the café's order counter: a queue for waiting orders, a dict to find any order, a stack for undo, and a recursive menu lookup, all tested."
goal: "Combine a queue, a dict, a stack and recursion in one tested program, and count steps to show dict lookups stay flat while list search grows."
requires: [queues, hash-tables, stacks, recursion-and-loops]
aliases: []
tags: [project, queues, dict, stacks, recursion]
related: [project-kitchen-queue, queues, hash-tables]
---
## What you'll build

> **Key idea:** each part of the counter needs a different **structure**, chosen by what it does most.

The café's till needs an order counter. Customers place orders, the barista serves them oldest
first, staff look up any order by its number, and a mistake can be undone. Every one of these jobs
matches a structure from Track 1:

| Job | Structure | Why |
|---|---|---|
| serve orders oldest first | a queue: `deque` (lesson 5.2) | O(1) at both ends |
| find an order by number | a `dict` (lesson 6.1) | O(1) lookups on average |
| undo the last action | a stack: `list` (lesson 5.1) | the newest action comes off first |
| price an item on the nested menu | recursion (lesson 7.1) | the menu nests a few levels deep |

You'll write four files: `menu.py`, `counter.py`, `test_counter.py` and `steps.py`. The last one
counts comparisons to show that the dict really does stay flat while a list search grows. You need
Python 3.14 or later; nothing else to install.

## Steps

**Step 1. The menu.** In `menu.py`, define the `Menu` type and a nested `MENU` with drinks (coffee
and tea) and food (with a cakes section), in cents. Write `price_of(menu, name)`, which returns an
item's price or `None`. This is lesson 7.1's Try it; recursion is fine here because a menu is only a
few levels deep (lesson 7.3).

**Step 2. Orders.** In `counter.py`, write a frozen dataclass `Order` with a `number`, the `items` as
a tuple, and the `total` in cents. Frozen means an order can't change once placed.

**Step 3. The counter.** Write `OrderCounter` with three attributes: `waiting`, a `deque` of orders;
`orders`, a dict from number to order; and `history`, a list of `(action, order)` pairs. Then write
`place(number, items)`. It prices every item, raises `ValueError` for an item that isn't on the
menu, and only then adds the order to all three structures.

**Step 4. Serving and finding.** `serve()` takes the oldest order from the front of `waiting` and
records `("serve", order)` in the history. `find(number)` returns the order from the dict.

**Step 5. Undo.** `undo()` pops the newest history entry and reverses it. Undoing a "place" removes
the order from the back of the queue and from the dict. Undoing a "serve" puts the order back at the
front of the queue. Because the history is a stack, each action is undone in exactly the state it
left behind.

**Step 6. Tests.** In `test_counter.py`, write small test functions with `assert`: pricing across
nested categories, oldest-first serving, finding by number, undoing both actions, and rejecting an
unknown item. Run them all at the bottom of the file and print how many passed.

**Step 7. Count the steps.** In `steps.py`, write a `CountedNumber` class whose `__eq__` adds one to
a counter every time it is called, with a matching `__hash__` (lesson 6.1). For 1,000, 10,000 and
100,000 orders, count the comparisons needed to find the newest order in a list and in a dict.

## Check your work

- `python test_counter.py` reports that all five tests passed.
- An order for a latte and a brownie totals 620 cents, even though they sit in different categories.
- After placing 1041 and 1042, serving one and undoing twice, only 1041 is waiting.
- Placing an order with an unknown item raises `ValueError` and leaves the counter unchanged.
- In `steps.py`, the list needs n comparisons for n orders, while the dict needs 1 every time.

## Solution

```python
# menu.py
type Menu = dict[str, int | Menu]

MENU: Menu = {
    "drinks": {
        "coffee": {"latte": 320, "mocha": 360, "flat white": 340},
        "tea": {"green": 250, "chai": 290},
    },
    "food": {"scone": 280, "cakes": {"brownie": 300}},
}


def price_of(menu: Menu, name: str) -> int | None:
    for key, value in menu.items():
        if isinstance(value, dict):
            found = price_of(value, name)
            if found is not None:
                return found
        elif key == name:
            return value
    return None
```

```python
# counter.py
from collections import deque
from dataclasses import dataclass

from menu import MENU, price_of


@dataclass(frozen=True)
class Order:
    number: int
    items: tuple[str, ...]
    total: int  # in cents


class OrderCounter:
    def __init__(self) -> None:
        self.waiting: deque[Order] = deque()  # queue: oldest first
        self.orders: dict[int, Order] = {}  # every order, by number
        self.history: list[tuple[str, Order]] = []  # stack, for undo
```

```python
# counter.py (continued)
    def place(self, number: int, items: list[str]) -> Order:
        total = 0
        for item in items:
            price = price_of(MENU, item)
            if price is None:
                raise ValueError(f"not on the menu: {item}")
            total += price
        order = Order(number, tuple(items), total)
        self.waiting.append(order)
        self.orders[number] = order
        self.history.append(("place", order))
        return order
```

`place()` checks every item before it changes anything, so a bad order leaves no trace.

```python
# counter.py (continued)
    def serve(self) -> Order:
        order = self.waiting.popleft()
        self.history.append(("serve", order))
        return order

    def find(self, number: int) -> Order:
        return self.orders[number]

    def undo(self) -> None:
        if not self.history:
            return
        action, order = self.history.pop()
        if action == "place":
            self.waiting.pop()  # the newest order is at the back
            del self.orders[order.number]
        else:
            self.waiting.appendleft(order)  # back to the front
```

```python
# test_counter.py
from counter import OrderCounter


def test_prices_nested_menu() -> None:
    counter = OrderCounter()
    assert counter.place(1041, ["latte", "brownie"]).total == 620


def test_serves_oldest_first() -> None:
    counter = OrderCounter()
    for number in [1041, 1042, 1043]:
        counter.place(number, ["chai"])
    assert counter.serve().number == 1041
    assert [order.number for order in counter.waiting] == [1042, 1043]


def test_finds_by_number() -> None:
    counter = OrderCounter()
    counter.place(1041, ["scone"])
    counter.place(1042, ["green", "mocha"])
    assert counter.find(1042).items == ("green", "mocha")
```

```python
# test_counter.py (continued)
def test_undo() -> None:
    counter = OrderCounter()
    counter.place(1041, ["latte"])
    counter.place(1042, ["mocha"])
    counter.serve()
    counter.undo()  # 1041 goes back to the front
    assert [order.number for order in counter.waiting] == [1041, 1042]
    counter.undo()  # 1042 was never placed
    assert [order.number for order in counter.waiting] == [1041]
    assert 1042 not in counter.orders


def test_rejects_unknown_item() -> None:
    counter = OrderCounter()
    try:
        counter.place(1041, ["pizza"])
    except ValueError:
        assert not counter.orders
    else:
        raise AssertionError("expected ValueError")
```

```python
# test_counter.py (continued)
TESTS = [test_prices_nested_menu, test_serves_oldest_first, test_finds_by_number,
         test_undo, test_rejects_unknown_item]
for test in TESTS:
    test()
print(f"all {len(TESTS)} tests passed")
```

`python test_counter.py` prints:

```text
all 5 tests passed
```

```python
# steps.py
class CountedNumber:
    """An order number that counts how often it is compared."""

    comparisons = 0

    def __init__(self, value: int) -> None:
        self.value = value

    def __eq__(self, other: object) -> bool:
        CountedNumber.comparisons += 1
        return isinstance(other, CountedNumber) and self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
```

```python
# steps.py (continued)
for n in [1_000, 10_000, 100_000]:
    numbers = [CountedNumber(i) for i in range(n)]
    by_number = {number: True for number in numbers}
    newest = CountedNumber(n - 1)  # the last order: worst case for the list
    CountedNumber.comparisons = 0
    assert newest in numbers
    in_list = CountedNumber.comparisons
    CountedNumber.comparisons = 0
    assert newest in by_number
    print(f"{n:>7} orders: list {in_list:>6} comparisons, dict {CountedNumber.comparisons}")
```

`python steps.py` prints:

```text
   1000 orders: list   1000 comparisons, dict 1
  10000 orders: list  10000 comparisons, dict 1
 100000 orders: list 100000 comparisons, dict 1
```

The list compares the newest order with every order before it. The dict hashes the number, goes
straight to its slot, and compares once: Python only calls `__eq__` when the stored hash matches.

## Recap

- A queue serves orders oldest first; a `deque` makes both ends O(1).
- A dict finds any order by number with one comparison, however many orders there are.
- A history stack undoes actions newest first, each in the state it left.
- Recursion prices items on a nested menu, which is only a few levels deep.
- Counting comparisons proves the growth rates: n for the list, 1 for the dict.

**You now know how to choose and combine the basic structures, and Track 1 is done.** Next,
lesson 8.1 starts Track 2 with binary search: finding things fast in sorted data.
