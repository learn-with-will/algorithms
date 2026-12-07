---
slug: unbalanced-tree
title: "A tree that turned into a list"
topic: search-trees
kind: troubleshoot
summary: "Load the menu cheapest first and the search tree becomes a line: height n − 1, searches 30–50 times slower, listing it hits RecursionError. Shuffle or rebuild."
goal: "Explain why sorted input makes a search tree degenerate, measure the damage, and fix it by shuffling, rebuilding it balanced, or choosing another structure."
requires: [binary-search-trees, call-stack]
aliases: [bst-degeneration-to-linked-list]
tags: [fix-it, binary-search-tree, height, balance]
related: [binary-search-trees, tree-rotations, avl-trees]
---
## What you see

> **Key idea:** the **same** 2,000 items, the **same** code, and searches are **30–50 times** slower.

The café's full price list, 2,000 items, is loaded into the search tree from lesson 13.2. One
morning it's loaded from a file that's already sorted by price, and everything slows down. This
script loads the items in a random order and then in sorted order, measures the height of each
tree, and times a search for every price:

```python
# tree_height.py
from collections import deque

from bst import Item


def height(root: Item | None) -> int:
    """The depth of the deepest node, found level by level (no recursion)."""
    levels = -1
    queue = deque([root] if root else [])
    while queue:
        levels += 1
        for _ in range(len(queue)):  # one whole level
            node = queue.popleft()
            queue.extend(child for child in (node.left, node.right) if child)
    return levels
```

```python
# slow_menu.py
import random
import time

from bst import insert, search
from tree_height import height

random.seed(4)
prices = list(range(100, 2100))  # 2,000 items, from 1.00 to 20.99
for label, order in (("shuffled", random.sample(prices, len(prices))), ("sorted", prices)):
    root = None
    for price in order:
        root = insert(root, price, f"item {price}")
    start = time.perf_counter()
    for price in prices:
        search(root, price)
    seconds = time.perf_counter() - start
    print(f"{label:>8}: height {height(root):4}, 2,000 searches in {seconds:.3f} s")
```

`python slow_menu.py` prints something like:

```text
shuffled: height   25, 2,000 searches in 0.001 s
  sorted: height 1999, 2,000 searches in 0.033 s
```

Loading the sorted file also takes far longer, and printing the menu with `in_order()` crashes:

```text
    yield from in_order(node.left)
               ~~~~~~~~^^^^^^^^^^^
RecursionError: maximum recursion depth exceeded
```

## Why it happens

> **Key idea:** a search tree's shape comes from the **order** items arrive in; sorted order builds a **line**.

Each new price in a sorted file is bigger than every price already in the tree, so `insert()` goes
right at every node and hangs it at the very bottom:

![Six items inserted in price order form a line](images/bst-degenerate.svg)

The tree has turned into a linked list (lesson 4.1) with an unused left link in every node. Its
height is n − 1, so:

- each search walks on average 1,000 nodes instead of about 12, which is O(n), not O(log n);
- building it costs 1 + 2 + … + n steps, which is O(n²);
- any recursive walk goes 2,000 calls deep and passes Python's limit of 1000 (lesson 7.2).

Nothing in the code is wrong. The search tree rule allows this shape; it just doesn't prevent it.
Reverse-sorted input does the same thing to the left, and nearly sorted input (a price list with a
few new items at the end) comes close.

## How to fix it

> **Key idea:** control the **shape**: shuffle the input, rebuild from the middle, or use a tree that balances itself.

**1. Shuffle before loading.** In a random order, the tree's height stays near a small multiple of
log₂ n: 25 for 2,000 items above. It's a one-line fix, `random.shuffle(items)`, when you load all the
items at once.

**2. Rebuild a balanced tree from sorted data.** If the items are already sorted, that's an
advantage. Make the middle item the root, then build the left half and the right half the same way:

```python
# balanced.py
from bst import Item


def build_balanced(items: list[tuple[int, str]]) -> Item | None:
    """Build a tree from (price, name) pairs sorted by price: the middle one becomes the root."""
    if not items:
        return None
    mid = len(items) // 2
    price, name = items[mid]
    return Item(price, name, build_balanced(items[:mid]), build_balanced(items[mid + 1:]))
```

```python
# fixed_menu.py
import time

from balanced import build_balanced
from bst import in_order, search
from tree_height import height

items = [(price, f"item {price}") for price in range(100, 2100)]  # sorted by price
root = build_balanced(items)
start = time.perf_counter()
for price, _ in items:
    search(root, price)
print(f"height {height(root)}, 2,000 searches in {time.perf_counter() - start:.3f} s")
print(len(list(in_order(root))), "items listed")
```

`python fixed_menu.py` prints something like:

```text
height 10, 2,000 searches in 0.001 s
2000 items listed
```

A height of 10 is the best possible for 2,000 items, since log₂ 2000 is just under 11. You can also
rebuild an existing tree this way: list it with an inorder walk (written with a loop if it's deep),
then call `build_balanced()`.

**3. Pick a structure that can't degenerate.** Shuffling and rebuilding fix a tree once, but
items added later can still unbalance it. A **self-balancing tree** fixes its own shape after
every insert and delete, keeping the height O(log n) whatever the order. Chapter 14 shows how. In
Python, a sorted list with `bisect` (lesson 8.3) can't degenerate either, and for a menu of 2,000
items its O(n) inserts are fast enough.

## Recap

- Inserting keys in sorted order makes a search tree a line with height n − 1.
- Searches become O(n), building becomes O(n²), and recursive walks hit RecursionError.
- Random insertion order keeps the height a small multiple of log₂ n.
- Building from the middle of sorted data gives the smallest possible height.
- Self-balancing trees (chapter 14) keep the height O(log n) through every change.

**You now know how to spot and fix a degenerate search tree.** Next, chapter 14 builds trees that
keep themselves balanced, starting with rotations.
