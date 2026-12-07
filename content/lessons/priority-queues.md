---
slug: priority-queues
title: "Priority queues with heapq"
topic: heaps
kind: task
summary: "A priority queue hands out the most urgent item first. Python's heapq runs one on a plain list: tuples for tie-breaks, nlargest, merge, and max-heaps from 3.14."
goal: "Run a priority queue with heapq using tuples and tie-breakers, find top items with nlargest, merge sorted streams, and use the max-heap functions."
requires: [heap-operations]
aliases: [heapsort-and-heapq-module]
tags: [heaps, heapq, priority-queue, heapsort]
related: [heap-operations, quickselect, project-kitchen-queue]
---
## Why you need it

> **Key idea:** a **priority queue** serves the most urgent item first, not the oldest.

A queue (lesson 5.2) serves orders in the order they arrived. The kitchen wants something else: the
order with the earliest pickup time, whenever it came in. That's a **priority queue**, and a heap
is how it's built. You won't write your own: Python's **`heapq`** module provides the push, pop and
build functions from lesson 12.2, written in C, working on a plain list.

## The kitchen's queue

> **Key idea:** push **tuples**; Python compares them field by field, so the first field is the priority.

Each order goes on the heap as a tuple `(pickup, number, item)`. Tuples compare by their first
field, then the second if the first fields tie, and so on, so the earliest pickup comes out first:

```python
# kitchen.py
import heapq

orders = [("12:20", "latte"), ("12:05", "scone"), ("12:20", "mocha"), ("12:10", "chai")]
queue: list[tuple[str, int, str]] = []
for number, (pickup, item) in enumerate(orders, start=1):
    heapq.heappush(queue, (pickup, number, item))

while queue:
    pickup, number, item = heapq.heappop(queue)
    print(pickup, f"#{number}", item)
```

`python kitchen.py` prints:

```text
12:05 #2 scone
12:10 #4 chai
12:20 #1 latte
12:20 #3 mocha
```

The order number is the **tie-breaker**. The latte and the mocha share a pickup time, so their
numbers decide, and the order placed first is made first. Without it, a tie would compare the next
field, and if that can't be compared, `heappush()` fails:

```python
>>> import heapq
>>> queue = [("12:20", {"item": "latte"})]
>>> heapq.heappush(queue, ("12:20", {"item": "mocha"}))
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

A running counter as the second field fixes it for good: no two entries ever reach the third field.
`queue.PriorityQueue`, for programs with several threads, is built on `heapq` too.

## The top few, and merging

> **Key idea:** **`nlargest()`** and **`nsmallest()`** find the top k in O(n log k); **`merge()`** joins sorted streams.

The owner wants the three best sellers. Sorting all the counts works, but `heapq.nlargest()` keeps
only a heap of size k as it scans, so it costs O(n log k):

```python
>>> import heapq
>>> sold = {"latte": 41, "scone": 17, "mocha": 29, "chai": 33, "brownie": 12}
>>> heapq.nlargest(3, sold, key=sold.get)
['latte', 'chai', 'mocha']
```

`collections.Counter.most_common(3)` calls `nlargest()` for you. For a large k, close to n, plain
`sorted()` is just as good.

Each branch keeps its own log of order times, already sorted. `heapq.merge()` joins sorted inputs
lazily, holding one item from each input in a small heap:

```python
>>> import heapq
>>> list(heapq.merge(["09:02", "09:15", "10:40"], ["09:05", "09:30"]))
['09:02', '09:05', '09:15', '09:30', '10:40']
```

## Max-heaps, and heapsort

> **Key idea:** since Python **3.14**, `heapq` has **`_max`** versions of its functions for max-heaps.

`heapq` makes min-heaps. Until Python 3.13 the usual trick for a max-heap was to push negated
numbers and negate them again on the way out. Python 3.14 added `heapify_max()`,
`heappush_max()`, `heappop_max()`, `heapreplace_max()` and `heappushpop_max()`:

```python
>>> import heapq
>>> totals = [320, 450, 290, 680]
>>> heapq.heapify_max(totals)
>>> heapq.heappop_max(totals), totals[0]
(680, 450)
```

Popping everything from a heap gives the items in order, and that's a sort called **heapsort**:

```python
# heapsort.py
import heapq


def heapsort(items: list[int]) -> list[int]:
    heap = list(items)
    heapq.heapify(heap)  # O(n)
    return [heapq.heappop(heap) for _ in range(len(heap))]  # n pops, O(log n) each
```

It is O(n log n) in every case, like merge sort. The classic version works inside the list with a
max-heap and needs no extra memory, but it isn't stable, and it jumps around the list in a way that
makes it slower than merge sort or quicksort in practice. Its real value is the heap underneath.

## Try it

Write `k_earliest(times, k)`, which returns the k earliest pickup times, sorted, while keeping at
most k times in memory. Keep a max-heap of the k earliest so far: while it's not full, push with
`heappush_max()`; after that, use `heappushpop_max()`, which pushes the new time and pops the
latest. This is how `nsmallest()` gets its O(n log k).

Check your work: `k_earliest(["12:40", "12:05", "12:30", "12:10", "12:55", "12:20"], 3)` returns
`['12:05', '12:10', '12:20']`, and `k_earliest(["12:40"], 3)` returns `['12:40']`.

## Common mistakes

- **Pushing tuples without a tie-breaker.** Ties fall through to fields that may not compare.
- **Reading `queue[1]` as the second most urgent.** Only `queue[0]` is guaranteed; the second is
  one of its children.
- **Using the negation trick on strings.** You can't negate `"12:05"`; use the `_max` functions on
  Python 3.14 or later.
- **Sorting everything to get the top 3.** `nlargest(3, …)` does less work.

## Recap

- A priority queue serves the most urgent item first; a heap implements it.
- `heapq` works on a plain list: `heappush()`, `heappop()`, `heapify()`.
- Push tuples like `(priority, counter, item)`; the counter breaks ties.
- `nlargest()` and `nsmallest()` find the top k in O(n log k); `merge()` joins sorted inputs.
- Python 3.14 added `heapify_max()`, `heappush_max()`, `heappop_max()` and friends.
- Heapsort is O(n log n) in every case, but slower in practice than merge sort or quicksort.

**You now know how to use a priority queue, and chapter 12 is done.** Next, chapter 13 looks at
trees in their own right, starting with ways to walk through one.
