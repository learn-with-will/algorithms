---
slug: doubly-linked-lists
title: "Doubly linked lists"
topic: linked-structures
kind: task
summary: "Give every node a link back as well as forward, and close the chain around one empty sentinel node: removing a node you hold becomes O(1) with no special cases."
goal: "Build a doubly linked list with a sentinel node, remove any node you hold in O(1), and spot where Python uses the same design."
requires: [linked-lists]
aliases: [sentinel-nodes-for-edge-cases]
tags: [linked-lists, doubly-linked, sentinel, data-structures]
related: [linked-lists, lost-list-tail, queues]
---
## Why you need it

> **Key idea:** to unlink a node you must change the node **before** it.

A customer cancels order 1042 while it waits in the middle of the rail. With the singly linked rail
from lesson 4.1, you can't simply drop that node. The node *before* it has to point past it, and
nothing links back to that node, so you must walk from the head to find it: O(n).

This lesson gives every node a second link, pointing back, and adds one extra node that never
leaves. Together they make removal O(1) and remove every special case from the code.

## Two links per node

> **Key idea:** each node has a **prev** link and a **next** link.

In a **doubly linked list**, every node knows both of its neighbours. Holding any node, you can reach
the one before it in one step, so unlinking it is just two link changes: the node before points
forward past it, and the node after points back past it.

The price is memory: two links per node instead of one, and both must be kept right on every
change. Forget one and the chain reads differently forwards than backwards.

## Sentinel nodes

> **Key idea:** a **sentinel** is a dummy node that is always there, so no link is ever `None`.

The awkward cases in a linked list are at the edges: removing the head, removing the tail, adding to
an empty list. Each needs an `if`:

```python
# no_sentinel.py (excerpt)
    def remove(self, node: Node) -> None:
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
```

A sentinel removes those cases. It is one extra node that holds no order. Its `next` is the first
ticket and its `prev` is the last, so the nodes form a ring. An empty rail is just the sentinel
linked to itself:

![A ring of four nodes. The sentinel node links forward to 1041, 1041 to 1042, 1042 to 1043, and 1043 back to the sentinel. Every link also has a matching link in the other direction.](images/doubly-linked-sentinel.svg)

Now every real node has a real node on both sides, and the code has no `if` at all:

```python
# ring.py
class DNode:
    def __init__(self, order: int) -> None:
        self.order = order
        self.prev: DNode = self
        self.next: DNode = self


class Ring:
    """Tickets in a doubly linked ring with a sentinel."""

    def __init__(self) -> None:
        self.sentinel = DNode(0)  # holds no real order

    def insert_before(self, spot: DNode, order: int) -> DNode:
        node = DNode(order)
        node.prev = spot.prev
        node.next = spot
        spot.prev.next = node
        spot.prev = node
        return node

    def push_back(self, order: int) -> DNode:
        return self.insert_before(self.sentinel, order)
```

`push_back()` inserts before the sentinel, which is the same as after the last ticket. On an empty
rail, `spot.prev` is the sentinel itself, and the same four lines still work.

## Removing a node you hold

> **Key idea:** removal is O(1) only when you **hold** the node; finding it is still a walk.

```python
# ring.py (continued)
    def remove(self, node: DNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def orders(self) -> list[int]:
        result = []
        node = self.sentinel.next
        while node is not self.sentinel:
            result.append(node.order)
            node = node.next
        return result
```

To cancel order 1042 without a walk, the kitchen keeps a dict from order number to node. The dict
finds the node in O(1) and the ring unlinks it in O(1):

```python
# main.py
from ring import Ring

ring = Ring()
nodes = {}
for order in [1041, 1042, 1043]:
    nodes[order] = ring.push_back(order)
print(ring.orders())
ring.remove(nodes.pop(1042))  # order 1042 is cancelled
print(ring.orders())
ring.remove(nodes.pop(1041))
ring.remove(nodes.pop(1043))
print(ring.orders(), ring.sentinel.next is ring.sentinel)
```

`python main.py` prints:

```text
[1041, 1042, 1043]
[1041, 1043]
[] True
```

After the last removal the sentinel points at itself again: the rail is empty and ready for more.

> **You might think:** a doubly linked list makes finding an order fast.
>
> **Actually:** finding a value is still O(n). The O(1) part is unlinking a node you already have,
> which is why the dict of nodes matters.

## Where Python uses it

> **Key idea:** the standard library pairs **dicts** with doubly linked rings to get O(1) reordering.

A dict plus a doubly linked list is a classic pair. The dict finds an entry; the links keep entries
in order and let one move or leave in O(1). The pure-Python `OrderedDict` in the standard library
keeps its keys in a circular doubly linked list with a sentinel. The pure-Python version of
`functools.lru_cache` does the same to track which result was used least recently.

`collections.deque` is a doubly linked list too, but of *blocks*. In CPython each block holds 64
items, which keeps the links few and the items close together in memory. You'll use it in lesson 5.2 for
orders waiting their turn. Note that `deque.remove(x)` still searches for `x`, so it is O(n).

## Try it

A ticket gets bumped to the end of the rail. Add `move_to_back(node)` to `Ring`: unlink the node and
link the *same* node back in just before the sentinel, without creating a new `DNode`.

Check your work: with orders 1041, 1042 and 1043, `move_to_back(nodes[1041])` gives
`[1042, 1043, 1041]`. Moving the node that is already last leaves the order unchanged.

## Common mistakes

- **Updating only one direction.** Every insert or removal changes both a `next` and a `prev`.
- **Overwriting `spot.prev` too early.** In `insert_before()`, link `spot.prev.next` first.
- **Treating the sentinel as a ticket.** Walks start at `sentinel.next` and stop at the sentinel.
- **Expecting O(1) search.** Keep a dict of nodes if you need to find them quickly.

## Recap

- A doubly linked node has `prev` and `next`, so any node you hold can be unlinked in O(1).
- A sentinel node closes the list into a ring and removes the empty, head and tail special cases.
- An empty ring is the sentinel linked to itself.
- A dict of nodes plus a doubly linked ring gives O(1) find, move and remove.
- `OrderedDict`, `lru_cache` and `deque` use doubly linked structures inside.

**You now know how a doubly linked list with a sentinel works.** Next, lesson 4.3 fixes a rail that
loses all but one ticket when it is reversed.
