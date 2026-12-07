---
slug: quickselect
title: "Quickselect"
topic: quicksort-family
kind: task
summary: "To find the median, you don't need to sort. Partition once, then keep only the side that holds the answer: O(n) on average. Python's tools cover everyday cases."
goal: "Find the k-th smallest item with quickselect in O(n) on average, and choose between it, statistics.median and heapq.nsmallest."
requires: [quicksort, slow-quicksort]
aliases: [quickselect-kth-smallest-element]
tags: [selection, quickselect, median, partition]
related: [quicksort, priority-queues, binary-heaps]
---
## Why you need it

> **Key idea:** sorting answers every "what's the k-th item?" question; you need **one**.

The owner wants the median order total for the day: the middle value, with half the orders below it
and half above. Sorting the totals and taking the middle works, but sorting puts every single item in
its place, O(n log n), when you only care about one position. **Quickselect** finds it in O(n) on
average, using the partition from lesson 10.1.

## Keeping one side

> **Key idea:** after partitioning, the answer is on **one** side of the pivot; throw the other away.

Partitioning puts the pivot at its final position p: everything to its left is smaller, everything
to its right is not. To find the item that belongs at position k:

- if k is p, the pivot is the answer;
- if k is less than p, the answer is in the left part, so search only there;
- otherwise it's in the right part.

It's binary search's idea (lesson 8.1) applied to unsorted data. Each round throws away one side,
and nothing ever needs to recurse twice:

```python
# quickselect.py
import random

from quicksort import partition


def quickselect(items: list[int], k: int) -> int:
    """Return the item that would be at position k if items were sorted. Reorders items."""
    low, high = 0, len(items) - 1
    while low < high:
        r = random.randint(low, high)  # a random pivot (lesson 10.2)
        items[r], items[high] = items[high], items[r]
        p = partition(items, low, high)
        if k == p:
            return items[p]
        if k < p:
            high = p - 1
        else:
            low = p + 1
    return items[low]
```

`partition()` is Lomuto's from `quicksort.py` in lesson 10.1, which uses the last item as its
pivot, so a randomly chosen item is swapped there first.

```python
>>> from quickselect import quickselect
>>> sales = [52, 31, 47, 18, 66, 25, 40]
>>> quickselect(sales, 3)  # the median of 7 items is at position 3
40
>>> quickselect(sales, 0), quickselect(sales, 6)
(18, 66)
```

## Why it's O(n) on average

> **Key idea:** the work **halves** each round: n + n/2 + n/4 + … is less than **2n**.

With a reasonable pivot, each round keeps about half of the range. The first partition looks at n
items, the next at about n/2, then n/4, and so on. That sum never reaches 2n, so quickselect is
O(n) on average, whereas sorting is O(n log n). In recurrence terms (lesson 9.4) it is
T(n) = T(n/2) + n: the root wins, and the answer is O(n).

The worst case is still O(n²), if every pivot is the biggest or smallest item, as in lesson 10.2.
Random pivots make that so unlikely that it can be ignored in practice. There is also an algorithm
called **median of medians** that picks pivots carefully enough to guarantee O(n) in the worst case,
but it is slower on typical data.

## Python's tools

> **Key idea:** for everyday work, use **`statistics.median()`** or **`heapq.nsmallest()`**.

Here is quickselect against sorting, on a million order totals:

```python
# median_race.py
import random
import statistics
import time

from quickselect import quickselect

random.seed(6)
totals = random.sample(range(10_000_000), 1_000_001)
start = time.perf_counter()
print("quickselect:", quickselect(list(totals), 500_000), f"{time.perf_counter() - start:.3f} s")
start = time.perf_counter()
print("median:     ", statistics.median(totals), f"{time.perf_counter() - start:.3f} s")
```

`python median_race.py` prints something like:

```text
quickselect: 4999866 0.154 s
median:      4999866 0.241 s
```

Quickselect wins, but by less than you might expect. `statistics.median()` simply sorts, but the
sort runs in C, while this quickselect runs in Python. In a compiled language, or with NumPy's
`numpy.partition()`, the gap between O(n) and O(n log n) shows in full. Which tool to reach for:

| Job | Tool | Cost |
|---|---|---|
| one median, clear code | `statistics.median(totals)` | O(n log n) |
| the k smallest or largest items | `heapq.nsmallest(k, totals)`, `heapq.nlargest(k, totals)` | O(n log k) |
| many positions from the same data | sort once, then index | O(n log n) once |
| one position, large data, speed matters | quickselect | O(n) on average |

Lesson 12.3 explains how `heapq.nsmallest()` does it.

## Try it

`statistics.median()` handles lists of even length by averaging the two middle values. Write
`median_of(totals)` with quickselect that does the same.

1. For odd n, return the item at position n // 2.
2. For even n, find the items at positions n // 2 − 1 and n // 2 and return their average.
3. Work on a copy, since quickselect reorders the list.

Check your work: `median_of([450, 320, 680, 360])` returns 405.0, and `median_of([52, 31, 47])`
returns 47.

## Common mistakes

- **Sorting just to get a median.** It works, but it does more than you need.
- **Forgetting that quickselect reorders the list.** Pass a copy if the order matters.
- **Using a fixed pivot.** Sorted data then makes it O(n²), as in lesson 10.2.
- **Calling quickselect in a loop for many positions.** Sort once instead.

## Recap

- Quickselect partitions, then keeps only the side that holds position k.
- The work halves each round, so it is O(n) on average and O(n²) in the worst case.
- Random pivots make the worst case very unlikely.
- `statistics.median()` sorts; `heapq.nsmallest()` and `nlargest()` find the top k in O(n log k).
- In Python, a C-coded sort is close to a pure-Python quickselect; the O(n) gap shows at scale or in compiled code.

**You now know how to select without sorting, and chapter 10 is done.** Next, lesson 11.1 sorts
without comparing items at all.
