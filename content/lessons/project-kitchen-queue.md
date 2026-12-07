---
slug: project-kitchen-queue
title: "Project: the kitchen queue"
topic: kitchen-project
kind: build
summary: "Build the café kitchen's system: a heap picks the next order, a sorted price list answers range questions, and the day's report sorts and ranks, all tested."
goal: "Combine a heap, bisect on a sorted list and multi-key sorting in one program, test each part against a brute-force version, and measure the heap's lead."
requires: [priority-queues, bisect-module, sorting-in-python, correctness]
aliases: []
tags: [project, heaps, bisect, sorting, testing]
related: [project-order-counter, priority-queues, bisect-module]
---
## What you'll build

> **Key idea:** each job in the kitchen matches a tool from Track 2, and each tool gets **tested against a slow, obvious version**.

The order counter from lesson 7.4 takes orders; now the kitchen has to make them. Orders arrive with
pickup times and must be made earliest first. The owner asks price-range questions about the menu.
At closing time, the day's orders go into a report and a list of best sellers:

| Job | Tool | Cost |
|---|---|---|
| make the order due soonest | a heap with `heapq` (lesson 12.3) | O(log n) per order |
| "what costs from 2.80 to 3.20?" | `bisect` on a sorted list (lesson 8.3) | O(log n + k) |
| the report: item A–Z, dearest first | `sorted()` with a tuple key (lesson 9.1) | O(n log n) |
| the top three sellers | `Counter` and `heapq.nlargest()` | O(n log k) |

You'll write seven files: `kitchen.py`, `price_list.py`, `report.py`, `orders.py`, `day.py`,
`test_kitchen.py` and `race.py`. The tests follow lesson 1.2's advice: on hundreds of random days,
each fast part must give exactly the answer of a slow version that's obviously right. You need
Python 3.14 or later; nothing to install.

## Steps

**Step 1. Orders.** In `kitchen.py`, write a frozen dataclass `Order` with a `number`, a `pickup`
time as an `"HH:MM"` string, the `item` and its `price` in cents. With two digits for hours and
minutes, the strings compare in time order (lesson 12.1).

**Step 2. The kitchen queue.** In the same file, write `Kitchen`, holding a heap of
`(pickup, number, order)` tuples. `add(order)` pushes; `next_order()` pops and returns the order;
`len(kitchen)` says how many are waiting. The order number breaks ties, so two orders with the same
pickup time are made in the order they were placed, and `Order` objects are never compared.

**Step 3. The price list.** In `price_list.py`, write `PriceList`, keeping `(price, name)` pairs
sorted. `add()` uses `insort()`; `between(low, high)` finds both ends with `bisect_left()` and
`bisect_right()`, using `key=` to compare prices only, and returns the slice between them.

**Step 4. The report.** In `report.py`, write `by_item(served)`, which sorts by item name A–Z, then
dearest first, then by order number, using one tuple key with a negated price. Write
`top_sellers(served, k)`, which counts items with `Counter` and returns the k biggest counts with
`heapq.nlargest()`.

**Step 5. A day of orders.** In `orders.py`, write `random_orders(n, seed)`, which makes n orders
with random pickup times between 11:00 and 14:55 and random menu items. Using `random.Random(seed)`
makes each day repeatable. Then write `day.py`, which runs a small day through every part.

**Step 6. Tests against brute force.** In `test_kitchen.py`, check each part on 200 random days. The
heap must hand orders out exactly as `sorted()` orders them by `(pickup, number)`. `between()` must
match a plain filter over the whole list. The report's neighbours must all be in order, and
`top_sellers()` must match sorting all the counts.

**Step 7. The race.** In `race.py`, make 5,000 orders and hand them all out twice: with the heap,
and by scanning a plain list for the soonest order and removing it each time. Time both and check
they agree.

## Check your work

- `python test_kitchen.py` reports that 3 tests passed on 200 random days each.
- In `day.py`, the first order made is the one due at 11:30, even though it was the 11th placed.
- `between(280, 320)` returns scone, chai, brownie and latte, cheapest first.
- Ties on pickup time are made in order-number order.
- In `race.py`, the heap finishes hundreds of times faster than the list scan, with the same result.

## Solution

```python
# kitchen.py
import heapq
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    number: int
    pickup: str  # "HH:MM", two digits each, so strings compare correctly
    item: str
    price: int  # in cents
```

```python
# kitchen.py (continued)


class Kitchen:
    """Orders waiting to be made, earliest pickup first."""

    def __init__(self) -> None:
        self.heap: list[tuple[str, int, Order]] = []

    def add(self, order: Order) -> None:
        heapq.heappush(self.heap, (order.pickup, order.number, order))

    def next_order(self) -> Order:
        return heapq.heappop(self.heap)[2]  # IndexError if nothing is waiting

    def __len__(self) -> int:
        return len(self.heap)
```

```python
# price_list.py
from bisect import bisect_left, bisect_right, insort


class PriceList:
    """Menu items kept sorted by price, for range questions."""

    def __init__(self) -> None:
        self.items: list[tuple[int, str]] = []  # (price, name), sorted

    def add(self, name: str, price: int) -> None:
        insort(self.items, (price, name))

    def between(self, low: int, high: int) -> list[tuple[int, str]]:
        """Items priced from low to high, cheapest first."""
        start = bisect_left(self.items, low, key=lambda entry: entry[0])
        end = bisect_right(self.items, high, key=lambda entry: entry[0])
        return self.items[start:end]
```

`bisect_left()` finds the first item priced at least `low`, and `bisect_right()` the first one
priced above `high`. With `key=`, the value searched for is a price, while the list holds pairs
(lesson 8.3).

