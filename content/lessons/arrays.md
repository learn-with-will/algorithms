---
slug: arrays
title: "Arrays"
topic: arrays-and-lists
kind: task
summary: "A Python list is an array of references: reading item i is O(1), but inserting or deleting in the middle shifts everything after it, and slices copy."
goal: "Explain why list indexing is O(1), why inserting or deleting near the front is O(n), and when a slice makes a copy."
requires: [growth-rates]
aliases: [contiguous-memory-and-indexing, array-insertion-and-deletion-costs, list-slicing-and-copy-overheads]
tags: [arrays, lists, indexing, slicing]
related: [dynamic-arrays, queues, linked-lists]
---
## Why you need it

> **Key idea:** the same list can be instant for one job and **painfully slow** for another.

The kiosk keeps the day's orders in a Python list, oldest first. Reading "the 500th order" is
instant. Then the café adds a priority button: priority orders go to the *front* of the list.
On a busy afternoon, every priority order makes the kiosk stutter.

To understand why, you need to know what a list is underneath. Python's list is an **array**, and
an array is very good at some operations and bad at others. This lesson shows which, so you can
pick the right operation (or the right structure) before the kiosk stutters.

## Arrays

> **Key idea:** an array keeps its items in **one row** of equal-sized slots, side by side in memory.

Picture a row of numbered pigeonholes, all the same width. If you know where the row starts and
how wide each hole is, you can walk straight to hole 500 without looking at holes 0 to 499:

> address of slot i = address of slot 0 + i × slot size

That is one multiplication and one addition, whatever i is, so **reading or writing by index is
O(1)**. It is the defining strength of an array.

CPython, the standard Python interpreter, stores a list as an array of **references**. Each slot
holds the address of an object (a number, a string, another list), not the object itself. That's
why one list can hold an `int` next to a `str`: every slot is the same size, because every slot
holds just an address. The Python FAQ describes lists exactly this way: a variable-length array
of references.

## Inserting and deleting

> **Key idea:** to open a gap at position i, every item **after** i has to move one slot.

Slots sit side by side, so there's no room "between" two items. To insert a priority order at
position 1, the list first moves every later item one slot to the right, starting from the end:

![A list of five orders with one spare slot. The orders at positions 1 to 4 each move one slot to the right, then the new order 1099 goes into position 1.](images/list-insert-shift.svg)

Inserting at position i moves n − i items. At the end, nothing moves. At the front, all n items
move, so `insert(0, x)` is **O(n)**. Deleting is the mirror image: `pop(i)` closes the gap by
moving every later item one slot left, so `pop(0)` is O(n) and `pop()` (the last item) is O(1).

The difference is easy to measure. This builds a list of 50,000 order numbers twice, once adding
at the end and once at the front:

```python
# front_or_back.py
import time

n = 50_000

start = time.perf_counter()
orders: list[int] = []
for number in range(n):
    orders.append(number)
print(f"append:    {time.perf_counter() - start:.3f} s")

start = time.perf_counter()
orders = []
for number in range(n):
    orders.insert(0, number)
print(f"insert(0): {time.perf_counter() - start:.3f} s")
```

`python front_or_back.py` printed this on one machine; your times will differ:

```text
append:    0.003 s
insert(0): 0.691 s
```

Two hundred times slower, and the gap keeps widening: each `insert(0)` costs O(n), so n of them
cost O(n²). If you really need to add and remove at the front, use `collections.deque`
(lesson 5.2), which is built for it.

## Slices copy

> **Key idea:** a slice is a **new list**, built by copying k references.

`orders[10:20]` doesn't give you a window onto the old list. It builds a new list and copies ten
references into it, so a slice of k items costs O(k) time and O(k) memory. `orders[:]` copies the
whole list.

That is usually fine, but it hides cost in loops. `cheapest()` in lesson 1.2 loops over
`prices[1:]`, which copies all but one price before the loop even starts. For a menu of twenty
drinks that doesn't matter. For a list of millions inside another loop, loop over indexes instead
(`for i in range(1, len(prices))`), or use `itertools.islice`, which walks part of a list without
copying it.

## What each operation costs

> **Key idea:** **index** and **end** operations are cheap; anything that shifts or searches is O(n).

| Operation | Cost |
|---|---|
| `orders[i]`, `orders[i] = x`, `len(orders)` | O(1) |
| `orders.append(x)`, `orders.pop()` | O(1) (lesson 3.2 explains append) |
| `orders.insert(i, x)`, `orders.pop(i)`, `del orders[i]` | O(n − i) |
| `orders.insert(0, x)`, `orders.pop(0)` | O(n) |
| `x in orders`, `orders.index(x)`, `orders.remove(x)` | O(n) |
| `orders[a:b]` | O(b − a) |

The Python wiki's *TimeComplexity* page lists the same costs for CPython.

## Try it

The café cancels some orders at closing time. Here is a first version that removes them:

```python
# cancel.py
def remove_cancelled(orders: list[int], cancelled: list[int]) -> list[int]:
    result = orders[:]
    for number in cancelled:
        result.remove(number)
    return result


print(remove_cancelled([1041, 1042, 1043, 1044, 1045], [1042, 1045]))
```

It prints `[1041, 1043, 1044]`. Each `remove()` searches and then shifts, so k cancellations cost
O(n · k).

1. Write `keep_open(orders, cancelled)` that builds a **new** list in one pass:
   `[n for n in orders if n not in gone]`, where `gone = set(cancelled)`.
2. Check that both functions give the same result on the example above.
3. Time both on 100,000 orders with 10,000 cancellations (every tenth order).

A set answers `in` in O(1) on average (lesson 6.1), so `keep_open()` is O(n + k). On the computer
used for this course, the first version took about 3.6 seconds and the second about 0.003 seconds.

## Common mistakes

- **Taking items from the front of a long list.** `pop(0)` is O(n) per call. Use `collections.deque`.
- **Removing items while looping over the same list.** Items shift under the loop and some get
  skipped. Build a new list instead, as in the Try it.
- **Slicing inside a hot loop.** `items[1:]` copies. Use indexes or `itertools.islice`.

## Recap

- An array stores items in one row of equal-sized slots, so indexing is O(1).
- A Python list is an array of references to objects.
- Inserting or deleting at position i moves the n − i items after it; at the front that's O(n).
- `append()` and `pop()` at the end are cheap; `insert(0, x)` and `pop(0)` are not.
- A slice copies the items it covers.

**You now know what a Python list costs.** Next, lesson 3.2 shows how a list grows when it runs out
of slots, and why `append()` is still O(1).
