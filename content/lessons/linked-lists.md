---
slug: linked-lists
title: "Linked lists"
topic: linked-structures
kind: task
summary: "A linked list is a chain of nodes, each pointing to the next. Adding or removing at the front is O(1), but reaching item i means walking i links."
goal: "Build a singly linked list of nodes, walk it, add and remove at the front in O(1), and compare it with a Python list."
requires: [arrays]
aliases: [singly-linked-list-nodes, linked-list-insert-and-delete]
tags: [linked-lists, nodes, data-structures]
related: [doubly-linked-lists, lost-list-tail, stacks]
---
## Why you need it

> **Key idea:** a list that never has to **shift** its items can add at the front for free.

In the kitchen, order tickets hang on a rail. A rush ticket gets clipped at the front, and a
finished ticket comes off the front. Lesson 3.1 showed that a Python list is bad at exactly this:
`insert(0, x)` and `pop(0)` shift every other item.

A **linked list** stores items a different way. Nothing sits side by side, so nothing ever has to
shift. You trade away fast indexing to get it, and this lesson shows both sides of that trade.

## Nodes and links

> **Key idea:** each **node** holds one item and a **link** to the next node.

A linked list is a chain of small objects called **nodes**. Each node stores one value (here an
order number) and a reference to the next node. The last node's link is `None`, which marks the
end. The list itself only needs to remember its first node, the **head**:

![A chain of three nodes: head points to 1041, 1041 points to 1042, 1042 points to 1043, and 1043 points to None.](images/linked-list-chain.svg)

The nodes can live anywhere in memory; only the links tie them together. In Python a node is a
small class:

```python
# rail.py
class Node:
    def __init__(self, order: int) -> None:
        self.order = order
        self.next: Node | None = None


class Rail:
    """The kitchen's ticket rail as a singly linked list."""

    def __init__(self) -> None:
        self.head: Node | None = None

    def push_front(self, order: int) -> None:
        node = Node(order)
        node.next = self.head
        self.head = node

    def pop_front(self) -> int:
        if self.head is None:
            raise IndexError("pop from an empty rail")
        node = self.head
        self.head = node.next
        return node.order
```

The annotation `Node | None` inside `__init__` is a note for the type checker, so it can name the
class that is still being defined.

## Adding and removing at the front

> **Key idea:** changing the front means changing **two links**, however long the list is.

`push_front()` makes a new node, points it at the current head, and makes it the new head. Nothing
else in the chain is touched. `pop_front()` moves the head to the second node and returns the
first node's order. Both are **O(1)**: the same few steps for a rail of three tickets or three
thousand.

Watch the order of the two lines in `push_front()`. The new node must take the old head
*before* `self.head` is overwritten; swap them and the new node points at itself and the rest of
the rail is lost. Lesson 4.3 is all about that kind of mistake.

## Walking the list

> **Key idea:** to reach a node you have to **follow** the links from the head, one by one.

There are no slot numbers, so reading "the fifth ticket" means starting at the head and following
four links. Walking the whole chain is the basic loop of every linked-list algorithm:

```python
# rail.py (continued)
    def orders(self) -> list[int]:
        result = []
        node = self.head
        while node is not None:
            result.append(node.order)
            node = node.next
        return result

    def insert_after(self, existing: Node, order: int) -> None:
        node = Node(order)
        node.next = existing.next
        existing.next = node
```

`insert_after()` is O(1) too, but only once you already *have* the node to insert after. Finding
that node by its order number is a walk: O(n).

```python
# main.py
from rail import Rail

rail = Rail()
for order in [1043, 1042, 1041]:
    rail.push_front(order)
print(rail.orders())
assert rail.head is not None
rail.insert_after(rail.head, 1099)
print(rail.orders())
print("done:", rail.pop_front(), "left:", rail.orders())
```

`python main.py` prints:

```text
[1041, 1042, 1043]
[1041, 1099, 1042, 1043]
done: 1041 left: [1099, 1042, 1043]
```

Pushing 1043, then 1042, then 1041 onto the front leaves them in the order 1041, 1042, 1043. The
`assert` tells the type checker that the rail isn't empty, so `rail.head` is a `Node`.

## Linked list or Python list

> **Key idea:** pick the structure whose **cheap** operations are the ones you do most.

| Operation | Python list | Linked list |
|---|---|---|
| read item i | O(1) | O(i) |
| add or remove at the front | O(n) | O(1) |
| add after a node you hold | O(n) | O(1) |
| add at the end | O(1) amortized | O(n), or O(1) with a tail reference |
| find a value | O(n) | O(n) |
| memory per item | one reference | a whole node object |

In everyday Python you will rarely write a linked list. `collections.deque` (lesson 5.2) already
gives O(1) work at both ends. For almost everything else a list is faster, because its slots sit
together in memory. You still need the idea: trees (chapter 13) are built from linked nodes, and
reasoning about links is the skill that chapter relies on.

More practice with links:
[LeetCode #21: Merge Two Sorted Lists](https://learn-with-will.github.io/coding-problems/lesson/merge-two-sorted-lists)
and
[LeetCode #19: Remove Nth Node From End of List](https://learn-with-will.github.io/coding-problems/lesson/remove-nth-node-from-end-of-list).

## Try it

Adding at the end of the rail is O(n): you must walk to the last node first.

1. Add a `tail` attribute to `Rail` that always refers to the last node (or `None`).
2. Write `push_back(order)` in O(1) using `tail`.
3. Update `push_front()` and `pop_front()` so `tail` stays right, including when the rail becomes
   empty or gets its first node.

Check your work: pushing 1041 and 1042 to the back, then 1040 to the front, gives
`[1040, 1041, 1042]`; popping the front three times empties the rail, and a `push_back(1050)`
after that gives `[1050]`.

## Common mistakes

- **Overwriting a link before using it.** In `push_front()`, set `node.next` before `self.head`.
- **Forgetting the empty list.** `self.head` can be `None`; every method must handle that.
- **Treating `insert_after()` as a search.** It is O(1) only if you already hold the node.
- **Using a linked list where a Python list fits.** For indexing and appending, a list wins.

## Recap

- A linked list is a chain of nodes; each node holds an item and a link to the next.
- The list remembers only its head; the last node links to `None`.
- Adding or removing at the front changes two links: O(1).
- Reaching item i, or finding a value, means walking the links: O(n).
- In Python, `deque` covers most linked-list jobs; the node idea returns in trees and graphs.

**You now know how a singly linked list works.** Next, lesson 4.2 adds a second link to every node
so items can leave from the middle in O(1).
