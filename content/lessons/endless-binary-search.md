---
slug: endless-binary-search
title: "A binary search that never ends"
topic: searching
kind: troubleshoot
summary: "A binary search misses the cheapest price and freezes on the dearest. Two lines break the invariant: low = mid stalls the range, and < skips the last item."
goal: "Recognise the two classic binary search bugs, fix them by keeping one invariant, and test every position and every gap."
requires: [binary-search]
aliases: [binary-search-off-by-one-traps]
tags: [fix-it, binary-search, off-by-one, testing]
related: [binary-search, bisect-module, correctness]
---
## What you see

> **Key idea:** the search **misses** one price and **never returns** for another.

A colleague wrote their own binary search for the price list. It looks almost the same as the one
in lesson 8.1:

```python
# search_bug.py
def binary_search(prices: list[int], target: int) -> int | None:
    low, high = 0, len(prices) - 1
    while low < high:
        mid = (low + high) // 2
        if prices[mid] == target:
            return mid
        if prices[mid] < target:
            low = mid
        else:
            high = mid - 1
    return None
```

Most searches work. But the cheapest price, which is definitely in the list, isn't found:

```python
>>> from search_bug import binary_search
>>> prices = [120, 150, 180, 210, 250, 280, 300, 320, 340, 360, 390, 420, 450, 480, 520]
>>> binary_search(prices, 390)
10
>>> binary_search(prices, 120) is None
True
```

And searching for the dearest price, 520, freezes the till. To see why, add a print and a safety
limit inside the loop, a common way to debug a loop that never ends:

```python
# debug_search.py
def binary_search(prices: list[int], target: int) -> int | None:
    low, high = 0, len(prices) - 1
    turns = 0
    while low < high:
        turns += 1
        if turns > 6:
            raise RuntimeError("stuck: stopped after 6 turns")
        mid = (low + high) // 2
        print(f"low={low} high={high} mid={mid}")
        if prices[mid] == target:
            return mid
        if prices[mid] < target:
            low = mid
        else:
            high = mid - 1
    return None


binary_search([120, 150, 180, 210, 250, 280, 300, 320, 340, 360, 390, 420, 450, 480, 520], 520)
```

`python debug_search.py` prints:

```text
low=0 high=14 mid=7
low=7 high=14 mid=10
low=10 high=14 mid=12
low=12 high=14 mid=13
low=13 high=14 mid=13
low=13 high=14 mid=13
Traceback (most recent call last):
...
RuntimeError: stuck: stopped after 6 turns
```

From the fifth turn on, nothing changes.

## Why it happens

> **Key idea:** two lines **break the invariant** from lesson 8.1, each in its own way.

The search keeps `high` as the last position that might hold the target, so the invariant is "if
the target is present, it is somewhere from `low` to `high`, inclusive". Two lines don't respect
that.

**`low = mid` can stop the range shrinking.** When `high` is `low + 1`, `mid` rounds down to `low`.
If that price is too small, `low = mid` sets `low` to the value it already had. The range is the
same as before, so the next turn does exactly the same thing, forever. That's the frozen search for
520: at `low=13`, `high=14`, `mid` is 13 every time.

**`while low < high` gives up one item too early.** The loop stops when `low == high`, but with an
inclusive `high` that range still holds one candidate, `prices[low]`, which is never checked. That's
the missing 120: the range shrinks to position 0 alone, and the loop ends without looking at it.

Both are **off-by-one errors**: a boundary that is one place wrong. They hide easily, because most
searches never reach the exact range where they bite.

## How to fix it

> **Key idea:** pick **one** invariant, and make the loop test and both moves agree with it.

There are two consistent ways to write binary search. Mixing parts of them is what caused both bugs:

| Style | Range holds | Start | Loop while | Too small | Too big |
|---|---|---|---|---|---|
| closed | `low` to `high` | `high = len(prices) - 1` | `low <= high` | `low = mid + 1` | `high = mid - 1` |
| half-open | `low` up to, not including, `high` | `high = len(prices)` | `low < high` | `low = mid + 1` | `high = mid` |

In both styles, `mid` is left out of the range after every comparison, so the range always shrinks.
Lesson 8.1's `binary_search()` uses the closed style. The half-open style suits searches for a
position rather than an exact match, like the Try it in lesson 8.1.

Then test it in a way that reaches every boundary. Searching for a few typical prices isn't enough;
search for **every** item and **every gap** between items, in lists of many lengths, including the
empty list:

```python
# test_search.py
from search import binary_search

for n in range(20):
    prices = list(range(10, 10 + 10 * n, 10))  # 10, 20, 30, ... (n prices)
    for i, price in enumerate(prices):
        assert binary_search(prices, price) == i, (n, price)
    for gap in range(5, 10 * n + 15, 10):  # 5, 15, 25, ...: every gap and both ends
        assert binary_search(prices, gap) is None, (n, gap)
print("every position and every gap passes")
```

`python test_search.py` prints:

```text
every position and every gap passes
```

Run against `search_bug.py`, this test fails on the very first list with one price: the loop never
starts, so the price is missed.

> **You might think:** `(low + high) // 2` can overflow on huge lists.
>
> **Actually:** not in Python, whose integers have no fixed size. In languages with fixed-size
> integers, such as Java or C, it really can, and it went unnoticed in widely used libraries for
> years. There, `low + (high - low) // 2` avoids it.

## Recap

- `low = mid` can leave the range unchanged, so the loop never ends.
- `while low < high` with an inclusive `high` skips the last candidate.
- Choose closed or half-open bounds, and make the loop test and both moves match it.
- Make sure every turn leaves `mid` out, so the range always shrinks.
- Test every position and every gap, in lists of every small length.

**You now know how to write a binary search that always ends and never misses.** Next, lesson 8.3
lets Python's `bisect` module do the searching for you.
