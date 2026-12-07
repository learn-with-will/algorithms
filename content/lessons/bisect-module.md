---
slug: bisect-module
title: "The bisect module"
topic: searching
kind: task
summary: "Python's bisect module is a tested binary search: bisect_left finds the first item at or after a value, bisect_right the first after it, insort keeps order."
goal: "Use bisect_left and bisect_right to find positions and count ranges, keep a list sorted with insort, and search records with key=."
requires: [binary-search, endless-binary-search]
aliases: [python-bisect-module]
tags: [searching, bisect, standard-library]
related: [binary-search, binary-search-on-answers, sorting-in-python]
---
## Why you need it

> **Key idea:** don't write binary search by hand when **`bisect`** already does it right.

Lesson 8.2 showed how easily a hand-written binary search goes wrong. Python's standard library has
one that has been tested for decades: the `bisect` module. Its functions don't answer "is it
there?" Instead they answer a more useful question: **where** in a sorted list would this value go?

## bisect_left and bisect_right

> **Key idea:** **bisect_left** finds the first item at or after x; **bisect_right** the first item after x.

The till logs the time of each order, in order, as zero-padded `"HH:MM"` strings. Zero-padded times
sort correctly as text, so the list is sorted:

```python
>>> from bisect import bisect_left, bisect_right
>>> times = ["08:55", "09:40", "10:00", "10:00", "10:25", "11:05"]
>>> bisect_left(times, "10:00")
2
>>> bisect_right(times, "10:00")
4
>>> bisect_left(times, "11:00") - bisect_left(times, "10:00")
3
```

Both return a position in the list, not an item:

| Function | Returns the first position where the item is | Here |
|---|---|---|
| `bisect_left(a, x)` | at least `x` | 2: the first order at or after 10:00 |
| `bisect_right(a, x)` | more than `x` | 4: the first order after 10:00 |

When `x` isn't in the list, the two agree: both give the place where `x` would be inserted. When it
is, the two positions bracket every copy of it. So `bisect_right(times, "10:00") -
bisect_left(times, "10:00")` is 2, the number of orders at exactly 10:00. Both are O(log n).

Two positions also count a range, as the last line above shows: three orders from 10:00 up to, but
not including, 11:00.

## Lookup tables

> **Key idea:** `bisect` turns a sorted list of **thresholds** into a fast lookup.

Loyalty tiers start at 100, 500 and 1,000 points. Find a member's tier by asking where their points
fit among the thresholds:

```python
# tiers.py
from bisect import bisect_right

THRESHOLDS = [100, 500, 1000]
TIERS = ["none", "bronze", "silver", "gold"]


def tier(points: int) -> str:
    return TIERS[bisect_right(THRESHOLDS, points)]
```

```python
>>> from tiers import tier
>>> [tier(p) for p in [99, 100, 499, 500, 1000, 5000]]
['none', 'bronze', 'bronze', 'silver', 'gold', 'gold']
```

`bisect_right` is the right choice here: someone with exactly 100 points has *reached* bronze, so
100 must count as past the first threshold. `bisect_left` would put them back in "none".

## Keeping a list sorted

> **Key idea:** **insort** finds the place in O(log n) but still **shifts** items to insert: O(n).

A late order, logged at 09:50, must go in the right place. `insort` finds the spot with a binary
search and inserts there:

```python
>>> from bisect import insort
>>> times = ["08:55", "09:40", "10:00", "10:00", "10:25", "11:05"]
>>> insort(times, "09:50")
>>> times
['08:55', '09:40', '09:50', '10:00', '10:00', '10:25', '11:05']
```

The search is fast, but `list.insert()` still shifts every later item one place (lesson 3.1). One
insort is O(n), so building a list of n items this way is O(n²). If you add many items at once,
append them all and sort once (O(n log n)). If you only ever need the smallest item, a heap is
better (chapter 12).

## Searching records with key=

> **Key idea:** with **`key=`**, bisect compares a field of each item, and `x` is that field's value.

Usually the list holds whole records, sorted by one field. Give `bisect` a key function that pulls
that field out:

```python
# orders.py
from dataclasses import dataclass


@dataclass
class Order:
    time: str
    number: int


ORDERS = [Order("08:55", 1041), Order("09:40", 1042), Order("10:00", 1043), Order("10:25", 1044)]
```

```python
>>> from bisect import bisect_left, insort
>>> from orders import ORDERS, Order
>>> ORDERS[bisect_left(ORDERS, "10:00", key=lambda o: o.time)].number
1043
>>> insort(ORDERS, Order("09:50", 1045), key=lambda o: o.time)
>>> [o.number for o in ORDERS]
[1041, 1042, 1045, 1043, 1044]
```

Watch what you pass. `bisect_left` compares `x` with `key(item)`, so `x` is a time, not an `Order`.
`insort` is different: it applies the key to the new item too, so you pass a whole `Order`.

## Try it

Write `orders_between(times, start, end)`, which returns the times from `start` up to, but not
including, `end`, using two `bisect_left` calls and a slice.

Check your work: with the original six `times`, `orders_between(times, "10:00", "11:00")` returns
`['10:00', '10:00', '10:25']` and `orders_between(times, "07:00", "08:00")` returns `[]`. More
practice:
[LeetCode #34: Find First and Last Position of Element in Sorted Array](https://learn-with-will.github.io/coding-problems/lesson/find-first-and-last-position-of-element-in-sorted-array)
is `bisect_left` and `bisect_right` in disguise.

## Common mistakes

- **Using bisect on an unsorted list.** It returns a position anyway, and it's wrong.
- **Mixing up left and right.** Left gives the first item at or after `x`; right the first after it.
- **Building a big list with insort.** Each insert shifts items: O(n²) overall. Sort once instead.
- **Passing a whole record as x with key=.** For `bisect_left`, pass the key value.

## Recap

- `bisect_left(a, x)` is the first position with an item at least `x`; `bisect_right(a, x)` the first after `x`.
- The difference of two bisects counts items in a range, in O(log n).
- A sorted list of thresholds plus `bisect_right` makes a fast lookup table.
- `insort` keeps a list sorted, but each insert is O(n).
- With `key=`, bisect compares one field; pass the field's value as `x`.

**You now know how to use Python's binary search.** Next, lesson 8.4 uses binary search to find an
answer rather than an item.