```python
# report.py
import heapq
from collections import Counter

from kitchen import Order


def by_item(served: list[Order]) -> list[Order]:
    """Item A to Z; for the same item, dearest first; then by order number."""
    return sorted(served, key=lambda order: (order.item, -order.price, order.number))


def top_sellers(served: list[Order], k: int) -> list[tuple[str, int]]:
    """The k items sold most often, with their counts."""
    counts = Counter(order.item for order in served)
    return heapq.nlargest(k, counts.items(), key=lambda pair: pair[1])
```

```python
# orders.py
import random

from kitchen import Order

MENU = {"latte": 320, "mocha": 360, "chai": 290, "tea": 250, "scone": 280, "brownie": 300}


def random_orders(n: int, seed: int) -> list[Order]:
    rng = random.Random(seed)
    names = list(MENU)
    orders = []
    for number in range(1, n + 1):
        pickup = f"{rng.randint(11, 14):02}:{rng.choice(range(0, 60, 5)):02}"
        item = rng.choice(names)
        orders.append(Order(number, pickup, item, MENU[item]))
    return orders
```

```python
# day.py
from kitchen import Kitchen
from orders import MENU, random_orders
from price_list import PriceList
from report import by_item, top_sellers

orders = random_orders(12, seed=1)
kitchen = Kitchen()
for order in orders:
    kitchen.add(order)
for _ in range(3):
    order = kitchen.next_order()
    print("make next:", order.pickup, f"#{order.number}", order.item)

prices = PriceList()
for name, price in MENU.items():
    prices.add(name, price)
print("2.80 to 3.20:", prices.between(280, 320))
print("first in report:", by_item(orders)[0])
print("top sellers:", top_sellers(orders, 3))
```

`python day.py` prints:

```text
make next: 11:30 #11 brownie
make next: 11:50 #10 scone
make next: 12:30 #12 brownie
2.80 to 3.20: [(280, 'scone'), (290, 'chai'), (300, 'brownie'), (320, 'latte')]
first in report: Order(number=3, pickup='14:35', item='brownie', price=300)
top sellers: [('latte', 5), ('brownie', 4), ('tea', 2)]
```

```python
# test_kitchen.py
from kitchen import Kitchen
from orders import random_orders
from price_list import PriceList
from report import by_item, top_sellers


def test_kitchen_order(trials: int) -> None:
    for seed in range(trials):
        orders = random_orders(50, seed)
        kitchen = Kitchen()
        for order in orders:
            kitchen.add(order)
        made = [kitchen.next_order() for _ in range(len(kitchen))]
        assert made == sorted(orders, key=lambda o: (o.pickup, o.number))
```

```python
# test_kitchen.py (continued)


def test_price_range(trials: int) -> None:
    for seed in range(trials):
        prices = PriceList()
        orders = random_orders(30, seed)
        for order in orders:
            prices.add(f"{order.item} #{order.number}", order.price)
        for low, high in [(250, 300), (300, 300), (100, 200), (290, 999)]:
            expected = sorted(e for e in prices.items if low <= e[0] <= high)
            assert prices.between(low, high) == expected
```

The ranges include a single price (300 to 300), one below every price (100 to 200) and one above
them all. Edge cases like these are where `bisect_left()` and `bisect_right()` get mixed up.

```python
# test_kitchen.py (continued)


def test_report(trials: int) -> None:
    for seed in range(trials):
        served = random_orders(40, seed)
        report = by_item(served)
        for a, b in zip(report, report[1:]):  # each neighbour pair is in order
            assert (a.item, -a.price, a.number) <= (b.item, -b.price, b.number)
        counts: dict[str, int] = {}
        for order in served:
            counts[order.item] = counts.get(order.item, 0) + 1
        slow = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:3]
        assert top_sellers(served, 3) == slow


for test in (test_kitchen_order, test_price_range, test_report):
    test(200)
print("3 tests passed on 200 random days each")
```

`python test_kitchen.py` prints:

```text
3 tests passed on 200 random days each
```

The slow version of `top_sellers()` sorts every count. The documentation for `heapq.nlargest()`
says it is equivalent to exactly that, ties included, so the two must agree item for item.

```python
# race.py
import time

from kitchen import Kitchen, Order
from orders import random_orders

orders = random_orders(5_000, seed=15)

start = time.perf_counter()
kitchen = Kitchen()
for order in orders:
    kitchen.add(order)
by_heap = [kitchen.next_order() for _ in range(len(orders))]
print(f"heap:      {time.perf_counter() - start:.3f} s")

start = time.perf_counter()
waiting: list[Order] = list(orders)
by_scan = []
while waiting:
    soonest = min(waiting, key=lambda o: (o.pickup, o.number))  # O(n) scan
    waiting.remove(soonest)  # another O(n)
    by_scan.append(soonest)
print(f"list scan: {time.perf_counter() - start:.3f} s")
print(by_heap == by_scan)
```

`python race.py` prints something like:

```text
heap:      0.002 s
list scan: 0.747 s
True
```

The scan does O(n) work for each of n orders, O(n²) in total; the heap does O(log n) per order. With
4 times as many orders (20,000), the scan took about 12 seconds when measured, 16 times as long,
while the heap stayed around a hundredth of a second.

## Recap

- A heap of `(pickup, number, order)` tuples always hands out the order due soonest.
- A sorted list with `insort()` and `bisect` answers price ranges in O(log n + k).
- One tuple key sorts by several fields; negating a number reverses just that field.
- `Counter` with `heapq.nlargest()` finds the top sellers in O(n log k).
- Testing each part against a slow, obvious version on random days catches edge-case bugs.

**You now know how to combine searching, sorting and heaps, and Track 2 is done.** Next, lesson 16.1
starts Track 3 with graphs: the café's delivery map.
