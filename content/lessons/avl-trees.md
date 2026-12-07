---
slug: avl-trees
title: "AVL trees"
topic: self-balancing-trees
kind: task
summary: "An AVL tree keeps both sides of every node within one level, fixing any break with rotations. Sorted input can't hurt it: its height stays O(log n)."
goal: "Track heights and balance factors, fix the four unbalanced cases with rotations, and explain why an AVL tree's height stays below about 1.44 log₂ n."
requires: [tree-rotations]
aliases: [avl-tree-balance-factor, avl-rebalancing-four-cases]
tags: [trees, avl-tree, balance, rotations]
related: [tree-rotations, red-black-trees, unbalanced-tree]
---
## Why you need it

> **Key idea:** an AVL tree **checks its balance after every insert** and rotates as soon as it slips.

Lesson 13.4's tree turned into a line because nothing watched its shape. An **AVL tree**, named after
its inventors Adelson-Velsky and Landis (1962), watches every node. After each insert it walks back
up the path it came down, and wherever one side has grown two levels taller than the other, it
rotates. Load the 2,000 sorted prices from lesson 13.4 into an AVL tree, and its height is 10, not
1,999.

## Heights and balance factors

> **Key idea:** each node stores its **height**; its **balance factor** is left height minus right height.

A node's **balance factor** is the height of its left subtree minus the height of its right one. An
AVL tree allows −1, 0 or 1 at every node. To get the factor cheaply, every node stores its own height,
and an empty subtree counts as −1 (lesson 13.1's convention):

```python
# avl.py
from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: Node | None = None
    right: Node | None = None
    height: int = 0  # a leaf has height 0


def height(node: Node | None) -> int:
    return node.height if node else -1


def update(node: Node) -> None:
    node.height = 1 + max(height(node.left), height(node.right))


def balance(node: Node) -> int:
    """Left height minus right height: -1, 0 or 1 in a balanced node."""
    return height(node.left) - height(node.right)
```

The rotations from lesson 14.1 now also update the two heights they change, lower node first:

```python
# avl.py (continued)


def rotate_right(node: Node) -> Node:
    top = node.left
    assert top is not None
    node.left = top.right
    top.right = node
    update(node)
    update(top)
    return top


def rotate_left(node: Node) -> Node:
    top = node.right
    assert top is not None
    node.right = top.left
    top.left = node
    update(node)
    update(top)
    return top
```

## The four cases

> **Key idea:** a balance factor of **+2 or −2** means one of four shapes, and each has a fixed rotation.

When a node reaches +2 (left too tall) or −2 (right too tall), look one step further down the tall
side. Either the tall part continues in a straight line or it zig-zags:

![The four unbalanced shapes and their fixes](images/avl-four-cases.svg)

| Case | Node | Tall child | Fix |
|---|---|---|---|
| left-left | +2 | leans left or level | rotate right at the node |
| right-right | −2 | leans right or level | rotate left at the node |
| left-right | +2 | leans right | rotate left at the child, then right at the node |
| right-left | −2 | leans left | rotate right at the child, then left at the node |

In code, the two zig-zag cases first turn into straight ones:

```python
# avl.py (continued)


def rebalance(node: Node) -> Node:
    update(node)
    if balance(node) > 1:  # left side too tall
        assert node.left is not None
        if balance(node.left) < 0:  # left-right case: first make it left-left
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if balance(node) < -1:  # right side too tall
        assert node.right is not None
        if balance(node.right) > 0:  # right-left case: first make it right-right
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node
```

Insert is lesson 13.2's insert, written recursively so that every node on the path gets rebalanced
on the way back up:

```python
# avl.py (continued)


def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)
    return rebalance(node)
```

Recursion is safe here, because the tree's height, and so the recursion depth, stays O(log n).

## How tall can it get?

> **Key idea:** an AVL tree's height is **at most about 1.44 log₂ n**, whatever the insert order.

```python
# avl_heights.py
import random

from avl import Node, insert

random.seed(14)
for n in (2_000, 100_000):
    for label, keys in (("sorted", list(range(n))), ("shuffled", random.sample(range(n), n))):
        root: Node | None = None
        for key in keys:
            root = insert(root, key)
        assert root is not None
        print(f"{n:>7,} {label:>8}: height {root.height}")
```

`python avl_heights.py` prints something like:

```text
  2,000   sorted: height 10
  2,000 shuffled: height 12
100,000   sorted: height 16
100,000 shuffled: height 19
```

log₂ 2000 is about 11 and log₂ 100,000 about 16.6, so these trees are close to the best possible. Why
can't any order do much worse? Picture the thinnest AVL tree of height h. To use as few nodes as
possible, one subtree has height h − 1 and the other h − 2. Those subtrees are thinnest trees too, so
for heights 0, 1, 2, 3, … the smallest sizes are 1, 2, 4, 7, 12, 20, 33, …, each the sum of the two
before it plus one. Each is roughly 1.6 times the one before.
Turning that round, a tree of n nodes can't be taller than about 1.44 log₂ n. For a million items
that's at most 28 levels.

Each insert does at most one single or double rotation, then the heights above it stop changing.
Deleting works the same way, rebalancing on the way back up, but it may need a rotation at several
levels: still O(log n).

## Try it

Write `check_avl(node)`, which returns the height of a tree and raises `AssertionError` if any node's
stored height is wrong or its balance factor is outside −1 to 1. Use it on a tree built from 1,000
shuffled keys, then on one built from 1,000 sorted keys.

Check your work: both pass, and `check_avl(None)` returns −1. Then remove the `rebalance()` call from
`insert()` and confirm `check_avl()` fails on sorted keys.

## Common mistakes

- **Updating heights top-down.** Update the lower node first; its new height feeds the upper one.
- **Fixing a zig-zag with one rotation.** Look at the tall child's balance to choose a double
  rotation.
- **Rebalancing only the new node's parent.** Every node on the path back to the root may need
  checking.
- **Writing your own for production.** In Python, a sorted list with `bisect` or a third-party
  package (lesson 14.3) is usually the better choice.

## Recap

- An AVL tree keeps every node's balance factor (left height minus right height) at −1, 0 or 1.
- Each node stores its height, so balance factors are O(1) to compute.
- A factor of ±2 is one of four cases: two straight ones (one rotation) and two zig-zags (two).
- Insert rebalances every node on the path back up; each insert needs at most one fix.
- The height stays at most about 1.44 log₂ n, so search, insert and delete are O(log n).

**You now know how an AVL tree keeps itself balanced.** Next, lesson 14.3 looks at red-black trees,
the balanced tree most libraries choose.
