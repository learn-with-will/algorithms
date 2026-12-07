---
slug: binary-heaps
title: "Binary heaps"
topic: heaps
kind: task
summary: "A heap keeps the smallest item on top without sorting the rest: each parent is smaller than its children. It's a tree stored in a plain list."
goal: "Explain the heap property, move between a heap's tree drawing and its list, and check whether a list is a heap."
requires: [dynamic-arrays, sorting-in-python]
aliases: [binary-heap-properties, array-representation-of-heaps]
tags: [heaps, trees, priority-queue, lists]
related: [heap-operations, priority-queues, quickselect]
---
## Why you need it

> **Key idea:** the kitchen needs the **next** order, not all orders in order.

Orders come in with pickup times, and the kitchen always makes the one due soonest. Keeping the
list sorted costs O(n) for every new order, because items shift to make room (lesson 3.1). Scanning
for the earliest each time costs O(n) too. A **heap** keeps the earliest pickup on top, and both
adding an order and taking the next one cost only O(log n) (lesson 12.2).

## The heap property

> **Key idea:** in a **min-heap**, every parent is **no later** than its children.

A heap is a **binary tree**: each item, called a **node**, has at most two **children** below it,
the node at the top is the **root**, and a node with no children is a **leaf** (chapter 13 covers trees in full). A **min-heap** adds one
rule, the **heap property**: each node is smaller than or equal to its children. So the smallest
item is always at the root:

![A heap of seven pickup times as a tree](images/heap-tree-and-list.svg)

Notice what the rule does not say. 12:15 is on the left and 12:10 on the right; 12:40 sits a level
above 12:25. A heap is only partly ordered: each path from the root down gets later, but items in
different branches can be in any order. That's why it is cheaper to keep than a sorted list.

A **max-heap** is the same with the rule flipped: each parent is bigger, so the biggest item is at
the root.

## A tree stored in a list

> **Key idea:** number the nodes level by level; the children of position i are **2i + 1** and **2i + 2**.

A heap is always a **complete** tree: every level is full except possibly the last, which fills
from the left. That means there are no gaps, so the nodes can be numbered level by level, left to
right, and kept in a plain list. No objects and no links are needed:

| Relationship | Position |
|---|---|
| root | 0 |
| children of i | 2i + 1 and 2i + 2 |
| parent of i | (i − 1) // 2 |

```python
>>> pickups = ["12:05", "12:15", "12:10", "12:40", "12:20", "12:30", "12:25"]
>>> pickups[0]                # the root: the earliest pickup
'12:05'
>>> pickups[2 * 1 + 1], pickups[2 * 1 + 2]  # the children of position 1
('12:40', '12:20')
>>> pickups[(6 - 1) // 2]     # the parent of position 6
'12:10'
```

The times are strings, and `"12:05" < "12:10"` is true because strings compare character by
character. That works for times written with two digits each, like these.

A complete tree with n nodes has about log₂ n levels: 7 nodes fit in 3 levels, 1,000,000 in 20.
That height is why heap operations cost O(log n).

## Checking a heap

> **Key idea:** a list is a heap if **every item** is at least as big as its **parent**.

```python
# is_heap.py
def is_heap(items: list[str]) -> bool:
    """True if items is a min-heap: no item is smaller than its parent."""
    return all(items[(i - 1) // 2] <= items[i] for i in range(1, len(items)))


print(is_heap(["12:05", "12:15", "12:10", "12:40", "12:20", "12:30", "12:25"]))
print(is_heap(["12:05", "12:15", "12:10", "12:12"]))
print(is_heap(sorted(["12:40", "12:05", "12:20"])))
```

`python is_heap.py` prints:

```text
True
False
True
```

The second list fails because 12:12 at position 3 is earlier than its parent, 12:15 at position 1.
The third shows that every sorted list is a heap, though most heaps are not sorted. Python's `heapq`
module (lesson 12.3) works on plain lists in exactly this layout.

## Try it

Write `children_of(heap, i)`, which returns the children of position i as a list: two items, one,
or none if i is a leaf. Then write `is_max_heap(items)` for the flipped rule.

Check your work: on the pickup list above, `children_of(pickups, 2)` returns `['12:30', '12:25']`
and `children_of(pickups, 3)` returns `[]`. `is_max_heap([9, 7, 8, 3])` is `True` and
`is_max_heap([9, 7, 8, 8])` is `False`.

## Common mistakes

- **Expecting a heap to be sorted.** Only the root is guaranteed; use `sorted()` if you need order.
- **Using 2i and 2i + 1.** Those are the formulas for lists that start at position 1; Python's start at 0.
- **Comparing times like "9:05" and "12:10" as strings.** "9:05" is bigger because "9" > "1"; write
  times with two-digit hours, or use numbers.
- **Mixing up min-heap and max-heap.** `heapq` makes min-heaps unless you use its `_max` functions.

## Recap

- A min-heap keeps every parent no bigger than its children, so the smallest item is at the root.
- It is only partly ordered, which makes it cheaper to keep than a sorted list.
- A heap is a complete tree, stored level by level in a list.
- The children of position i are at 2i + 1 and 2i + 2; its parent is at (i − 1) // 2.
- With about log₂ n levels, its operations cost O(log n).

**You now know what a heap is and how it lives in a list.** Next, lesson 12.2 adds and removes
items while keeping the heap property.
