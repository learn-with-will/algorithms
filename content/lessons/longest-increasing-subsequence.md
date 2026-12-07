---
slug: longest-increasing-subsequence
title: "Longest increasing subsequence"
topic: dp-sequences
kind: task
summary: "Find the longest run of days with rising sales, where days may be skipped. Solve it with an O(n²) table, then in O(n log n) with bisect."
goal: "Solve the longest increasing subsequence with an O(n²) DP table, then with the O(n log n) tails method using bisect, and explain why tails stays sorted."
requires: [edit-distance, bisect-module]
aliases: [longest-increasing-subsequence-lis]
tags: [dynamic-programming, sequences, binary-search, bisect]
related: [longest-common-subsequence, bisect-module, binary-search]
---
## Why you need it

> **Key idea:** the **longest increasing subsequence** is the longest rising pattern in one sequence, gaps allowed.

The café tracks how many cakes it sells each day. The owner wants to see how steady growth has
been: the longest list of days, in date order, where each day sold more than the one before. Other
days may come in between. This is the **longest increasing subsequence** (LIS). A DP table solves it
in O(n²), and a cleverer table with binary search solves it in O(n log n).

```python
>>> sales = [12, 9, 15, 11, 14, 10, 18, 16, 20, 13]
```

## A table of run lengths

> **Key idea:** `length[i]` is the longest rising run that **ends on day i**.

A rising run that ends on day i is either just day i, or a run ending on some earlier day j with
smaller sales, plus day i. So `length[i]` is 1 plus the largest `length[j]` over earlier days j with
`sales[j] < sales[i]`. The answer is the largest value anywhere in the table, since the best run can
end on any day:

```python
# lis.py
from bisect import bisect_left


def lis_slow(values: list[int]) -> int:
    """length[i]: the longest rising run that ends at values[i]. O(n²)."""
    length = [1] * len(values)
    for i in range(len(values)):
        for j in range(i):
            if values[j] < values[i]:
                length[i] = max(length[i], length[j] + 1)
    return max(length, default=0)
```

![Rising sales: one longest run and the length table](images/rising-sales.svg)

For these ten days the answer is 5: for example 9, 11, 14, 16, 20. Each day looks back at every
earlier day, so this is **O(n²)**.

## The tails trick

> **Key idea:** keep, for each run length, the **smallest last value** seen so far; that list stays **sorted**, so bisect can search it.

A run that ends on a small value is more useful than one of the same length that ends on a big
value: more later days can extend it. So keep a list `tails`, where `tails[k]` is the smallest last
value of any rising run of length k + 1 found so far.

`tails` is always sorted. A run of length k + 1 contains a run of length k ending on a smaller value,
so `tails[k - 1] < tails[k]`. For each new value v, `bisect_left` (lesson 8.3) finds the first tail
that's at least v:

- **No such tail.** v is bigger than every tail, so it extends the longest run. Append it.
- **Otherwise.** v can end a run of that length with a smaller last value. Replace that tail.

```python
# lis.py (continued)


def lis_fast(values: list[int]) -> int:
    """tails[k]: the smallest last value of any rising run of length k + 1. O(n log n)."""
    tails: list[int] = []
    for v in values:
        k = bisect_left(tails, v)
        if k == len(tails):
            tails.append(v)
        else:
            tails[k] = v
    return len(tails)
```

```python
>>> from lis import lis_slow, lis_fast
>>> sales = [12, 9, 15, 11, 14, 10, 18, 16, 20, 13]
>>> lis_slow(sales), lis_fast(sales)
(5, 5)
```

The length of `tails` is the answer, but `tails` itself isn't always a real run: at the end it's
`[9, 10, 13, 16, 20]`, and 13 came after 16. It only promises the lengths. Each value costs one
binary search, so the whole thing is **O(n log n)**.

## The race

> **Key idea:** for 5,000 days, the bisect version is **hundreds of times** faster.

```python
# lis_race.py
import random
import time

from lis import lis_fast, lis_slow

random.seed(1)
days = [random.randrange(1_000_000) for _ in range(5_000)]
for solve in (lis_slow, lis_fast):
    start = time.perf_counter()
    answer = solve(days)
    print(f"{solve.__name__}: {answer} in {time.perf_counter() - start:.4f} s")
```

`python lis_race.py` prints:

```text
lis_slow: 134 in 0.3390 s
lis_fast: 134 in 0.0004 s
```

Your times will differ, but the gap won't: 25 million comparisons against about 5,000 binary
searches.

## Try it

The owner decides that a day with the **same** sales as the day before still counts as steady. Write
`lis_steady(values)`, the longest run where each value is **at least** the previous one. One change
to `lis_fast` is enough: think about where an equal value should go in `tails`.

Check your work: `lis_steady([12, 12, 9, 12, 15])` is 4 (12, 12, 12, 15), while `lis_fast` gives 3
for the same list.

## Common mistakes

- **Returning `length[-1]`.** The longest run can end on any day; take the maximum.
- **Treating `tails` as the answer's values.** Only its length is guaranteed.
- **Using `bisect_right` for a strictly rising run.** Equal values would then extend a run.
- **Confusing subsequence with a run of consecutive days.** Consecutive days is a simpler, O(n),
  problem.

## Recap

- The LIS is the longest strictly rising subsequence, gaps allowed.
- `length[i]`, the longest run ending at i, gives an O(n²) table.
- `tails[k]`, the smallest end of a run of length k + 1, stays sorted.
- With bisect, each value is placed in O(log n), so the LIS takes O(n log n).
- For 5,000 days: 0.34 seconds against 0.0004 seconds.

**You now know three classic DP problems on sequences.** Next, chapter 22 explores every possible
choice, and learns to stop early, with backtracking.
