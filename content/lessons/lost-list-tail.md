---
slug: lost-list-tail
title: "A reversed list that loses its tail"
topic: linked-structures
kind: troubleshoot
summary: "Reversing the ticket rail leaves only one ticket: a link was overwritten before it was saved. Three pointers fix it, and a loop avoids RecursionError."
goal: "Recognise a link overwritten too early, reverse a linked list in place with three pointers, and avoid RecursionError on long lists."
requires: [linked-lists]
aliases: [reversing-a-linked-list]
tags: [fix-it, linked-lists, reversal, pointers]
related: [linked-lists, doubly-linked-lists, call-stack]
---
## What you see

> **Key idea:** after reversing, the rail holds **one** ticket and the rest are gone.

At closing time the kitchen wants the rail in reverse order. Someone writes a `reverse()` function
next to `rail.py` from lesson 4.1:

```python
# reverse_bug.py
from rail import Node, Rail


def reverse(rail: Rail) -> None:
    prev: Node | None = None
    current = rail.head
    while current is not None:
        current.next = prev
        prev = current
        current = current.next
    rail.head = prev


rail = Rail()
for order in [1044, 1043, 1042, 1041]:
    rail.push_front(order)
print("before:", rail.orders())
reverse(rail)
print("after: ", rail.orders())
```

`python reverse_bug.py` prints:

```text
before: [1041, 1042, 1043, 1044]
after:  [1041]
```

No error, no warning. Three tickets have simply vanished, and the loop stopped after one turn.

## Why it happens

> **Key idea:** the code **overwrites** `current.next` before saving where it pointed.

Follow the first turn of the loop. `current` is node 1041, whose `next` is 1042.

1. `current.next = prev` makes 1041 point to `None`. The only link to 1042 is now gone.
2. `prev = current` moves `prev` to 1041.
3. `current = current.next` reads 1041's `next`, which is now `None`, so the loop ends.

The head becomes 1041, which points to `None`. Nodes 1042, 1043 and 1044 still exist for a moment,
but nothing refers to them any more, so Python frees them. A linked list is only as good as its
links: lose one and everything after it is lost too.

## How to fix it

> **Key idea:** **save** the next node first, then turn the link around.

Use a third name, `after`, to remember the rest of the rail before changing the link:

```python
# reverse_fixed.py
from rail import Node, Rail


def reverse(rail: Rail) -> None:
    prev: Node | None = None
    current = rail.head
    while current is not None:
        after = current.next  # save the rest of the rail first
        current.next = prev
        prev = current
        current = after
    rail.head = prev


rail = Rail()
for order in [1044, 1043, 1042, 1041]:
    rail.push_front(order)
reverse(rail)
print("after:", rail.orders())
```

`python reverse_fixed.py` prints:

```text
after: [1044, 1043, 1042, 1041]
```

At every moment, `prev` holds the part already reversed and `current` the part still to go:

![Four ticket nodes being reversed. 1042 now points back to 1041, which points to None. prev is on 1042, current is on 1043, and 1043 still points forward to 1044.](images/reverse-three-pointers.svg)

| After turn | prev part (reversed) | current part (to do) |
|---|---|---|
| 0 | empty | 1041, 1042, 1043, 1044 |
| 1 | 1041 | 1042, 1043, 1044 |
| 2 | 1042, 1041 | 1043, 1044 |
| 4 | 1044, 1043, 1042, 1041 | empty |

Each node is visited once and no new nodes are made: O(n) time and O(1) extra memory.

A version that calls itself once per node is shorter, but it fails on long rails. 5,000 tickets go
past Python's default limit of 1,000 nested calls and stop with
`RecursionError: maximum recursion depth exceeded`. Lesson 7.2 explains that limit. For linked
lists of unknown length, use the loop.

The same save-then-relink habit solves
[LeetCode #24: Swap Nodes in Pairs](https://learn-with-will.github.io/coding-problems/lesson/swap-nodes-in-pairs)
and
[LeetCode #25: Reverse Nodes in k-Group](https://learn-with-will.github.io/coding-problems/lesson/reverse-nodes-in-k-group).

## Recap

- Reversal broke because a link was overwritten before the node it pointed to was saved.
- Lose one link and every node after it is lost.
- Three names fix it: `prev` (reversed part), `current`, and `after` (saved before the change).
- In-place reversal is O(n) time and O(1) extra memory.
- A function that calls itself once per node hits `RecursionError` on long lists; a loop doesn't.

**You now know how to reverse a linked list safely.** Next, lesson 5.1 builds a structure
that only ever works at one end.
