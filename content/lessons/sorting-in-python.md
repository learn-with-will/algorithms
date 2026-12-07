---
slug: sorting-in-python
title: "Sorting in Python"
topic: sorting
kind: task
summary: "sorted() returns a new list and list.sort() sorts in place. Both take key= and reverse=, and both are stable, so you can sort by several fields."
goal: "Sort records with sorted() and list.sort(), using key= and reverse=, sort by several fields, and use stability on purpose."
requires: [big-o-notation]
aliases: [sorting-stability-explained, in-place-sorting-trade-offs]
tags: [sorting, stability, key-functions, standard-library]
related: [simple-sorts, merge-sort, bisect-module]
---
## Why you need it

> **Key idea:** before writing any sort yourself, know the one Python **already has**.

The kitchen screen lists orders, and staff want them in different orders at different times: by
time placed, by price, or ready ones first. Sorting is also the first step of many other
algorithms, such as binary search (chapter 8). This chapter looks inside sorting algorithms, but
in everyday Python you'll use the built-in sort, which is fast, tested and has some useful
guarantees. This lesson shows how to use it well.

## sorted() and list.sort()

> **Key idea:** **sorted()** builds a new list; **list.sort()** changes the list and returns `None`.

Each order has a time, a number, a status and a total in cents:

```python
# orders.py
from dataclasses import dataclass


@dataclass
class Order:
    time: str
    number: int
    status: str
    total: int


ORDERS = [
    Order("09:12", 1043, "waiting", 450),
    Order("09:05", 1041, "ready", 320),
    Order("09:12", 1044, "ready", 680),
    Order("09:08", 1042, "waiting", 360),
    Order("09:15", 1045, "ready", 290),
]
```

```python
>>> from orders import ORDERS
>>> totals = [o.total for o in ORDERS]
>>> sorted(totals)
[290, 320, 360, 450, 680]
>>> totals
[450, 320, 680, 360, 290]
>>> totals.sort()
>>> totals
[290, 320, 360, 450, 680]
```

`sorted()` works on anything you can loop over and leaves the original alone. `list.sort()` only
works on lists, rearranges the list itself (**in place**), and returns `None`. In place saves
memory on big lists. A new list is safer when other code still needs the original order.

## key= and reverse=

> **Key idea:** **key=** says what to compare; **reverse=** flips the order.

Orders can't be compared with each other directly, so tell the sort what to compare. `key=` takes a
function that is called once per item, and the items are sorted by what it returns:

```python
>>> from orders import ORDERS
>>> [o.number for o in sorted(ORDERS, key=lambda o: o.time)]
[1041, 1042, 1043, 1044, 1045]
>>> [o.number for o in sorted(ORDERS, key=lambda o: o.total, reverse=True)]
[1044, 1043, 1042, 1041, 1045]
```

`operator.attrgetter("time")` does the same as `lambda o: o.time`, and many people find it easier to
read.

## Sorting by several fields

> **Key idea:** a key that returns a **tuple** sorts by the first field, then the second, and so on.

Tuples compare field by field, so a tuple key sorts by status first and by time within each status:

```python
>>> from orders import ORDERS
>>> [o.number for o in sorted(ORDERS, key=lambda o: (o.status, o.time))]
[1041, 1044, 1045, 1042, 1043]
>>> [o.number for o in sorted(ORDERS, key=lambda o: (o.status, -o.total))]
[1044, 1041, 1045, 1043, 1042]
```

The second line wants status A to Z but totals from high to low. `reverse=` would flip both, so the
key negates the number instead. That trick only works for numbers; for text, use the stability
trick below.

## Stability

> **Key idea:** a **stable** sort keeps items with equal keys in their original order.

Orders 1043 and 1044 were both placed at 09:12. Sorted by time, 1043 still comes first, because it
came first in `ORDERS`. Python's sort promises this for every sort, including with `reverse=True`.

Stability lets you sort by several fields in separate passes. Sort by the **least** important field
first, then by the most important. Each pass keeps the order of the one before for equal keys:

```python
>>> from orders import ORDERS
>>> by_time = sorted(ORDERS, key=lambda o: o.time)
>>> [o.number for o in sorted(by_time, key=lambda o: o.status)]
[1041, 1044, 1045, 1042, 1043]
```

The result matches the tuple key above. Passes are handy when the fields need different directions
and can't be negated, such as status Z to A but time oldest first.

## How fast it is

> **Key idea:** Python's sort is O(n log n), and much **faster** on data that's already nearly sorted.

CPython sorts with an algorithm called **Timsort**: a merge sort (lesson 9.3) that looks for runs of
items that are already in order and merges them. Short runs are first extended with insertion sort
(lesson 9.2). On random data it does O(n log n) comparisons, the best a comparison sort can do. On
data that is already sorted, or nearly so, it needs only about n comparisons. It is stable by
design, and the key function is called just once per item.

## Try it

The kitchen wants waiting orders first, then ready ones, each group oldest first. Alphabetical
order would put "ready" first, so give each status a rank:

1. Write `RANK = {"waiting": 0, "ready": 1}`.
2. Sort `ORDERS` with a tuple key built from the rank and the time.

Check your work: the order numbers come out as `[1042, 1043, 1041, 1044, 1045]`.

## Common mistakes

- **Writing `orders = orders.sort()`.** `sort()` returns `None`, so you lose the list.
- **Expecting `sorted()` to change the list.** It returns a new one; assign it.
- **Using `reverse=True` for a mixed-direction sort.** It flips every field; negate a number or sort in passes.
- **Sorting passes in the wrong order.** Sort by the least important field first.

## Recap

- `sorted()` returns a new list; `list.sort()` sorts in place and returns `None`.
- `key=` picks what to compare and is called once per item; `reverse=True` flips the order.
- A tuple key sorts by several fields; negate numbers to flip one field's direction.
- Python's sort is stable, so equal items keep their order, and sorting in passes works.
- It's O(n log n), and close to O(n) on nearly sorted data.

**You now know how to sort anything in Python.** Next, lesson 9.2 looks inside three simple sorts
to see why sorting is harder than it looks.
