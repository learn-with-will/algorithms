---
slug: heap-operations
title: "Heap operations"
topic: heaps
kind: task
summary: "Push adds an item at the end and sifts it up; pop moves the last item to the top and sifts it down. Both are O(log n), and building a heap is O(n)."
goal: "Push and pop on a heap with sift up and sift down in O(log n), and build a heap from a list in O(n)."
requires: [binary-heaps]
aliases: [sift-up-and-sift-down, linear-time-build-heap]
tags: [heaps, sift-up, sift-down, heapify]
related: [binary-heaps, priority-queues]
---
## Why you need it

> **Key idea:** each change to a heap touches only **one path** from top to bottom.

A heap is only useful if it stays a heap while orders arrive and leave. Both changes break the heap
property in one place, then repair it by swapping along a single path between the root and a leaf.
That path is about log₂ n long, so pushing and popping cost **O(log n)**, even with a million
orders waiting.

## Push: sift up

> **Key idea:** append the new item, then **swap it with its parent** while it's earlier.

The new item goes at the end of the list, the next free spot in the bottom level, so the tree stays
complete. It may be earlier than its parent, so it **sifts up**: swap with the parent until the
parent is no later, or it reaches the root:

![Pushing 12:08 onto the heap, step by step](images/heap-push-steps.svg)

```python
# heap.py
def sift_up(heap: list[str], i: int) -> None:
    """Move heap[i] up while it is smaller than its parent."""
    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] <= heap[i]:
            break
        heap[parent], heap[i] = heap[i], heap[parent]
        i = parent


def push(heap: list[str], item: str) -> None:
    heap.append(item)
    sift_up(heap, len(heap) - 1)
```

Each swap moves up one level, and there are about log₂ n levels: O(log n).

## Pop: sift down

> **Key idea:** move the **last** item to the top, then swap it with its **earlier child** while it's later.

The root is the answer, but removing it leaves a hole at the top. Fill it with the last item,
which keeps the tree complete, then **sift down**: swap it with the earlier of its two children until
neither child is earlier:

![Popping the heap, step by step](images/heap-pop-steps.svg)

It must swap with the earlier child. Swapping with the later one would put a later time above an
earlier one, breaking the heap property at once.

```python
# heap.py (continued)


def sift_down(heap: list[str], i: int) -> None:
    """Move heap[i] down while a child is smaller, swapping with the smaller child."""
    n = len(heap)
    while True:
        smallest = i
        for child in (2 * i + 1, 2 * i + 2):
            if child < n and heap[child] < heap[smallest]:
                smallest = child
        if smallest == i:
            return
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest


def pop(heap: list[str]) -> str:
    """Remove and return the smallest item. The heap must not be empty."""
    last = heap.pop()
    if not heap:
        return last
    top, heap[0] = heap[0], last  # take the root, fill the hole with the last item
    sift_down(heap, 0)
    return top
```

```python
>>> from heap import push, pop
>>> heap: list[str] = []
>>> for time in ["12:20", "12:40", "12:05", "12:30", "12:10"]:
...     push(heap, time)
>>> heap
['12:05', '12:10', '12:20', '12:40', '12:30']
>>> [pop(heap) for _ in range(5)]
['12:05', '12:10', '12:20', '12:30', '12:40']
```

The list itself isn't sorted, but popping repeatedly hands the times back in order.

## Building a heap in O(n)

> **Key idea:** sift down every parent, **last first**; most nodes are near the bottom and barely move.

To turn a whole list of orders into a heap, you could push them one at a time: n pushes at O(log n)
each, O(n log n). There's a faster way. Leaves are already tiny heaps, so start at the last parent
and sift each parent down, working back to the root:

```python
# heap.py (continued)


def build_heap(items: list[str]) -> None:
    """Turn items into a heap in place: sift down every parent, last one first."""
    for i in range(len(items) // 2 - 1, -1, -1):
        sift_down(items, i)
```

Why is it O(n)? Half the nodes are leaves and don't move. A quarter sit one level up and move at
most 1 level; an eighth move at most 2; and so on. The total, n/4 × 1 + n/8 × 2 + n/16 × 3 + …, stays
below n. Only the few nodes near the top can move far.

```python
# build_race.py
import time

from heap import build_heap, push

tickets = [f"{i:07}" for i in range(1_000_000, 0, -1)]  # the latest arrive first
start = time.perf_counter()
heap = list(tickets)
build_heap(heap)
print(f"build_heap: {time.perf_counter() - start:.2f} s")
start = time.perf_counter()
pushed: list[str] = []
for ticket in tickets:
    push(pushed, ticket)
print(f"push each:  {time.perf_counter() - start:.2f} s")
```

`python build_race.py` prints something like:

```text
build_heap: 0.14 s
push each:  0.89 s
```

With tickets arriving latest first, every push sifts its ticket all the way up: about 18 swaps each
when counted, against about 1 per item for `build_heap()`. Python's `heapq.heapify()` uses the same
bottom-up method.

## Try it

Write `replace_top(heap, item)`, which pops the earliest time and pushes a new one in a single step:
put the new item at the root and sift it down. It should return the old root. This is how
`heapq.heapreplace()` works, and it costs one sift instead of two.

Check your work: on the heap `['12:05', '12:10', '12:20', '12:40', '12:30']`,
`replace_top(heap, '12:25')` returns `'12:05'` and leaves `['12:10', '12:25', '12:20', '12:40', '12:30']`.

## Common mistakes

- **Popping with `heap.pop(0)`.** That removes the root but shifts every item, which breaks the
  parent–child positions.
- **Swapping with any smaller child.** Sift down must pick the smaller of the two children.
- **Building with pushes when you have the list already.** `build_heap()` or `heapq.heapify()` is
  O(n) instead of O(n log n).
- **Sifting parents first to last when building.** Lower parents must be heaps before their
  ancestors sift down onto them.

## Recap

- Push appends the item and sifts it up past later parents: O(log n).
- Pop returns the root, moves the last item to the top and sifts it down: O(log n).
- Sift down always swaps with the smaller child.
- Building a heap bottom-up, last parent first, takes O(n), because most nodes barely move.
- `heapq.heappush()`, `heappop()` and `heapify()` do exactly this, in C.

**You now know how a heap stays a heap.** Next, lesson 12.3 puts Python's `heapq` to work in the
kitchen.
